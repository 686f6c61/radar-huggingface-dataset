# cs-hug/documind-intent

## Resumen

DocuMind intent classifier (M1) es un clasificador de texto de tipo encoder, construido sobre el modelo base intfloat/multilingual-e5-small y publicado por el usuario cs-hug. Su funcion es etiquetar cada mensaje de un asistente documental en una de seis categorias de intencion: smalltalk, fact, opinion, multi_part, visual o summary. El modo automatico de DocuMind lo emplea para decidir si responde de forma rapida, deriva la consulta al agente de investigacion o genera un resumen del documento.

El modelo se distribuye en formato ONNX con embeddings cuantizados a int8 y una cabeza de regresion logistica externa (head.json), de modo que la inferencia se ejecuta sobre ONNX Runtime en CPU sin necesidad de PyTorch. El repositorio ocupa 0,2 GB y la licencia es MIT, igual que la del modelo base.

Es relevante por su enfoque de enrutamiento ligero: con 5,6 ms de latencia mediana en CPU y un tamano reducido, sustituye un conjunto de reglas heuristicas con una mejora de Macro-F1 de +0,189 puntos en el conjunto de prueba escrito a mano. Esta pensado para ingles, hindi (devanagari) e hinglish, y esta integrado en el proyecto DocuMind, cuyo codigo de backend y scripts de entrenamiento son publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (cuerpo de multilingual-e5-small) + cabeza de regresion logistica sobre embeddings mean-pooled y L2-normalizados |
| Parametros totales | no disponible (el repositorio pesa 0,2 GB; el cuerpo corresponde a e5-small) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Embeddings en int8 dentro del grafo ONNX |
| Idiomas soportados | Ingles, hindi (devanagari) e hinglish |
| Licencia | MIT |
| Formato de pesos | ONNX (model.onnx), tokenizer.json y head.json |

## Arquitectura y entrenamiento

El modelo reutiliza el cuerpo del encoder multilingual-e5-small, exportado a ONNX con embeddings cuantizados a int8. La clasificacion no se realiza con una capa entrenada dentro del transformer, sino con una cabeza de regresion logistica separada que se aplica sobre el vector de embedding: se antepone el prefijo "query: " al mensaje, se calcula la media de los embeddings de tokens (mean-pooling), se normaliza a norma L2 y se aplica softmax sobre W·x + b. Esta separacion permite sustituir o reentrenar la cabeza sin reexportar el cuerpo del modelo.

El entrenamiento se genero con 2007 mensajes sinteticos escritos por LLM (gpt-oss-120b y Gemini Flash-Lite) a partir de pasajes de documentos de dominio publico (NIST, IRS, Federal Reserve, Constitucion de EE. UU., NASA, Medicare, FEMA, FAR y dos novelas de Project Gutenberg), sin usar nunca los documentos de evaluacion. El conjunto de prueba consta de 296 mensajes escritos y etiquetados a mano sobre otros tipos de documentos (contratos de arrendamiento, polizas de seguro, novelas, manuales y estudios). Las 54 preguntas de benchmark se reservaron como comprobacion final. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Clasificacion de intencion en seis clases: smalltalk, fact, opinion, multi_part, visual y summary.
- Procesamiento multilingue limitado a ingles, hindi en devanagari e hinglish.
- Enrutamiento de consultas en un asistente documental: decide entre respuesta rapida, agente de investigacion o resumen de documento.
- Inferencia en CPU mediante ONNX Runtime, sin dependencia de PyTorch ni de GPU.
- Integracion con reglas de patron exacto para mitigar la confusion entre smalltalk y seguimientos cortos.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni vision; es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento en asistentes documentales: el modelo etiqueta cada mensaje entrante y el backend decide si responde con una plantilla rapida, invoca el agente de investigacion o genera un resumen, con 5,6 ms de latencia mediana en CPU.
- Atencion al cliente sobre documentos contractuales: clasifica consultas sobre contratos de arrendamiento o polizas de seguro como fact, opinion o multi_part para dirigirlas al flujo adecuado.
- Moderacion de smalltalk: detecta mensajes conversacionales y evita gastar llamadas a un LLM mayor, combinando la prediccion con reglas de patron exacto para reducir falsos positivos.
- Despliegue en entornos sin GPU: al ejecutarse en ONNX Runtime sobre CPU, puede integrarse en contenedores ligeros o funciones serverless con coste minimo.
- Analisis de consultas compuestas: la clase multi_part permite identificar mensajes con varias preguntas y dividirlos antes de procesarlos.
- Soporte multilingue en mercados indios: clasifica mensajes en hindi e hinglish, util para asistentes documentales dirigidos a usuarios que alternan idiomas.
- Filtro previo a pipelines RAG: descarta o redirige consultas que no requieren recuperacion de documentos antes de invocar el motor de busqueda.

