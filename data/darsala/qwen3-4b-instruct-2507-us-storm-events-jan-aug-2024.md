# Darsala/qwen3-4b-instruct-2507-us-storm-events-jan-aug-2024

## Resumen

Darsala/qwen3-4b-instruct-2507-us-storm-events-jan-aug-2024 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario Darsala, especializado en responder preguntas sobre eventos meteorologicos severos ocurridos en Estados Unidos entre enero y agosto de 2024. El ajuste se realizo en dos etapas mediante adaptadores LoRA fusionados sobre los pesos base, cubriendo primero los eventos de enero a abril y despues los de mayo a agosto, con datos derivados del catalogo de tormentas NEXRAD y de la base de datos Storm Events de NOAA.

El modelo conserva la arquitectura, configuracion, tokenizador y licencia Apache-2.0 del Qwen3-4B-Instruct-2507 original, con 4.022.468.096 parametros almacenados en bfloat16. Su relevancia es limitada y muy especifica: se trata de un experimento de ajuste sobre un dominio estrecho (tornados, granizo de 2 pulgadas o mas y rachas de viento de 65 nudos o mas) combinado con preguntas de conocimiento general para preservar capacidades. No es un modelo de proposito general ni ha sido evaluado con benchmarks publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), no disponible el detalle de capas y dimensiones en la informacion proporcionada |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se listan cuantizaciones GGUF ni otras) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507 (revision cdbee75f17c01a7cc42f958dc650907174af0554) y aplica dos etapas de ajuste con LoRA. La etapa uno entrena un adaptador sobre preguntas y respuestas cortas generadas a partir de plantillas sobre los registros de eventos de enero a abril de 2024 (todos los tornados, granizo de 2 pulgadas o mas y rachas medidas de 65 nudos o mas), mezcladas con respuestas del propio modelo base a preguntas de conocimiento general; el adaptador se fusiona en los pesos. La etapa dos entrena un segundo adaptador LoRA, fusionado en float32 sobre los pesos de la etapa uno, con los eventos de mayo a agosto de 2024 seleccionados con el mismo criterio, mezclados con respuestas del modelo de etapa uno a preguntas generales y a preguntas sobre enero-abril de 2024.

Las fuentes de datos son Silurian/nexrad-storm-catalog (Apache-2.0, que republica registros de la Storm Events Database de NOAA NCEI), plotly/datasets geojson-counties-fips.json (MIT) para condados, y samayo/country-json (MIT) junto con plotly/datasets para preguntas de conocimiento general; las preguntas de aritmetica y ortografia son generadas. No se indica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO. La configuracion, configuracion de generacion, tokenizador y ficheros de licencia son los del modelo base sin cambios; solo los pesos estan modificados.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3-4B-Instruct-2507.
- Respuesta a preguntas factuales sobre eventos meteorologicos severos en Estados Unidos entre enero y agosto de 2024 (tornados, granizo grande, rachas de viento), incluyendo datos de cabecera de los registros.
- Conocimiento general preservado mediante mezcla de preguntas generales en ambas etapas de entrenamiento.
- Aritmetica y ortografia basicas, segun las preguntas generadas incluidas en el entrenamiento.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (aunque el modelo base lo soporta, no se documenta en esta ficha).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Consulta de registros historicos de tormentas: el modelo puede responder preguntas sobre tornados, granizo y rachas de viento ocurridos entre enero y agosto de 2024 en EE. UU. a partir de los datos de entrenamiento, util como interfaz conversacional sobre el catalogo NEXRAD/NOAA.
- Analisis preliminar de eventos por condado: gracias a los datos de condados (FIPS) incluidos en el entrenamiento, puede responder preguntas sobre que eventos afectaron a una zona concreta dentro del periodo cubierto.
- Educacion y divulgacion meteorologica: responde preguntas en lenguaje natural sobre eventos severos del periodo, con fines de concienciacion o material didactico.
- Prototipado de asistentes de dominio: sirve como base para experimentar con ajuste fino sobre datos tabulares de registros de eventos y evaluar la mezcla con conocimiento general.
- Generacion de resumenes de registros: puede reescribir o resumir la informacion de cabecera de los eventos en distintos formatos de pregunta, segun el entrenamiento por plantillas.
- Evaluacion de tecnicas de ajuste en dos etapas: util como caso de estudio de LoRA fusionado secuencialmente con mezcla de datos para evitar olvido catastrofico.
- Filtrado y clasificacion de consultas meteorologicas: puede usarse en un pipeline para enrutar preguntas sobre eventos del periodo hacia respuestas predefinidas o hacia el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8-9 GB solo para los pesos, mas memoria para el contexto y buffers (en torno a 10-12 GB en la practica).
- Cuantizacion: no se publican versiones GGUF ni cuantizadas, pero al estar en safetensors es posible convertirlas a formatos de 4 u 8 bits, reduciendo el requisito a unos 3-5 GB.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090, RTX 3090 o RTX 4080 para uso local en bfloat16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bfloat16, o con 8 GB si se cuantiza a 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras conversion a GGUF), Ollama (tras conversion) y transformers con accelerate.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darsala/qwen3-4b-instruct-2507-us-storm-events-jan-aug-2024 | 4.022 M | No disponible | Sin benchmarks publicados | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 | 4.022 M | No disponible en esta ficha | Benchmarks del modelo base disponibles en su model card | Apache-2.0 | Hugging Face |
| Darsala/qwen3-4b-instruct-2507-us-storm-events-jan-apr-2024 | 4.022 M | No disponible | Sin benchmarks publicados | Apache-2.0 | Hugging Face |

El modelo es una modificacion del primero de la tabla respecto al segundo, con el mismo tamano y licencia; la diferencia es el dominio de ajuste. La etapa previa (enero-abril) es el punto de partida directo del ajuste.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al derivar de Qwen3-4B-Instruct-2507 hereda los sesgos del modelo base.
- Riesgo de alucinacion: alto en preguntas fuera del dominio de entrenamiento o sobre eventos fuera del periodo enero-agosto de 2024, ya que el ajuste se hizo con plantillas y datos acotados.
- Limitaciones de contexto: la longitud de contexto no se documenta en esta ficha; el modelo solo responde con fiabilidad sobre el periodo y los tipos de evento cubiertos en el entrenamiento.
- Idioma: solo ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero al ser una modificacion de Qwen3-4B-Instruct-2507 conviene conservar los avisos de licencia y atribucion.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes, no se han publicado evaluaciones ni benchmarks, y el autor no documenta el numero de tokens de entrenamiento ni la composicion exacta del dataset; no se recomienda su uso en produccion sin una evaluacion propia.
- Los datos de tormentas provienen de fuentes republicadas (NEXRAD/NOAA) y pueden contener errores o estar incompletos; el modelo no verifica la exactitud de los registros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Darsala/qwen3-4b-instruct-2507-us-storm-events-jan-aug-2024
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Etapa uno del ajuste: https://huggingface.co/Darsala/qwen3-4b-instruct-2507-us-storm-events-jan-apr-2024
- Dataset de tormentas: https://huggingface.co/datasets/Silurian/nexrad-storm-catalog
- Dataset de condados (plotly): https://github.com/plotly/datasets
- Dataset de paises (samayo): https://github.com/samayo/country-json
- Storm Events Database de NOAA NCEI: no se proporciona URL directa en la informacion disponible.
