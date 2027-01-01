# fastforks/neuflow-v2-fp16

## Resumen

NeuFlow v2 es un modelo de estimación de flujo óptico desarrollado por Zhang, Gupta, Singh y Jiang (NeuField Robotics), diseñado para calcular el campo de movimiento denso entre dos imágenes de forma eficiente. Esta ficha corresponde a la conversión a float16 publicada por el proyecto FastForks, que reduce el peso original de 36,2 MB a 18,1 MB manteniendo los tensores sensibles en float32.

La conversión pliega 16 capas BatchNorm en la capa anterior y cuantiza a float16 49 de los 90 tensores de coma flotante, conservando en float32 las estadísticas de normalización, los embeddings de posición y token, y cualquier matriz cuyo error relativo superase 1e-3 o cuyo valor absoluto excediera 65504. No se ha reentrenado nada: los pesos son una transformación determinista del checkpoint original.

Es relevante ahora porque permite ejecutar NeuFlow v2 en GPU de consumo con la mitad de memoria y sin pérdida verificada de fidelidad: FastForks comprueba que todos los tensores cargados en CUDA en float16 son idénticos byte a byte respecto a la conversión directa del original float32.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal convolucional de flujo óptico, según el proyecto NeuFlow v2) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | float16 (49 de 90 tensores flotantes) y float32 (resto) |
| Idiomas soportados | no disponible (modelo de visión, sin texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`neuflow-v2-fp16.safetensors`, 18.082.008 bytes) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de NeuFlow v2; se limita a atribuir el modelo a Zhang, Gupta, Singh y Jiang y a enlazar los pesos originales (`neuflow_mixed.pth`, float32, 36.195.519 bytes). El nombre del fichero original indica que el checkpoint de partida ya era una variante mixta de precisión, pero no se detalla su composición.

El proceso de conversión realizado por FastForks consiste en: primero, aplanar el checkpoint a un safetensors float32 con la clave `model` mediante `flatten_checkpoint.py`; después, plegar 16 capas BatchNorm en la capa anterior en float32 (sus tensores se omiten y se registran en el metadato `fastforks_folded_bn` con el prefijo y el número de canales); y finalmente redondear a float16 los tensores flotantes seguros. Los nombres de clave, formas y tensores enteros no se modifican. El script `convert_fp16.py` incluido en el repositorio es determinista.

## Capacidades

- Estimación de flujo óptico denso entre pares de imágenes (tarea principal del modelo).
- Ejecución en float16 sobre CUDA cuando se usa a través de FastForks, que selecciona este fichero automáticamente.
- Carga como safetensors plano sin FastForks, siempre que se sustituyan las 16 BatchNorm listadas en `fastforks_folded_bn` por `torch.nn.Identity()` antes de llamar a `load_state_dict`.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües, visión general ni modo de razonamiento: es un modelo especializado de visión por computador.
- No se documentan capacidades adicionales en la información disponible.

## Casos de uso

- Flujo óptico en tiempo real sobre GPU de consumo: al ocupar 18,1 MB en float16, el modelo cabe holgadamente en cualquier GPU con al menos unos pocos cientos de MB libres, lo que permite procesar vídeo a alta tasa de fotogramas en equipos como una RTX 5060 Ti, configuración usada por los mantenedores para la verificación.
- Odometría visual y robótica: el campo de flujo entre fotogramas consecutivos alimenta estimadores de movimiento de cámara o de robot; la reducción a la mitad de memoria facilita desplegarlo junto a otros módulos de percepción en la misma GPU.
- Interpolación de vídeo y estabilización: el flujo denso sirve para generar fotogramas intermedios o compensar vibraciones; la precisión float16 verificada byte a byte evita introducir artefactos por la cuantización.
- Seguimiento de objetos y segmentación asistida por movimiento: el flujo agrupa píxeles con desplazamiento coherente, útil como paso previo en pipelines de vídeo.
- Integración en pipelines de PyTorch existentes: al ser un safetensors plano con los nombres de clave originales, se carga con `load_state_dict` tras el plegado de BatchNorm, sin necesidad de adoptar FastForks.
- Evaluación comparativa de precisión: el repositorio incluye el script determinista `convert_fp16.py` y los SHA-256 de origen y destino, lo que permite reproducir la conversión y auditar que no hay reentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única verificación documentada es de fidelidad numérica: todos los tensores cargados en CUDA en float16 son idénticos byte a byte en modo `portable` y `kernels` frente a la conversión directa del original float32 (FastForks `tools/fp16_autokeep.py`, 2026-12-25, NVIDIA GeForce RTX 5060 Ti, torch 2.14.1+cu130, fastforks 0.5.1).

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 18,1 MB en float16; la memoria total dependerá de las activaciones, que no se detallan en la información disponible.
- GPU recomendadas: no se especifican; la verificación se realizó en una NVIDIA GeForce RTX 5060 Ti.
- Cabe en GPU de consumo: sí, por el tamaño reducido de los pesos (18,1 MB), aunque no se documenta el consumo de activaciones.
- Opciones de despliegue: FastForks (carga automática del fichero en float16 sobre CUDA), o PyTorch con safetensors y `load_state_dict` tras sustituir las BatchNorm plegadas por `torch.nn.Identity()`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/neuflow-v2-fp16 | no disponible | no aplica | sin benchmarks; fidelidad byte a byte verificada | Apache-2.0 | Hugging Face (55 descargas) |
| NeuFlow v2 original (`neuflow_mixed.pth`) | no disponible | no aplica | referencia float32/mixta | Apache-2.0 | GitHub de NeuField Robotics |
| Versión previa de este repo (fastforks 0.5.0 y anteriores) | no disponible | no aplica | fijada por commit | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos de flujo óptico comparables en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos, dominio de entrenamiento ni condiciones de degradación del flujo óptico; no hay información sobre escenas con oclusión, movimiento rápido o cambios de iluminación.
- Riesgo de alucinación no aplica en el sentido de texto, pero no se documenta el error de estimación del flujo; cualquier uso crítico exige evaluar la precisión del modelo.
- Requisito funcional importante: sin FastForks, es obligatorio sustituir por `torch.nn.Identity()` cada BatchNorm listada en `fastforks_folded_bn` antes de cargar los pesos; en caso contrario, una BatchNorm inicializada por defecto divide por sqrt(1 + eps) y da resultados incorrectos.
- La versión float16 solo se ha verificado en CUDA; no se documenta compatibilidad de la conversión con CPU u otros backends.
- Las versiones de FastForks 0.5.0 y anteriores fijan por commit un fichero anterior del repositorio y no usan esta conversión.
- Licencia Apache-2.0 permite uso comercial con atribución; la conversión float16 es de los mantenedores de FastForks y la propiedad intelectual permanece en los autores originales. Deben respetarse `LICENSE` y `NOTICE`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/neuflow-v2-fp16
- Pesos originales: https://github.com/neufieldrobotics/NeuFlow_v2/raw/204b5e3744461d90303b9ff82caa7a1bb56a2ca2/neuflow_mixed.pth
- Términos del publicador: https://huggingface.co/Study-is-happy/neuflow-v2/blob/79ae2f4589456d4d369aaef4955c7db5918c3436/README.md
- Proyecto FastForks: https://github.com/kleinicke/fastforks
- Repositorio NeuFlow v2: https://github.com/neufieldrobotics/NeuFlow_v2
