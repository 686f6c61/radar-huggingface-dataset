# invincibleambuj/Ambuj-Tripathi-Llama-3.1-8B-IndianLegal-GGUF

## Resumen

Ambuj-Tripathi-Llama-3.1-8B-IndianLegal-GGUF es un ajuste fino (fine-tuning) del modelo Meta Llama 3.1 8B Instruct, realizado por Ambuj Kumar Tripathi mediante QLoRA y distribuido en formato GGUF para inferencia local, incluso en CPU. El modelo está especializado en preguntas y respuestas sobre derecho indio, en concreto sobre la Constitución de la India, el Código Penal Indio (IPC) y el Código de Procedimiento Criminal (CrPC).

El proyecto tiene un propósito declarado educativo y de investigación: sirve como banco de pruebas para fine-tuning con terminología jurídica densa y para el estudio de patrones de alucinación en tareas de QA legal. Se entrenó con 14.543 pares de pregunta-respuesta legales en 1.820 pasos (2 épocas completas), alcanzando una pérdida final de 0,566.

Es relevante porque valida el pipeline completo QLoRA -> GGUF -> inferencia local sin GPU y porque ofrece una variante especializada de Llama 3.1 8B con una huella de 4,92 GB en cuantización Q4_K_M, desplegable en hardware de consumo. El autor advierte explícitamente de que el modelo no debe usarse como asesoramiento jurídico ni como sustituto de un abogado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B Instruct), ajustado con LoRA |
| Parametros totales | 8,07 mil millones (8,07B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta 128K, pero el autor no lo documenta para este ajuste) |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada, 4,92 GB) |
| Idiomas soportados | Ingles (en) e hindi (hi) |
| Licencia | Llama 3.1 Community License (llama3.1) |
| Formato de pesos | GGUF |

Otros datos tecnicos: parametros entrenables 41,94M de 8,07B (0,52%), LoRA rank 64, LoRA alpha 16, modulos objetivo q/k/v/o_proj y gate/up/down_proj, 1.820 pasos, 2 epocas, perdida final 0,566, optimizador adamw_8bit, tamano del repositorio 4,9 GB, 135 descargas y 0 me gusta.

## Arquitectura y entrenamiento

El modelo parte de unsloth/Meta-Llama-3.1-8B-Instruct, un transformer decoder-only denso de 8,07B parametros. El ajuste se realizo con QLoRA (cuantizacion 4-bit del modelo base mas adaptadores LoRA de rango 64 y alpha 16) sobre los modulos de atencion (q/k/v/o_proj) y de la capa feed-forward (gate/up/down_proj). El entrenamiento uso el framework Unsloth junto con TRL y PEFT, con tamano de lote 2 por dispositivo, acumulacion de gradientes de 4 pasos (lote efectivo 8), tasa de aprendizaje 2e-4 y optimizador adamw_8bit.

El conjunto de datos consta de 14.543 pares de QA legales extraidos de recursos publicos de Kaggle, repartidos en tres ficheros: constitution_qa.json (preguntas sobre la Constitucion de India), ipc_qa.json (Indian Penal Code) y crpc_qa.json (Code of Criminal Procedure). El entrenamiento se ejecuto en la capa gratuita de Kaggle con dos NVIDIA T4, con coste cero. La progresion de la perdida fue de 3,752 en el paso 10, 1,184 en el paso 20, 0,661 en el paso 1800 y 0,566 en el paso 1820, lo que el autor presenta como convergencia consistente en dos epocas y mejor que las variantes de 1B (perdida 1,578) y 3B (perdida 0,695) de la misma serie. No se documenta uso de RLHF, DPO ni otras tecnicas de alineacion adicionales sobre el ajuste.

## Capacidades

- Generacion de texto conversacional en ingles e hindi, orientada a preguntas y respuestas sobre derecho indio.
- Respuesta a preguntas sobre la Constitucion de India, el Indian Penal Code y el Code of Criminal Procedure, segun los datos de entrenamiento.
- Ajuste a formato de instruccion con prompt de tipo instruccion/respuesta, compatible con el formato Jinja de llama.cpp (opcion `--jinja`).
- Capacidad de ejecucion en CPU sin GPU, principalmente gracias al formato GGUF y al despliegue con LM Studio, Ollama o llama.cpp.
- El modelo base Llama 3.1 8B Instruct soporta tool calling, agentes y razonamiento multi-paso, pero el autor no documenta si estas capacidades se conservan tras el ajuste QLoRA; por tanto, se consideran no verificadas para este modelo.
- No se documentan capacidades de vision, audio o modo de razonamiento extendido (etiquetas think) en este ajuste.

## Casos de uso

