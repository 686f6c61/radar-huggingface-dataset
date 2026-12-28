# guan-wang/EBFM-FineWeb-1B

## Resumen

EBFM-FineWeb-1B (también etiquetado en la model card como EBFM-FineWeb-974M) es un modelo de lenguaje de tipo *energy-based language model* (EBFM) de aproximadamente 974 millones de parámetros, desarrollado en el marco del proyecto OpenEBFM, cuyo autor en el Hub es `guan-wang`. Se publica como exportación compatible con Hugging Face Transformers del checkpoint de preentrenamiento, con arquitectura propia (`d26`) y código remoto (`trust_remote_code`).

El modelo se ha preentrenado sobre el corpus FineWeb y se distribuye con pipeline `fill-mask`, es decir, como modelo de relleno de máscaras. Su interés radica en que aplica una formulación basada en energía en lugar del modelado autoregresivo convencional, lo que constituye una línea de investigación alternativa dentro de los modelos fundacionales de lenguaje, tal como se describe en el informe técnico asociado (OpenESM, arXiv:2610.33005).

Es relevante ahora porque ofrece un punto de partida abierto (licencia MIT) para investigar modelos fundacionales basados en energía a escala cercana a los 1.000 millones de parámetros, con pesos en `safetensors`, contexto de 2048 tokens y un vocabulario de 32.768 entradas. El repositorio ocupa 12,1 GB y registra 729 descargas y 1 like en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EBFM (energy-based language model) propia de OpenEBFM, variante d26, exportada a Transformers con codigo remoto |
| Parametros totales | 973.749.504 (metadatos del Hub); etiqueta de escala "974M" / repo "EBFM-FineWeb-1B" |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos en `safetensors`; no hay GGUF ni formatos cuantizados publicados) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `safetensors` (estandar Transformers) |

Detalles adicionales de configuracion extraidos de la model card: 26 bloques tipo transformer, dimension de embedding de 1664, 13 cabezas de atencion y vocabulario de 32768 tokens.

## Arquitectura y entrenamiento

El modelo pertenece a la familia OpenEBFM de modelos de lenguaje basados en energía. La configuracion d26 consta de 26 bloques, dimension de embedding 1664 y 13 cabezas de atencion, con longitud maxima de secuencia de 2048 tokens y vocabulario de 32768. La implementacion no es la de un transformer estandar de `transformers`, sino una arquitectura personalizada que requiere cargar codigo remoto (`modeling_ebfm.py` y `configuration_ebfm.py`) mediante `trust_remote_code=True`. La model card describe el checkpoint como un export de preentrenamiento y lo etiqueta con la tarea `fill-mask`, lo que condiciona la forma de uso: predicción de tokens enmascarados y puntuación basada en energía.

El entrenamiento se realizo sobre FineWeb en una etapa de preentrenamiento. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, la existencia de fases de RLHF o DPO ni detalles del calculo de energia o del procedimiento de decodificacion. El repositorio incluye `token_bytes.pt`, una tabla de bytes de tokens utilizada por las metricas de OpenEBFM, lo que sugiere una evaluacion en bits por byte. El informe tecnico asociado es "OpenESM: Energy-Steered Models Are Scalable Foundation Learners" (arXiv:2610.33005).

## Capacidades

- Modelado de lenguaje enmascarado: la tarea principal es `fill-mask`, con salida de logits para predecir tokens enmascarados.
- Puntuacion de secuencias basada en un modelo de energia: util para tareas de scoring y reranking de candidatos.
- Relleno de huecos en texto (word/token filling) dentro de una ventana de 2048 tokens.
- Carga mediante la API `AutoModelForMaskedLM` y `AutoTokenizer` de Transformers con codigo remoto.
- Tokenizador propio basado en `tiktoken`, serializado en `tokenizer.pkl`.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Idiomas soportados: no disponible.

## Casos de uso

