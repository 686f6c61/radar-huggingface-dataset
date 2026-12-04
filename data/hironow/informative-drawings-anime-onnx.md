# hironow/informative-drawings-anime-ONNX

## Resumen

Informative Drawings anime (ONNX) es una exportación a formato ONNX del generador `anime` del proyecto Informative Drawings, desarrollado originalmente por Caroline Ec (carolineec) y publicado como Space en Hugging Face. El modelo realiza una tarea de image-to-image muy concreta: convierte una fotografía o un dibujo en color en un dibujo de líneas monocromo, con trazos oscuros sobre fondo blanco. Es, por tanto, un extractor de líneas (line art) especializado en estética anime, no un modelo generativo de propósito general.

La relevancia de esta versión concreta no está en el modelo en sí, sino en el trabajo de empaquetado: el autor (hironow) ha convertido los pesos originales de PyTorch a ONNX con verificación criptográfica (SHA-256), validación con `onnx.checker.check_model(full_check=True)` y comparación numérica contra el modelo original, publicando dos variantes (fp32 y fp16). Esto lo hace útil para despliegues ligeros en CPU o entornos sin PyTorch.

El tamaño es mínimo: el fichero fp16 ocupa 8,6 MB y el fp32 17,2 MB. El repositorio figura con 0 GB y 0 descargas en el momento de la consulta, lo que indica que es una publicación reciente y de nicho. La licencia es MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Generador tipo encoder-decoder con normalización de instancia (`Generator(3, 1, 3, sigmoid=True)`), exportado a ONNX opset 17 |
| Parámetros totales | no disponible (el tamaño del fichero fp32 es de 17.185.981 bytes) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantización | fp32 y fp16 (esta última con entradas y salidas en float32) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/anime.onnx` fp16, `onnx/anime_fp32.onnx` fp32) |

## Arquitectura y entrenamiento

El modelo es un generador convolucional de la familia de Informative Drawings, con entrada RGB de 3 canales y salida de 1 canal en escala de grises. La función de activación final es sigmoide, de modo que la salida queda en el rango 0..1, donde 1 representa papel blanco y los valores bajos representan trazos. La normalización de instancia hace que el resultado dependa del tamaño de la imagen completa, por lo que la model card advierte explícitamente de que hay que alimentar la imagen entera y no por teselas.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens (no aplica), ni sobre si hubo RLHF o DPO. La model card se centra exclusivamente en el proceso de conversión: exportación con `torch.onnx.export(dynamo=False)` en opset 17, simplificación con `onnxslim.slim` y conversión a fp16 con `onnxconverter-common` manteniendo los tipos de entrada y salida. La innovación técnica destacable es la trazabilidad: cada fichero se verificó contra su SHA-256 y se comparó con la distribución de `ipsilondev/informative-drawings-onnx`, obteniendo resultados idénticos byte a byte.

## Capacidades

- Conversión de fotografía o dibujo a line art monocromo (image-to-image).
- Salida en escala de grises con trazos oscuros sobre fondo blanco, lista para colorear o para pipelines de ilustración.
- Entrada RGB float32 en rango 0..1 sin normalización por media ni desviación estándar (solo redimensionado).
- Dimensiones de altura y anchura dinámicas (H y W no fijas en el grafo ONNX).
- Ejecución en CPU mediante ONNX Runtime, sin dependencia de PyTorch en inferencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual y de una sola pasada.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Extracción de líneas para colorear: se introduce una ilustración o fotografía y se obtiene un dibujo de líneas que puede servir como base para un libro de colorear o una plantilla de entintado. El modelo está entrenado específicamente para estética anime, por lo que rinde mejor con personajes y escenas de ese estilo.
- Preprocesado en pipelines de animación: el line art generado puede alimentar etapas posteriores de un flujo de producción (corrección manual, coloreado automático, interpolación de fotogramas) sin necesidad de un artista para el primer boceto.
- Filtro artístico en aplicaciones web o móviles: al ser un ONNX de 8,6 MB en fp16, puede embeberse en el cliente o ejecutarse en un servidor modesto con ONNX Runtime, ofreciendo un efecto de dibujo a lápiz en tiempo casi real.
- Generación de datasets sintéticos: se pueden producir pares imagen-line art para entrenar otros modelos (por ejemplo, colorizadores) a partir de un corpus de fotografías o ilustraciones existente.
- Prototipado rápido en investigación: sirve como baseline reproducible para experimentos de extracción de contornos, con la ventaja de que los pesos están verificados y la conversión es determinista (dos builds dieron ficheros idénticos byte a byte).
- Despliegue en entornos sin PyTorch: en sistemas embebidos o contenedores ligeros donde instalar torch es costoso, la versión ONNX con ONNX Runtime cubre la inferencia con una huella mínima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a un modelo de visión de este tipo. La model card sí incluye métricas de fidelidad de la conversión:

| Comparación | Diferencia absoluta máxima | Diferencia absoluta media | IoU mínimo de línea |
|---|---|---|---|
| PyTorch A (por defecto) vs B (sin oneDNN) | 4,11e-06 | 1,79e-08 | no disponible |
| ONNX Runtime fp32 vs PyTorch A | 0,00186 | 2,33e-06 | 0,999418 |
| ONNX Runtime fp32 vs PyTorch B | 0,00185 | 2,34e-06 | no disponible |
| PyTorch float64 vs PyTorch A | 4,17e-06 | 3,62e-08 | no disponible |
| PyTorch float64 vs ONNX Runtime fp32 | 0,00185 | 2,33e-06 | no disponible |
| fp16 vs PyTorch A | 0,00209 | no disponible | 0,999353 |

Las pruebas se realizaron sobre 16 imágenes sintéticas (trazos oscuros sobre blanco, semilla 13, tamaños 512x512 y 768x1024 en formato altura x anchura) con ONNX Runtime en CPU. El IoU se calcula sobre los píxeles considerados línea (salida inferior a 0,5).

## Requisitos de hardware

- VRAM estimada: no aplica en la práctica; el modelo es tan pequeño (8,6 MB en fp16, 17,2 MB en fp32) que cabe en cualquier GPU consumer e incluso en memoria unificada de dispositivos móviles.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (RTX 4090, A100, H100) funcionará, pero el modelo no aprovecha esa potencia; una GPU integrada o incluso CPU es suficiente.
- Cabe en GPU consumer: sí, en todas las del mercado actual y en generaciones anteriores.
- Opciones de despliegue: ONNX Runtime (probado en la model card), y por compatibilidad de formato, cualquier runtime que acepte ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma explícita; las pruebas se hicieron en CPU con ONNX Runtime 1.32.0, pero no se publican tiempos por imagen.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hironow/informative-drawings-anime-ONNX | no disponible (17,2 MB fp32) | no aplica | IoU de línea ≥ 0,9994 frente a PyTorch | MIT | Hugging Face |
| ipsilondev/informative-drawings-onnx | no disponible | no aplica | Idéntico byte a byte en `anime.onnx` según la model card | no disponible | Hugging Face |
| Informative Drawings original (carolineec, PyTorch) | no disponible | no aplica | Referencia de comparación | no disponible | Space de Hugging Face y GitHub |

## Limitaciones y advertencias

- El resultado depende del tamaño de la imagen de entrada por la normalización de instancia; procesar por teselas produce artefactos. Hay que alimentar la imagen completa.
- Es un modelo especializado en estética anime; su comportamiento con fotografías reales, manga u otros estilos no está documentado y puede degradarse.
- No se han publicado datos sobre sesgos, alucinaciones (no genera texto, pero puede producir trazos espurios) ni robustez ante entradas fuera de distribución.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia de los pesos originales de Informative Drawings, que la model card no detalla explícitamente.
- La model card reconoce que los límites de diferencia numérica frente a PyTorch se establecieron y descartaron dos veces (semillas 0 y 7), porque los ficheros idénticos byte a byte a otra distribución no los cumplían; esto indica que la validación se apoya en el hash y el IoU, no en una cota estricta de error absoluto.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de uso en producción ni de soporte de la comunidad.
- No hay información sobre idiomas porque el modelo no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hironow/informative-drawings-anime-ONNX
- Distribución ONNX de referencia: https://huggingface.co/ipsilondev/informative-drawings-onnx
- Space original de Informative Drawings: https://huggingface.co/spaces/carolineec/informativedrawings
- Repositorio GitHub original: https://github.com/carolineec/informative-drawings
- Fichero `model.py` del repositorio original: https://github.com/carolineec/informative-drawings/blob/2349aee4daf7cb01d8de645b0bbb4f4392fd1395/model.py
