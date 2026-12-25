# glasalab/qwen3.8-27b-raw2env-builder-poc

## Resumen

Raw2Env Builder LoRA (pilot) es un adaptador LoRA desarrollado por glasalab sobre el modelo base Qwen/Qwen3.8-27B, orientado a una tarea muy concreta: convertir un esquema de base de datos en bruto y un brief de aplicacion en codigo de entorno (`environment.py`) y artefactos de verificacion para entornos de aprendizaje por refuerzo. No es un modelo independiente, sino un adaptador PEFT de rango 16 y alpha 32 que se carga sobre el modelo base de Qwen.

El proyecto se enmarca en la investigacion Raw2Env, que busca generar entornos ejecutables y verificables para entrenar agentes mediante RL. El adaptador se ha entrenado con 980 pares publicos de esquema a entorno del dataset Snowflake/AgentWorldModel-1K y 862 turnos de trazas de builder derivadas de BIRD, con solo 16 pasos de optimizacion en una unica H200.

Es relevante ahora como prueba de concepto reproducible y transparente: el propio autor documenta que la mejora es limitada (de 0% a 25% en generacion de Python valido para `environment.py` en 20 prompts reservados) y que no se ha logrado generar ningun verificador valido. La ficha debe leerse como evidencia experimental inicial, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.8-27B; rango 16, alpha 32; solo target en el modelo de lenguaje, sin tocar pesos de vision |
| Parametros totales | No disponible (adaptador LoRA sobre un base de 27B; el numero exacto de parametros del adaptador no se especifica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se sugiere cargar en bfloat16; el adaptador es compatible con PEFT, lo que permite cuantizacion del base si se usa con librerias como bitsandbytes, pero no se documenta) |
| Idiomas soportados | No disponible (heredados del base Qwen3.8-27B; no se detalla) |
| Licencia | other (base Qwen Apache-2.0; datos AWM CC BY 4.0; derivados BIRD CC BY-SA 4.0) |
| Formato de pesos | Adaptador LoRA en formato PEFT (safetensors, presumiblemente; no se especifica explicitamente) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado exclusivamente al modelo de lenguaje del base Qwen/Qwen3.8-27B, dejando intactos los pesos de vision. Se cargo con `AutoModelForImageTextToText` y `PeftModel`, lo que confirma que el base es un modelo multimodal, aunque el entrenamiento se ha realizado sobre prompts de texto (esquema en bruto mas brief de aplicacion).

Los datos de entrenamiento combinan 980 pares publicos de esquema a entorno del dataset Snowflake/AgentWorldModel-1K (CC BY 4.0) con 24 sesiones exitosas del builder de DeepSeek sobre bases derivadas de BIRD, que aportan 862 turnos tokenizados de builder. En total se tokenizaron 2.000 ejemplos publicos mas 862 turnos de traza. El entrenamiento consistio en 16 pasos de optimizador con 32 ejemplos por paso, learning rate 5e-5 y un plan de una epoca. La perdida paso de aproximadamente 0,156 en el paso 1 a 0,125 en el paso 16; el autor advierte explicitamente que esa perdida no mide la calidad del entorno generado.

## Capacidades

- Generacion de codigo Python estructurado: produce paquetes JSON con `environment.py` y verifiers a partir de un esquema de base de datos y un brief.
- Generacion de entornos para RL a partir de esquemas SQL (tarea text-to-SQL y entorno de agentes).
- Salidas largas: el autor indica que se esperan respuestas extensas; el limite de muestreo usado en la evaluacion fue de 24.000 tokens por respuesta.
- Capacidad multimodal heredada del base Qwen3.8-27B (el adaptador no modifica los pesos de vision), aunque solo se ha entrenado para la tarea de construccion de entornos en texto.
- Multilingue: no disponible; no se detalla el soporte de idiomas.

## Casos de uso

- Generacion de entornos de RL para entrenar agentes de bases de datos: dado un esquema SQL en bruto y un brief, el adaptador intenta emitir un `environment.py` y verificadores para que un agente interactue con la base de datos mediante tool calling. Es el caso de uso principal del piloto.
- Generacion de tareas de evaluacion text-to-SQL: a partir de esquemas de BIRD o similares, construir tareas con verificadores automaticos para evaluar modelos de SQL, aunque el autor advierte que los verificadores todavia no son fiables.
- Prototipado rapido de bancos de pruebas de agentes: el adaptador puede servir para generar borradores de entornos sobre bases de datos de empresa o datos abiertos, que luego se revisan y completan manualmente antes de usarlos.
- Curacion de datasets de entrenamiento para agentes: generar pares esquema-entorno que se usen como ejemplos de entrenamiento de modelos mas pequenos o de otros adaptadores, siempre con revision humana de la validez del codigo.
- Investigacion reproducible sobre generacion de entornos: el repositorio incluye script de entrenamiento, evaluacion y manifest de datos, lo que permite reproducir el experimento y comparar variantes de LoRA o de datos.
- Evaluacion del comportamiento de Qwen3.8-27B en tareas de generacion de codigo estructurado de salida larga, como referencia para comprobar como responde el base cuando se le pide JSON con codigo Python anidado.

## Benchmarks y rendimiento

