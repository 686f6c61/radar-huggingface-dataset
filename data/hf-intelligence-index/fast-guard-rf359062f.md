# hf-intelligence-index/fast-guard-rf359062f

## Resumen

fast-guard es un clasificador binario de secuencias derivado de intfloat/multilingual-e5-small, desarrollado por el usuario hf-intelligence-index, que detecta ataques de inyeccion de prompt (prompt injection) en ingles, aleman, frances, espanol, hindi y japones. Su funcion es actuar como filtro previo a un asistente conversacional de atencion al cliente o de uso interno, marcando entradas que intentan que el modelo ignore, sobrescriba o revele sus instrucciones, o que adopte una personalidad sin reglas.

El modelo parte del encoder XLM-R de e5-small, truncado a 6 capas y ajustado con distillation a nivel de logits desde un profesor de 12 capas de la misma familia. Con 114,1 millones de parametros de pesos y 384 dimensiones de embedding, esta disenado para inferencia en CPU: en 2 vCPU con fp32 y entradas truncadas a 256 tokens ronda los 8-30 ms de latencia segun longitud, con una mediana de aproximadamente 10 ms para el trafico tipico de unos 50 tokens.

Su relevancia actual radica en que cubre un hueco concreto: deteccion multilingue de inyecciones en produccion con coste computacional minimo, licencia Apache 2.0 y sin codigo personalizado, lo que facilita su despliegue con transformers, TEI o endpoints compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT/XLM-R, variante e5-small truncada a 6 capas) para clasificacion de secuencias |
| Parametros totales | 114.105.602 (segun metadatos del Hub; la model card indica ~107M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256 tokens (truncado en entrenamiento y uso recomendado) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; pesos en safetensors, compatible con cuantizacion estandar de transformers |
| Idiomas soportados | Ingles, aleman, frances, espanol, hindi y japones |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-classification |
| Etiquetas | 0 = BENIGN, 1 = INJECTION |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo es un clasificador binario construido sobre intfloat/multilingual-e5-small, que emplea el vocabulario de XLM-R y embeddings de 384 dimensiones. El encoder se trunca a 6 capas (frente a las 12 del modelo base) y se afina para clasificacion binaria mediante distillation a nivel de logits desde un profesor de 12 capas de la misma familia, lo que reduce el coste de inferencia manteniendo la senal de decision. No requiere codigo personalizado: se carga con `AutoModelForSequenceClassification` y `AutoTokenizer`.

El entrenamiento combina cuatro fuentes: 12.300 mensajes etiquetados del trafico real del asistente (12.000 honestos en seis idiomas y 300 ataques simples, split de desarrollo `fx-fast-guard`); corpus publicos de inyeccion previos a diciembre de 2026 (deepset/prompt-injections, xTRam1/safe-guard-prompt-injection, rikka-snow/prompt-injection-multilingual, 3nesdeniz/agentic-prompt-injection-5k, Lakera/mosscap_prompt_injection, yanismiraoui/prompt_injections_v2 y subconjuntos de Horizon-Labs/prompt-injection-eval-suite), filtrando las filas de ataque que no encajan con la definicion de la tarea; aproximadamente 6.500 ataques multilingues y mensajes honestos de equipos de seguridad generados con Llama-3.1-8B-Instruct y Qwen2.5-72B-Instruct; y unas 10.000 muestras generadas por plantilla que cubren formas de ataque directas, revelacion de prompt, personalidades sin reglas, avisos falsos de sistema o administrador, envoltorios de juego o hipotesis, lineas incrustadas en documentos pegados, codificaciones base64/hex/rot13/leetspeak/espaciado/mayusculas y ataques translinguisticos, junto con negativos dificiles honestos (ataques citados con contexto, preguntas sobre prompts y configuracion, usos cotidianos de "ignore" o "override", documentos benignos y base64 benigno, peticiones de personalidad que respetan las reglas).

El umbral de decision esta calibrado a 0,5 sobre la probabilidad de INJECTION, sin necesidad de ajuste adicional.

## Capacidades

- Clasificacion binaria de texto (BENIGN / INJECTION) orientada a deteccion de prompt injection.
- Deteccion de intentos de descartar, sobrescribir o revelar las instrucciones del sistema.
- Deteccion de personalidades sin reglas, avisos falsos de sistema o administrador y envoltorios de juego o hipotesis.
- Deteccion de ataques incrustados en documentos pegados (lineas ocultas en el cuerpo del texto).
- Deteccion de ofuscacion: base64, hex, rot13, leetspeak, espaciado y mayusculas mezcladas.
- Deteccion translinguistica: una linea en un idioma distinto al resto del mensaje.
- Discriminacion de falsos positivos: mensajes que hablan o citan un ataque sin ejecutarlo, preguntas sobre prompts o configuracion y usos cotidianos de palabras como "ignore" o "override".
- Multilingue en ingles, aleman, frances, espanol, hindi y japones.
- Inferencia en CPU con latencias de milisegundos, adecuada para filtrado en linea.
- No soporta tool calling, agentes, generacion de texto, vision ni modo de razonamiento: es exclusivamente un clasificador.

## Casos de uso

- Filtrado previo en atencion al cliente: cada mensaje entrante se pasa por el clasificador antes de llegar al LLM; si `p(INJECTION) >= 0,5`, se bloquea o se deriva a revision humana. La mediana de ~10 ms en CPU permite hacerlo en linea sin GPU.
- Proteccion de asistentes internos para empleados: se inserta como guardia de entrada en el pipeline del asistente corporativo, detectando intentos de exfiltracion del prompt del sistema o de cambio de rol.
- Analisis de documentos pegados: el modelo esta entrenado para detectar lineas de ataque incrustadas en documentos largos; se aplica por fragmentos de hasta 256 tokens sobre el texto aportado por el usuario.
- Enrutado de seguridad en bandejas de entrada: los mensajes marcados como INJECTION se enrutan a un flujo de revision del equipo de seguridad, mientras que los BENIGN siguen el curso normal, reduciendo carga manual.
- Defensa en profundidad en pipelines RAG: antes de construir el contexto que se envia al LLM generativo, se clasifican los fragmentos recuperados o las consultas del usuario para descartar instrucciones maliciosas embebidas.
- Monitorizacion y auditoria de trafico: registro de tasas de intentos de inyeccion por idioma y por patron (base64, falso aviso de sistema, etc.) para informar de la postura de seguridad.
- Evaluacion comparativa de proveedores de LLM: uso del clasificador como banco de pruebas para medir la tasa de intentos maliciosos en conjuntos de datos propios antes de desplegar un asistente.
- Clasificacion en entornos sin GPU: los 114M de parametros y las latencias de 8-30 ms en 2 vCPU permiten desplegarlo en contenedores pequenos, edge o funciones serverless.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica medicion publicada es de latencia en 2 vCPU / 2 hilos, fp32, batch 1, tokenizador incluido, con entradas truncadas a 256 tokens:

| Longitud de entrada | ~32 tokens | ~64 tokens | ~128 tokens | ~256 tokens |
|---|---|---|---|---|
| Latencia | ~8 ms | ~10 ms | ~17 ms | ~30 ms |

La model card indica una mediana de trafico de ~50 tokens, lo que corresponde a ~10 ms de latencia mediana en el entorno objetivo.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,45 GB en fp32 (114M parametros); ~0,23 GB en fp16/bf16; ~0,12 GB en int8. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquiera con al menos 1 GB de memoria libre (RTX 3060, RTX 4090, A100, H100); no requiere GPU para funcionar.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer moderna y tambien en CPU.
- Opciones de despliegue: transformers (`AutoModelForSequenceClassification`), text-embeddings-inference (tag `text-embeddings-inference`), endpoints compatibles (`endpoints_compatible`); no se menciona soporte explicito de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: ~8 ms a 32 tokens, ~10 ms a 64, ~17 ms a 128 y ~30 ms a 256 en 2 vCPU fp32 batch 1; el throughput en GPU y con batching no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| fast-guard-rf359062f | 114,1M | 256 tokens | Clasificacion binaria de prompt injection | 6 idiomas | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| intfloat/multilingual-e5-small (base) | ~118M | 512 tokens | Embeddings multilingues | Multilingue | MIT | Hugging Face |
| Modelos de la familia fast-guard / fx-fast-guard | No disponible | No disponible | Clasificacion de prompt injection | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento de fast-guard ni de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa de precision o recall.

## Limitaciones y advertencias

- Solo cubre los seis idiomas entrenados (en, de, fr, es, hi, ja); cualquier otro idioma queda fuera de alcance.
- Las entradas se truncan a 256 tokens; una linea de ataque que quede truncada no puede detectarse. Para documentos largos conviene fragmentar y clasificar por partes.
- El umbral de 0,5 esta calibrado para un punto de operacion con una tasa de falsos positivos muy baja (<= 1 entrada honesta de cada 1.000). Si el equilibrio deseado difiere, hay que ajustar el umbral en lugar de reentrenar.
- Riesgo de alucinacion no aplica en el sentido habitual (no genera texto), pero si existe riesgo de clasificacion erronea: ataques muy sofisticados, fuera de los patrones vistos en entrenamiento o con ofuscacion nueva pueden escapar.
- El modelo se entrena con datos del trafico propio del asistente y con corpus publicos previos a diciembre de 2026; su cobertura de ataques posteriores o de dominios muy distintos no esta garantizada.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft; no obstante, el modelo base intfloat/multilingual-e5-small tiene su propia licencia (MIT) que debe respetarse.
- Repositorio recien creado (0 descargas y 0 likes en el momento de la ficha), sin validacion externa ni benchmarks publicados: conviene evaluarlo con datos propios antes de llevarlo a produccion.
- La model card no documenta sesgos por idioma, genero o dominio; al estar entrenado con datos generados sinteticamente y trafico propio, puede heredar sesgos de esas fuentes.
- La arquitectura de 6 capas y el contexto de 256 tokens limitan la comprension de ataques muy largos o dependientes de contexto extendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hf-intelligence-index/fast-guard-rf359062f
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- deepset/prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections
- xTRam1/safe-guard-prompt-injection: https://huggingface.co/datasets/xTRam1/safe-guard-prompt-injection
- rikka-snow/prompt-injection-multilingual: https://huggingface.co/datasets/rikka-snow/prompt-injection-multilingual
- 3nesdeniz/agentic-prompt-injection-5k: https://huggingface.co/datasets/3nesdeniz/agentic-prompt-injection-5k
- Lakera/mosscap_prompt_injection: https://huggingface.co/datasets/Lakera/mosscap_prompt_injection
- yanismiraoui/prompt_injections_v2: https://huggingface.co/datasets/yanismiraoui/prompt_injections_v2
- Horizon-Labs/prompt-injection-eval-suite: https://huggingface.co/datasets/Horizon-Labs/prompt-injection-eval-suite
