# AletheiaAING/sabiyarn-0.6B

## Resumen

Sabiyarn-0.6B es un modelo de lenguaje de tipo base (no instruido) desarrollado por AletheiaAING, orientado a generacion de texto multilingue con enfasis en lenguas africanas. Cuenta con 650.205.184 parametros y se distribuye en formato safetensors bajo la libreria transformers, con la etiqueta de arquitectura `sabiyarn_dense` y codigo personalizado (`custom_code`), lo que implica que requiere cargar codigo propio del repositorio para su ejecucion.

El modelo cubre 21 idiomas, entre ellos yoruba, igbo, hausa, pcm, suajili, amharico, tigrina, zulu, xhosa, shona, kinyarwanda, twi, akan, ewe, fon, wolof, ingles, frances y arabe. Esta orientacion lo convierte en una propuesta relevante para tareas de procesamiento de lenguaje natural en contextos africanos, donde la mayoria de los modelos abiertos tienen cobertura limitada.

Es relevante ahora porque combina un tamano compacto (0,65B) con una cobertura linguistica poco frecuente y una licencia permisiva (CC-BY-4.0), aunque el acceso esta restringido (gated) y no se han publicado datos tecnicos detallados sobre entrenamiento, contexto ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `sabiyarn_dense` (transformer denso, codigo personalizado; detalles no disponibles) |
| Parametros totales | 650.205.184 (~0,65B) |
| Parametros activos | no disponible (no es MoE segun la etiqueta `dense`) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en el repositorio; no se listan GGUF ni otras) |
| Idiomas soportados | 21: yo, ig, ha, pcm, sw, am, ti, zu, xh, sn, rw, tw, ak, ee, fon, wo, en, fr, ar |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |
| Tipo de modelo | base-model (no instruido) |
| Tamano del repositorio | 7,8 GB |
| Acceso | restringido (gated), requiere aceptar condiciones en Hugging Face |

## Arquitectura y entrenamiento

La arquitectura declarada es `sabiyarn_dense`, implementada con codigo personalizado (`custom_code`) sobre transformers. La etiqueta indica un transformer denso convencional, sin mezcla de expertos. No se dispone de informacion publicada sobre el numero de capas, dimensiones de atencion, tipo de atencion (completa o lineal), funcion de activacion ni mecanismo de tokenizacion.

Tampoco hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion del corpus, el uso de RLHF, DPO o instruccion supervisada. La etiqueta `base-model` sugiere que no ha recibido ajuste conversacional formal, aunque el repositorio incluye la etiqueta `conversational`. No se han documentado innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en 21 idiomas, con cobertura destacada de lenguas africanas de Africa Occidental, Oriental y Austral.
- Procesamiento multilingue: yoruba, igbo, hausa, pcm, suajili, amharico, tigrina, zulu, xhosa, shona, kinyarwanda, twi, akan, ewe, fon, wolof, ademas de ingles, frances y arabe.
- Modelo base: adecuado como punto de partida para ajuste fino (fine-tuning) en tareas especificas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidad especial de thinking mode, vision o audio: no disponible.
- No se documentan capacidades de codigo, matematicas o razonamiento avanzado.

## Casos de uso

- Ajuste fino para clasificacion o generacion de texto en lenguas africanas: al ser un modelo base con cobertura de 21 idiomas, sirve como inicializacion para tareas de etiquetado, traduccion o resumen en yoruba, hausa, suajili o wolof, donde escasean alternativas abiertas de este tamano.
- Traduccion automatica de bajo recurso: entrenando o ajustando el modelo sobre pares de frases, se puede cubrir la direccion entre lenguas africanas e ingles o frances, aprovechando que el modelo ya ha visto esos idiomas.
- Sistemas de atencion al cliente en contextos linguisticos locales: un modelo de 0,65B se puede desplegar en infraestructura modesta y adaptarse con datos propios para responder en la lengua del usuario.
- Generacion aumentada por recuperacion (RAG) en dominios locales: combinado con una base de documentos en suajili o hausa, puede responder preguntas sobre contenido especifico tras un ajuste ligero.
- Investigacion linguistica computacional: util como linea base para estudiar el comportamiento de modelos pequenos en lenguas de bajos recursos y comparar con modelos mas grandes.
- Prototipado rapido en entornos con recursos limitados: su tamano permite iterar en una sola GPU consumer, lo que facilita experimentos de ajuste fino y evaluacion sin grandes presupuestos.
- Generacion de contenido en medios locales: redaccion asistida de textos en lenguas africanas para publicaciones, siempre con revision humana por la ausencia de datos de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 1,3 GB para los pesos, mas overhead de activaciones y cache KV (que depende de la longitud de contexto, no disponible).
- VRAM estimada en cuantizacion de 8 bits: en torno a 0,7-0,8 GB para pesos; en 4 bits, aproximadamente 0,4 GB. No obstante, no se ofrecen ficheros GGUF ni cuantizados en el repositorio.
- GPU recomendadas: cabe con holgura en cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090), asi como en A100, H100 o L4 para despliegues en servidor.
- Cabe en GPU consumer: si, practicamente en cualquier tarjeta moderna con al menos 4 GB de VRAM.
- Opciones de despliegue: transformers con `trust_remote_code=True` (obligatorio por `custom_code`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF, las opciones basadas en llama.cpp no estan disponibles de forma directa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sabiyarn-0.6B | 0,65B | no disponible | 21 (enfasis africano) | CC-BY-4.0 | Hugging Face (gated) |
| Qwen2.5-0.5B | 0,5B | no disponible en esta ficha | multilingue amplio | Apache 2.0 | Hugging Face |
| Gemma-2-2B | 2B | no disponible en esta ficha | multilingue | Gemma Terms | Hugging Face (gated) |

La comparativa detallada de rendimiento no esta disponible porque no se han publicado benchmarks para Sabiyarn-0.6B. La principal diferencia frente a alternativas como Qwen2.5-0.5B o Gemma-2-2B es la cobertura especifica de lenguas africanas, que estos modelos generalistas no ofrecen de forma tan amplia.

## Limitaciones y advertencias

- Es un modelo base: no esta instruido ni alineado, por lo que puede generar texto incoherente o repetitivo sin ajuste previo.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; en lenguas de bajos recursos este riesgo suele ser elevado.
- Ausencia de datos tecnicos: no se conoce la longitud de contexto, el tokenizador, la composicion del corpus ni el proceso de entrenamiento, lo que dificulta evaluar su comportamiento en produccion.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar.
- Codigo personalizado: la carga exige `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene revisarlo antes de usarlo en entornos sensibles.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero exige citar al autor y no ofrece garantias; conviene revisar las condiciones exactas del repositorio.
- No hay cuantizaciones oficiales (GGUF, AWQ, GPTQ) ni soporte documentado en motores de inferencia optimizados.
- Sesgos: al no documentarse la composicion del dataset, no se pueden evaluar sesgos conocidos por idioma o dominio.

## Enlaces

- Hugging Face: https://huggingface.co/AletheiaAING/sabiyarn-0.6B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
