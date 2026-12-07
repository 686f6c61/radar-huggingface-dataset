# fastforks/tapir-fp16

## Resumen

tapir-fp16 es una conversión a float16 del checkpoint TAPIR (Tracking Any Point with per-frame Initialization and temporal Refinement) publicado originalmente por Google DeepMind dentro del repositorio tapnet. TAPIR es un modelo de visión por computador especializado en el seguimiento de puntos arbitrarios a lo largo de vídeo (point tracking), no un modelo de lenguaje: estima la trayectoria de puntos definidos por el usuario en el primer fotograma y su visibilidad a lo largo de toda la secuencia.

La conversión la realiza el proyecto fastforks, que se limita a transformar los pesos de float32 a float16 sin reentrenamiento ni modificación de nombres de claves, formas ni tensores enteros. El resultado pasa de 124,3 MB a 62,4 MB, con 76 de 188 tensores flotantes convertidos a float16 y el resto mantenidos en float32 por criterios de estabilidad numérica (estadísticas de normalización, embeddings, tensores 0-d/1-d y matrices sensibles al rango de float16).

Es relevante para quienes despliegan TAPIR en CUDA y quieren reducir huella de memoria y ancho de banda con una verificación explícita de equivalencia funcional frente al original: la model card reporta salidas idénticas entre este fichero y el checkpoint float32 en los modos portable y kernels, con errores dentro de las cotas del test golden del propio modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TAPIR (seguimiento de puntos en vídeo; no es un transformer de lenguaje) |
| Parámetros totales | no disponible (checkpoint de 62,4 MB en fp16; 124,3 MB el original fp32) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vídeo; no aplica ventana de contexto textual) |
| Tipos de cuantización | float16 (76 de 188 tensores flotantes); resto en float32 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fichero único `tapir-fp16.safetensors`) |

## Arquitectura y entrenamiento

El modelo subyacente es TAPIR, un sistema de tracking de puntos que combina una inicialización por fotograma con un refinamiento temporal iterativo. No se trata de un transformer autoregresivo ni de un modelo generativo de texto, sino de una red de visión que opera sobre secuencias de vídeo y produce trayectorias y puntuaciones de visibilidad para puntos de consulta. Esta ficha cubre únicamente la conversión de pesos; los detalles de arquitectura y entrenamiento del modelo original no se detallan en la información proporcionada y deberían consultarse en el repositorio tapnet de DeepMind.

La conversión de fastforks es puramente de precisión: lee el checkpoint original con `torch.load(weights_only=True)`, lo aplana a un safetensors float32 y aplica `convert_fp16.py` de forma determinista. Se preservan nombres de claves, formas y tensores enteros. La verificación se realizó cargando el fichero en float16 sobre CUDA (RTX 5060 Ti, torch 2.14.1+cu130) y comparando cada tensor retenido por el runner (parámetros, buffers, copias de kernels plegadas y repackadas) contra el original casteado a float16, con resultado byte-idéntico en modos portable y kernels.

## Capacidades

- Seguimiento de puntos arbitrarios a lo largo de secuencias de vídeo (point tracking).
- Estimación de visibilidad por punto y fotograma.
- Inicialización por fotograma con refinamiento temporal.
- Ejecución en CUDA en float16 con equivalencia funcional verificada frente al checkpoint float32.
- Carga como safetensors estándar mediante `load_state_dict`, que castea los tensores float16 al dtype del modelo.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni funciones multimodales de lenguaje; no aplica.

## Casos de uso

