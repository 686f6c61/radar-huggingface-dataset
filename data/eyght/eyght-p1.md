# Eyght/eyght-p1

## Resumen

eyght-p1 es un modelo de generacion de texto de 1.500 millones de parametros desarrollado por Eyght, ajustado a partir de Qwen/Qwen2.5-1.5B-Instruct mediante aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization). Su orientacion declarada es el despliegue en dispositivo ("on-device"), en el telefono movil y en entornos de borde, con soporte para PocketPal y otros runtimes de inferencia local.

El modelo se presenta como una alternativa ligera para tareas de razonamiento, generacion de codigo y uso como agente, con soporte multilingue declarado en nueve idiomas (ingles, chino, espanol, frances, aleman, japones, coreano, arabe e hindi) y una ventana de contexto heredada del modelo base. Su relevancia actual radica en que combina un tamano de 1.5B, apto para cuantizacion agresiva y ejecucion en CPU o GPU integrada, con un ajuste de refuerzo posterior a la instruccion.

La informacion publicada sobre el modelo es escasa: la model card no detalla la arquitectura exacta, los datos de entrenamiento ni el numero de tokens utilizados, y el acceso esta restringido mediante puerta de Hugging Face. Los datos de la ficha proceden de la metadata del repositorio y de los resultados declarados por el autor en el model-index.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct; detalles especificos no disponibles) |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles, chino, espanol, frances, aleman, japones, coreano, arabe e hindi |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato de la libreria transformers; no se detallan otros formatos) |

## Arquitectura y entrenamiento

eyght-p1 parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parametros con atencion causal estandar. Sobre ese punto de partida, el autor aplica un ajuste de aprendizaje por refuerzo con GRPO, una variante de politica de grupo que compara multiples respuestas muestreadas para una misma entrada y optimiza una funcion de recompensa sin necesitar un modelo critico separado. La metadata no especifica la composicion del dataset de refuerzo, el numero de pasos efectivos ni la funcion de recompensa empleada, mas alla de declarar en el model-index un valor de "100" asociado a la metrica "GRPO Steps" y a un dataset de tipo "custom" denominado "GRPO Reward Training".

No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o modos de pensamiento explicitos. Los tags del repositorio mencionan "reasoning", "coding", "agent" y "safety", pero no se aportan detalles tecnicos sobre el ajuste de seguridad ni sobre el procedimiento de alineacion posterior.

## Capacidades

- Generacion de texto en formato conversacional, heredada del tuning de instrucciones de Qwen2.5.
- Razonamiento de varios pasos y resolucion de problemas, segun los tags declarados ("reasoning", "agi").
- Generacion de codigo y asistencia de programacion, segun el tag "coding".
- Uso como agente y encadenamiento de pasos, segun el tag "agent".
- Soporte multilingue en nueve idiomas: ingles, chino, espanol, frances, aleman, japones, coreano, arabe e hindi.
- Orientacion a despliegue en dispositivo ("edge", "phone", "on-device") e integracion con PocketPal.
- Ajuste de seguridad declarado en los tags ("safety"), sin documentacion tecnica disponible.
- Compatibilidad con endpoints de inferencia (tag "endpoints_compatible").
- Soporte de tool calling y function calling: heredado del modelo base, aunque no se documenta de forma explicita para este ajuste concreto.

## Casos de uso

- Asistentes conversacionales en telefono movil: el tamano de 1.5B permite ejecutar inferencia local en dispositivos con memoria limitada. Se usaria mediante runtimes compatibles con GGUF o formatos cuantizados en apps tipo PocketPal, reduciendo la dependencia de la nube.
- Generacion de codigo en editores ligeros: el modelo puede completar y explicar fragmentos de codigo en entornos sin GPU dedicada, gracias a su huella de memoria reducida y al tuning de instrucciones.
- Clasificacion y extraccion de informacion en el borde: en escenarios de IoT o movilidad, se puede usar para etiquetar texto, extraer entidades o resumir mensajes antes de reenviarlos a un servidor.
- Automatizacion de agentes de bajo coste: el tag "agent" y la herencia de Qwen2.5 permiten encadenar llamadas a herramientas en tareas sencillas (calendario, busqueda local, formularios) con presupuesto de computo muy bajo.
- Atencion al cliente multilingue en dispositivos sin conectividad: el soporte de nueve idiomas facilita respuestas en la lengua del usuario en quioscos o terminales locales.
- Filtrado y moderacion previa: con el ajuste de seguridad declarado, puede actuar como primera capa de moderacion de contenido en un dispositivo antes de pasar a un modelo mayor.
- Prototipado de investigacion en RL: el procedimiento GRPO documentado (aunque incompleto) permite reutilizar el modelo como base para experimentos de refuerzo a pequena escala en una unica GPU de consumo.

