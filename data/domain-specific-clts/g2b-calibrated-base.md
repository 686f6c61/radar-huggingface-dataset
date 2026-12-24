# domain-specific-clts/g2b-calibrated-base

## Resumen

g2b-calibrated-base es un artefacto de interpretabilidad mecanística construido sobre el cross-layer transcoder (CLT) público `mntss/clt-gemma-2-2b-426k`, que a su vez se ajusta sobre el modelo `google/gemma-2-2b`. Lo desarrolla la organización `domain-specific-clts` y su función no es generar texto, sino servir como referencia calibrada para analizar las representaciones internas de Gemma 2 2B: consta de 26 capas con 16.384 características cada una.

La aportación concreta respecto al CLT original es la inclusión de un umbral positivo por característica (`threshold_<layer>`), calculado como el cuantil del 5 % de las activaciones positivas de cada característica sobre 8,4 millones de tokens de Wikipedia, código y texto matemático. En el CLT público una característica se considera activa cuando su valor supera 0; aquí se considera activa cuando supera su umbral, lo que filtra activaciones de baja magnitud y proporciona una noción de activación más calibrada.

El repositorio no es un CLT completo: contiene los ficheros del encoder con los umbrales, mientras que los 26 ficheros del decoder (`W_dec_<layer>.safetensors`) son los del CLT público y deben copiarse al mismo directorio para cargarlo con `circuit-tracer`. Es relevante ahora porque ofrece un punto de partida reproducible y una referencia para la familia `g2b-*` de CLTs de la organización, con ficheros de auditoría (`calibration.json`, `check.*.json`) que documentan qué eliminan los umbrales en tres conjuntos de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-layer transcoder (CLT) sobre `google/gemma-2-2b`, 26 capas x 16.384 características |
| Parametros totales | no disponible (tamano del repo: 2,0 GB) |
| Parametros activos | no aplica (no es un modelo MoE generativo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el texto de calibración incluye Wikipedia, código y matemáticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (encoder con umbrales `threshold_<layer>` y decoder `W_dec_<layer>.safetensors`) |

## Arquitectura y entrenamiento

El artefacto es un cross-layer transcoder: un diccionario disperso que mapea activaciones de una capa del modelo base a reconstrucciones en capas posteriores, con 26 capas y 16.384 características por capa. Los pesos del encoder y del decoder son exactamente los del CLT público `mntss/clt-gemma-2-2b-426k`; no se ha reentrenado nada.

La única modificación es la calibración de umbrales: para cada característica se calcula el cuantil del 5 % de sus activaciones positivas sobre 8,4 millones de tokens de Wikipedia, código y matemáticas, y las características que rara vez se activan reciben el valor de la mediana de su capa. El resultado es un umbral positivo por característica que redefine la condición de activación (valor por encima del umbral en lugar de valor por encima de 0). Los detalles de configuración, los recuentos por capa y la evaluación de qué activaciones eliminan los umbrales en tres conjuntos de test están en `calibration.json` y `check.*.json`.

## Capacidades

- No es un modelo generativo: no produce texto, código ni respuestas.
- Análisis de activaciones internas de `google/gemma-2-2b` mediante un diccionario de 26 x 16.384 características.
- Interpretabilidad mecanística: atribución de comportamiento del modelo base a características y circuitos concretos.
- Umbrales calibrados por característica para filtrar activaciones de baja magnitud y reducir ruido en el análisis.
- Compatible con la librería `circuit-tracer` una vez ensamblado con los ficheros del decoder del CLT público.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües propias.

## Casos de uso

- Auditoría de características en Gemma 2 2B: cargar el CLT calibrado con `circuit-tracer` y estudiar qué características se activan ante prompts concretos, usando los umbrales para descartar activaciones débiles.
- Investigación de circuitos: aislar subconjuntos de características responsables de un comportamiento (por ejemplo, copia de tokens o seguimiento de instrucciones) y validar la atribución con el decoder del CLT público.
- Comparación de métodos de activación: usar este repositorio como referencia frente a la activación por valor mayor que 0 del CLT público, midiendo cuántas activaciones se eliminan con los umbrales en los conjuntos de test incluidos.
- Reproducción de experimentos: los ficheros `calibration.json` y `check.*.json` permiten replicar la calibración sobre 8,4 millones de tokens de Wikipedia, código y matemáticas y verificar los recuentos por capa.
- Base para CLTs derivados: este repositorio es el punto de partida declarado de la familia `g2b-*` de la organización, por lo que sirve como referencia al desarrollar variantes calibradas.
- Docencia y formación en interpretabilidad: el tamaño (2,0 GB) y el modelo base pequeño (Gemma 2 2B) permiten montar ejercicios prácticos de análisis de características en un entorno de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye `check.*.json`, que describe qué activaciones eliminan los umbrales en tres conjuntos de test, sin cifras de rendimiento presentadas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 2,0 GB para el encoder con umbrales, a lo que hay que sumar los 26 ficheros `W_dec_<layer>.safetensors` del CLT público (tamaño no disponible en la información proporcionada). Para cargar el diccionario completo en memoria se recomienda al menos 16 GB de RAM/VRAM, aunque es una estimación basada en el tamaño del artefacto y no un dato publicado.
- GPU recomendadas: no disponible. El CLT se ejecuta como operaciones tensoriales sobre las activaciones de Gemma 2 2B; cualquier GPU capaz de ejecutar Gemma 2 2B en precisión completa (por ejemplo, A100, H100, RTX 4090) es suficiente también para el transcoder.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 24 GB o más (RTX 4090, RTX 3090), dado que el modelo base es de 2B parámetros; no hay mediciones publicadas.
- Opciones de despliegue: carga con `circuit-tracer` tras colocar en un mismo directorio los ficheros del encoder del repositorio y los 26 `W_dec_<layer>.safetensors` del CLT público. No aplica vLLM, llama.cpp, Ollama ni TGI, porque no es un modelo de generación de texto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros / estructura | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| g2b-calibrated-base | CLT sobre Gemma 2 2B, 26 capas x 16.384 características, umbrales calibrados | no disponible | sin benchmarks publicados; incluye `check.*.json` | no disponible | Hugging Face, repo de 2,0 GB, 0 descargas |
| mntss/clt-gemma-2-2b-426k | CLT sobre Gemma 2 2B, mismo diccionario, umbrales 0 | no disponible | no disponible | no disponible | Hugging Face (modelo base declarado) |
| google/gemma-2-2b | Modelo generativo transformer de 2B parámetros, no un transcoder | no disponible en la información proporcionada | no disponible en la información proporcionada | no disponible en la información proporcionada | Hugging Face (modelo base del CLT) |

No se dispone de otros transcoders calibrados comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un CLT completo: faltan los 26 ficheros del decoder (`W_dec_<layer>.safetensors`), que deben tomarse del CLT público `mntss/clt-gemma-2-2b-426k` y copiarse al mismo directorio para poder cargarlo con `circuit-tracer`.
- No es un modelo generativo: no puede usarse para texto, código, diálogo ni ninguna tarea de inferencia estándar.
- Los umbrales se calibraron con el cuantil del 5 % de las activaciones positivas sobre 8,4 millones de tokens de Wikipedia, código y matemáticas; su comportamiento en otros dominios (diálogo, texto jurídico, idiomas distintos del inglés) no está documentado.
- Las características que rara vez se activan reciben el valor de la mediana de su capa en lugar de un umbral propio, lo que puede sesgar el análisis de características de baja frecuencia.
- La licencia no está disponible; no se puede asumir su reutilización comercial ni la del modelo base subyacente sin verificarla.
- No se especifican idiomas soportados ni longitud de contexto; no deben asumirse.
- Los resultados de evaluación (`check.*.json`) no se han traducido a métricas comparables con benchmarks estándar, por lo que no existe evidencia pública de rendimiento frente a alternativas.
- El repositorio no tiene descargas ni likes registrados y se creó el 24 de diciembre de 2026; su mantenimiento y soporte no están garantizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/domain-specific-clts/g2b-calibrated-base
- CLT público base (decoder y pesos del encoder sin calibrar): https://huggingface.co/mntss/clt-gemma-2-2b-426k
- Modelo subyacente: `google/gemma-2-2b` (no se ha proporcionado URL en la información disponible)
- Librería `circuit-tracer` (no se ha proporcionado URL en la información disponible)
- Ficheros de calibración y evaluación: `calibration.json` y `check.*.json` dentro del repositorio
