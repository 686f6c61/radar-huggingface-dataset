# JaydeepDhole/Qwen2.5-0.5B-Instruct.Q4_K_M_automotive-hvac-temp-command

## Resumen

Qwen2.5-0.5B-Instruct.Q4_K_M_automotive-hvac-temp-command es un ajuste fino (fine-tuning) del modelo Qwen2.5-0.5B-Instruct de Alibaba, desarrollado por Jaydeep Dhole y publicado en formato GGUF con cuantizacion Q4_K_M. Su proposito es muy concreto: convertir comandos de lenguaje natural en ingles sobre temperatura de la cabina de un vehiculo en un objeto JSON de seis campos que una aplicacion pueda validar antes de interactuar con los servicios de climatizacion del coche. Resuelve, por tanto, un problema de reconocimiento de intencion y extraccion de slots (intent recognition y slot extraction) en el dominio del HVAC automotriz.

El modelo parte de la arquitectura transformer densa de Qwen2.5 con aproximadamente 494 millones de parametros y una ventana de contexto de 32.768 tokens (heredada del modelo base). Se distribuye como un unico fichero GGUF de unos 0,4 GB, lo que lo hace apto para inferencia local y experimentacion en entornos de borde, incluidos prototipos de Android Automotive. Su relevancia actual radica en que demuestra como un modelo muy pequeno, cuantizado y especializado puede sustituir a modelos mucho mayores en una tarea de extraccion estructurada acotada, con un coste computacional minimo.

La licencia es Apache 2.0, lo que facilita su uso comercial y su integracion en productos. El modelo solo procesa texto: no hace reconocimiento de voz, no identifica la posicion del ocupante y no controla hardware, por lo que debe integrarse dentro de un pipeline mas amplio (ASR, validacion, capa de control del vehiculo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), ajuste fino supervisado sobre Qwen2.5-0.5B-Instruct |
| Parametros totales | 494.032.768 (aproximadamente 0,5 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5) |
| Tipos de cuantizacion | Q4_K_M (unica publicada en el repositorio) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 0,4 GB |
| Tarea | Text-to-JSON: reconocimiento de intencion y extraccion de slots |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Dataset de entrenamiento | JaydeepDhole/automotive-hvac-synthetic-temperature-commands |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de la familia Qwen2.5. Conserva la arquitectura del modelo base (atencion con RoPE, normalizacion RMSNorm, capas MLP con activacion SwiGLU) y su ventana de contexto de 32.768 tokens, aunque la tarea objetivo apenas requiere contexto largo. El ajuste fino se realizo sobre un dataset sintetico propio, Automotive HVAC: Synthetic Temperature Control Commands, compuesto por comandos en ingles de control de temperatura de cabina y sus correspondientes salidas JSON etiquetadas segun el esquema de seis campos.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; la model card solo indica que es un fine-tuning sobre el modelo instruct. La innovacion principal no es arquitectonica sino funcional: el modelo esta entrenado para producir exclusivamente un objeto JSON valido con un esquema fijo y un conjunto cerrado de valores permitidos, lo que reduce la necesidad de post-procesado y facilita la validacion determinista en produccion. La cuantizacion Q4_K_M reduce el peso a unos 0,4 GB manteniendo una calidad adecuada para una tarea de clasificacion y extraccion acotada.

## Capacidades

- Generacion de texto en ingles orientada a una unica tarea: interpretar comandos de temperatura y emitir JSON estructurado.
- Reconocimiento de intencion con cuatro valores: `set_temperature`, `increase_temperature`, `decrease_temperature` y `unknown`.
- Extraccion de slots: zona (`driver`, `passenger`, `all`, `unspecified`), temperatura absoluta, ajuste relativo, unidad (`celsius`, `fahrenheit`, `unspecified`) y estado (`success`, `unsupported`, `clarification_required`).
- Salida JSON estricta de seis campos en orden fijo, sin Markdown ni texto adicional.
- Manejo de reglas de negocio embebidas: rango valido de 16 °C a 30 °C, ajuste por defecto de 1 °C, rechazo de Fahrenheit con `status="unsupported"`, peticiones ambiguas o fuera de rango con `clarification_required`.
- Capacidad de distinguir comandos no relacionados con la climatizacion y marcarlos como `unsupported`.
- No soporta tool calling ni function calling generico.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multimodales (vision, audio) ni modo de razonamiento extendido.
- Multilingue: no; solo ingles.

