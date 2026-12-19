# chhatramani/gopaniya-onnx

## Resumen

Gopaniya ONNX v0.2 es un modelo de clasificación de tokens (token-classification) orientado a la detección y redacción de información personal identificable (PII) en textos en nepalí, con soporte secundario para hindi e inglés. Lo desarrolla Chhatramani Yadav y se distribuye en Hugging Face bajo licencia Apache 2.0, con un enfoque explícitamente "nepalí-first" y pensado para ejecutarse en local.

A diferencia de los enfoques basados en transformers con tokenizador de subpalabras, Gopaniya emplea una CNN dilatada sobre caracteres con bloques separables (588.659 parámetros) combinada con reglas transparentes. El artefacto ONNX en INT8 ocupa 0,67 MB (2,38 MB en FP32), lo que lo hace apto para entornos con recursos muy limitados.

Su relevancia actual radica en cubrir un hueco poco atendido: la anonimización de PII en nepalí, un idioma con escasa cobertura en modelos de NLP comerciales. El autor lo describe como un checkpoint de investigación, no como una garantía de anonimización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN dilatada sobre caracteres con bloques separables (sin tokenizador de subpalabras) |
| Parametros totales | 588.659 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (0,67 MB) y FP32 (2,38 MB) en formato ONNX |
| Idiomas soportados | nepalí (ne), hindi (hi), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es una red convolucional dilatada que opera directamente sobre caracteres, con bloques separables y 588.659 parámetros. No utiliza un tokenizador de subpalabras, lo que simplifica el preprocesado y reduce el tamaño del artefacto. La inferencia combina la salida neuronal con un conjunto de reglas transparentes ("híbrido reglas + neuronal"), y el autor recomienda un umbral neuronal de 0,7.

El entrenamiento se realizó con el corpus sintético Gopaniya (documentos cortos y largos), los spans gold de train/dev de NepPIICorpus (CC BY 4.0, de fiste-ai) y etiquetas de destilación generadas por Rakshya Lite v1.1 (pesos Apache 2.0) únicamente sobre textos de entrenamiento. El conjunto NepPIIBench no se utilizó en el entrenamiento, según indica el autor. La curación de datos se realizó con "multi-agents", sin más detalle disponible sobre el proceso.

## Capacidades

- Detección de PII mediante clasificación de tokens en nepalí, hindi e inglés.
- Redacción (redaction) de entidades detectadas combinando reglas y salida neuronal.
- Perfil de 19 etiquetas personales en la configuración híbrida medida por el autor.
- Ejecución local en ONNX, con variantes INT8 y FP32.
- Funcionamiento sin tokenizador de subpalabras.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Anonimización previa al registro de datos en aplicaciones nepalíes: el modelo puede procesar textos antes de almacenarlos o enviarlos a terceros, reduciendo la exposición de PII gracias a su huella de 0,67 MB en INT8.
- Cumplimiento y auditoría de documentos: integrar el detector en pipelines de revisión para marcar spans con PII en expedientes en nepalí e hindi, con reglas transparentes que facilitan la trazabilidad de cada detección.
- Preprocesado de datasets para entrenamiento: filtrar o enmascarar PII en corpus antes de publicarlos o compartirlos, usando el umbral 0,7 recomendado por el autor.
- Despliegue en el borde o en entornos sin GPU: al ser ONNX de menos de 1 MB en INT8, puede ejecutarse en CPU en servicios con memoria muy restringida.
- Moderación de contenido en foros y chats: detectar y redactar datos personales en tiempo real en plataformas de comunidades nepalófonas.
- Investigación en NLP de bajos recursos: servir como línea base ligera y reproducible para comparar enfoques de detección de PII en nepalí frente a modelos transformer de mayor tamaño.

## Benchmarks y rendimiento

Resultados medidos por el autor en configuración híbrida (reglas + neuronal INT8, umbral 0,7, perfil personal de 19 etiquetas):

| Conjunto | Exact F1 | Char F1 | Char leakage |
|---|---|---|---|
| Gopaniya Bench (3.000) | 0,7497 | 0,9402 | 0,072 |
| NepPIIBench (380, externo) | 0,7524 | 0,9331 | 0,054 |

Referencia del autor: Rakshya Lite (29,8 MB) publica en NepPIIBench exact 0,9468 y char 0,9822; medido en Gopaniya Bench, exact 0,792. Gopaniya v0.2 es aproximadamente 44 veces más pequeño pero queda por debajo de Rakshya en precisión.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el artefacto INT8 ocupa 0,67 MB y el FP32 2,38 MB, por lo que cabe en CPU y memoria RAM mínima.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en GPU de consumo: sí, aunque no es necesario; el modelo está pensado para ejecución en CPU.
- Opciones de despliegue: runtime de ONNX (ONNX Runtime) en CPU; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto | Rendimiento (NepPIIBench exact F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gopaniya ONNX v0.2 | 588.659 (0,67 MB INT8) | no disponible | 0,7524 | Apache 2.0 | Hugging Face (ONNX) |
| Rakshya Lite v1.1 | 29,8 MB | no disponible | 0,9468 (publicado por el autor) | Apache 2.0 | pesos referenciados por el autor |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor lo califica como checkpoint de investigación y no como garantía de anonimización; no debe usarse como única barrera de privacidad en producción.
- Precisión inferior a Rakshya Lite: exact F1 de 0,7524 frente a 0,9468 en NepPIIBench.
- Tasa de fuga de caracteres (char leakage) de 0,054 en NepPIIBench y 0,072 en Gopaniya Bench, lo que implica que parte de la PII puede quedar sin redactar.
- Cobertura lingüística limitada a nepalí, hindi e inglés; el rendimiento en otros idiomas no está documentado.
- No se documentan sesgos conocidos ni riesgos específicos de alucinación (es un modelo de clasificación, no generativo).
- Longitud de contexto no disponible; el comportamiento en documentos muy largos no está cuantificado en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza de investigación del checkpoint aconseja validación propia antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chhatramani/gopaniya-onnx
- Corpus de entrenamiento: chhatramani/gopaniya-corpus (Hugging Face)
- Benchmark propio: chhatramani/gopaniya-bench (Hugging Face)
- NepPIICorpus: fiste-ai (CC BY 4.0)
- Rakshya Lite v1.1: pesos Apache 2.0 referenciados por el autor (sin URL directa en la información disponible)
