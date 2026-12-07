# Ertugrul1611/AKIL-3-517M-GGUF

## Resumen

AKIL 3 (517M) es un modelo de lenguaje de tipo asistente, entrenado desde cero, que destaca por combinar un tamano muy reducido (517 millones de parametros) con capacidad de tool calling y soporte para nueve idiomas, con el turco como idioma principal. Lo desarrolla el autor independiente Ertugrul1611 y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial. La version aqui descrita es la cuantizada en formato GGUF, pensada para su ejecucion en llama.cpp y Ollama.

El modelo resuelve un nicho concreto: asistentes conversacionales ligeros que necesitan invocar herramientas (calculadora, conversion de unidades, fecha y hora, busqueda web) sin requerir infraestructura de GPU. Su ventana de contexto es de 4096 tokens y emplea una plantilla de chat en formato Qwen3, con etiquetas think y marcadores de llamada a herramientas, embebida directamente en el fichero GGUF.

Su relevancia actual radica en que demuestra que un modelo de menos de 600 millones de parametros, entrenado desde cero y con cuantizacion Q8_0 de tan solo 552 MB, puede mantener paridad de tokenizacion y de llamadas a herramientas con la version original en transformers. Esto lo hace util para entornos con recursos muy limitados, despliegues en CPU y prototipos de agentes locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (entrenado desde cero; detalles internos no disponibles) |
| Parametros totales | 517.240.544 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | F16 (1037 MB) y Q8_0 (552 MB) |
| Idiomas soportados | tr, en, de, es, fr, ru, zh, ja, he |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama); safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible confirma que AKIL 3 es un transformer decoder-only entrenado desde cero (tag from-scratch), con 517 millones de parametros y una ventana de contexto de 4096 tokens. No se detallan en la model card el numero de capas, la dimension oculta, el numero de cabezas de atencion ni la composicion exacta del dataset de entrenamiento.

El modelo emplea SentencePiece como tokenizador, con paridad verificada entre SentencePiece, transformers y llama.cpp sobre 7.144 textos sin diferencias. La plantilla de chat sigue el formato Qwen3, con marcadores de llamada a herramientas y etiquetas think para el razonamiento. No se especifican en la informacion proporcionada los volumenes de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno en nueve idiomas (turco, ingles, aleman, espanol, frances, ruso, chino, japones y hebreo).
- Tool calling / function calling: el modelo emite llamadas a herramientas con el marcador tool_call, devueltas como tool_calls en el endpoint compatible con OpenAI /v1/chat/completions de llama.cpp.
- Razonamiento con etiquetas think, siguiendo el formato Qwen3.
- Integracion con un puente de herramientas opcional (kopru/sohbet.py) que incluye calculadora (hesap), conversion de unidades (birum), fecha y hora (tarih_saat), diferencia de fechas (tarih_farki) y calculo horario (saat_hesap).
- Busqueda web experimental a traves del puente, con Tavily como proveedor y clave propia del usuario.
- Capacidad de citar fuentes cuando responde a partir de pasajes de Wikipedia.
- No se documentan capacidades de vision, audio ni generacion de codigo especializada.

## Casos de uso