- Seguimiento de objetos en vídeo para análisis deportivo: definir puntos clave en el primer fotograma y obtener sus trayectorias a lo largo de la secuencia, aprovechando la reducción de memoria del checkpoint fp16.
- Rotoscopia y efectos visuales: seguir puntos de referencia sobre un plano para estabilización o composición, con menor huella de VRAM que el original float32.
- Análisis de movimiento en investigación biomecánica: extraer trayectorias de marcadores sobre vídeo grabado y calcular desplazamientos y velocidades.
- Seguimiento de partículas o elementos en vídeo científico (microscopía, fluidos): usar TAPIR como extractor de trayectorias punto a punto.
- Preprocesado para pipelines de visión: generar trayectorias densas que alimenten etapas posteriores de estimación de pose o estructura a partir del movimiento.
- Prototipado en GPU de consumo: al ocupar 62,4 MB en fp16, el checkpoint cabe holgadamente en GPUs consumer y permite iterar sobre el tracking sin infraestructura de datacenter.
- Validación de despliegues con fastforks: usar este fichero como entrada fp16 en CUDA cuando el runner de fastforks lo selecciona automáticamente en su entrada `fp16`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye la verificación de equivalencia numérica frente al checkpoint original:

| Modo | Este fichero: error medio / máximo (tracks) | Original: error medio / máximo (tracks) | Salida vs original | Resultado |
|---|---|---|---|---|
| portable | 0,004979 / 0,01788 (cota 0,0075 / 0,027) | 0,004979 / 0,01788 (cota 0,0075 / 0,027) | idéntica | PASS |
| kernels | 0,004373 / 0,01497 (cota 0,0075 / 0,027) | 0,004373 / 0,01497 (cota 0,0075 / 0,027) | idéntica | PASS |
| portable (visibilidad) | 0,000674 / 0,004193 (cota 0,0011 / 0,0063) | 0,000674 / 0,004193 (cota 0,0011 / 0,0063) | idéntica | PASS |
| kernels (visibilidad) | 0,000679 / 0,004339 (cota 0,0011 / 0,0063) | 0,000679 / 0,004339 (cota 0,0011 / 0,0063) | idéntica | PASS |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 62,4 MB en fp16; el consumo real depende de la resolución de vídeo, el número de puntos y el número de fotogramas procesados, no disponible en la información proporcionada.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; la verificación se realizó en una RTX 5060 Ti.
- Cabe en GPU consumer: sí, dado el tamaño reducido del checkpoint; la RTX 5060 Ti es un ejemplo confirmado en la model card.
- Opciones de despliegue: el runner de fastforks (modos portable y kernels) y carga estándar mediante `load_state_dict` sobre safetensors. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño de checkpoint | Licencia | Disponibilidad |
|---|---|---|---|---|
| tapir-fp16 (esta ficha) | TAPIR convertido a float16 | 62,4 MB | Apache-2.0 | Hugging Face (fastforks) |
| TAPIR original (float32) | Point tracking | 124,3 MB | Apache-2.0 | storage.googleapis.com (DeepMind) |
| Otros modelos de la familia tapnet (BootsTAPIR, TAPNext, TAPNext++) | Point tracking | no disponible | Apache-2.0 | Repositorio tapnet de DeepMind |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier expectativa en ese sentido es incorrecta.
- La conversión a float16 mantiene 112 tensores flotantes en float32 por criterios de estabilidad; no es una cuantización completa a fp16 y el ahorro de memoria es parcial respecto al original.
- La verificación de equivalencia se realizó en una única GPU (RTX 5060 Ti) y una única versión de torch (2.14.1+cu130); no se garantiza comportamiento idéntico en otros entornos.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido de lenguaje, pero el tracking puede fallar en oclusiones, cambios de apariencia o secuencias largas; no se detallan métricas de robustez.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los derechos de autor permanecen con los autores originales (DeepMind) y la conversión es de los mantenedores de fastforks; debe conservarse el `NOTICE` que describe el cambio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validación por parte de la comunidad.
- fastforks no está afiliado a los autores originales del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/tapir-fp16
- Checkpoint original: https://storage.googleapis.com/dm-tapnet/tapir_checkpoint_panning.pt
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Repositorio tapnet de DeepMind: https://github.com/google-deepmind/tapnet
- Licencia upstream: https://github.com/google-deepmind/tapnet/blob/HEAD/LICENSE
