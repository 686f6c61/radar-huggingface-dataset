# ghahremansystem/Diba-Base

## Resumen

Diba-Base (دیبا) es un modelo de lenguaje de aproximadamente 4.000 millones de parámetros desarrollado por Dibachain, presentado como el primer LLM iraní de propósito general con enfoque principal en persa (farsi). Está diseñado para destacar en persa escrito, conocimiento de Irán (incluida su historia contemporánea) y generación de código a partir de instrucciones en persa o inglés, con soporte de tool calling y despliegue offline en CPU mediante archivos GGUF.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors y GGUF, y una ventana de contexto de 8.192 tokens según la configuración de ejemplo de llama.cpp. Su relevancia radica en cubrir un nicho poco atendido por los modelos abiertos generalistas: el persa de calidad con conocimiento local de Irán, manteniendo un tamaño lo bastante reducido como para ejecutarse en hardware consumer o incluso en CPU sin GPU.

La model card incluye una comparativa propia frente a modelos de tamaño similar (Gemma 3 4B, Granite 4.0 Micro 3B, Phi-4-mini 3.8B y SmolLM3 3B) en tareas de código y conocimiento de historia iraní, donde Diba-Base obtiene los mejores resultados en JavaScript e historia de Irán.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (definición de modelo propia, requiere `trust_remote_code=True`) |
| Parametros totales | ~4B (según model card; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (configuración recomendada en llama.cpp con `-c 8192`) |
| Tipos de cuantizacion | GGUF Q4_K_M (archivo de ~2,8 GB); otros niveles no disponibles |
| Idiomas soportados | Persa (fa), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de indicar que es un transformer decoder-only de aproximadamente 4.000 millones de parámetros con una definición de modelo personalizada incluida en el repositorio (etiqueta `custom_code`), lo que obliga a cargarlo con `trust_remote_code=True` en Transformers. No se especifica si emplea atención completa o variantes eficientes, ni el número de capas o dimensión oculta.

Tampoco se publican datos sobre el corpus de entrenamiento: no se indica el número de tokens, la composición del dataset ni si hubo fases de ajuste fino supervisado, RLHF o DPO. La única información sobre entrenamiento es funcional: el modelo está optimizado para persa escrito con ortografía correcta y ZWNJ, conocimiento de Irán e historia contemporánea, y generación de código en Python, JavaScript, TypeScript y otros lenguajes. La model card menciona un modo de razonamiento opcional controlable mediante el parámetro `enable_thinking` en la plantilla de chat, recomendado en `false` para respuestas directas.

## Capacidades

- Generación de texto conversacional en persa e inglés, respondiendo en el idioma del mensaje del usuario.
- Persa escrito de registro formal con ortografía y ZWNJ correctos.
- Conocimiento de geografía, cultura e historia contemporánea de Irán.
- Generación de código en Python, JavaScript, TypeScript y otros lenguajes a partir de prompts en persa o inglés.
- Tool calling / function calling: recibe definiciones de funciones y decide cuál invocar con sus argumentos.
- Modo de razonamiento opcional (etiquetas think) desactivable mediante `enable_thinking=false`.
- Ejecución offline en CPU mediante GGUF, sin necesidad de GPU ni servicios en la nube.
- Compatibilidad con endpoints y con el ecosistema llama.cpp, Ollama y LM Studio.

## Casos de uso

- Atención al cliente en persa: el modelo mantiene conversaciones multi-turno en farsi con registro formal y responde en el idioma del usuario, adecuado para soporte local en Irán con despliegue en CPU.
- Asistente de código para desarrolladores persohablantes: genera funciones en Python y JavaScript desde prompts en persa; con temperatura 0 y tool calling puede integrarse en editores o pipelines de revisión.
- Chatbot offline en dispositivos sin GPU: el GGUF Q4_K_M de ~2,8 GB se ejecuta en CPU con llama.cpp u Ollama, útil para entornos con conectividad limitada o requisitos de privacidad.
- Educación y consultas sobre historia y cultura iraní: su conocimiento específico de Irán (29/40 en las pruebas del autor frente a 4-15/40 de modelos generalistas) lo hace útil para aplicaciones divulgativas locales.
- Automatización con agentes y herramientas: el soporte de function calling permite construir flujos que consulten APIs o ejecuten acciones a partir de instrucciones en persa.
- Sistemas de chat integrados en aplicaciones web o móviles iraníes: la compatibilidad con endpoints y con LM Studio facilita prototipado rápido y despliegue en servidores modestos.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (decodificación greedy, mismas pruebas para todos los modelos):

| Modelo | Python | JavaScript | Historia de Irán (fa) | Responde en persa |
|---|---|---|---|---|
| **Diba-Base** | 13/20 | 13/20 | 29/40 | 10/10 |
| Gemma 3 4B | 11/20 | 12/20 | 15/40 | 10/10 |
| Granite 4.0 Micro 3B | 14/20 | 11/20 | 11/40 | 10/10 |
| Phi-4-mini 3.8B | 11/20 | 10/20 | 5/40 | 10/10 |
| SmolLM3 3B | 11/20 | 10/20 | 4/40 | 9/10 |

Las pruebas de código consisten en 20 tareas de Python y 20 de JavaScript con pruebas unitarias reales; las de historia, en 40 preguntas sobre Irán. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; para un modelo de ~4B en bfloat16 serían necesarios aproximadamente 8 GB, y con el GGUF Q4_K_M de ~2,8 GB puede ejecutarse en CPU o en GPUs con 4 GB o más.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabría en RTX 3060/4060 y superiores en cuantización Q4, y en A100/H100 para precisión completa.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 4-8 GB de VRAM según cuantización (dato no confirmado por el autor).
- Opciones de despliegue: Transformers (con `trust_remote_code=True`), llama.cpp (`llama-server`), Ollama (`Modelfile` incluido) y LM Studio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque diferencial |
|---|---|---|---|---|
| Diba-Base | ~4B | 8.192 tokens | Apache 2.0 | Persa primero, conocimiento de Irán, tool calling, GGUF para CPU |
| Gemma 3 4B | ~4B | no disponible en la información | Licencia propia de Google | Multilingüe generalista |
| Granite 4.0 Micro 3B | ~3B | no disponible en la información | Apache 2.0 | Generalista con buen rendimiento en Python |
| Phi-4-mini 3.8B | ~3,8B | no disponible en la información | Licencia MIT | Razonamiento y código en inglés |
| SmolLM3 3B | ~3B | no disponible en la información | Apache 2.0 | Modelo pequeño multilingüe |

Según los datos del autor, Diba-Base lidera en JavaScript e historia de Irán, empata en Python con Granite 4.0 Micro y queda por detrás de este en Python (13/20 frente a 14/20), mientras que supera claramente a todos en conocimiento de Irán.

## Limitaciones y advertencias

- Sesgos conocidos: la model card advierte de que refleja las perspectivas presentes en sus datos de entrenamiento; no se detallan sesgos específicos.
- Riesgo de alucinación: el autor recomienda verificar hechos importantes y código generado antes de confiar en ellos, especialmente por el tamaño compacto del modelo.
- Limitaciones de idioma: solo persa e inglés; el rendimiento en otros idiomas no está documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; no se mencionan restricciones adicionales.
- Caveats para producción: requiere `trust_remote_code=True` en Transformers por la definición de modelo personalizada; el recuento de parámetros no está verificado; no hay benchmarks estándar publicados; el contexto de 8.192 tokens es reducido frente a modelos actuales de mayor ventana.
- El modelo se publica con 0 descargas y 1 like en el momento de la ficha, por lo que la validación comunitaria es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/ghahremansystem/Diba-Base
- Sitio web: https://dibachain.ir
- Agente: https://dibaai-diba-agent.hf.space
- Chat (GPU): https://huggingface.co/spaces/DibaAi/diba-chat-gpu
- Chat (CPU): https://huggingface.co/spaces/DibaAi/diba-chat
- Diba-Embed: https://huggingface.co/Dibachain/Diba-Embed
- Diba-Vision: https://huggingface.co/Dibachain/Diba-Vision
- Diba-STT: https://huggingface.co/Dibachain/Diba-STT