## Benchmarks y rendimiento

El model-index del repositorio declara un unico resultado, no verificado por el autor:

| Modelo | Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|---|
| eyght-p1 | text-generation | GRPO Reward Training (custom) | GRPO Steps (reward-improvement) | 100 | No |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos de la tabla anterior son declaraciones del autor y no constituyen una evaluacion comparativa con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): en torno a 3-4 GB solo para los pesos, mas memoria para el contexto KV; aproximadamente 4-6 GB en la practica.
- Cuantizacion a 8 bits: alrededor de 2 GB de pesos; a 4 bits, aproximadamente 1 GB de pesos, apto para memoria unificada en moviles y GPUs integradas.
- GPU recomendadas para servidor: NVIDIA A100, H100 y L4 no son necesarias; una T4, L4 o incluso una GPU integrada es suficiente dado el tamano del modelo.
- GPU de consumo: cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con al menos 4 GB de memoria; tambien es viable en CPU con cuantizacion de 4 bits.
- Despliegue: transformers y vLLM para inferencia en servidor; llama.cpp, Ollama y PocketPal para dispositivo; TGI como alternativa si se exporta a GGUF o formato compatible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. No hay mediciones publicadas de tokens por segundo ni latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| eyght-p1 | 1.5B | No disponible | Apache 2.0 | Acceso restringido (gated) | Ajuste GRPO sobre Qwen2.5-1.5B-Instruct |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | No disponible en esta ficha | Apache 2.0 | Acceso publico | Modelo base del que parte eyght-p1 |
| Qwen2.5-1.5B (variantes publicas de Qwen) | 1.5B | No disponible en esta ficha | Apache 2.0 | Acceso publico | Referencia directa de la misma familia |
| Alternativas de ~1.5B de otros autores | 1.5B | No disponible | Variable | Variable | No se dispone de datos comparativos verificados en la informacion proporcionada |

No hay datos comparativos de rendimiento verificables entre estos modelos en la informacion disponible.

## Limitaciones y advertencias

- Acceso restringido: el repositorio esta gated y requiere aceptar condiciones en Hugging Face; no es de descarga directa para uso comercial sin dicho tramite.
- Documentacion insuficiente: no se especifican datos de entrenamiento, licencia de los datos de refuerzo, procedimiento de seguridad ni evaluacion independiente; los riesgos de alucinacion y de sesgo no estan cuantificados.
- Dependencia del modelo base: los sesgos y limitaciones de Qwen2.5-1.5B-Instruct se heredan; el ajuste GRPO puede alterar comportamientos de forma no documentada.
- Contexto limitado por el tamano del modelo: aunque no se publica la ventana exacta, los modelos de 1.5B suelen degradarse en contextos largos; no se recomienda para tareas que requieran ventanas extensas sin evaluacion previa.
- Riesgo de alucinacion en tareas de razonamiento y codigo: sin benchmarks publicados, no se puede garantizar la fiabilidad en produccion.
- Licencia Apache 2.0 sobre pesos: la licencia cubre los pesos del ajuste, pero la del modelo base y de los datos debe verificarse antes de un uso comercial.
- Nivel de madurez: 0 descargas y 1 like en el momento de la consulta; el modelo no cuenta con validacion de la comunidad.
- Metrica de rendimiento no verificada: el unico dato del model-index ("GRPO Steps" = 100) esta marcado como no verificado y no es una metrica estandar de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/Eyght/eyght-p1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Paper de GRPO (orientativo, no enlazado en la model card): no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