El autor publica una evaluacion sobre 20 prompts reservados (fuera de entrenamiento), con decodificacion greedy y un maximo de 24.000 tokens por respuesta, evaluando validez de JSON y compilacion del codigo con el parser `ast` de Python.

| 20 prompts reservados | Base | Raw2Env LoRA (paso 16) |
|---|---:|---:|
| Paquete JSON parseable | 0 (0%) | 6 (30%) |
| `environment.py` presente y Python valido | 0 (0%) | 5 (25%) |
| Al menos un verificador Python valido | 0 (0%) | 0 (0%) |
| Paquete completo con entorno y verificador | 0 (0%) | 0 (0%) |

El base intento llamar a herramientas no disponibles en las 20 casos y devolvio respuestas cortas. El LoRA aprendio a generar la estructura de artefacto solicitada directamente. Catorce de las 20 respuestas del adaptador alcanzaron el limite de tokens y seis completaron objetos JSON. Ninguna produjo un verificador valido. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El adaptador solo pesa las capas LoRA de rango 16, por lo que el requisito de VRAM lo domina el modelo base Qwen3.8-27B. En bfloat16, el base de 27B requiere aproximadamente 54 GB de VRAM solo para pesos, mas memoria para KV cache y activaciones; el adaptador anade una cantidad marginal.
- Para el entrenamiento documentado se uso una unica H200 (141 GB de VRAM en configuracion SXM). Esa es la unica referencia de hardware publicada.
- Para inferencia en bfloat16 completo o sin cuantizacion, son adecuadas GPU con 80 GB o mas (A100 80 GB, H100 80 GB, H200, B200). El autor no documenta throughput ni latencia.
- Cuantizado a 4 bits o 8 bits, el base podria caber en consumer GPU de gama alta (por ejemplo, RTX 4090 con 24 GB para 4 bits, o 48 GB para 8 bits), aunque el autor no proporciona configuraciones verificadas ni recomendaciones al respecto.
- Opciones de despliegue: el autor muestra carga con transformers y PEFT. No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI; al ser un adaptador LoRA sobre un base multimodal, las opciones son mas restringidas que para un modelo de texto puro.
- La evaluacion uso decodificacion greedy con hasta 24.000 tokens por respuesta, lo que implica latencias y costes de contexto elevados en produccion.
- Se recomienda sandbox de ejecucion para el codigo generado, ya que el autor advierte que los entornos no estan verificados y pueden no ser seguros ni ejecutables.

## Comparativa con modelos similares

No hay modelos publicos equivalentes directamente comparables en la informacion disponible. Se puede contextualizar frente al modelo base, que es el punto de referencia experimental:

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3.8-27B (base) | 27B (aproximado, no se detalla) | No disponible | 0% JSON parseable; 0% `environment.py` valido | Apache-2.0 | Hugging Face |
| glasalab/qwen3.8-27b-raw2env-builder-poc (este) | LoRA rango 16 sobre 27B | No disponible | 30% JSON parseable; 25% `environment.py` valido; 0% verificadores | other | Hugging Face |
| CAD LoRAs (mencionados por el autor) | No disponible | No disponible | No disponible | No disponible | No disponible |
| Modelos completos Raw2Env de cuatro dominios | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un piloto de construccion de entornos publicos, no el modelo Raw2Env completo de cuatro dominios ni una version entrenada para ensenar a un estudiante.
- El adaptador no ha generado ningun verificador valido en la evaluacion reportada (0 de 20); los paquetes completos con entorno y verificador son 0%.
- El rendimiento medido se limita a 20 prompts reservados. Es una muestra pequena que no permite estimar varianza ni generalizacion a otros dominios (hojas de calculo, BIM, DABstep, datos de empresa).
- Catorce de las 20 respuestas del adaptador alcanzaron el limite de 24.000 tokens, lo que indica riesgo de salidas truncadas y coste computacional elevado.
- La perdida de entrenamiento (0,156 a 0,125) no es una medida de calidad del entorno; el autor lo advierte explicitamente.
- Restricciones de licencia: el base es Apache-2.0, los datos de AWM son CC BY 4.0 y los derivados de BIRD son CC BY-SA 4.0. Cualquier uso o redistribucion de derivados debe respetar esas licencias, incluido el caracter compartir-igual de BIRD.
- El codigo generado no esta verificado como seguro, correcto ni ejecutable; siempre debe revisarse y ejecutarse en sandbox.
- Riesgo de alucinacion: el adaptador aprende a imitar la estructura JSON y el formato de codigo del entrenamiento, pero puede producir codigo sintacticamente valido y semanticamente incorrecto o inseguro.
- No se documenta el soporte multilingue del base ni el comportamiento en idiomas distintos del ingles.
- El modelo no debe confundirse con los CAD LoRAs ni con un checkpoint renombrado de otra clase.
- Descargas e interacciones en Hugging Face: 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/glasalab/qwen3.8-27b-raw2env-builder-poc
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset Snowflake/AgentWorldModel-1K: https://huggingface.co/datasets/Snowflake/AgentWorldModel-1K
- Repositorio de investigacion Raw2Env (carpeta `builder_poc/`): no disponible como URL en la informacion proporcionada
- Paper de Raw2Env / Agent World Model: no disponible como URL en la informacion proporcionada
- Paper de BIRD: no disponible como URL en la informacion proporcionada
