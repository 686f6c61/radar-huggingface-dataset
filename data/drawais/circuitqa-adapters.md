# drawais/circuitqa-adapters

## Resumen

CircuitQA Adapters es un conjunto de adaptadores LoRA publicados por Muhammad Awais, Octavian Adrian Postolache y Sancho Moura Oliveira (repositorio `drawais`) sobre el modelo base Qwen2.5-Coder-7B-Instruct. No se trata de un modelo independiente, sino de pesos PEFT que especializan el modelo base para responder preguntas en lenguaje natural sobre disenos RTL digitales (Verilog) apoyandose en una arquitectura de recuperacion y enrutamiento entre multiples backends de analisis (EDA). El paquete incluye un decodificador de respuestas entrenado con tres semillas y un modulo de enrutamiento de consultas.

La relevancia del proyecto reside en su enfoque grounded: las respuestas no se generan libremente, sino que se construyen a partir de las salidas de herramientas de analisis de circuitos, lo que reduce el riesgo de alucinacion en un dominio donde la precision sintactica y estructural es critica. El modelo base aporta 7.000 millones de parametros y una ventana de contexto amplia, adecuada para fragmentos de codigo RTL extensos.

El repositorio ocupa 4,5 GB e incluye unicamente los pesos de los adaptadores y sus configuraciones; el modelo base y el tokenizador deben cargarse desde su propio repositorio. La licencia de los adaptadores es CC BY-NC 4.0, lo que restringe el uso comercial, mientras que el modelo base mantiene su licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | no disponible (adaptadores LoRA; el modelo base tiene 7.000 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (pesos LoRA en fp32; modelo base cargado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC 4.0 (adaptadores); Apache 2.0 (modelo base) |
| Formato de pesos | safetensors (PEFT), requiere `peft>=0.21` |

## Arquitectura y entrenamiento

Los adaptadores son LoRA con rango r = 64 y alpha = 128, almacenados en fp32 mientras el modelo base se carga en bf16. El repositorio organiza los pesos en siete subcarpetas: `s3_seed42`, `s3_seed123` y `s3_seed456` corresponden al Response Decoder entrenado sobre las preguntas de plantilla del split repository-disjoint (tres semillas); `router_s3` es el modulo de enrutamiento de consultas entrenado sobre las mismas preguntas; y `s2_seed42`, `s2_seed123` y `s2_seed456` son el Response Decoder entrenado sobre las preguntas de plantilla del split design-disjoint.

El entrenamiento se realizo sobre preguntas y respuestas de plantilla calculadas a partir de las salidas de los backends de analisis, usando una version anterior del corpus de `drawais/circuitqa` (el corpus publicado recalcula cada respuesta con los backends liberados). Los datos de entrenamiento derivan de disenos de repositorios upstream, incluyendo NVDLA (NVIDIA Open NVDLA License v1.0) y `pConst/basic_verilog` (CC BY-SA 4.0), reducidos a resultados de analisis. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal es la separacion entre un modulo de enrutamiento de consultas y un decodificador de respuestas, ambos adaptados sobre el mismo modelo base, lo que permite dirigir cada pregunta al backend de analisis adecuado antes de generar la respuesta final.

## Capacidades

- Generacion de respuestas en lenguaje natural sobre disenos RTL digitales, fundamentadas en salidas de herramientas de analisis EDA.
- Enrutamiento de consultas entre multiples backends de analisis (modulo `router_s3`).
- Comprension de codigo Verilog y estructuras de diseno digital.
- Question answering sobre repositorios de diseno completos, con splits repository-disjoint y design-disjoint.
- Capacidades heredadas del modelo base Qwen2.5-Coder-7B-Instruct (generacion de codigo, razonamiento, matematicas), aunque no verificadas especificamente para estos adaptadores.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada para los adaptadores.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistencia a ingenieros de verificacion: responder preguntas sobre la jerarquia de modulos, senales y parametros de un diseno RTL, usando el modulo de enrutamiento para seleccionar el backend de analisis adecuado y el decodificador para redactar la respuesta.
- Documentacion automatica de repositorios de hardware: generar descripciones de modulos y bloques a partir de los resultados de analisis, reduciendo el trabajo manual en proyectos con cientos de ficheros Verilog.
- Auditoria de disenos previa a sintesis: consultar dependencias, anchos de bus y conexiones entre modulos para detectar inconsistencias antes de la implementacion fisica.
- Formacion y onboarding: permitir que nuevos miembros del equipo consulten en lenguaje natural la estructura de un diseno legado sin navegar manualmente por el codigo fuente.
- Investigacion en EDA asistida por IA: servir como base reproducible (tres semillas, dos tipos de split) para estudiar generalizacion de adaptadores LoRA en dominios tecnicos.
- Integracion en pipelines de CI de hardware: consultar automaticamente propiedades estructurales del RTL tras cada commit, apoyandose en los backends de analisis para mantener las respuestas ancladas a datos reales.
- Evaluacion de tecnicas grounded: comparar el enfoque de enrutamiento multi-backend frente a generacion libre en tareas de QA sobre circuitos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica; el modelo base de 7.000 millones en bf16 requiere aproximadamente 14-16 GB, y los adaptadores anaden una sobrecarga reducida.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del modelo base, cabria esperar GPUs con al menos 16-24 GB de VRAM.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el modelo base en bf16 esta en el limite de GPUs consumer de gama alta.
- Opciones de despliegue: carga mediante `transformers` + `peft` (ejemplo oficial con `PeftModel.from_pretrained` y `device_map="auto"`); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para estos adaptadores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CircuitQA Adapters (este) | Adaptadores LoRA sobre 7B | no disponible | QA grounded sobre RTL con enrutamiento multi-backend | CC BY-NC 4.0 (adaptadores) | Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7B | no disponible en esta ficha | Generacion de codigo general | Apache 2.0 | Hugging Face |
| Alternativas especializadas en Verilog/EDA | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparacion cuantitativa con otros modelos.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial de los adaptadores sin autorizacion; el modelo base mantiene Apache 2.0, pero la combinacion practica queda condicionada por la licencia mas restrictiva.
- Entrenados exclusivamente sobre preguntas y respuestas de plantilla: el rendimiento fuera de ese formato no esta documentado y podria degradarse.
- Dependencia de los backends de analisis: las respuestas estan ancladas a sus salidas; sin ellos, el modelo puede generar respuestas no fundamentadas.
- Los adaptadores contienen solo pesos LoRA, no codigo fuente de disenos, pero los datos de entrenamiento derivan de proyectos con licencias especificas (NVDLA, CC BY-SA 4.0) que pueden imponer obligaciones adicionales.
- Requiere `peft>=0.21`; versiones anteriores pueden no cargar las configuraciones correctamente.
- Idiomas soportados no documentados; el sesgo linguistico heredado del modelo base no se ha caracterizado para este dominio.
- Riesgo de alucinacion en preguntas fuera del corpus de plantilla o sobre disenos no representados en el entrenamiento.
- Sin datos publicados de benchmarks, latencia ni throughput: la evaluacion en produccion requiere validacion propia.
- Proyecto con cero descargas y cero likes en el momento de la consulta: ecosistema de validacion limitado.

## Enlaces

- Repositorio de adaptadores: https://huggingface.co/drawais/circuitqa-adapters
- Dataset y codigo: https://huggingface.co/datasets/drawais/circuitqa
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- Repositorio de disenos de referencia: https://github.com/pConst/basic_verilog
