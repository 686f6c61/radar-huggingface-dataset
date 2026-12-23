# justin06lee/intent-bge-small-v2

## Resumen

`intent-bge-small-v2` es un modelo de embeddings de frases (encoder contrastivo) de 33,4 millones de parametros desarrollado por el usuario `justin06lee` y publicado en Hugging Face bajo licencia MIT. Se trata de un fine-tune de `BAAI/bge-small-en-v1.5` orientado a una tarea muy concreta: mapear prompts de usuario y descripciones de habilidades (`SKILL.md`) a un espacio de intenciones y acciones, en lugar del espacio de similitud tematica habitual. El objetivo es que agentes de IA personales puedan enrutar peticiones hacia la skill procedural correcta en unos 5 ms de forma local, sin invocar un LLM en cada paso de enrutado.

El problema que resuelve es el de las "trampas de tema": los embeddings semanticos estandar agrupan frases por sustantivos y topicos, de modo que "explicar como funciona Kubernetes ingress" y "depurar por que mi Kubernetes ingress devuelve 502" quedan muy cerca aunque requieran habilidades completamente distintas. El modelo reentrena el encoder con negativos duros del mismo topico, tripletas de negacion/pivote y pares de intencion nula fuera de alcance (OOS), e incorpora Matryoshka Representation Learning para permitir truncar el vector de 384 a 256, 128 o 64 dimensiones.

Su relevancia actual radica en que ofrece una alternativa ligera y determinista al enrutado por LLM en arquitecturas de agentes: 33,4 M de parametros, embeddings de 384 dimensiones, inferencia en CPU en el orden de milisegundos y un mecanismo de compuerta OOS que reduce falsos positivos en consultas que no corresponden a ninguna skill disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder), base `BAAI/bge-small-en-v1.5` |
| Parametros totales | 33.360.000 (33,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de bge-small-en-v1.5); secuencia de entrenamiento: 96 tokens |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; cuantizacion no documentada por el autor) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `sentence-transformers`) |
| Dimension del embedding | 384, con truncado Matryoshka a 256, 128 y 64 |
| Funcion de perdida | `MultipleNegativesRankingLoss` (scale=20.0) envuelta en `MatryoshkaLoss` |
| Tamano del repositorio | 0,1 GB |
| Pipeline | `sentence-similarity` / `feature-extraction` |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer BERT de 33,4 M de parametros y 384 dimensiones de salida, inicializado desde `BAAI/bge-small-en-v1.5` y ajustado mediante aprendizaje contrastivo. La perdida empleada es `MultipleNegativesRankingLoss` con `scale=20.0`, dos negativos duros explicitos por tripleta mas negativos en lote (in-batch negatives), todo ello envuelto en `MatryoshkaLoss` con dimensiones `[384, 256, 128, 64]`, lo que permite truncar el vector de salida sin reentrenar.

El conjunto de entrenamiento v2 consta de 25.446 tripletas de entrenamiento y 1.338 de validacion, sintetizadas y muestreadas a partir de seis datasets publicos de intenciones y tool calling (`clinc/clinc_oos`, `SetFit/amazon_massive_intent_en-US`, `mteb/banking77`, `NousResearch/hermes-function-calling-v1`, `Team-ACE/ToolACE`, `OpenAssistant/oasst2`), 243 ficheros `SKILL.md` open source cosechados de `NousResearch/hermes-agent`, `anthropics/skills` y `ComposioHQ/awesome-claude-skills`, 4.608 tripletas de negativos duros generadas con una rejilla de mismo topico (96 intenciones disjuntas x 48 escenarios), 563 tripletas de negacion y pivote contrastivo del tipo "X esta bien / sáltate X, haz Y" y 1.500 pares contrastivos de intencion nula (OOS) estrictamente disjuntos del conjunto de entrenamiento. La longitud de secuencia de entrenamiento es de 96 tokens. No se documenta el uso de RLHF ni DPO: el ajuste es puramente contrastivo supervisado sobre tripletas.

La innovacion tecnica principal es el diseno del espacio de intenciones: en lugar de optimizar similitud semantica generica, el entrenamiento fuerza que prompts con la misma accion pero distinto dominio queden proximos, y que prompts con el mismo topico pero distinta accion queden separados. El modelo se acompania de un componente externo, `IntentRouter`, del repositorio `intent-vectors`, que anade indexado multi-vector, compuerta de intencion nula para OOS y division en clausulas.

## Capacidades

- Generacion de embeddings de frases normalizados (384 dimensiones) para similitud semantica y recuperacion.
- Clasificacion de intenciones y enrutado de skills (skill routing) en agentes de IA personales.
- Memoria de agente (agent memory): recuperacion de skills y procedimientos por intencion en lugar de por topico.
- Deteccion de intencion fuera de alcance (OOS) mediante pares de intencion nula entrenados; el autor reporta 0,0 % de falsos positivos con la configuracion completa del router.
- Truncado Matryoshka a 256, 128 y 64 dimensiones con renormalizacion, para reducir coste de almacenamiento e indexado.
- Separacion de negaciones y pivotes ("X esta bien, sáltate X y haz Y") mediante tripletas contrastivas especificas.
- Recuperacion multi-consulta (multi-vector) y division en clausulas a traves del `IntentRouter` externo.
- Soporte de `text-embeddings-inference` y compatibilidad con endpoints de Hugging Face.
- No soporta generacion de texto, tool calling generativo, vision, audio ni razonamiento multi-paso por si mismo: es exclusivamente un encoder de representaciones.