- Asistente conversacional local en CPU: con el fichero Q8_0 (552 MB) y Ollama, el modelo puede gestionar conversaciones multi-turno de hasta 4096 tokens en equipos sin GPU, como demuestra la prueba del autor con Ollama 0.40.19 en CPU.
- Automatizacion de calculos y conversiones: mediante las herramientas hesap y birim del puente, el modelo puede resolver operaciones aritmeticas y conversion de unidades invocando codigo determinista en lugar de generarlas, lo que reduce errores.
- Gestion de fechas y agendas: las herramientas tarih_saat, tarih_farki y saat_hesap permiten responder consultas temporales (fecha actual, diferencia entre fechas, calculo de horas) sin que el modelo tenga que inferirlas.
- Soporte multilingue en atencion al cliente: al cubrir nueve idiomas con foco en turco, puede atender consultas basicas en espanol, ingles, aleman, frances, ruso, chino, japones y hebreo en un unico despliegue ligero.
- Prototipado de agentes con busqueda web: con --arama web y una clave de Tavily, el modelo emite llamadas de busqueda y presenta fuentes, util para asistentes de consulta documental en fase experimental.
- Despliegue en entornos embebidos o de borde: el peso de 552 MB en Q8_0 y su ejecucion en llama.cpp lo hacen viable en dispositivos con poca memoria, para tareas de asistencia offline.
- Integracion en pipelines compatibles con OpenAI: al exponer /v1/chat/completions con tool_calls, puede conectarse a frameworks que esperan esa interfaz sin adaptadores adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta pruebas de paridad: con decodificacion greedy, el fichero F16 es identico token a token a la version transformers en 31 de 32 prompts, y el Q8_0 en 24 de 32 (las diferencias provienen de la cuantizacion). En Ollama sobre CPU con Q8_0, el numero de tokens de prompt coincidio con transformers en 40 de 40 prompts de chat, y en 9 de 9 preguntas con herramientas en 9 idiomas Ollama interpreto la misma llamada que transformers.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en Q8_0 ocupa 552 MB de memoria y en F16 1037 MB, por lo que cabe en cualquier equipo con al menos 1-2 GB de RAM libre.
- GPU recomendadas: no se especifican; el modelo esta pensado para CPU mediante llama.cpp y Ollama.
- Cabe en GPU consumer: si, en cualquier GPU con 2 GB o mas de VRAM, aunque no es su escenario objetivo.
- Opciones de despliegue: llama.cpp (llama-server con --jinja -c 4096) y Ollama (ollama create con el Modelfile incluido). Tambien es compatible con endpoints OpenAI a traves de llama-server.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|---|
| AKIL 3 517M | 517M | 4096 | Si (formato Qwen3) | 9 | Apache 2.0 | GGUF, safetensors |
| Qwen3 0.6B | 0.6B | no disponible | Si (formato propio) | multilingue | Apache 2.0 | safetensors, GGUF |
| SmolLM2 360M | 360M | no disponible | no disponible | principalmente ingles | Apache 2.0 | safetensors, GGUF |
| Gemma 3 270M | 270M | no disponible | no disponible | multilingue | Gemma license | safetensors, GGUF |

La comparativa se limita a la categoria de modelos sub-1B; los datos de contexto y tool calling de los modelos alternativos no se han verificado en la informacion proporcionada y deben consultarse en sus fichas oficiales.

## Limitaciones y advertencias

- Modelo de 517M parametros: su capacidad de razonamiento y conocimiento factual es limitada en comparacion con modelos de mayor tamano; es adecuado para tareas acotadas, no para razonamiento complejo.
- Riesgo de alucinacion: la propia model card indica que, con resultados de busqueda web, el modelo tiende a decir que no encontro la respuesta con mas frecuencia de la debida, incluso cuando la informacion esta en los resultados.
- Contexto limitado a 4096 tokens, insuficiente para documentos largos o conversaciones muy extensas.
- El modelo no ejecuta herramientas por si mismo: solo escribe tool_call; requiere un puente externo (kopru/sohbet.py) para responder a las llamadas.
- La busqueda web es experimental y depende de una clave de Tavily propia; se eliminan datos personales de las consultas y se filtran sitios para adultos, pero no se garantiza su robustez en produccion.
- El foco linguistico es el turco; el rendimiento en los otros ocho idiomas no esta cuantificado en la informacion disponible.
- Ollama reescribe el esquema de herramientas en su propio orden de campos; aunque las pruebas muestran paridad, conviene validar el comportamiento en la version de Ollama utilizada.
- Licencia Apache 2.0 permite uso comercial, pero al redistribuir deben conservarse los ficheros LICENSE y NOTICE y marcar los ficheros modificados; las atribuciones de datos estan en ATTRIBUTION.md.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Ertugrul1611/AKIL-3-517M-GGUF
- Modelo base: https://huggingface.co/Ertugrul1611/AKIL-3-517M
- Model card en turco: https://huggingface.co/Ertugrul1611/AKIL-3-517M-GGUF/blob/main/README_tr.md
- Documentacion del puente de herramientas (turco): kopru/BENIOKU.md dentro del repositorio
- No se han encontrado en la informacion proporcionada papers, blogs, demos ni repositorios adicionales.
