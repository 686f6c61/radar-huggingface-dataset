# G-Maxime-N/llama3-8b-finqa-sft

## Resumen

Llama-3-8B-FinQA-SFT-v2 es un adaptador LoRA desarrollado por G-Maxime-N sobre el modelo base `meta-llama/Meta-Llama-3-8B` (no la variante Instruct). Resuelve un problema muy concreto: responder preguntas numericas sobre extractos de informes financieros (texto y tablas) del conjunto de datos FinQA, devolviendo un programa simbolico ejecutable en lugar de una respuesta en lenguaje natural. Cuando el informe no contiene la informacion necesaria, el modelo rechaza responder con una frase fija.

La relevancia del modelo reside en su enfoque de "razonamiento numerico verificable": en lugar de generar directamente el numero, produce una secuencia de operaciones (por ejemplo `subtract(5829, 5735), divide(#0, 5735)`) que puede ejecutarse de forma determinista, lo que permite auditar cada paso. Ademas, incorpora un mecanismo de abtencion en inferencia (mayoria de 6 muestras) que reduce la tasa de respuestas erroneas entre las contestadas del 23,7% al 19,4%.

El adaptador tiene rango LoRA 16, alfa 32, se aplica sobre todas las proyecciones de atencion y MLP, y ademas almacena `lm_head` y los embeddings de tres tokens de chat que el modelo base no entrena. El contexto heredado del modelo base es de 8.192 tokens. La version v2 (diciembre de 2026) corrige un bug de token de parada de la v1 (abril de 2026), que queda archivada en el tag `v1`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3) con adaptador LoRA (r=16, alpha=32) sobre todas las proyecciones de atencion y MLP |
| Parametros totales | 8.030 millones (modelo base Meta-Llama-3-8B); el adaptador LoRA anade un subconjunto de pesos entrenables no especificado en la model card |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (heredado del modelo base) |
| Tipos de cuantizacion | no disponible (la model card solo documenta inferencia en bf16; el adaptador es compatible con cuantizacion del modelo base via PEFT, pero no se especifican formatos probados) |
| Idiomas soportados | Ingles |
| Licencia | Meta Llama 3 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Llama-3-8B, un transformer decoder-only con atencion causal estandar. El adaptador modifica todas las proyecciones de atencion y MLP con rango 16 y alpha 32, y ademas almacena el `lm_head` completo y los embeddings de tres tokens de chat (`<|start_header_id|>`, `<|end_header_id|>`, `<|eot_id|>`) que no estan entrenados en el modelo base. El entrenamiento se realizo con TRL 1.19.0, transformers 5.22.2, peft 0.22.0 y torch 2.14.0, en bf16, sobre una unica NVIDIA A40 de 48 GB durante 3,9 horas.

Los datos de entrenamiento provienen del split de train de FinQA, fijado a un commit concreto, con un 5% de filings reservados para validacion, lo que da 6.885 ejemplos. De ellos, 1.035 (15%) son rechazos sobre versiones sinteticas no respondibles de preguntas del train. El objetivo es la concatenacion de los ids de evidencia gold mas el programa gold. El procedimiento es SFT con perdida solo en la completion, 2 epocas, 288 pasos de optimizador, learning rate 2e-4 y perdida de validacion final de 0,0647. No se documenta RLHF ni DPO.

## Capacidades

- Generacion de programas FinQA: dado un contexto financiero con lineas indexadas (`[text_0]`, `[table_1]`, etc.), produce los ids de evidencia usados y un programa de operaciones aritmeticas encadenadas.
- Razonamiento numerico verificable: la salida es ejecutable mediante un interprete externo (`src/finqa_executor.py`), lo que permite obtener el numero final de forma determinista y auditable.
- Abtencion ante evidencia ausente: devuelve la frase fija "I cannot answer this based on the provided text." cuando el contexto no contiene la informacion.
- Identificacion de evidencia: lista explicitamente las lineas del informe que sustentan el calculo.
- Soporte de plantilla de chat Llama 3: el adaptador incluye la plantilla usada en entrenamiento.
- Capacidades multilingues: solo ingles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; el modelo resuelve programas de varios pasos dentro del dominio FinQA.
- Vision, audio, modo thinking: no disponible.

## Casos de uso

- Extraccion auditada de metricas financieras: dado un fragmento de informe anual con tablas, el modelo devuelve el programa de calculo y las lineas de evidencia, lo que permite que un analista verifique manualmente cada operacion antes de aceptar el resultado.
- Generacion de pipelines de QA financiero con abtencion: integrado con el ejecutor de programas y la regla de mayoria de 6 muestras a temperatura 0,7, se puede desplegar como componente de un sistema que solo responde cuando al menos 3 de 6 programas coinciden, reduciendo respuestas erroneas al 19,4%.
- Investigacion en fidelidad numerica: sirve como baseline reproducible para estudiar QA numerico fiel sobre documentos, ya que el codigo de formateo, ejecucion y evaluacion esta publicado en el repositorio de GitHub.
- Deteccion de preguntas no respondibles: el modelo puede usarse para clasificar consultas sobre informes como respondibles o no, con tasas de rechazo superiores al 98% cuando la pregunta trata de otro periodo o filing, y del 67% cuando falta evidencia pero hay numeros similares.
- Prototipado de asistentes de analisis de estados financieros: en un entorno de investigacion, permite construir demos que responden preguntas como "cual fue el cambio porcentual en ingresos de 2018 a 2019" sobre extractos de informes estadounidenses.
- Evaluacion de selective risk en modelos financieros: el adaptador y su configuracion (`abstention.json`) permiten medir cobertura, riesgo selectivo y confidence-target score (Kalai et al. 2025) en pipelines de evaluacion propios.
- Fine-tuning incremental sobre dominios contables: al ser un adaptador LoRA, puede combinarse o reentrenarse sobre el mismo base para otros subdominios financieros, reutilizando el formato de prompt y el ejecutor publicados.

