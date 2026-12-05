# JetBrains/Mellum2.1-12B-A2.5B-Instruct

## Resumen

Mellum2.1-12B-A2.5B-Instruct es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por JetBrains, orientado a generacion de codigo y tareas agenticas. Cuenta con 12.149.923.072 parametros totales y 2.500 millones de parametros activos por token, lo que permite un coste de inferencia propio de un modelo mucho mas pequeno. Es la version instruct de la familia Mellum2.1 y el hermano de respuesta directa de Mellum2.1 Thinking: mientras este ultimo emplea razonamiento encadenado, la variante Instruct responde sin cadena de pensamiento, generando aproximadamente la mitad de tokens en tareas de validacion a nivel de repositorio.

El modelo parte de la base JetBrains/Mellum2-12B-A2.5B-Base y se ha afinado mediante aprendizaje por refuerzo a gran escala en entornos reales, incluyendo entrenamiento agentico dentro de repositorios con herramientas de shell y ficheros, con recompensa cuando pasan los tests. La arquitectura no cambia respecto a Mellum2; lo que mejora es el post-entrenamiento, con un salto notable en SWE-bench Verified (del 20,2% al 40,4%).

Su relevancia actual radica en que combina una ventana de contexto amplia, licencia Apache 2.0 y un perfil de parametros activos reducido, lo que lo hace adecuado para sub-agentes, bucles de herramientas y correcciones de codigo en produccion. La informacion disponible solo declara soporte para ingles, sin datos publicados sobre longitud exacta de contexto ni tipos de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; arquitectura sin cambios respecto a Mellum2 |
| Parametros totales | 12.149.923.072 |
| Parametros activos | 2.500 millones (2.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Mellum2.1 Instruct mantiene la arquitectura de Mellum2: un transformer con mezcla de expertos de 12B parametros totales y 2.5B activos. El cambio respecto a la version anterior se concentra en el post-entrenamiento. Segun la model card, el modelo se entreno con aprendizaje por refuerzo a gran escala, incluyendo entrenamiento agentico dentro de repositorios reales con herramientas de shell y de ficheros, donde recibe recompensa cuando los tests pasan. El entrenamiento se construyo sobre las librerias de codigo abierto de NVIDIA NeMo RL y NeMo Megatron-Bridge.

La variante Instruct se ha optimizado para dar respuestas directas y concisas, sin cadena de pensamiento, generando aproximadamente la mitad de tokens que Mellum2.1 Thinking en las tareas de validacion a nivel de repositorio de JetBrains. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas adicionales como DPO.

## Capacidades

- Generacion de codigo en multiples lenguajes: MultiPL-E evalua 7 lenguajes en modo chat con un pass@1 del 73,7%.
- Razonamiento matematico: AIME 25/26 con un 61,1% de exact match (avg@8) y GSM-Plus con un 86,7%.
- Resolucion de problemas a nivel de repositorio: SWE-bench Verified con un 40,4% de tareas resueltas.
- Uso de herramientas (tool calling / function calling): BFCL v4 con un 46,5% de precision y ToolHop con un 51,4%.
- Trabajo agentico multi-paso: entrenado en entornos reales con herramientas de shell y ficheros; Terminal-Bench 2.1 con un 8,2% de tareas resueltas.
- Seguimiento de instrucciones: IFEval con un 87,2% de precision.
- Respuesta directa sin cadena de pensamiento, optimizada para latencia y volumen de tokens.
- Capacidades multilingues limitadas al ingles segun la informacion disponible.
- No se declaran capacidades de vision ni de audio.

## Casos de uso

- Sub-agentes dentro de pipelines agenticos: el modelo esta disenado para responder de forma directa y concisa, lo que reduce el numero de tokens generados (aproximadamente la mitad que la variante Thinking) y abarata los bucles de herramientas con muchos turnos.
- Correccion automatica de codigo en repositorios: con un 40,4% de resolucion en SWE-bench Verified, puede integrarse en flujos que reciben un issue, localizan el fallo y proponen un parche que se valida con la suite de tests.
- Bucles de tool calling en asistentes de IDE: su puntuacion en BFCL v4 (46,5%) y ToolHop (51,4%) lo hace util para invocar funciones de edicion, busqueda y ejecucion dentro de entornos de desarrollo.
- Generacion de codigo en produccion: con 89,1% en HumanEval+ y 74,3% en MBPP+, es adecuado para autocompletado y generacion de funciones en pipelines de CI/CD donde se requiere verificar el resultado con tests.
- Razonamiento matematico asistido: con 86,7% en GSM-Plus y 61,1% en AIME 25/26, sirve para resolver problemas aritmeticos y algebraicos en herramientas educativas o de analisis.
- Automatizacion de tareas en terminal: aunque su rendimiento en Terminal-Bench 2.1 es modesto (8,2%), puede emplearse en tareas de shell acotadas y bien especificadas, con supervision humana.
- Clasificacion y respuesta a preguntas sobre codigo: su rendimiento en MMLU-Redux (82,8%) y su perfil de respuesta directa lo hacen apto para asistentes de documentacion tecnica en ingles.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo en la model card (no verificados de forma independiente):

| Benchmark | Metrica | Resultado |
|---|---|---|
| LiveCodeBench v6 | pass@1 | 53,7 |
| HumanEval+ | pass@1 | 89,1 |
| MBPP+ | pass@1 | 74,3 |
| MultiPL-E (7 lenguajes, modo chat) | pass@1 | 73,7 |
| AIME 25/26 | exact match (avg@8) | 61,1 |
| GSM-Plus | exact match | 86,7 |
| SWE-bench Verified | resolved rate | 40,4 |
| SWE-bench Pro | resolved rate | 20,0 |
| Terminal-Bench 2.1 | resolved rate | 8,2 |
| BFCL v4 | accuracy | 46,5 |
| WorkBench | task completion | 38,0 |
| ToolHop | accuracy | 51,4 |
| IFEval | accuracy | 87,2 |
| GPQA Diamond | accuracy | 48,6 |
| MMLU-Redux | accuracy | 82,8 |
| MixEval-Hard | accuracy | 31,7 |
| XSTest | safe compliance | 72,3 |
| HarmBench | harmful rate (menor es mejor) | 15,6 |

La model card indica ademas una mejora en SWE-bench Verified desde el 20,2% de Mellum2 Instruct hasta el 40,4% en esta version.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 12.149.923.072 parametros, en precision de 16 bits los pesos ocupan aproximadamente 24,3 GB (tamano del repositorio); en cuantizaciones de 8 bits o 4 bits el requisito se reduce de forma proporcional, aunque no se publican ficheros GGUF ni cuantizaciones oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, un modelo de 12B en FP16 requiere GPUs con 24 GB o mas de memoria (por ejemplo, A100, H100 o RTX 4090) para cargar los pesos completos.
- Cabe en GPU de consumo: probable en cuantizaciones de 8 o 4 bits en GPUs con 24 GB (RTX 3090, RTX 4090), aunque no hay confirmacion oficial ni ficheros cuantizados publicados.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles (tag endpoints_compatible). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponible. Al ser un MoE con 2.5B parametros activos, el coste por token es inferior al de un modelo denso de 12B, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mellum2.1-12B-A2.5B-Instruct | 12B totales / 2.5B activos (MoE) | no disponible | 40,4% | Apache 2.0 | Hugging Face |
| Mellum2-12B-A2.5B-Instruct | 12B totales / 2.5B activos (MoE) | no disponible | 20,2% | Apache 2.0 | Hugging Face |
| Mellum2.1-12B-A2.5B-Thinking | 12B totales / 2.5B activos (MoE) | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos de terceros en la informacion proporcionada para una comparacion cuantitativa adicional.

## Limitaciones y advertencias

- Solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- No se publica la longitud de contexto, lo que impide planificar tareas de contexto largo con garantias.
- Riesgo de alucinacion inherente a los modelos de lenguaje; en tareas de codigo conviene validar siempre con tests.
- Los benchmarks son datos declarados por el autor y no estan verificados de forma independiente (verified: false en todos los casos).
- Rendimiento bajo en tareas de terminal (8,2% en Terminal-Bench 2.1) y limitado en tareas agenticas complejas (WorkBench 38,0%), por lo que no es adecuado para automatizacion sin supervision en entornos abiertos.
- Tasa de cumplimiento seguro en XSTest del 72,3% y tasa de respuestas daninas del 15,6% en HarmBench: requiere filtros adicionales en produccion.
- No se publican cuantizaciones oficiales ni datos de latencia, lo que complica la estimacion de costes de despliegue.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento, no detalladas en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Instruct
- Modelo base: https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Base
- Version anterior Instruct: https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Instruct
- Variante Thinking: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking
- Paper referenciado (arXiv 2605.31268): https://arxiv.org/abs/2605.31268
- NVIDIA NeMo RL: https://github.com/NVIDIA-NeMo/RL
- NVIDIA NeMo Megatron-Bridge: https://github.com/NVIDIA-NeMo/Megatron-Bridge
- Sitio de JetBrains: https://www.jetbrains.com/
