# anmol-arora/ScamTrail-AI-LoRA

## Resumen

ScamTrail-AI-LoRA es un adaptador LoRA de rango 32 (alpha 64) entrenado sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario anmol-arora en el contexto del evento AI BuildFest 2026. Su proposito es especializar un modelo de lenguaje generalista en la deteccion de fraude en el ambito del reclutamiento: recibe una oferta de empleo, una conversacion con un reclutador, un correo, un SMS o una carta de oferta y devuelve una salida estructurada en JSON con veredicto, nivel de riesgo, fase de la estafa, tacticas de alerta con evidencia textual citada, explicacion y siguiente paso seguro.

El adaptador se entreno mediante la herramienta AutoScientist de Adaption (ejecucion `7d7cdba0`, 3 iteraciones) sobre un conjunto de 2.000 filas unicas: 964 postings reales del corpus EMSCAD con etiquetas humanas de fraude y 1.036 ejemplos sinteticos generados con Invent-a-Dataset (chats, negativos dificiles, casos ambiguos y textos en Hinglish). El resultado es un modelo pequeno y desplegable en hardware modesto, pensado para integrarse en flujos de moderacion o verificacion de ofertas de empleo.

La relevancia actual del modelo reside en su enfoque de "evidence grounding": no solo clasifica, sino que exige citar fragmentos verbatim del texto de entrada como justificacion, lo que facilita la auditoria humana. No obstante, sus propios resultados publicados muestran una limitacion importante: un F1 de 0,40 en postings reales en solitario, que sube a 0,83 al combinarse en OR con un clasificador TF-IDF + regresion logistica. Es, por tanto, un componente de un sistema mayor mas que una solucion autonoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3.5-4B |
| Parametros totales | Adaptador LoRA con r=32, alpha=64 (parametros del adaptador no disponibles; el modelo base tiene 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen/Qwen3.5-4B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | ingles (en), hindi (hi); incluye textos en Hinglish |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre el modelo Qwen/Qwen3.5-4B, un transformer decoder-only de 4.000 millones de parametros. El repositorio solo contiene los pesos del adaptador (0,2 GB), no el modelo base, que debe descargarse por separado. La salida esperada es un objeto JSON con campos de veredicto, riesgo, fase de la estafa, tacticas con evidencia verbatim, explicacion y siguiente paso seguro; el formato de prompt se documenta en `intel/schema.py:user_message` del proyecto ScamTrail.

El entrenamiento se realizo con AutoScientist de Adaption en tres iteraciones sobre 2.000 filas unicas: 964 postings reales del corpus EMSCAD con etiquetas humanas de fraude, obtenidos mediante Adaption Adaptive Data, y 1.036 ejemplos sinteticos de Invent-a-Dataset que cubren conversaciones de chat, negativos dificiles, casos ambiguos y textos en Hinglish. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion destacable es el enfasis en la fundamentacion de la evidencia: el modelo debe citar fragmentos literales del texto de entrada, lo que permite verificar cada alerta contra el original.

## Capacidades

- Clasificacion de fraude en ofertas de empleo, chats de reclutador, correos, SMS y cartas de oferta.
- Salida estructurada en JSON con veredicto, nivel de riesgo, fase de la estafa, tacticas de alerta, explicacion y siguiente paso seguro.
- Extraccion de evidencia verbatim: cita fragmentos literales del texto de entrada como justificacion de cada alerta.
- Deteccion de tacticas de fraude de reclutamiento (senales de alarma) y seguimiento de la "fase" de la estafa.
- Soporte de textos en ingles, hindi y Hinglish (mezcla de ambos).
- Manejo de negativos dificiles y casos ambiguos, segun la composicion del dataset de entrenamiento.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Moderacion de ofertas de empleo en portales: el modelo puede procesar cada posting y devolver un veredicto con evidencia citada, que se revisa manualmente antes de retirar o marcar la oferta. Su F1 de 0,40 en postings reales en solitario aconseja combinarlo con un clasificador TF-IDF + regresion logistica (F1 0,83 en OR).
- Filtro previo en bandejas de correo de candidatos: analiza correos de reclutadores desconocidos y devuelve un JSON con riesgo y tacticas detectadas, permitiendo priorizar la revision humana de los casos de mayor riesgo.
- Analisis de conversaciones de chat con reclutadores: el modelo esta entrenado con chats sinteticos y puede procesar conversaciones multi-turno, citando los mensajes concretos que activan cada alerta.
- Deteccion en SMS de ofertas de empleo: procesa mensajes cortos y devuelve veredicto y siguiente paso seguro, util para integraciones en filtros antispam de operadores o aplicaciones de mensajeria.
- Revision de cartas de oferta: analiza el documento y senala clausulas o tacticas sospechosas con evidencia textual, apoyando al candidato antes de aceptar.
- Soporte a candidatos en India y comunidades Hinglish: el modelo cubre hindi e Hinglish, con un F1 de 1,00 en el conjunto sintetico de evaluacion de ese idioma, lo que lo hace adecuado para mercados donde el fraude de reclutamiento se comunica en lengua mixta.
- Auditoria y trazabilidad: al exigir citas verbatim, la salida es auditable y puede registrarse como evidencia en flujos de cumplimiento o reclamaciones.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Metrica | Resultado |
|---|---|---|
| Postings reales (frozen test) | F1 en solitario | 0,40 |
| Postings reales (frozen test) | F1 combinado en OR con TF-IDF + LR | 0,83 |
| Hinglish/Hindi sintetico | F1 | 1,00 |
| Fundamentacion de evidencia | Precision de grounding | 98,5 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre un modelo base de 4B, los requisitos son los del modelo base Qwen/Qwen3.5-4B en la cuantizacion elegida.
- GPU recomendadas: no disponible para el adaptador; para el modelo base de 4B, una GPU consumer con suficiente VRAM para la cuantizacion seleccionada es suficiente en la mayoria de casos.
- Cabe en GPU consumer: previsiblemente si, al ser un modelo base de 4B, aunque no se documentan cifras concretas en la informacion disponible.
- Opciones de despliegue: la libreria declarada es PEFT; el adaptador puede cargarse con transformers + PEFT. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScamTrail-AI-LoRA | Adaptador LoRA sobre 4B | no disponible | Deteccion de fraude de reclutamiento con evidencia verbatim | Apache-2.0 | Hugging Face (0 descargas) |
| Clasificador TF-IDF + regresion logistica | no disponible | no disponible | Clasificacion de fraude en postings | no disponible | Referenciado en la evaluacion del autor |
| Qwen/Qwen3.5-4B (modelo base) | 4B | no disponible | Modelo generalista | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros detectores de fraude de reclutamiento en la informacion proporcionada.

## Limitaciones y advertencias

- Bajo recall en postings reales sin senales de alarma citables: F1 de 0,40 en solitario, segun la propia model card.
- El rendimiento en Hinglish/Hindi (F1 1,00) proviene de un conjunto sintetico, por lo que no garantiza generalizacion a datos reales.
- Riesgo de alucinacion en las citas de evidencia: la model card advierte de que siempre debe verificarse que las citas verbatim aparezcan realmente en el texto de entrada.
- No sustituye la verificacion de la identidad del empleador; es una herramienta de apoyo, no una garantia.
- Cobertura limitada a ingles, hindi y Hinglish; no se documentan otros idiomas.
- El repositorio solo contiene el adaptador; requiere descargar el modelo base Qwen/Qwen3.5-4B por separado.
- Los datos de entrenamiento no se incluyen en el repositorio, lo que dificulta la reproducibilidad.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad.
- Licencia Apache-2.0 para el adaptador y el modelo base, lo que permite uso comercial, pero la model card no detalla restricciones adicionales derivadas de las reglas del evento AI BuildFest 2026.

## Enlaces

- Hugging Face: https://huggingface.co/anmol-arora/ScamTrail-AI-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Resultados de evaluacion: RESULTS.md (referenciado en la model card, no enlazado directamente)
- Pagina de modelo y evidencia de la app ScamTrail: referenciada en la model card, no enlazada directamente
- Adaption AutoScientist: no disponible enlace directo en la informacion proporcionada
- Corpus EMSCAD: no disponible enlace directo en la informacion proporcionada
