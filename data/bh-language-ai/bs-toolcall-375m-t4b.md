# BH-Language-AI/bs-toolcall-375m-t4b

## Resumen

bs-toolcall-375m-t4b es un modelo de lenguaje especializado en tool calling (llamada a funciones) para bosnio, desarrollado por BH-Language-AI. Se trata de un modelo entrenado desde cero (from-scratch) cuyo unico proposito es transformar una peticion del usuario en una llamada estructurada del tipo `<tool_call>{"name": ..., "arguments": {...}}</tool_call>`, limitado a un conjunto cerrado de seis herramientas: `vremenska_prognoza` (prevision meteorologica), `posalji_email` (enviar correo), `prevedi_tekst` (traducir texto), `otvori_aplikaciju` (abrir aplicacion), `procitaj_fajl` (leer fichero) y `kalkulator` (calculadora).

El modelo forma parte de una familia de tres repositorios: un modelo base (`bs-base-375m-t2b`, entrenado con 2.000 millones de tokens), esta variante en formato nativo y una variante equivalente en formato estandar `LlamaForCausalLM` (`bs-toolcall-375m-t4b-llama`). Los pesos en safetensors suman 442.549.248 parametros reales, aunque el nombre comercial del repositorio indica 375M; el repositorio completo ocupa 0,9 GB.

Su relevancia es acotada y muy especifica: demuestra que es posible construir un especialista de tool calling funcional en un idioma de bajos recursos como el bosnio con un modelo de menos de 500 millones de parametros y licencia Apache 2.0. No obstante, su ventana de contexto de 1024 tokens, su entrenamiento 100 % orientado a tool calling y su tendencia a inventar argumentos lo inhabilitan para uso general o para produccion sin validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, segun el smoke test de la model card); repositorio con `custom_code` |
| Parametros totales | 442.549.248 (pesos safetensors); el nombre del repo indica 375M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | bosnio (bs), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de que el modelo se entrena desde cero y de que existe una variante estandar `LlamaForCausalLM`, lo que sugiere una arquitectura transformer decoder-only de tipo Llama. El repositorio principal requiere `custom_code`, por lo que la implementacion nativa difiere del cargador estandar de transformers. El modelo base de la familia se entreno con 2.000 millones de tokens (`t2b`), mientras que esta variante de tool calling se denomina `t4b`, lo que sugiere un entrenamiento adicional de aproximadamente 4.000 millones de tokens, aunque la model card no desglosa la composicion del dataset ni confirma esa cifra.

El entrenamiento consistio en un SFT (supervised fine-tuning) con datos compuestos al 100 % por ejemplos de tool calling, segun declara el propio autor al advertir que tareas como clasificacion, comprension lectora o topicos miden 0 % en el benchmark. No se menciona RLHF, DPO ni ninguna innovacion de decodificacion (sin decodificacion especulativa, atencion lineal ni modos de razonamiento). Un detalle operativo relevante es la correccion del tokenizer el 2026-12-05: hasta esa fecha el repositorio incluia un tokenizer BPE incorrecto con distinto orden de vocabulario que producia salidas incoherentes; la version corregida reporta 0,735 bits por byte (bpb) y bosnio coherente.

## Capacidades

- Generacion de llamadas a herramientas en formato estructurado `<tool_call>{"name": ..., "arguments": {...}}</tool_call>` para seis herramientas concretas.
- Extraccion de argumentos a partir de la peticion del usuario en bosnio (fecha, destinatario, texto, expresion aritmetica, nombre de fichero o aplicacion, segun el caso).
- Comprension y generacion de texto en bosnio e ingles, limitada al dominio de instrucciones de accion.
- No soporta tool calling abierto: ante una herramienta desconocida devuelve la mas parecida de las seis aprendidas.
- No dispone de modo de razonamiento (thinking), vision, audio ni capacidades de agente multi-paso.
- No soporta function calling generico fuera del esquema fijo entrenado ni encadenamiento de varias llamadas.

## Casos de uso

- Prototipado de asistentes de voz o chat en bosnio: el modelo convierte una frase como "posalji email Ani" en una llamada estructurada que un orquestador externo ejecuta, con validacion previa de los argumentos generados.
- Enrutamiento de intenciones en un bot de soporte: dado un mensaje corto en bosnio, el modelo selecciona una de las seis acciones disponibles y extrae los parametros, siempre que la peticion encaje en el esquema entrenado.
- Demostracion academica de tool calling en lenguas de bajos recursos: sirve como referencia reproducible de que un modelo de 442M parametros entrenado desde cero puede alcanzar un 77,9 % de acierto en el nombre de la herramienta sobre un subconjunto interno.
- Componente de un pipeline de automatizacion domestica o de escritorio: las acciones `otvori_aplikaciju` y `procitaj_fajl` permiten mapear ordenes en bosnio a operaciones locales, con sandbox y lista blanca de aplicaciones y rutas.
- Preprocesado en sistemas de traduccion o correo: `prevedi_tekst` y `posalji_email` actuan como primer paso de clasificacion y extraccion de parametros antes de invocar APIs reales.
- Evaluacion de tecnicas de validacion de argumentos: por su tendencia documentada a inventar datos (por ejemplo, fechas), es util como caso de prueba para capas de validacion y desambiguacion en sistemas de agentes.
- Fine-tuning posterior: al tener licencia Apache 2.0 y 442M parametros, sirve como punto de partida para especializar tool calling en otros idiomas o dominios con recursos modestos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| BosnianBench 2.0, subconjunto interno de 77 items con las 6 herramientas | name_acc | 77,9 % |
| BosnianBench 2.0, subconjunto interno de 77 items con las 6 herramientas | exact match | 31,2 % |
| Test completo con 24 herramientas | name_acc | 23 % |
| Test completo con 24 herramientas | exact match | 8 % |
| Tareas fuera de dominio (clasificacion, comprension lectora, topicos) | rendimiento | 0 % |