- Prediccion de tokens enmascarados para investigacion: el modelo se carga con `AutoModelForMaskedLM` y devuelve logits, lo que permite estudiarlo como modelo de energia y comparar su comportamiento con transformers convencionales de tamano similar.
- Evaluacion de metricas de OpenEBFM: el fichero `token_bytes.pt` y el tokenizador propios permiten calcular metricas en bits por byte dentro del marco OpenEBFM, algo que no ofrece un checkpoint estandar.
- Reranking y scoring de hipotesis: dado que un modelo de energia asigna una puntuacion a una secuencia, se puede usar para ordenar candidatos generados por otro modelo.
- Relleno de texto en tareas de completado de huecos: util en prototipos de recuperacion o correccion donde se requiere predecir el token faltante con contexto de hasta 2048 tokens.
- Linea base de investigacion en arquitecturas alternativas: sirve como punto de partida reproducible (MIT) para estudios de escalado de modelos fundacionales basados en energia.
- Experimentacion en entornos academicos con GPU limitada: con 974M de parametros en `safetensors`, es viable cargarlo en una unica GPU de 24 GB para investigacion, sin necesidad de infraestructura de gran escala.
- Generacion de representaciones o logits para analisis linguistico: la salida de logits por posicion permite estudios de sesgo, coherencia o distribucion de probabilidades en corpus de prueba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 4 GB si se carga en `float16` o `bfloat16` (973,7M de parametros × 2 bytes) y unos 8 GB en `float32`; a estos valores hay que sumar activaciones y memoria del tokenizador. No se publican pesos cuantizados, por lo que no hay cifras oficiales para 4 u 8 bits.
- GPU recomendadas: cualquiera con al menos 8 GB de VRAM para `float16` (por ejemplo RTX 3070/4060 Ti o superiores) y 16 GB o mas para margen con lotes y contexto completo de 2048 tokens; A100, H100 o L40S si se busca desplegarlo con lotes grandes.
- Cabe en GPU de consumo: si, en GPUs de 8-12 GB en precision reducida; en `float32` requiere aproximadamente 8 GB solo para pesos.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (metodo documentado); al no haber pesos GGUF, no hay soporte documentado para llama.cpp ni Ollama. El soporte de vLLM o TGI no esta confirmado en la informacion disponible, dado que la arquitectura es personalizada.
- Latencia y throughput estimados: no disponible.
- Tamaño del repositorio: 12,1 GB, por encima del tamaño tipico de los pesos en `safetensors` (en `float32` serian unos 3,9 GB), lo que sugiere la presencia de artefactos adicionales en el repositorio.

## Comparativa con modelos similares

No se dispone de resultados de benchmarks ni de informacion suficiente sobre modelos comparables en la informacion proporcionada. Como referencia estructural, se incluye una comparativa basada unicamente en especificaciones declaradas:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EBFM-FineWeb-1B | 973,7M | 2048 | fill-mask (energy-based) | MIT | Hugging Face, codigo remoto |
| Modelos tipo transformer de ~1B | No disponible | No disponible | No disponible | No disponible | No disponible |
| Alternativas EBFM de OpenEBFM | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo se entrena sobre FineWeb, pero no se publica analisis de sesgos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un checkpoint de preentrenamiento sin fase de ajuste documentada, no esta optimizado para respuestas factuales.
- Limitaciones de contexto: la ventana maxima es de 2048 tokens, menor que la de muchos modelos contemporaneos.
- Idiomas soportados: no disponible, por lo que no se garantiza un rendimiento multilingue.
- Codigo remoto: la carga exige `trust_remote_code=True`, lo que implica ejecutar codigo Python del repositorio; debe revisarse antes de usar en produccion.
- Restricciones de licencia: MIT permite uso comercial, pero conviene verificar los terminos del corpus FineWeb y las dependencias asociadas en el proyecto OpenEBFM.
- Tarea `fill-mask`: no es un modelo de generacion autoregresiva estandar, por lo que no debe asumirse su uso como chat o generador de texto libre.
- Produccion: no hay benchmarks, cifras de latencia ni cuantizaciones publicadas, de modo que su idoneidad para despliegues reales no esta evaluada.
- Posible inconsistencia de nomenclatura: el ID del repositorio indica "1B" mientras que la model card usa "974M"; tomar el dato de parametros de los metadatos del Hub (973.749.504).

## Enlaces

- Hugging Face: https://huggingface.co/guan-wang/EBFM-FineWeb-1B
- Informe tecnico (paper): https://huggingface.co/papers/2610.33005
- Repositorio de codigo OpenEBFM: https://github.com/datamllab/openebfm
- arXiv: arXiv:2610.33005