## Casos de uso

- Interfaz de voz automotriz: tras la conversion de voz a texto (ASR), el modelo parsea el comando del conductor y devuelve el JSON que la capa de control del vehiculo valida antes de ajustar el climatizador. Su tamano reducido permite ejecutarlo en la propia unidad de infoentretenimiento.
- Prototipos de Android Automotive e IVI: integracion en aplicaciones de infoentretenimiento para experimentar con comandos de temperatura en local, sin depender de la nube, gracias al formato GGUF y a su bajo consumo de memoria.
- Inferencia en el borde (edge AI): despliegue en dispositivos con recursos limitados (Raspberry Pi, moviles, SBC) usando llama.cpp u Ollama, donde un modelo de 0,4 GB cabe holgadamente en RAM.
- Evaluacion de modelos pequenos para extraccion estructurada: uso como referencia en estudios comparativos sobre la viabilidad de modelos sub-1B para tareas de intent y slot filling en dominios restringidos.
- Pipeline de validacion determinista: el esquema cerrado de valores permitidos facilita escribir validadores estrictos y tests automatizados, lo que lo hace util en entornos con requisitos de seguridad funcional.
- Filtrado de comandos no soportados: el modelo clasifica peticiones ajenas a la climatizacion o en Fahrenheit como `unsupported`, lo que permite descartarlas antes de llegar al sistema de control.
- Generacion de datos sinteticos de prueba: combinado con el dataset de entrenamiento, sirve para construir conjuntos de prueba de comandos y respuestas esperadas en el desarrollo de asistentes de cabina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB con cuantizacion Q4_K_M (el fichero pesa unos 0,4 GB y hay que sumar el contexto y el overhead del runtime).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior ofrece margen de sobra. Tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU y en dispositivos de borde.
- Opciones de despliegue: llama.cpp, Ollama, y runtimes compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requeririan convertir los pesos a safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera una latencia de milisegundos en GPU y de decenas a pocos cientos de milisegundos en CPU, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Este modelo (Qwen2.5-0.5B HVAC) | 0,49 B | 32.768 | GGUF Q4_K_M | Apache 2.0 | Extraccion JSON de temperatura HVAC |
| Qwen/Qwen2.5-0.5B-Instruct | 0,49 B | 32.768 | safetensors, GGUF | Apache 2.0 | Chat general |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 | safetensors, GGUF | Apache 2.0 | Chat general, mayor capacidad |
| Llama 3.2 1B Instruct | 1,2 B | 128.000 | safetensors, GGUF | Llama 3.2 Community License | Chat general, multilingue |

La comparativa con modelos de proposito general no es directa: este modelo esta especializado en una tarea cerrada y no compite en razonamiento abierto. Frente al Qwen2.5-0.5B-Instruct original, la diferencia es que el ajuste fino impone un esquema de salida estricto y reglas de negocio, a costa de perder capacidad conversacional general. No se dispone de datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Solo procesa ingles; no soporta otros idiomas.
- No realiza reconocimiento de voz ni identifica la posicion del ocupante; depende de un ASR previo y de contexto externo para resolver expresiones como "my side".
- No controla hardware: la aplicacion debe validar el JSON y aplicar las restricciones del sistema antes de ejecutar cualquier accion.
- Riesgo de alucinacion en la estructura de salida: aunque el entrenamiento fuerza el esquema, un modelo de 0,5 B puede en ocasiones emitir JSON mal formado o valores fuera del conjunto permitido; es imprescindible validar la salida.
- Solo se soporta Celsius; las peticiones en Fahrenheit se marcan como `unsupported` y no se convierten.
- Rango de temperatura absoluta limitado a 16-30 °C; valores fuera de rango se marcan como `clarification_required`.
- Dataset de entrenamiento sintetico: el modelo puede generalizar mal a expresiones coloquiales, dialectos o ruido de transcripcion no representados en el dataset.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo se distribuye "tal cual".
- No apto para tareas generales de chat, razonamiento, codigo o matematicas.
- Sin datos publicados de benchmarks ni de evaluacion en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JaydeepDhole/Qwen2.5-0.5B-Instruct.Q4_K_M_automotive-hvac-temp-command
- Dataset de entrenamiento: https://huggingface.co/datasets/JaydeepDhole/automotive-hvac-synthetic-temperature-commands
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