## Benchmarks y rendimiento

La model card documenta evaluacion sobre el split de test completo de FinQA (1.147 preguntas) y 300 preguntas sinteticas no respondibles (100 de cada tipo: evidencia eliminada, periodo intercambiado, contexto de otro filing). Las metricas reportadas son:

| Metrica | Resultado |
|---|---|
| Tasa de respuestas erroneas entre las contestadas (sin abtencion) | 23,7% |
| Tasa de respuestas erroneas entre las contestadas (con abtencion por mayoria de 6) | 19,4% |
| Tasa de rechazo con evidencia faltante pero numeros similares presentes | 67% |
| Tasa de rechazo cuando la pregunta trata de otro periodo o filing | >= 98% |
| Perdida de validacion final (SFT) | 0,0647 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible. Los valores de execution exact match, cobertura y confidence-target score se mencionan como metricas definidas pero sus cifras no aparecen en el extracto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16 GB para el modelo base de 8.000 millones de parametros, mas el overhead del adaptador LoRA (repo de 1,4 GB) y la cache KV para 8.192 tokens de contexto.
- GPU recomendadas: NVIDIA A40 (48 GB), A100 (40/80 GB) o H100 para inferencia en bf16 con contexto completo; el autor valido el modelo en una A40.
- GPU de consumo: cabe en tarjetas con 24 GB (RTX 3090, RTX 4090) en bf16 con contexto moderado, y en 12-16 GB si se cuantiza el modelo base (no documentado por el autor).
- Opciones de despliegue: transformers + peft (probado con transformers 5.22.2 y peft 0.22.0), con `device_map="auto"`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador; al ser un adaptador LoRA sobre Llama-3-8B, seria necesario fusionarlo con el base para usarlo en servidores de inferencia que no soporten PEFT.
- Latencia y throughput: no disponibles. La generacion recomendada usa `max_new_tokens=384` y 6 muestras por consulta en modo abtencion, lo que multiplica el coste de inferencia por 6 respecto a una pasada unica.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia estructural, se puede comparar con el modelo base y con adaptadores genericos de la misma familia:

| Modelo | Parametros | Contexto | Especializacion | Licencia |
|---|---|---|---|---|
| Llama-3-8B-FinQA-SFT-v2 (este) | 8.030 M + LoRA r=16 | 8.192 | QA numerico FinQA con abtencion | Meta Llama 3 Community |
| meta-llama/Meta-Llama-3-8B (base) | 8.030 M | 8.192 | Generacion general; no produce programas FinQA | Meta Llama 3 Community |
| Adaptadores LoRA genericos sobre Llama-3-8B | 8.030 M + LoRA | 8.192 | Variable segun dataset; sin evaluacion FinQA publicada | Segun autor |

No se han publicado comparaciones directas con otros adaptadores FinQA ni con modelos especializados en razonamiento financiero en la informacion disponible.

## Limitaciones y advertencias

- Alrededor del 19% de las respuestas emitidas con abtencion son erroneas, y usan numeros reales del informe, por lo que resultan plausibles; es obligatorio revisar las lineas de evidencia citadas.
- El rechazo es debil cuando falta la evidencia necesaria pero hay numeros similares en el contexto (67% de rechazo), frente a casos de otro periodo o filing (>= 98%).
- El modelo solo soporta ingles y documentos del tipo de informes anuales estadounidenses (FinQA); queda fuera de alcance cualquier otro tipo de documento o idioma.
- No es apto para asesoramiento financiero ni para decisiones sin verificacion humana.
- No soporta chat libre; su uso esta restringido al formato de prompt con contexto indexado y pregunta.
- La evaluacion se realizo con una sola semilla de entrenamiento, por lo que los intervalos de confianza no incluyen la varianza de entrenamiento.
- Las preguntas no respondibles de evaluacion son sinteticas, generadas editando items de FinQA, lo que puede no reflejar la distribucion real de casos no respondibles.
- La licencia Meta Llama 3 Community impone restricciones de uso comercial y requiere aceptar los terminos de Meta; ademas, el modelo base esta gated en Hugging Face y requiere solicitar acceso.
- La version v1 tenia un bug de token de parada y esta superada; debe usarse la v2 o fijar `revision="v1"` solo para reproducibilidad.
- El adaptador requiere cargar el modelo base completo, por lo que el coste de VRAM y de licencia recae sobre el base.

## Enlaces

- Hugging Face: https://huggingface.co/G-Maxime-N/llama3-8b-finqa-sft
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B
- Repositorio de codigo, preparacion de datos y evaluacion: https://github.com/mnguegnang/Model_alignment_FinQA
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact
- Referencia de confidence-target score: Kalai et al. 2025, seccion 4.2 (no se proporciona URL en la informacion disponible)