## Casos de uso

- Enrutado de skills en agentes personales: dado un prompt del usuario y un catalogo de ficheros `SKILL.md` con descripciones de habilidades, el modelo calcula el embedding de la consulta y lo compara por producto escalar con los embeddings de las skills; el autor reporta R@1 del 93,4 % en skills no vistas y latencias de aproximadamente 5 ms, lo que permite prescindir de una llamada a LLM por cada decision de enrutado.
- Compuerta de alcance (OOS) en asistentes: antes de ejecutar una skill, el par de intencion nula entrenado permite descartar peticiones que no corresponden a ninguna habilidad disponible, con 0,0 % de falsos positivos reportados en la evaluacion zero-shot; util para evitar ejecuciones erroneas en produccion.
- Memoria procedimental de agentes: indexar descripciones de procedimientos y recuperar el mas adecuado para una peticion concreta, separando peticiones que comparten tema pero no accion (por ejemplo, "explicar" frente a "depurar").
- RAG sobre documentacion de acciones: en lugar de recuperar por similitud de topicos, recuperar fragmentos que describen la accion solicitada; el truncado a 128 dimensiones mantiene el 92,1 % de R@1 con vectores tres veces mas pequenos, adecuado para indices grandes en memoria.
- Clasificacion de intenciones en pipelines de atencion al cliente o back-office: el modelo se entreno con `clinc_oos`, `banking77` y `amazon_massive_intent_en-US`, por lo que puede usarse como clasificador de intenciones por vecino mas cercano sobre un conjunto etiquetado reducido, sin fine-tune adicional.
- Desambiguacion de peticiones compuestas: con la division en clausulas del `IntentRouter`, un prompt del tipo "el certificado SSL se renovo bien, ahora configura los registros MX y DKIM" se parte en subconsultas y se enruta cada una a su skill, evitando que la primera parte arrastre la decision.
- Filtrado previo en pipelines de tool calling: dado un conjunto de herramientas descritas en lenguaje natural, prefiltrar las candidatas relevantes antes de pasar la lista reducida al LLM, disminuyendo tokens de prompt y latencia.
- Deduplicacion y agrupacion de tickets o incidencias por accion solicitada, no por sistema afectado, usando los embeddings truncados a 128 dimensiones para el clustering.

## Benchmarks y rendimiento

Evaluacion zero-shot del autor sobre 68 skills estrictamente no vistas (32 skills de taxonomia retenidas y 36 ficheros `SKILL.md` reales de `NousResearch/hermes-agent` y `anthropics/skills`) con 300 consultas:

| Modelo | Modo | R@1 | R@3 | MRR | TopicTrap | Foil↓ | X-Dom | RealSkill | Multi R@3 | OOS FPR↓ | F1 | ms |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| bge-small-en-v1.5 | vanilla (canonical) | 0,754 | 0,890 | 0,830 | 0,667 | 0,333 | 0,750 | 0,694 | 1,000 | 0,139 | 0,968 | 10,3 |
| bge-base-en-v1.5 (109M) | vanilla (canonical) | 0,754 | 0,912 | 0,837 | 0,729 | 0,271 | 0,833 | 0,657 | 1,000 | 0,278 | 0,949 | 29,4 |
| bge-small-en-v1.5 | vanilla + mv+lex+null | 0,860 | 0,983 | 0,917 | 0,667 | 0,292 | 0,750 | 0,907 | 1,000 | 0,028 | 0,991 | 18,4 |
| intent-bge-small-v2 | canonical + null | 0,860 | 0,961 | 0,912 | 0,875 | 0,042 | 0,917 | 0,796 | 1,000 | 0,014 | 0,989 | 5,3 |
| intent-bge-small-v2 | mv + null | 0,930 | 0,983 | 0,957 | 0,917 | 0,042 | 0,875 | 0,926 | 1,000 | 0,000 | 1,000 | 4,9 |
| intent-bge-small-v2 | mv + lex + null | 0,934 | 0,978 | 0,960 | 0,896 | 0,062 | 0,917 | 0,935 | 1,000 | 0,000 | 1,000 | 5,1 |
| intent-bge-small-v2 | mv + lex + null (128d) | 0,921 | 0,974 | 0,949 | 0,896 | 0,042 | 0,875 | 0,917 | 1,000 | 0,000 | 1,000 | 4,8 |

