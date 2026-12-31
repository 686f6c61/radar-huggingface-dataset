# DeepCybo/PhysBrain1.6-9B-Preview

## Resumen
PhysBrain 1.6 9B Preview es un modelo de fundamentos fisicos (physical foundation model) multimodal desarrollado por DeepCybo, construido mediante fine-tuning de Qwen/Qwen3.5-9B. Combina comprension de escenas, razonamiento espacial y uso de robots en bucle cerrado (closed-loop robot use). Con 9.409.813.744 parametros, esta disenado para tareas de IA encarnada (embodied AI): identificacion de objetos, razonamiento sobre relaciones espaciales, anticipacion de como evolucionan las escenas y traduccion de instrucciones en lenguaje natural a codigo ejecutable para controlar robots.

El modelo forma parte de la familia PhysBrain 1.6 Preview, junto con una variante de 27B. Extiende el paradigma de entrenamiento de PhysBrain 1.5 con post-entrenamiento agente ("Physics-Aware and Robot-Use Agentic Post-Training"). Segun la informacion disponible, ocupa el segundo puesto entre 10 modelos ligeros en una evaluacion que abarca 39 benchmarks de comprension fisica, con una puntuacion media de 78.7, y alcanza una tasa de exito media del 57.00% en 11 benchmarks de manipulacion robótica en simulacion.

Es relevante ahora porque combina, en un unico modelo, percepcion visual-espacial y planificacion robótica mediante "Code as Policy", lo que simplifica las pilas de agentes robóticos al eliminar la dependencia de modelos externos de percepcion como SAM o Depth Anything.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (VLM) basada en transformer; inferida de base_model Qwen/Qwen3.5-9B; detalles de arquitectura interna no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (en el repo solo constan pesos safetensors; no se listan GGUF/AWQ/GPTQ) |
| Idiomas soportados | en, zh (en la model card figura arabe en los tags de metadatos, pero la declaracion de idiomas del modelo solo lista en y zh) |
| Licencia | mitnc-1.1 (etiquetada como "other" con nombre de licencia mitnc-1.1) |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

## Arquitectura y entrenamiento
El modelo es un vision-language model multimodal para entrada de imagen y texto y salida de texto, derivado mediante fine-tuning de Qwen/Qwen3.5-9B. Los metadatos indican custom_code, por lo que la carga requiere codigo personalizado (remote code). La arquitectura interna concreta (vision encoder, conexiones, etc.) no esta descrita en la informacion proporcionada.

Segun la model card, PhysBrain 1.6 Preview amplia el paradigma de entrenamiento introducido en PhysBrain 1.5 con post-entrenamiento agente orientado a fisica y uso de robot (Physics-Aware and Robot-Use Agentic Post-Training). El modelo soporta modo pensar (thinking) y modo no pensar (non-thinking). El entrenamiento/sintesis de datos se apoya en el DeepCybo Harness (interfaz de programacion comun para robot de un brazo, doble brazo y manipuladores moviles), el RUA Agent Sandbox y SimBox (Simulation as a Service), con interaccion a traves de un servicio MCP de "Code as Policy". No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades
- Comprension visual de escenas y razonamiento fisico: identificacion de objetos, razonamiento sobre relaciones espaciales y anticipacion de la evolucion de la escena.
- Razonamiento espacial multivist y razonamiento de trayectorias visuales (visual trace and trajectory reasoning).
- Grounding y affordances: localizacion y atributos de objetos de accion.
- Razonamiento y planificacion encarnados (embodied reasoning and planning).
- Uso de robot en bucle cerrado mediante "Code as Policy": traduccion de instrucciones en lenguaje natural a codigo ejecutable para controlar end-effector, pinza y base movil, con refinamiento continuo por retroalimentacion visual.
- Comprension de video y OCR (identificado en los tags, aunque no detallado en el texto de la card).
- Modo thinking y modo non-thinking: evaluacion hibrida en la que se usa no-thinking para percepcion y thinking para razonamiento profundo.
- Soporte de tool calling / function calling a traves del servicio MCP de Code as Policy en el harness (no se afirma soporte generico de tool calling fuera de ese entorno).
- Capacidades multilingues: solo se declaran en y zh.
- Capacidades de navegacion (tag de metadatos), sin mayor detalle.

## Casos de uso
- Manipulacion robotica en simulacion: el modelo interpreta observaciones del robot y combina funciones predefinidas de control de pose, pinza y base movil mediante Code as Policy; adecuado por su tasa media de exito del 57.00% (9B) en los benchmarks del DeepCybo Harness.
- Percepcion de escenas para agentes fisicos: con el modo no-thinking puede identificar objetos y relaciones espaciales con menor latencia, util cuando la escena cambia entre observacion y accion.
- Planificacion encarnada multi-paso: con el modo thinking puede descomponer instrucciones complejas en secuencias de acciones y planificar en entornos cambiantes.
- Grounding y affordances para interaccion: detectar objetos y atributos relevantes para acciones (p. ej. que parte de un objeto hay que agarrar), reduciendo la necesidad de modelos externos de segmentacion/deteccion.
- Comprension de video egocentrico: analizar flujos de video en primera persona para seguimiento de trayectorias y trazas visuales, con aplicaciones en asistencia robótica y analisis de tareas.
- Navegacion y OCR en interiores: combinar deteccion de texto en escenas con planificacion de desplazamiento en robot movil (capacidades etiquetadas en los metadatos, no validadas con numeros publicados).
- Investigacion en IA encarnada: servir de base para evaluar/metodologias de post-entrenamiento agente (RUA Sandbox, SimBox) mediante modelos ligeros de 9B desplegables en recursos reducidos.

