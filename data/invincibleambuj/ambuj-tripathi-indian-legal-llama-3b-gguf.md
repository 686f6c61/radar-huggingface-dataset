# invincibleambuj/Ambuj-Tripathi-Indian-Legal-Llama-3B-GGUF

## Resumen

Ambuj-Tripathi-Indian-Legal-Llama-3B-GGUF es una distribucion en formato GGUF de un ajuste fino QLoRA sobre `unsloth/Llama-3.2-3B-Instruct`, orientado a consultas de derecho indien (IPC, CrPC y Constitucion de la India). Lo desarrolla Ambuj Kumar Tripathi (usuario `invincibleambuj`) dentro de un proyecto educativo y de validacion de un pipeline completo QLoRA → GGUF ejecutado con recursos gratuitos (2x Tesla T4 de Kaggle, coste cero).

El modelo resuelve un caso de dominio muy concreto: responder preguntas legales indias en ingles y hindi siguiendo una plantilla conversacional de tipo Llama 3. Su relevancia es limitada pero ilustrativa: demuestra que un ajuste de 24,3 millones de parametros entrenables sobre una base de 3.240 millones puede especializarse en un nicho legal con 14.543 pares de pregunta-respuesta y publicarse listo para ejecucion local en CPU mediante GGUF.

El repositorio pesa 2,0 GB y contiene principalmente un fichero `llama-3.2-3b-instruct.Q4_K_M.gguf` junto con un Modelfile de Ollama. Es la variante "3B GGUF (CPU local)" de una familia que incluye adaptadores de 1B y 8B del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Llama 3.2 3B Instruct) con adaptadores LoRA sobre pesos cuantizados en 4 bits (QLoRA) |
| Parametros totales | No disponible de forma verificada; la model card cita 3,24B para la base y 24,3M de parametros entrenables (0,75 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; el ejemplo de uso fija `max_seq_length = 2048` |
| Tipos de cuantizacion | Q4_K_M (GGUF); el ajuste se realizo en 4 bits |
| Idiomas soportados | Ingles (en) e hindi (hi) |
| Licencia | Llama 3.2 Community License (`license: llama3.2`) |
| Formato de pesos | GGUF (`llama-3.2-3b-instruct.Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

La base es `unsloth/Llama-3.2-3B-Instruct`, un transformer decoder-only con atencion causal estandar. Sobre ella se aplico QLoRA: cuantizacion de los pesos base a 4 bits y entrenamiento de adaptadores LoRA con rango 16. Segun la model card, los parametros entrenables ascendian a 24,3 millones sobre 3.240 millones totales, es decir, aproximadamente el 0,75 % del modelo.

El entrenamiento se ejecuto con Unsloth sobre 2x Tesla T4 en una instancia gratuita de Kaggle, con un total de 1.820 pasos (una epoca completa) sobre 14.543 pares QA legales indios recopilados de recursos publicos de aprendizaje legal y de un dataset de Kaggle. La perdida convergio de 4,18 a 0,695. El proceso se describe explicitamente como una validacion del pipeline QLoRA → GGUF, no como un entrenamiento de produccion. Posteriormente, el modelo fusionado se convirtio a GGUF con Unsloth. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en formato chat de Llama 3 (system, user, assistant).
- Especializacion de dominio en derecho indien: reconocimiento y manejo del formato de consultas sobre IPC, CrPC y Constitucion de India.
- Respuestas en ingles y, segun los metadatos, tambien en hindi.
- Razonamiento basico de pregunta-respuesta legal tras el ajuste QLoRA.
- Ejecucion local en CPU o GPU de consumo mediante GGUF y plantilla Jinja (`llama-cli --jinja`).
- Compatibilidad con Ollama mediante el Modelfile incluido.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision ni modo de razonamiento explicito.

## Casos de uso

- Estudio de articulos del IPC y del CrPC: un estudiante pregunta por la definicion o el ambito de una seccion y el modelo devuelve un texto explicativo en ingles o hindi, util como primer paso antes de consultar la fuente oficial.
- Prototipado de asistentes legales educativos: sirve para validar plantillas de prompt, longitud de contexto (hasta 2.048 tokens en el ejemplo) y flujos de conversion a GGUF antes de invertir en un ajuste mayor.
- Demostracion local sin GPU: al estar en Q4_K_M, se puede ejecutar con `llama-cli -hf ... --jinja` o en Ollama sobre un portatil, lo que permite presentar un asistente legal de dominio a coste cero.
- Generacion de borradores de preguntas de examen o material didactico sobre derecho indien: el modelo adapta el formato de pregunta-respuesta legal aprendido durante el ajuste.
- Programa de recuperacion aumentada (RAG): combinado con una base documental oficial, actua como capa generativa para reformular y explicar fragmentos recuperados; el propio autor lo vincula a un proyecto "Indian Legal AI Expert" con RAG.
- Evaluacion pedagogica de tecnicas QLoRA: como artefacto reproducible para analizar el impacto de 1.820 pasos sobre 14.543 ejemplos y la conversion posterior a GGUF.
- Traduccion asistida de conceptos legales ingles-hindi: la etiqueta de idioma bilingue permite consultas cruzadas, aunque la calidad no esta medida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos numericos reportados son de entrenamiento: 1.820 pasos, una epoca completa sobre 14.543 ejemplos, y una perdida que descendio de 4,18 a 0,695.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero cuantizado Q4_K_M se publica en un repositorio de 2,0 GB; no se ha verificado el peso exacto del GGUF ni la VRAM medida.
- GPU recomendadas: cualquier GPU con al menos ~2-3 GB de VRAM libre es suficiente para Q4_K_M; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en tarjetas de gama media y baja (por ejemplo, 4 GB o mas de VRAM) y en ejecucion totalmente en CPU.
- Opciones de despliegue: `llama.cpp` (`llama-cli -hf invincibleambuj/Ambuj-Tripathi-Indian-Legal-Llama-3B-GGUF --jinja`), Ollama mediante el Modelfile incluido, LM Studio, y el adaptador PEFT original con Unsloth (`load_in_4bit = True`, `max_seq_length = 2048`).
- Latencia y throughput: no disponibles. El autor recomienda plantilla de sistema estricta y temperatura baja para mitigar artefactos en runtimes GGUF locales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ambuj-Tripathi-Indian-Legal-Llama-3B-GGUF | Base 3,24B, 24,3M entrenables | 2048 en el ejemplo de uso | Sin benchmarks publicados | Llama 3.2 | HF, GGUF + Ollama |
| llama-3.2-1b-legal-india-qlora (mismo autor) | Base 1B | No disponible | Sin benchmarks publicados | Llama 3.2 | HF |
| llama-3.1-8b-legal-india-qlora-v2 (mismo autor) | Base 8B | No disponible | Sin benchmarks publicados | Llama 3.2 | HF |
| Llama 3.2 3B Instruct (base sin ajuste) | 3,21B | 131.072 en la familia Llama 3.2 | Benchmarks publicados por Meta | Llama 3.2 | HF, amplio ecosistema GGUF |

No se dispone de modelos de dominio legal indien directamente comparables en la informacion proporcionada mas alla de las variantes del mismo autor.

## Limitaciones y advertencias

- Riesgo alto de alucinacion factual: el propio autor advierte que deben verificarse los numeros de seccion con fuentes oficiales.
- Dataset limitado (14.543 pares QA): insuficiente para sistemas de produccion, segun el autor, que cifra la necesidad en cientos de miles de ejemplos.
- No debe usarse para asesoramiento legal real ni para procedimientos judiciales; el proposito declarado es educativo y de investigacion.
- Posibles atribuciones incorrectas del nombre del creador heredadas del dataset de entrenamiento; el autor pide tratarlo como un artefacto incorrecto.
- Artefactos de formato: pueden aparecer tokens especiales en algunos runtimes GGUF locales; se recomienda plantilla de sistema estricta y temperatura baja.
- Declaracion explicita del creador de que no ha respaldado afirmaciones externas (por ejemplo, reels de redes sociales) que aseguren que el modelo "sustituye a abogados".
- Licencia Llama 3.2 Community: impone obligaciones de atribucion y politicas de uso aceptable; no es una licencia de codigo abierto convencional y requiere revision antes de uso comercial.
- Cobertura idiomatica limitada a ingles e hindi (hindi sin evaluacion de calidad documentada).
- Longitud de contexto: la unica referencia operativa es 2048 tokens en el script de ejemplo; no se documenta si el ajuste preserva la ventana extendida de la base.
- Repositorio con solo 32 descargas y 1 "like": no existe validacion independiente de la comunidad.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/invincibleambuj/Ambuj-Tripathi-Indian-Legal-Llama-3B-GGUF
- Adaptador PEFT 3B (referenciado en la model card): https://huggingface.co/invincibleambuj/llama-3.2-3b-legal-india-qlora-v2
- Adaptador 8B: https://huggingface.co/invincibleambuj/llama-3.1-8b-legal-india-qlora-v2
- Adaptador 1B: https://huggingface.co/invincibleambuj/llama-3.2-1b-legal-india-qlora
- Perfil del autor en Hugging Face: https://huggingface.co/invincibleambuj
- Portfolio del autor: https://ambuj-ai-portfolio.vercel.app/
- GitHub del autor: https://github.com/Ambuj123-lab
- Demo "Indian Legal AI Expert" (RAG): https://indian-legal-ai-expert.onrender.com
- Demo "Agentic Financial Intelligence Parser": https://agentic-rag-financial-parser.onrender.com
- Unsloth (herramienta de ajuste y conversion): https://github.com/unslothai/unsloth
