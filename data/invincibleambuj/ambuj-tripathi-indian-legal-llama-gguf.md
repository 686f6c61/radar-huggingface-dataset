# invincibleambuj/Ambuj-Tripathi-Indian-Legal-Llama-GGUF

## Resumen
Ambuj-Tripathi Indian Legal Llama GGUF es el modelo invincibleambuj/Ambuj-Tripathi-Indian-Legal-Llama-GGUF, una adaptacion conversacional en ingles especializada en derecho indio, derivada de Llama 3.2 1B Instruct mediante QLoRA de 4 bits. La ficha del modelo lo presenta como una prueba de concepto educativa y de investigacion (v0.1 Alpha) orientada a inferencia cuantizada en CPU, sin necesidad de GPU. El autor, Ambuj Kumar Tripathi, lo publica bajo la licencia comunitaria de Llama 3.2.
El modelo responde a consultas sobre la Constitucion de la India, el codigo penal indio (IPC) y el codigo procesal penal (CrPC), y esta disenado para rechazar preguntas ajenas al ambito legal. Su gran limitacion es el bajo entrenamiento: el autor indica que solo se completaron 100 pasos (unos 800 de 14.543 ejemplos, menos de una epoca), lo que provoca errores factuales y alucinaciones en numeros de articulo y seccion.
Con 1.235.814.432 parametros y un archivo GGUF Q4_K_M de aproximadamente 808 MB, el modelo es util para experimentacion con LLM legales ligeros y para demostrar un pipeline completo de QLoRA a GGUF en recursos gratuitos, no para produccion legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo decoder-only (base Llama 3.2 1B Instruct); inferencia en formato GGUF para llama.cpp |
| Parametros totales | 1.235.814.432 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | GGUF; repositorio con model.yaml y plantilla de preset JSON |

## Arquitectura y entrenamiento
El modelo parte de la base unsloth/llama-3.2-1b-instruct y se ha adaptado mediante QLoRA en 4 bits con adaptadores LoRA. El entrenamiento se realizo sobre 14.543 pares de preguntas y respuestas legales indias que cubren preguntas sobre la Constitucion de la India, el IPC y el CrPC. Segun la ficha, el proceso fue limitado por restricciones de computo en capa gratuita y solo se alcanzaron 100 pasos, aproximadamente el 5,5 % del conjunto de datos completo y menos de una epoca (unos 800 ejemplos vistos).
El autor describe el trabajo como una validacion del pipeline QLoRA a GGUF. No se informa de tecnicas de refuerzo con retroalimentacion humana, DPO ni de una extension de contexto o innovaciones arquitectonicas adicionales. El resultado es un modelo conversacional de dominio restringido que ha aprendido el formato y el tono de consulta legal india, pero no los hechos legales con fiabilidad.

## Capacidades
- Generacion de texto conversacional sobre derecho indio: Constitucion, IPC y CrPC.
- Reconocimiento del formato de consulta legal y respuesta en tono y estructura legales.
- Bloqueo de dominio: rechaza preguntas que no sean legales.
- Comprension basica de preguntas cortas y en ingles.
- Despliegue local en CPU mediante llama.cpp o LM Studio, con configuracion automatica v ia model.yaml.
- No dispone de vision, audio, tool calling, function calling ni modo de razonamiento extendido documentado.

## Casos de uso
- Experimentacion academica con modelos legales ligeros: permite probar un LLM de dominio especializado de 1,2 mil millones de parametros en portatiles sin GPU y compararlo con modelos base.
- Validacion de pipelines de ajuste fino: sirve como ejemplo reproducible de QLoRA seguido de conversion a GGUF y cuantizacion Q4_K_M con Unsloth.
- Demostraciones docentes sobre derecho indio: util para ilustrar conceptos basicos de Constitucion, IPC y CrPC en un entorno local, siempre que la salida se contraste con fuentes oficiales.
- Prototipado de asistentes con bloqueo de dominio: el rechazo de consultas no legales resulta util para disenar guardarrailes en chatbots restringidos.
- Pruebas de integracion en LM Studio y Jan: el repositorio incluye model.yaml y un preset JSON para automatizar parametros de muestra y temperatura.
- Evaluacion de riesgos de alucinacion: permite medir empiricamente el impacto de un entrenamiento incompleto en un dominio sensible y comparar con un modelo base.
- Pruebas de infraestructura CPU-first: con un archivo de unos 808 MB resulta practico para validar despliegues en entornos con poca memoria RAM.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La ficha del modelo solo aporta pruebas cualitativas manuales (por ejemplo, preguntas sobre el creador y sobre la seccion 302 del IPC) y cifras de descargas. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones legales.