## Benchmarks y rendimiento
Segun la model card (puntuaciones medias agregadas, no por benchmark individual):

| Evaluacion | Resultado | Comparativa relevante |
|---|---|---|
| Comprension fisica (39 benchmarks, media) | 78.7 (9B) | 2o entre 10 modelos ligeros; 27B obtiene 81.4 (1o). Solo 27B, Gemini 4 Carbon, GPT 6.3 Astra y Claude Fable 5.2 superan 80 |
| Manipulacion robotica en simulacion (DeepCybo Harness, 11 benchmarks, tasa media de exito) | 57.00% (9B) | 27B obtiene 78.86%, comparable a GPT-6 Astra (78.64%); supera a Kimi K3.2 Flash, DeepSeek V4.1 Flash 1214, MiniMax M4 y Qwen4-Max |
| Manipulacion en simulacion (10 benchmarks con comparativa VLA/WAM, media) | datos solo para 27B (79.01%) | Mejor publisher VLA/WAM: 70.91% (+8.10 pp para 27B); no hay cifra de 9B desglosada |

Nota: los metadatos de la card son mayoritariamente sobre la variante 27B; para el 9B solo se ofrecen las medias indicadas. No se han publicado resultados de benchmarks individuales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa por tamano (9.41B de parametros), en bf16 el modelo ocupa aproximadamente 18-19 GB de pesos (el repo pesa 18.8 GB), por lo que cabria en GPUs con 24 GB o mas (p. ej. RTX 4090) si se dispone de margen para el contexto y el encoder visual; cuantizado a 8 bits o 4 bits podria ejecutarse en GPUs de 12-16 GB, pero no hay datos oficiales de cuantizacion.
- GPU recomendadas: no disponible explicitamente. Por tamano, las GPUs de centro de datos (A100, H100) son las apropiadas; la card no indica configuraciones recomendadas.
- Cabida en GPU de consumo: probablemente si en RTX 4090 (24 GB) en bf16 con contexto moderado y en GPUs de 16 GB cuantizado, aunque no esta confirmado en la informacion disponible.
- Opciones de despliegue: transformers con codigo remoto (custom_code). No se mencionan vLLM, llama.cpp, Ollama ni TGI; al no haber pesos GGUF publicados, llama.cpp/Ollama no son opciones confirmadas.
- Latencia y throughput: no disponibles. La card destaca la importancia de la latencia para robots y ofrece un modo no-thinking para reducir el tiempo de razonamiento, pero no publica cifras.

## Comparativa con modelos similares
No se dispone de datos completos de modelos comparables de 9B en la informacion proporcionada; la comparativa se limita a los datos agregados de la card.

| Modelo | Parametros | Contexto | Rendimiento (datos disponibles) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhysBrain 1.6 9B Preview | 9.41B | no disponible | 78.7 en 39 benchmarks de comprension fisica; 57.00% en simulacion | mitnc-1.1 | Hugging Face y ModelScope |
| PhysBrain 1.6 27B Preview | 27B | no disponible | 81.4 en 39 benchmarks; 78.86% en simulacion | no disponible | misma familia (DeepCybo) |
| Qwen/Qwen3.5-9B (modelo base) | ~9B | no disponible | no disponible | no disponible | Hugging Face |
| Kimi K3.2 Flash, DeepSeek V4.1 Flash 1214, MiniMax M4, Qwen4-Max | no disponible | no disponible | inferiores al 27B en simulacion (sin cifras) | no disponible | no disponible |

## Limitaciones y advertencias
- Licencia "mitnc-1.1" (etiquetada como other): no es una licencia estandar de uso libre; las condiciones comerciales y restricciones de redistribucion no estan detalladas en la informacion disponible y deben revisarse en el archivo LICENSE antes de uso en produccion.
- Idiomas limitados a en y zh; el soporte de otros idiomas (incluido espanol) no esta garantizado.
- Longitud de contexto no especificada: no se puede evaluar el soporte de conversaciones o videos largos sin datos oficiales.
- Riesgo de alucinacion inherente a modelos VLM y de planificacion; la evaluacion en simulacion (57.00% de exito para el 9B) indica errores frecuentes en manipulacion real.
- Requiere custom_code y confianza en codigo remoto al cargar con transformers.
- Rendimiento en robot real no documentado: los resultados son en simulacion con el DeepCybo Harness; la transferencia al mundo fisico (sim-to-real) no esta validada en la informacion disponible.
- La mayoria de las comparativas de la card se refieren a la variante 27B, no al 9B.
- Sin datos de sesgos demograficos ni de evaluacion de seguridad publicados.

## Enlaces
- Hugging Face: https://huggingface.co/DeepCybo/PhysBrain1.6-9B-Preview
- ModelScope: https://www.modelscope.cn/models/DeepCybo/PhysBrain1.6-9B-Preview
- Paper PhysBrain 1.5 (referenciado): https://arxiv.org/abs/2609.14973
- Metadatos arXiv (tag): arxiv:2609.14973
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia: archivo LICENSE en el repositorio de Hugging Face (no se proporciona URL directa)
- Imagenes/demos de la card: assets/model_arch.png, assets/embodied_understanding.png, assets/simulation_mean.png (rutas dentro del repositorio; no se proporcionan URL absolutas)