- Estudio de alucinaciones en QA legal: el autor indica explicitamente que el modelo se construyo para analizar patrones de alucinacion en tareas de preguntas y respuestas juridicas; se usaria pidiendole citas concretas de articulos y comparando las respuestas con las fuentes oficiales para medir la tasa de error.
- Validacion de pipelines QLoRA -> GGUF -> inferencia local: sirve como caso de referencia para comprobar que el proceso de cuantizacion y despliegue en CPU con llama.cpp, Ollama o LM Studio funciona de extremo a extremo.
- Prototipado educativo de asistentes juridicos: en un entorno academico, el modelo puede generar explicaciones aproximadas sobre articulos constitucionales o secciones penales para apoyar el estudio, siempre con verificacion humana.
- Desarrollo de sistemas RAG sobre normativa india: el modelo puede usarse como generador en pipelines de recuperacion aumentada, combinado con bases de datos de actos legales; el propio autor enlaza un sistema RAG con mas de 20 actos como ejemplo.
- Aplicaciones de aprendizaje de idioma y terminologia juridica: al soportar ingles e hindi, permite practicar vocabulario legal indio con respuestas conversacionales, aunque con supervision de un profesional.
- Demostraciones de despliegue en hardware de consumo: con 4,92 GB en Q4_K_M, sirve para mostrar inferencia local en equipos sin GPU dedicada, por ejemplo en talleres o jornadas tecnicas sobre IA abierta.
- Generacion de borradores de resumen normativo para revision interna: puede producir resumenes preliminares de articulos o secciones que un abogado revisa y corrige, nunca como documento final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado por el autor es la perdida de entrenamiento (0,566) y su comparacion interna con las variantes de 1B (1,578) y 3B (0,695) de la misma serie. No hay datos de MMLU, HumanEval, GSM8K ni de benchmarks legales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo se publica solo en Q4_K_M con 4,92 GB de archivo, por lo que la huella de memoria ronda esos 4,92 GB mas la sobrecarga de la ventana de contexto (no cuantificada por el autor).
- GPU recomendadas: no disponibles; el autor solo indica que el entrenamiento se hizo en dos NVIDIA T4, pero para inferencia afirma que no se necesita GPU.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6-8 GB de VRAM para la cuantizacion Q4_K_M, aunque el autor no publica una lista concreta.
- Opciones de despliegue: LM Studio (recomendado por el autor, sin GPU), Ollama (con Modelfile incluido), llama.cpp (`llama-cli` con `--jinja`). Tambien se menciona compatibilidad con endpoints (tag endpoints_compatible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ambuj-Tripathi-Llama-3.1-8B-IndianLegal-GGUF | 8,07B | No disponible | Perdida 0,566 (sin benchmarks publicos) | Llama 3.1 Community License | GGUF, Q4_K_M |
| Ambuj-Tripathi-Indian-Legal-Llama (1B) | 1,247B | No disponible | Perdida 1,578 | Llama 3.2 / Llama Community | GGUF |
| Ambuj-Tripathi-Indian-Legal-Llama (3B) | 3,24B | No disponible | Perdida 0,695 | Llama 3.2 / Llama Community | GGUF |
| unsloth/Meta-Llama-3.1-8B-Instruct (modelo base) | 8,07B | 128K (segun ficha del modelo base) | No comparable directamente; sin perdida de ajuste legal | Llama 3.1 Community License | Multiples formatos, incluido GGUF |

Los tres modelos de la serie Indian Legal se diferencian por tamano y perdida de entrenamiento; la informacion disponible no incluye comparaciones con modelos legales indios de terceros.

## Limitaciones y advertencias

- Solo cubre Constitucion de India, IPC y CrPC; no incluye BNS, BNSS, IT Act ni Consumer Protection, por lo que puede responder de forma incorrecta o incompleta sobre normativa posterior.
- Riesgo alto de alucinacion en numeros de articulo o seccion; el propio autor advierte de que se verifiquen siempre contra fuentes oficiales.
- La variante de 1B de la serie tiene una tasa de alucinacion mayor que esta de 8B.
- No se ha evaluado en benchmarks legales no vistos durante el entrenamiento.
- La licencia Llama 3.1 Community License impone restricciones de uso comercial (incluidos requisitos de atribucion y politicas de uso aceptable); el autor declara que el modelo es solo educativo y no un producto legal comercial.
- El autor rechaza explicitamente cualquier afirmacion de terceros que diga que el modelo "sustituye a abogados"; no debe usarse como asesoramiento juridico ni como sustituto de un profesional.
- Las capacidades de tool calling y de agente heredadas del modelo base no estan verificadas tras el ajuste.
- El repositorio tiene un recuento de descargas bajo (135) y cero me gusta, lo que indica poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/invincibleambuj/Ambuj-Tripathi-Llama-3.1-8B-IndianLegal-GGUF
- Modelo base: https://huggingface.co/unsloth/Meta-Llama-3.1-8B-Instruct
- Variante 1B (GGUF): https://huggingface.co/invincibleambuj/Ambuj-Tripathi-Indian-Legal-Llama-GGUF
- Unsloth: https://github.com/unslothai/unsloth
- Sistema RAG Indian Legal AI Expert: https://indian-legal-ai-expert.onrender.com
- Documentacion de ingenieria del proyecto: https://ambuj-rag-docs.netlify.app
- Portfolio del autor: https://ambuj-ai-portfolio.vercel.app/
- GitHub del autor: https://github.com/Ambuj123-lab
- Perfil de Hugging Face del autor: https://huggingface.co/invincibleambuj