El autor indica que las predicciones por item del subconjunto interno no se publicaron y que el resultado procede de una ejecucion interna; en los 2.704 items publicos de la version v3 del dataset `bosnianbench` existe un score registrado para este modelo, pero la model card no lo reproduce. El descenso de 77,9 % a 23 % en name_acc al pasar de 6 a 24 herramientas se explica porque 18 de esas herramientas nunca aparecieron en el entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,8 GB solo de pesos (442M parametros x 4 bytes), mas overhead de activaciones y cache KV para 1024 tokens.
- VRAM estimada en fp16/bf16: aproximadamente 0,9 GB de pesos; en cuantizacion de 8 bits, unos 0,45 GB; en 4 bits, unos 0,25 GB (estimaciones teoricas, no publicadas por el autor).
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU con llama.cpp si se generan pesos GGUF, aunque el repositorio solo distribuye safetensors.
- GPU de datacenter (A100, H100) innecesarias para inferencia; utiles solo para reentrenamiento o fine-tuning.
- Despliegue: transformers con `trust_remote_code=True` para el repo nativo o carga estandar para la variante `-llama`; vLLM y TGI requeririan conversion y no estan documentados; llama.cpp/Ollama no tienen pesos publicados.
- Latencia y throughput: no disponibles. El tamano reducido sugiere latencias de decenas de milisegundos por llamada en GPU de consumo, pero no hay mediciones publicadas.
- Requisito operativo: usar la secuencia de parada `</tool_call>` para evitar que el modelo continue generando tras la llamada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Idiomas | Licencia |
|---|---|---|---|---|---|
| bs-toolcall-375m-t4b | 442M | 1024 | Cerrado, 6 herramientas | bs, en | Apache 2.0 |
| bs-base-375m-t2b (misma familia) | ~375M | no disponible | No (modelo base) | bs, en | Apache 2.0 |
| bs-toolcall-375m-t4b-llama (misma familia) | 442M | 1024 | Cerrado, 6 herramientas | bs, en | Apache 2.0 |
| Modelos generales de tool calling de 1-3B (por ejemplo, variantes pequenas de Qwen o Llama) | 1000M-3000M | 8k-128k | Abierto | Decenas de idiomas | Variables |

No se dispone de resultados de benchmarks comparables entre este modelo y alternativas de la misma categoria en la informacion proporcionada; la comparacion con modelos generales de tool calling de mayor tamano es cualitativa y no debe interpretarse como una equivalencia de rendimiento. La ventaja diferencial del modelo es su tamano minimo y su licencia permisiva; su desventaja es el contexto de 1024 tokens y el conjunto cerrado de seis herramientas.

## Limitaciones y advertencias

- Invencion de argumentos: el autor advierte explicitamente que el modelo fabrica datos ausentes en la peticion (por ejemplo, fechas), por lo que no es fiable para ejecutar acciones sin validacion externa.
- Generacion posterior a la llamada: puede seguir generando texto despues del cierre de la etiqueta de tool call; es obligatorio configurar la secuencia de parada correspondiente.
- Contexto muy corto: 1024 tokens limitan conversaciones multi-turno y peticiones con historial o documentos adjuntos.
- Dominio cerrado: solo conoce seis herramientas; con herramientas desconocidas devuelve la mas proxima, lo que puede provocar ejecuciones erroneas.
- Cero rendimiento fuera de dominio: no sirve para conversacion general, clasificacion, comprension lectora ni topicos, segun los propios datos del autor.
- Tokenizer historico defectuoso: las descargas anteriores al 2026-12-05 incluyen un tokenizer incorrecto que produce salidas sin sentido; es imprescindible volver a descargar el modelo.
- Idiomas limitados a bosnio e ingles; no hay evidencia de comportamiento en castellano.
- Riesgo de alucinacion estructural: al ser un modelo de 442M parametros entrenado solo con SFT de tool calling, no ha recibido alineacion adicional (RLHF/DPO documentados) que mitigue salidas incorrectas.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero no exime al integrador de validar las llamadas generadas ni de cumplir la normativa aplicable sobre automatizacion de correo o acceso a ficheros.
- Los espejos en GitCode, AtomGit y CSDN no se actualizan; solo el repositorio de Hugging Face es la version oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bs-toolcall-375m-t4b
- Variante estandar LlamaForCausalLM: https://huggingface.co/BH-Language-AI/bs-toolcall-375m-t4b-llama
- Modelo base de la familia: https://huggingface.co/BH-Language-AI/bs-base-375m-t2b
- Dataset de evaluacion BosnianBench: https://huggingface.co/datasets/bosnianbench
- Organizacion BH-Language-AI: https://huggingface.co/BH-Language-AI
