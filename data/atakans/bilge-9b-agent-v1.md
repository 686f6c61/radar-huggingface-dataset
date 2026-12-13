# atakans/Bilge-9B-Agent-v1

## Resumen

Bilge-9B-Agent-v1 es un ajuste fino de tipo agente desarrollado por el usuario independiente atakans sobre el modelo base BILGEM-AI/Bilge-9B-base, publicado por TUBITAK BILGEM. El modelo esta especializado en generacion de texto con capacidades de razonamiento y llamada a herramientas (tool calling y function calling) en turco e ingles, y esta pensado para construir agentes conversacionales que ejecutan acciones estructuradas mediante JSON.

La arquitectura subyacente es un transformer decoder-only de tipo Qwen3ForCausalLM con 9.031.693.312 parametros, una ventana de contexto de 40.000 tokens y un tokenizador optimizado para turco de 144.000 entradas. El ajuste se realizo en dos etapas: un SFT con QLoRA sobre 8.017 ejemplos validados por esquema y una etapa posterior de RL con GRPO y recompensas verificables, orientada a mejorar la robustez en la generacion de llamadas a herramientas y en la abstención cuando no procede invocar ninguna.

Su relevancia actual radica en que cubre un nicho poco atendido: el de los agentes de tool calling de calidad en turco, con evaluaciones publicadas sobre herramientas vistas y no vistas, y con cuantizaciones GGUF listas para inferencia local. La licencia Bilge Community 1.0 y el caracter de publicacion comunitaria independiente (sin afiliacion oficial con TUBITAK BILGEM) son factores a tener en cuenta antes de adoptarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3ForCausalLM) |
| Parametros totales | 9.031.693.312 (9,03B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.000 tokens |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (GGUF); bfloat16 en safetensors |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Bilge Community License v1.0 (bilge-community-1.0) |
| Formato de pesos | safetensors (transformers) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Bilge-9B-base, un transformer decoder-only de la familia Qwen3 con 9,03B parametros, contexto de 40.000 tokens y un tokenizador de 144.000 entradas optimizado para turco. El ajuste fino conserva los tokens especiales nativos del modelo base (`<|im_start|>`, `<|im_end|>`, `<tool_call>`, `</tool_call>`) sin redimensionar los embeddings, y anade un bloque de razonamiento delimitado por etiquetas think antes de cada accion o respuesta. Tambien se corrige el parametro `repetition_penalty`, que el modelo base fijaba en 1.1 en su `generation_config.json` y penalizaba claves JSON y el token de fin de turno durante el tool calling; esta version lo deja en 1.0.

El entrenamiento consta de dos etapas. La primera es un SFT con QLoRA (r=64, alpha=128, 2 epocas, enmascaramiento de perdida solo en turnos del asistente) sobre 8.017 ejemplos validados por esquema: 3.550 trayectorias agenticas en turco (multi-turno, llamadas en paralelo, recuperacion de errores y abstencion, cubriendo 10 dominios y 41 herramientas), 1.967 ejemplos de tool calling en ingles procedentes de NousResearch/hermes-function-calling-v1 y 2.500 instrucciones generales en turco de TFLai/Turkish-Alpaca. La segunda etapa aplica GRPO durante 400 pasos (num_generations=4, beta=0.04) sobre 1.600 prompts: 600 trampas adversarias en turco (argumentos faltantes, errores de enum o formato, abstencion por palabra clave, rechazo de acciones destructivas, despacho en paralelo), 400 prompts con 25 esquemas de herramientas nuevas no vistas y 600 prompts dentro de dominio. Se emplean cuatro funciones de recompensa verificables y deterministas: formato, esquema de herramienta, abstencion y coincidencia con referencia.

## Capacidades

- Generacion de texto conversacional multi-turno en turco e ingles.
- Razonamiento explicito mediante un bloque delimitado por etiquetas think antes de cada accion o respuesta.
- Tool calling y function calling con salida JSON validada contra el esquema declarado en el prompt.
- Llamadas a herramientas en paralelo (parallel dispatch) dentro de un mismo turno.
- Recuperacion de errores: gestion de argumentos faltantes, valores fuera de enum y formatos incorrectos.
- Abstencion: capacidad de decidir no invocar ninguna herramienta cuando la peticion no lo requiere.
- Rechazo de acciones destructivas ante instrucciones potencialmente peligrosas.
- Generalizacion a herramientas no vistas en entrenamiento (zero-shot tool use) a partir de su esquema.
- Soporte de agentes con razonamiento multi-paso.
- Capacidades multilingues limitadas a turco e ingles.

## Casos de uso

- Atencion al cliente automatizada en turco: el modelo puede mantener conversaciones multi-turno con contexto largo gracias a sus 40.000 tokens de ventana y decidir cuando consultar una herramienta (estado de pedido, gestion de incidencias) y cuando responder directamente.
- Orquestacion de agentes con APIs externas: integrado como planificador que traduce lenguaje natural a llamadas JSON validadas contra el esquema de cada API, con soporte de llamadas en paralelo para reducir latencia.
- Automatizacion de flujos internos en empresas turcas: el modelo puede encadenar herramientas de calendario, correo y bases de datos internas, con abstencion cuando la peticion es ambigua o no requiere accion.
- Asistentes de codigo con herramientas: soporta function calling para invocar linters, ejecutores de tests o sistemas de control de versiones desde un pipeline de CI/CD, con razonamiento previo sobre que herramienta usar.
- Despliegue en local o en el borde: las cuantizaciones Q4_K_M (5,2 GB) y Q8_0 (9,0 GB) permiten ejecutar el modelo en una unica GPU de consumo como la RTX 4090, util para prototipos y entornos con requisitos de privacidad.
- Evaluacion y red teaming de agentes: sus funciones de recompensa verificables y sus conjuntos de trampas adversarias documentados lo hacen util como referencia para medir robustez de tool calling en turco.
- Sistemas de rechazo seguro: el modelo incorpora comportamiento de rechazo ante acciones destructivas, aprovechable en asistentes que operan sobre infraestructura o datos sensibles.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 300 preguntas retenidas, sin solapamiento con entrenamiento.

Evaluacion en dominio (200 items: 150 en turco y 50 en ingles):

| Metrica | Base | Stage 1 (SFT) | Stage 2 (SFT + GRPO) | Ganancia GRPO |
|---|---:|---:|---:|---:|
| Strict Pass global | 0,0% | 87,5% | 89,0% | +1,5% |
| Strict Pass turco (150) | 0,0% | 85,3% | 86,7% | +1,4% |
| Strict Pass ingles (50) | 0,0% | 94,0% | 96,0% | +2,0% |
| Etiquetas think validas | 0,0% | 100,0% | 100,0% | — |
| JSON de herramienta valido | 0,0% | 98,3% | 99,4% | +1,1% |
| Esquema de herramienta valido | 0,0% | 97,7% | 98,3% | +0,6% |
| Nombre de herramienta exacto | 0,0% | 93,1% | 93,7% | +0,6% |
| Abstencion (sin herramienta) | — | 48,0% | 56,0% | +8,0% |

Evaluacion zero-shot con herramientas no vistas (100 items, 10 herramientas nuevas):

| Metrica | Base | Stage 1 (SFT) | Stage 2 (SFT + GRPO) | Ganancia GRPO |
|---|---:|---:|---:|---:|
| Strict Pass global | 0,0% | 64,0% | 66,0% | +2,0% |
| Etiquetas think validas | 0,0% | 100,0% | 100,0% | — |
| JSON de herramienta valido | 0,0% | 91,4% | 91,4% | — |
| Esquema de herramienta valido | 0,0% | 72,9% | 77,1% | +4,2% |
| Nombre de herramienta exacto | 0,0% | 70,0% | 74,3% | +4,3% |
| Abstencion (sin herramienta) | — | 50,0% | 46,7% | -3,3% |

Rendimiento de inferencia local (RTX 4090, llama.cpp, contexto de 16K):

| Formato | Tamano de fichero | VRAM (16K ctx) | Velocidad de decodificacion |
|---|---:|---:|---:|
| Q8_0 | 9,0 GB | 10,2 GiB | 89,7 tok/s |
| Q4_K_M | 5,2 GB | 6,6 GiB | 139,4 tok/s |

## Requisitos de hardware

- Inferencia en bfloat16: aproximadamente 18 GB de pesos, por lo que requiere al menos 24 GB de VRAM (RTX 4090, L4, A10G) o descarga parcial en CPU con `device_map="auto"`.
- Cuantizacion Q8_0: 9,0 GB de fichero y 10,2 GiB de VRAM con contexto de 16K; cabe en RTX 4090, RTX 3090, A10G y L4.
- Cuantizacion Q4_K_M: 5,2 GB de fichero y 6,6 GiB de VRAM con contexto de 16K; cabe en GPU de consumo con 8 GB o mas, como RTX 3060 Ti, RTX 4060 Ti o RTX 3070.
- GPUs recomendadas: RTX 4090 para desarrollo local; A100 o H100 para servicio concurrente con contexto completo de 40K.
- Opciones de despliegue: transformers, llama.cpp (GGUF), text-generation-inference (el repo incluye la etiqueta text-generation-inference y endpoints_compatible), y Ollama a partir del GGUF publicado.
- Throughput medido en RTX 4090 con llama.cpp y contexto de 16K: 89,7 tok/s en Q8_0 y 139,4 tok/s en Q4_K_M. No se han publicado datos de latencia en configuraciones multi-usuario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Bilge-9B-Agent-v1 | 9,03B | 40K | Tool calling turco/ingles con GRPO | Bilge Community 1.0 | Hugging Face (safetensors y GGUF) |
| BILGEM-AI/Bilge-9B-base | 9,03B | 40K | Modelo base sin ajuste de agente | Bilge Community 1.0 | Hugging Face |
| Qwen3 8B (referencia de arquitectura) | ~8B | no disponible | Modelo generalista multilingue | Apache 2.0 (segun publicacion original de Qwen) | Hugging Face |

No se dispone de datos de benchmarks comparativos directos con otras familias de modelos en la informacion proporcionada; los unicos resultados publicados son frente al modelo base y a la etapa SFT intermedia.

## Limitaciones y advertencias

- Sesgos: no se documenta una evaluacion de sesgos sociales, de genero o politicos; al estar entrenado parcialmente con datos sinteticos y de terceros (hermes-function-calling-v1, Turkish-Alpaca), puede heredar sesgos de esas fuentes.
- Alucinacion: la tasa de abstencion en dominio es del 56,0% y en zero-shot del 46,7%, lo que implica que en torno a la mitad de los casos que deberian abstenerse no lo hacen; puede invocar herramientas innecesarias o inventar argumentos.
- Generalizacion limitada a herramientas no vistas: el Strict Pass cae al 66,0% en herramientas nuevas, con un 77,1% de esquemas validos; no es adecuado para produccion con APIs arbitrarias sin validacion posterior.
- Idiomas: solo turco e ingles; no hay soporte declarado de castellano ni de otros idiomas.
- Licencia: Bilge Community License v1.0, no es una licencia open source estandar; es necesario revisar los terminos en bilge.gov.tr/license antes de cualquier uso comercial, ya que puede imponer restricciones adicionales.
- Afiliacion: publicacion comunitaria independiente, no afiliada ni respaldada oficialmente por TUBITAK BILGEM; la calidad y el mantenimiento dependen del autor individual.
- Configuracion de inferencia: es imprescindible fijar `repetition_penalty=1.0`; con el valor 1.1 del modelo base se degrada la generacion de JSON y la emision del token de fin de turno.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin adopcion comunitaria documentada.
- Contexto: aunque el modelo soporta 40K tokens, las mediciones de rendimiento publicadas se hicieron con 16K; no hay datos de throughput ni de calidad con la ventana completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atakans/Bilge-9B-Agent-v1
- Cuantizaciones GGUF: https://huggingface.co/atakans/Bilge-9B-Agent-v1-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge Community 1.0: https://bilge.gov.tr/license
- Dataset de tool calling agentico en turco: https://huggingface.co/datasets/atakans/tr-agentic-tool-calling-v1
- Dataset de function calling en ingles: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset de instrucciones en turco: https://huggingface.co/datasets/TFLai/Turkish-Alpaca