## Benchmarks y rendimiento

Macro-F1 sobre el conjunto de prueba escrito a mano, comparado con las reglas heuristicas que sustituye:

| Idioma | Mensajes | Modelo | Reglas |
|---|---|---|---|
| en | 116 | 0,892 | 0,771 |
| hi | 90 | 0,845 | 0,522 |
| hinglish | 90 | 0,779 | 0,574 |
| Todos | 296 | 0,845 | 0,659 |

La diferencia agregada es de +0,189 (intervalo de confianza bootstrap al 95 %: +0,131 a +0,249). En el benchmark de 54 preguntas, 4 se enrutaron al agente en lugar de a una respuesta rapida y ninguna se desvio fuera del flujo de respuesta. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; la inferencia esta disenada para CPU mediante ONNX Runtime.
- GPU recomendadas: no disponibles ni necesarias; el modelo no requiere aceleracion grafica.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,2 GB y los embeddings estan cuantizados a int8.
- Opciones de despliegue: ONNX Runtime (unica via documentada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 5,6 ms de mediana en CPU. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| DocuMind intent classifier (M1) | no disponible (base e5-small) | no disponible | Clasificacion de intencion en 6 clases | MIT | ONNX int8 |
| intfloat/multilingual-e5-small | no disponible | no disponible | Embeddings multilingues | MIT | safetensors |
| Reglas heuristicas de DocuMind | no aplica | no aplica | Clasificacion por patrones | MIT | codigo |

La comparativa con clasificadores de intencion genericos no esta disponible en la informacion proporcionada. Frente a su modelo base, M1 anade la cabeza de clasificacion y la exportacion ONNX; frente a las reglas, mejora el Macro-F1 en 0,189 puntos.

## Limitaciones y advertencias

- Los seguimientos cortos y el smalltalk se solapan: el modelo por si solo envio 1 de 240 mensajes respondibles a smalltalk, por lo que DocuMind solo emite la respuesta enlatada cuando sus reglas de patron exacto coinciden.
- El hinglish es el idioma con peor rendimiento (Macro-F1 de 0,779 frente a 0,892 en ingles).
- El entrenamiento usa datos sinteticos generados por LLM, lo que puede introducir sesgos de estilo o de dominio respecto a mensajes reales de usuarios.
- La cobertura de dominios de entrenamiento se limita a documentos publicos estadounidenses y dos novelas; el rendimiento en otros dominios no esta evaluado.
- Riesgo de alucinacion no aplica directamente al ser un clasificador, pero si el riesgo de etiquetas erroneas que desvien la consulta al flujo equivocado.
- La licencia MIT permite uso comercial, pero el modelo base multilingual-e5-small tambien es MIT; conviene verificar las condiciones de los datos sinteticos generados con modelos de terceros.
- Solo soporta tres variantes linguisticas; no hay soporte documentado para castellano ni otros idiomas.
- El repositorio tiene 0 descargas y 1 like, por lo que no existe validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/cs-hug/documind-intent
- Repositorio del proyecto DocuMind: https://github.com/cs-gitrp/documind-backend
- Scripts de entrenamiento: carpeta `training/m1_intent/` del repositorio anterior
- Servicio de inferencia: `services/intent.py` del repositorio anterior
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