Resumen de mejoras declaradas por el autor: reduccion del 87 % en distractores del mismo topico (de 33,3 % a 4,2 %), mejora de 10,6 puntos en R@1 puramente denso sobre `bge-small` y sobre `bge-base` (3,3 veces mas grande), 93,4 % de R@1 y 98,3 % de R@3 zero-shot con el `IntentRouter` completo en unos 5 ms, y truncado a 128 dimensiones que conserva el 92,1 % de R@1 con 4,2 % de foil y 0,0 % de falsos positivos OOS.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB) en la informacion disponible; los datos anteriores son evaluaciones propias del autor sobre su tarea objetivo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,2 GB en fp16 (33,4 M de parametros, repositorio de 0,1 GB); en cuantizacion de 8 bits o 4 bits el peso se situa por debajo de 100 MB, aunque el autor no documenta cuantizaciones especificas.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo esta disenado para ejecutarse en CPU. En GPU, el cuello de botella es la latencia de lote pequeno, no la memoria.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, portatiles con GPU integrada) y en CPU sin aceleracion dedicada; el autor reporta latencias de 4,8 a 5,3 ms por consulta con el router completo y de 10,3 ms para el `bge-small` vanilla en la misma evaluacion.
- Opciones de despliegue: `sentence-transformers` (via directa), `text-embeddings-inference` (el modelo esta etiquetado como compatible), endpoints de Hugging Face, y el CLI `intent-vectors` del repositorio del autor para el router completo con indexado multi-vector y compuerta OOS. No se documenta soporte de llama.cpp, Ollama, vLLM ni TGI en la informacion disponible.
- Throughput: no disponible de forma explicita; la latencia por consulta de aproximadamente 5 ms sugiere cientos de consultas por segundo en CPU con lotes pequenos, pero es una estimacion no confirmada por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | R@1 zero-shot (eval. del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| intent-bge-small-v2 | 33,4 M | 384 (Matryoshka 256/128/64) | 512 | 0,934 (mv+lex+null) / 0,860 (canonical+null) | MIT | Hugging Face |
| BAAI/bge-small-en-v1.5 | 33,4 M | 384 | 512 | 0,754 (canonical) | MIT | Hugging Face |
| BAAI/bge-base-en-v1.5 | 109 M | 768 | 512 | 0,754 (canonical) | MIT | Hugging Face |

La comparativa se limita a los modelos incluidos en la evaluacion del autor. Frente a `bge-small-en-v1.5`, del que deriva, `intent-bge-small-v2` mejora el R@1 en modo denso puro de 0,754 a 0,860 y reduce los distractores del mismo topico de 0,333 a 0,042, con una latencia menor (5,3 ms frente a 10,3 ms en modo canonico). Frente a `bge-base-en-v1.5`, que triplica el numero de parametros, mantiene la ventaja en R@1 y reduce los falsos positivos OOS de 0,278 a 0,014 en modo canonico. No se dispone de comparacion con otros encoders de intenciones o routers de skills en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no hay evaluacion ni entrenamiento documentado en otros idiomas, por lo que su uso en castellano no esta respaldado.
- Es un encoder de representaciones, no un modelo generativo: no puede producir texto, ejecutar tool calling ni razonar por si mismo; su utilidad depende de un sistema externo de indexado y recuperacion.
- Los benchmarks son autoinformados por el autor sobre su propia tarea y su propio conjunto de evaluacion (68 skills no vistas, 300 consultas); no hay evaluacion independiente ni resultados en MTEB u otros benchmarks estandar.
- La longitud de contexto util es de 512 tokens como maximo, y el entrenamiento se realizo con secuencias de 96 tokens; descripciones de skills o prompts muy largos pueden degradar la calidad del embedding.
- La compuerta OOS y el rendimiento reportado de 0,0 % de falsos positivos dependen de la configuracion completa del `IntentRouter` (multi-vector, lexico y null-intent); el uso directo con `sentence-transformers` en modo canonico obtiene 0,014 de FPR y 0,860 de R@1, cifras distintas.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de enrutado erroneo cuando una peticion cae cerca de una skill no representada en el catalogo o cuando el prompt mezcla varias acciones sin separacion de clausulas.
- El modelo se entreno con datasets publicos de intenciones y tool calling y con ficheros `SKILL.md` de terceros; pueden persistir sesgos de esos corpus en la representacion de dominios concretos.
- La licencia MIT permite uso comercial sin restricciones documentadas, pero el autor no ofrece garantias ni soporte; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- El repositorio asociado (`intent-vectors`) es codigo del mismo autor; la reproducibilidad de los resultados depende de ese componente y de su compilacion (`make`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/justin06lee/intent-bge-small-v2
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Repositorio del router y pipeline de entrenamiento: https://github.com/justin06lee/intent-vectors
- Skills de referencia: https://github.com/NousResearch/hermes-agent
- Skills de referencia: https://github.com/anthropics/skills
- Skills de referencia: https://github.com/ComposioHQ/awesome-claude-skills
- Dataset: https://huggingface.co/datasets/clinc/clinc_oos
- Dataset: https://huggingface.co/datasets/SetFit/amazon_massive_intent_en-US
- Dataset: https://huggingface.co/datasets/mteb/banking77
- Dataset: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset: https://huggingface.co/datasets/Team-ACE/ToolACE
- Dataset: https://huggingface.co/datasets/OpenAssistant/oasst2