## Requisitos de hardware
- VRAM estimada: no requiere GPU; en CPU se recomienda al menos unos 1,5-2 GB de RAM libres para cargar el GGUF Q4_K_M de unos 808 MB y mantener el espacio de trabajo.
- GPU recomendadas: cualquiera con 2 GB o mas de memoria puede ejecutarlo; una RTX 3060 o superior es suficiente.
- GPU de consumo: cabe en todas las tarjetas de consumo modernas, y tambien en equipos solo CPU.
- Opciones de despliegue: llama.cpp y LM Studio (compatibilidad con model.yaml), Jan mediante el preset JSON. No se documenta soporte especifico de vLLM, TGI, Ollama ni SGLang.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ambuj-Tripathi Indian Legal Llama GGUF | 1,24 B | no disponible | Llama 3.2 Community | Hugging Face, GGUF Q4_K_M |
| Llama 3.2 1B Instruct | 1,24 B | no disponible | Llama 3.2 Community | Hugging Face, safetensors y GGUF |
| Mistral 7B Instruct | 7,24 B | no disponible | Apache 2.0 | Hugging Face |
| Qwen2.5 1.5B Instruct | 1,54 B | no disponible | Apache 2.0 | Hugging Face |

La comparativa con modelos legales especializados en derecho indio no esta disponible. Frente a Llama 3.2 1B Instruct, este modelo anade bloqueo de dominio y formato legal, pero reduce fiabilidad factual por el entrenamiento parcial. Frente a modelos de 7B como Mistral, la diferencia de tamano limita su capacidad de razonamiento, aunque su ventaja en consumo de recursos es considerable.

## Limitaciones y advertencias
- Alucinacion factual: el autor avisa de que los numeros de articulo y seccion pueden ser incorrectos; no debe usarse para investigacion legal real ni para casos judiciales.
- Infraentrenamiento: solo se vieron unos 800 de 14.543 ejemplos (100 pasos, menos de una epoca), lo que produce un ajuste incompleto.
- Sesgos: dependen de los datos publicos de aprendizaje legal y de un conjunto de Kaggle; existen artefactos de datos heredados que pueden atribuir el modelo a otro creador.
- Artefactos de formato: pueden aparecer tokens especiales en algunos entornos GGUF locales.
- Idioma: solo ingles; no se documenta soporte de hindi ni de otras lenguas indias.
- Contexto: no se especifica la longitud de contexto soportada.
- Licencia: Llama 3.2 Community License, no Apache 2.0; hay que revisar sus condiciones de uso comercial y de atribucion.
- Uso previsto: educativo y de investigacion no comercial; no es una sustitucion de un abogado ni un producto legal comercial.
- Riesgo de terceros: el autor advierte de que circulan publicaciones externas que afirman que el modelo "sustituye abogados"; esas afirmaciones no estan avaladas.
- No hay benchmarks publicados que respalden su calidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/invincibleambuj/Ambuj-Tripathi-Indian-Legal-Llama-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/invincibleambuj
- Portfolio del autor: https://ambuj-ai-portfolio.vercel.app/
- Repositorio GitHub del autor: https://github.com/Ambuj123-lab/agentic-rag-financial-parser
- Demostracion Indian Legal AI Expert: https://indian-legal-ai-expert.onrender.com
- Demostracion Agentic Financial Intelligence Parser: https://agentic-rag-financial-parser.onrender.com
- LM Studio: https://lmstudio.ai/
- Modelo base: unsloth/llama-3.2-1b-instruct (no se proporciona URL directa en la informacion disponible)
