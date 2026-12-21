# HyperionGrayAI/cybermodels-crypto-tls

## Resumen

HyperionGrayAI/cybermodels-crypto-tls (v0.3) es un adaptador LoRA de tipo PEFT sobre el modelo base Qwen/Qwen3-Coder-Next, desarrollado por Hyperion Gray. Su objetivo es especializar al modelo base en conocimiento tecnico de seguridad defensiva, concretamente en criptografia aplicada y endurecimiento de TLS 1.3: disciplina de nonces en cifrados AEAD, hashing de contrasenas, verificacion en tiempo constante, configuracion de TLS 1.3 y gestion de claves.

El adaptador se entrena con una tecnica propietaria denominada GPUless native averaged MeZO + pTPU VNNI, con una adaptacion LoRA de rango 4 sobre `lm_head` y sin fuga de pasajes entre los conjuntos de entrenamiento y evaluacion. El repositorio incluye artefactos adicionales como un indice SQLite FTS5 de referencia offline, puntuaciones de evaluacion held-out y metadatos de procedencia.

Su relevancia radica en el enfoque de especializacion vertical con recursos minimos: un adaptador de rango 4 sobre un modelo de codigo de gran tamano que mejora ligeramente el rendimiento en tareas cerradas de dominio (52,29% frente a 49,62% en top-1 sin recuperacion) y mantiene el rendimiento cuando se combina con recuperacion FTS5 (75,19% frente a 75,04%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3-Coder-Next |
| Parametros totales | No disponible (adaptador rango 4 sobre `lm_head`; el modelo base no se detalla) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json; indice SQLite FTS5 (references.sqlite) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 4 aplicado sobre la capa `lm_head` del modelo base Qwen/Qwen3-Coder-Next. No se trata de un modelo completo, sino de un modulo PEFT que se carga junto al modelo base. El entrenamiento emplea una tecnica descrita por el autor como GPUless native averaged MeZO combinada con pTPU VNNI, orientada a reducir los requisitos de computo durante el ajuste fino. El autor indica que se garantiza la ausencia de fuga de pasajes entre los conjuntos de entrenamiento y evaluacion.

El conjunto de datos de entrenamiento se centra estrictamente en seguridad defensiva y conocimiento de ingenieria de sistemas, con enfasis en criptografia aplicada y TLS 1.3. El repositorio incluye un indice de referencia SQLite FTS5 que permite recuperacion offline de pasajes, lo que sugiere un diseno orientado a flujos RAG (retrieval-augmented generation) combinados con el adaptador. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con especializacion en seguridad defensiva y criptografia aplicada.
- Conocimiento tecnico sobre disciplina de nonces en cifrados AEAD, hashing de contrasenas, verificacion en tiempo constante, configuracion de TLS 1.3 y gestion de claves.
- Integracion con recuperacion offline mediante indice SQLite FTS5 incluido en el repositorio.
- Capacidad de respuesta en modo cerrado (sin recuperacion) y en modo RAG (con recuperacion FTS5).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de revision de configuracion TLS: el modelo puede responder consultas sobre parametros de TLS 1.3 (cifrados permitidos, curvas, versiones minimas) apoyandose en el indice FTS5 para citar pasajes de referencia y reducir alucinaciones en un dominio donde los errores de configuracion tienen impacto directo en seguridad.
- Auditoria de codigo criptografico: dado un fragmento de codigo que implementa cifrado AEAD o hashing de contrasenas, el modelo puede senalar practicas incorrectas como reutilizacion de nonces o comparaciones no constantes, gracias a su especializacion en seguridad defensiva.
- Generacion de guias de endurecimiento: el adaptador puede redactar recomendaciones de hardening para servidores TLS, integrando el indice de referencia offline para mantener las respuestas ancladas a fuentes.
- Soporte a pipelines de RAG en entornos sin GPU: al combinarse con el indice SQLite FTS5 y el modelo base, puede desplegarse en entornos con recursos limitados para responder preguntas tecnicas de seguridad sin conexion a servicios externos.
- Formacion interna de desarrolladores: el modelo puede actuar como tutor tecnico en criptografia aplicada, respondiendo preguntas cerradas sobre nonces, KDFs y verificacion en tiempo constante con un rendimiento top-1 del 52,29% en evaluacion cerrada.
- Clasificacion y triaje de consultas de seguridad: en un flujo de atencion a equipos de desarrollo, el modelo puede priorizar y categorizar preguntas sobre TLS y criptografia antes de escalarlas a especialistas humanos.

## Benchmarks y rendimiento

Evaluacion held-out sin fuga de pasajes entre entrenamiento y test, segun la model card:

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 262 | 49,62% | 52,29% | 3,157 | 3,028 |
| Con recuperacion FTS5 (`test-rag`) | 665 | 75,04% | 75,19% | 1,894 | 1,836 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un adaptador LoRA de rango 4 sobre el modelo base, los requisitos vendran determinados por Qwen/Qwen3-Coder-Next, cuyas especificaciones no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador es compatible con PEFT y puede cargarse sobre el modelo base en frameworks que soporten LoRA (por ejemplo, transformers con PEFT). No se especifican vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El adaptador se especializa en seguridad defensiva y criptografia aplicada sobre Qwen/Qwen3-Coder-Next, y no se han publicado comparativas con alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperionGrayAI/cybermodels-crypto-tls | Adaptador LoRA rango 4 sobre Qwen/Qwen3-Coder-Next (parametros del base no disponibles) | No disponible | Top-1 52,29% cerrado / 75,19% con RAG (evaluacion propia) | Apache 2.0 | Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado solo en ingles, el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: presente, aunque el diseno con indice FTS5 y evaluacion held-out sugiere que el autor busca mitigarlo; en modo cerrado (sin recuperacion) el top-1 es del 52,29%, lo que implica una tasa de error considerable.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no se especifica y dependera del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el adaptador depende de Qwen/Qwen3-Coder-Next, cuya licencia y condiciones deben verificarse por separado.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto reciente y poco validado por la comunidad. El tamano del repo es de 0,0 GB, coherente con un adaptador de rango 4, pero conviene verificar la integridad de los artefactos antes de desplegarlo. La evaluacion se limita a 262 y 665 tokens, por lo que la significacion estadistica de las mejoras (2,67 puntos en cerrado, 0,15 puntos con RAG) es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-crypto-tls
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.3: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.3
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
