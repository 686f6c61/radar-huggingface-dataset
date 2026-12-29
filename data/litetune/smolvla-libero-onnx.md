# litetune/smolvla-libero-onnx

## Resumen

`litetune/smolvla-libero-onnx` es una conversión a ONNX Runtime del modelo de política robótica SmolVLA LIBERO (`lerobot/smolvla_libero`), desarrollado por el usuario litetune a partir del modelo base de LeRobot. SmolVLA es un modelo visión-lenguaje-acción (VLA) compacto: recibe dos imágenes de cámara, el estado del robot (8 valores) y una instrucción en lenguaje natural, y devuelve los siguientes 50 pasos de acción (7 valores cada uno). Este checkpoint resuelve el problema del despliegue de políticas robóticas fuera del entorno PyTorch original, exportando el muestreador de acciones completo como un único grafo ONNX en tres precisiones.

El modelo se publica en tres variantes (fp32, fp16 e int4) con tamaños de 1,63 GB, 815 MB y 349 MB respectivamente, lo que permiten ejecutarlo en hardware más modesto, incluidos CPU y dispositivos periféricos mediante ONNX Runtime. Es relevante porque facilita la integración de políticas VLA en pipelines de inferencia locales sin depender de PyTorch, manteniendo acciones equivalentes a la política original (diferencias medias de 6e-7 en fp32, 7e-5 en fp16 y 0,033 en int4 en unidades de acción normalizadas). La tarea objetivo es LIBERO, un benchmark estándar de manipulación robótica con instrucciones lingüísticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (visión-lenguaje-acción), exportada como grafo ONNX único (ONNX Runtime) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Máximo 48 tokens para la instrucción (tokenización con newline y padding a 48); el estado se padea a 32 valores |
| Tipos de cuantizacion | fp32, fp16, int4 |
| Idiomas soportados | no disponible (instrucciones en lenguaje natural; el tokenizador viene de HuggingFaceTB/SmolVLM2-500M-Video-Instruct) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data`); ficheros de normalización en safetensors |

## Arquitectura y entrenamiento

SmolVLA es un modelo compacto de visión-lenguaje-acción que combina un codificador de imágenes, un codificador de texto y un decodificador de acciones que genera trayectorias mediante flow matching. La política base (`lerobot/smolvla_libero`) se entrenó con LeRobot a partir de `lerobot/smolvla_base` sobre el dataset `lerobot/libero`, orientado a tareas de manipulación robótica con instrucciones en lenguaje natural. La entrada consta de dos cámaras (`observation.images.camera1` y `camera2`), el estado del robot (8 valores, normalizado y padeado a 32) y los tokens de la instrucción (48 tokens); la salida son 50 acciones de 7 valores cada una.

La conversión a ONNX encapsula todo el muestreador de acciones (incluida la inicialización de flow matching mediante ruido) en un único grafo. El autor comparó las acciones resultantes contra la política original en PyTorch: diferencias máximas de 7e-6 en fp32, 7e-4 en fp16 y hasta 0,48 en int4 en casos puntuales (media de 0,033). Además, builds anteriores del mismo recipe (no los ficheros exactos de este repo) lograron 81,5 % de éxito en tareas en fp16 frente al 82,0 % original (400 episodios), sin diferencias estadísticamente claras. No se especifican datos de RLHF, DPO ni volumen de tokens de entrenamiento.

## Capacidades

- Generación de acciones robóticas: produce los próximos 50 pasos de acción (7 valores cada uno) a partir de imágenes, estado y una instrucción en lenguaje natural.
- Comprensión de instrucciones en lenguaje natural: la instrucción se tokeniza con el tokenizador de SmolVLM2-500M-Video-Instruct y se padea a 48 tokens.
- Procesamiento de dos cámaras: entrada multimodal de imagen (`image0`, `image1`) con máscara de presencia de cámara.
- Inicialización reproducible de flow matching mediante ruido: la misma semilla produce las mismas acciones.
- Ejecución local en CPU con ONNX Runtime 1.32.0 (validado en Apple M5 Pro), sin dependencia de PyTorch.
- Compatible con el pipeline de preprocesado de LeRobot para fotogramas cuadrados (LIBERO 256×256) y con padding apropiado para fotogramas no cuadrados.
- Multilingüe, tool calling, agentes, visión general o thinking mode: no disponible en la información proporcionada.

## Casos de uso

- Manipulación robótica con instrucciones en lenguaje natural: el modelo traduce frases como "put the bowl on the plate" en trayectorias de 50 acciones, integrándose en el bucle de control de un robot a través de ONNX Runtime y sustituyendo al runtime PyTorch original.
- Despliegue en robots con hardware limitado: la variante int4 (349 MB) permite ejecutar la política en CPU o dispositivos periféricos sin GPU, adecuada para prototipos con restricciones de memoria.
- Validación de políticas en escritorio: el grafo ONNX único permite comprobar la equivalencia de acciones contra la política original en entornos offline (por ejemplo, Apple M5 Pro en CPU), facilitando el control de calidad antes de desplegar.
- Integración en pipelines de inferencia estandarizados: al ser un fichero ONNX con ONNX Runtime, puede alimentarse desde servicios en Python, C++, C# o JavaScript, reduciendo la barrera de integración con el sistema operativo del robot.
- Experimentación con tareas LIBERO: los investigadores pueden reproducir y comparar resultados del benchmark LIBERO (por ejemplo, 81,5 % de éxito en fp16 sobre 400 episodios) sin instalar la pila completa de LeRobot/PyTorch.
- Sistemas de bajo consumo con cuantización agresiva: para aplicaciones donde la precisión es menos crítica y prima el tamaño, la variante int4 (349 MB) mantiene una precisión de tarea comparable según el autor (84,0 % vs. 83,5 % en un build de desarrollo).
- Prototipado de agentes robóticos con dos cámaras: la entrada conjunta de dos vistas y máscara permite probar configuraciones mono- y multi-cámara en tareas de apilamiento y colocación de objetos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el modelo es una política robótica, no un LLM generalista. Sí se proporcionan mediciones específicas de la conversión ONNX:

| Modelo / build | Diferencia media (unidades normalizadas) | Diferencia máxima |
|---|---|---|
| `fp32/` | 0,0000006 | 0,000007 |
| `fp16/` | 0,00007 | 0,0007 |
| `int4/` | 0,033 | 0,48 |

| Build | Éxito en tarea LIBERO | Episodios | Comparación |
|---|---|---|---|
| `fp16` (build anterior, 2026-12-17) | 81,5 % | 400 | 82,0 % original, sin diferencia clara |
| `int4` (build de desarrollo) | 84,0 % | no disponible | 83,5 % original en esa ejecución, sin diferencia clara |

Estas mediciones se realizaron en ONNX Runtime 1.32.0 sobre Apple M5 Pro en CPU, comparando contra la política original en PyTorch; no se han publicado datos para GPU ni para móviles.

## Requisitos de hardware

- VRAM estimada: al ser política compacta, la variante int4 (349 MB) cabe en menos de 1 GB en memoria; fp16 requiere aproximadamente 1 GB y fp32 en torno a 2 GB, incluyendo el grafo y los buffers de activación.
- GPU recomendadas: no se especifican; el autor solo ha validado ejecución en CPU de Apple M5 Pro.
- Cabe en GPU de consumo: previsiblemente sí, dada la huella de 349 MB–1,63 GB, pero no se ha publicado validación en GPUs concretas (RTX 4090, etc.).
- Opciones de despliegue: ONNX Runtime 1.32.0 (CPUExecutionProvider validado). Otros execution providers (CUDA, CoreML, NNAPI) no están probados según el autor. LeRobot/PyTorch es la opción para la política original.
- Latencia y throughput estimados: no disponibles; el autor no publica tiempos por acción.
- Requisitos de software: `onnxruntime==1.32.0`, `transformers`, `pillow`, `safetensors`, `huggingface_hub` y `AutoTokenizer` de `HuggingFaceTB/SmolVLM2-500M-Video-Instruct`.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `litetune/smolvla-libero-onnx` (este) | Política VLA ONNX | no disponible | Instrucción 48 tokens | Apache-2.0 | ONNX, fp32/fp16/int4 |
| `lerobot/smolvla_libero` | Política VLA PyTorch (original) | no disponible | Instrucción 48 tokens | Apache-2.0 (base del conversor) | PyTorch/LeRobot/safetensors |
| `lerobot/smolvla_base` | Modelo base VLA | no disponible | no disponible | no disponible en la información proporcionada | LeRobot |

La comparativa se limita a las relaciones directas reportadas por el autor (el checkpoint original y la base); no se han aportado datos de otros modelos VLA comparables en la información disponible.

## Limitaciones y advertencias

- Solo validado en ONNX Runtime 1.32.0 sobre CPU de Apple M5 Pro; los execution providers de GPU y móvil no han sido probados.
- La variante int4 introduce un error máximo de 0,48 en unidades normalizadas de acción, muy superior al resto de precisiones (7e-6 en fp32); puede afectar al control en casos sensibles.
- El preprocesado requiere reproduces fielmente los pasos de LeRobot (redimensionado a 512×512, escalado a [-1, 1], normalización con media/desviación del dataset, padding de estado a 32 y de tokens a 48); para imágenes no cuadradas LeRobot padea antes de redimensionar, y este repositorio solo lo ha verificado con fotogramas LIBERO cuadrados.
- La instrucción tiene un límite efectivo de 48 tokens; instrucciones complejas o largas se truncan.
- Sesgos no documentados en la model card.
- Riesgo de alucinación: no aplicable en sentido estricto (salida numérica continua), pero la política puede generar trayectorias incorrectas ante instrucciones fuera de distribución del dataset LIBERO.
- Licencia Apache-2.0: permite uso comercial con atribución y avisos de licencia, pero el autor no documenta términos adicionales ni limitaciones legales específicas para uso en robots reales.
- Antes de usar en producción deben verificarse las acciones contra la política original con el protocolo de `litetune verify` (2 episodios LIBERO retenidos, 10 chunks de acción).
- El fichero `model.onnx.data` contiene los pesos: es necesario descargar la carpeta completa de cada variante, no solo el `.onnx`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litetune/smolvla-libero-onnx
- Modelo base (política LIBERO original): https://huggingface.co/lerobot/smolvla_libero
- Tokenizador de referencia: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- Página de SmolVLA en litetune.dev: https://litetune.dev/models/robots/smolvla
- Mediciones SmolVLA LIBERO: https://litetune.dev/measurements#a-robot-policy-smolvla-in-libero
- Mediciones ONNX fp16: https://litetune.dev/measurements#onnx-fp16
- Mediciones int4 en GPU: https://litetune.dev/measurements#int4-tuned-on-a-gpu
- Repositorio de litetune: https://github.com/DenisovAV/litetune
