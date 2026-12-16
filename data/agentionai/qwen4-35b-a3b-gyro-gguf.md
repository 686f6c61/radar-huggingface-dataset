# agentionai/Qwen4-35B-A3B-Gyro-GGUF

## Resumen

Qwen4-35B-A3B-Gyro-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) con 35.896.231.808 parametros totales y 3.000 millones de parametros activos por token. La publica agentionai, un desarrollador independiente que aplica una tecnica propia de codificacion de expertos enrutados denominada "Gyro" para reducir el peso de los expertos sin degradar tanto la distribucion de salida como las cuantizaciones GGUF convencionales de tamano similar.

El interés de esta ficha reside en que demuestra que es posible comprimir un MoE de 35B a 16,9 GB (Gyro-L) o 12,2 GB (Gyro-M) manteniendo una divergencia KL media de 0,0713 y 0,1828 respectivamente frente a una referencia de 8 bits, lo que permite ejecutar el modelo en hardware de consumo y en plataformas como AMD Ryzen AI Max (Strix Halo). Incluye la capa de prediccion multi-token de Qwen para decodificacion especulativa y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con prediccion multi-token |
| Parametros totales | 35.896.231.808 |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Gyro-L (16,9 GB / 15,73 GiB), Gyro-M (12,2 GB / 11,36 GiB), tabla n-gram PLE Q8_0 (20,27 GiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 35.896.231.808 parametros totales y 3.000 millones activos por token, e incorpora una capa de prediccion multi-token (multi-token prediction) que el autor aprovecha para decodificacion especulativa. La cuantizacion Gyro sustituye la codificacion estandar de los expertos enrutados por un esquema propio de "rotor code" que reduce el tamano del fichero manteniendo una divergencia KL menor que las alternativas GGUF de 2 y 3 bits.

Los ficheros Gyro-L y Gyro-M no incluyen la tabla n-gram (PLE) en el mismo archivo: el usuario debe descargar por separado `Qwen4-35B-A3B-Q8_0-PLE.gguf` (20,27 GiB) desde el repositorio AP del mismo autor y cargarla junto a los pesos. El modelo fue construido y probado en AMD Ryzen AI Max (Strix Halo). No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento con modo "thinking" activado por defecto, segun la model card de Qwen4-35B-A3B.
- Generacion de codigo y tareas de agente de programacion: el autor reporta 121 y 119 tareas superadas de 152 en dos ejecuciones con Gyro-M.
- Soporte de tool calling y transcripciones de llamadas a herramientas, con divergencia KL medida especificamente sobre ese tipo de texto (0,1813 en Gyro-L).
- Ejecucion de sesiones de agente multi-paso: 90 sesiones sin bucles de repeticion reportadas con Gyro-M.
- Decodificacion especulativa mediante la capa de prediccion multi-token de Qwen incluida en los ficheros.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno y llamadas a herramientas con una huella de memoria de 12 a 17 GB, lo que permite desplegarlo en servidores modestos o estaciones de trabajo sin GPU de datacenter.
- Agentes de programacion autonoma: con soporte de tool calling y decodificacion especulativa, puede integrarse en pipelines que editan codigo, ejecutan tests y corrigen errores; el autor reporta 121/152 tareas superadas en dos ejecuciones con Gyro-M.
- Asistentes de terminal y CLI: la cuantizacion Gyro-M (12,2 GB) cabe en equipos con 16 GB de VRAM o en plataformas integradas como AMD Strix Halo, permitiendo asistentes locales con acceso a herramientas del sistema.
- Generacion de codigo en produccion: la baja divergencia KL en texto de codigo (0,0306 en Gyro-L) reduce el riesgo de degradacion en tareas de autocompletado y generacion de funciones, adecuado para integrarse en editores y CI/CD.
- Analisis de documentos y extraccion estructurada: la ventana de contexto (no disponible) y el soporte conversacional permiten procesar documentos y devolver salidas estructuradas mediante function calling.
- Prototipado e investigacion de MoE en local: sirve como banco de pruebas para estudiar el efecto de cuantizaciones agresivas en modelos MoE, con metricas de divergencia KL publicadas frente a cuantizaciones de unsloth e ISTA-DASLab.
- Despliegue en entornos con restricciones de memoria: Gyro-M reduce el peso a 12,2 GB frente a los 23,1 GB de AP-Q4_K_XL, habilitando inferencia en GPUs de consumo de gama alta.

## Benchmarks y rendimiento

Divergencia KL media de la distribucion del siguiente token frente a la referencia de 8 bits (menor es mejor), medida por el autor sobre cinco tipos de texto:

| Texto | Gyro-L | unsloth UD-Q2_K_XL | unsloth UD-IQ2_M | ISTA-DASLab IQ3_S |
|---|---:|---:|---:|---:|
| Texto held-out | 0,0713 | 0,0864 | 0,1010 | 0,1045 |
| Codigo | 0,0306 | 0,0356 | 0,0410 | 0,0405 |
| Transcripciones de tool calls | 0,1813 | 0,2734 | 0,3249 | 0,3232 |
| Web | 0,0539 | 0,0715 | 0,0843 | 0,0741 |
| Out-of-domain | 0,0644 | 0,0861 | 0,0995 | 0,0858 |
| Peso del fichero (sin tabla n-gram) | 16,9 GB | 16,2 GB | 15,1 GB | 16,6 GB |

Comparativa Gyro-L frente a Gyro-M:

| Texto | Gyro-L (16,9 GB) | Gyro-M (12,2 GB) |
|---|---:|---:|
| Texto held-out | 0,0713 | 0,1828 |
| Codigo | 0,0306 | 0,0770 |
| Transcripciones de tool calls | 0,1813 | 0,2950 |
| Web | 0,0539 | 0,1742 |
| Out-of-domain | 0,0644 | 0,1946 |

Coincidencia con el token top de la referencia para Gyro-L: 88,4% en texto held-out, 96,8% en codigo, 89,2% en tool calls, 89,7% en web y 90,6% en out-of-domain. El fichero AP-Q4_K_XL del mismo autor (23,1 GB, compatible con llama.cpp upstream) obtiene 0,0364 en texto held-out. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,9 GB para Gyro-L y 12,2 GB para Gyro-M, mas la tabla n-gram PLE Q8_0 (20,27 GiB) que se carga por separado; el consumo total depende de la implementacion del runtime.
- GPU recomendadas: no disponibles en la informacion proporcionada; el autor indica que el modelo se construyo y probo en AMD Ryzen AI Max (Strix Halo).
- Cabe en GPU de consumo: Gyro-M (12,2 GB) es compatible con GPUs de 16 GB o mas; Gyro-L (16,9 GB) requiere al menos 24 GB de VRAM o memoria unificada.
- Opciones de despliegue: los ficheros Gyro-L y Gyro-M usan tipos de tensor que llama.cpp upstream todavia no puede cargar; el soporte en otros motores esta en progreso. Para llama.cpp upstream (v1.1.1 o superior) debe usarse el repositorio AP del autor (`agentionai/Qwen4-35B-A3B-AP-GGUF`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KL held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Gyro-L | 35,9B totales / 3B activos | no disponible | 0,0713 | Apache-2.0 | GGUF (runtime no upstream) |
| Qwen4-35B-A3B Gyro-M | 35,9B totales / 3B activos | no disponible | 0,1828 | Apache-2.0 | GGUF (runtime no upstream) |
| Qwen4-35B-A3B AP-Q4_K_XL | 35,9B totales / 3B activos | no disponible | 0,0364 | Apache-2.0 | GGUF, llama.cpp upstream |
| unsloth UD-Q2_K_XL | 35,9B totales / 3B activos | no disponible | 0,0864 | Apache-2.0 | GGUF |
| unsloth UD-IQ2_M | 35,9B totales / 3B activos | no disponible | 0,1010 | Apache-2.0 | GGUF |
| ISTA-DASLab IQ3_S | 35,9B totales / 3B activos | no disponible | 0,1045 | Apache-2.0 | GGUF |

## Limitaciones y advertencias

- Los ficheros Gyro-L y Gyro-M emplean tipos de tensor propietarios que llama.cpp upstream no puede cargar todavia; el soporte en otros motores esta en progreso, lo que limita su uso en produccion con toolchains estandar.
- La tabla n-gram (PLE) se distribuye en un repositorio separado y debe descargarse y cargarse conjuntamente; sin ella los pesos Gyro no funcionan correctamente.
- La divergencia KL de Gyro-M es notablemente superior a la de Gyro-L (0,1828 frente a 0,0713 en texto held-out), por lo que el autor recomienda Gyro-L si el hardware lo permite.
- La divergencia KL en transcripciones de tool calls es la mas alta de todas las categorias medidas (0,1813 en Gyro-L, 0,2950 en Gyro-M), lo que indica mayor riesgo de degradacion en flujos de agentes con function calling.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de fidelidad o alucinacion en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero al ser una cuantizacion derivada de Qwen4-35B-A3B conviene verificar la licencia del modelo base.
- El proyecto lo mantiene una persona (AgentionAI); el soporte y la cadencia de actualizaciones pueden ser limitados.
- Los ficheros Gyro-M fueron re-codificados el 2026-12-13; conviene verificar la version descargada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/agentionai/Qwen4-35B-A3B-Gyro-GGUF
- Repositorio AP (ficheros compatibles con llama.cpp upstream y tabla PLE): https://huggingface.co/agentionai/Qwen4-35B-A3B-AP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web del autor: https://www.agention.ai/
- GitHub Sponsors: https://github.com/sponsors/agentionai
- Perfil en X: https://x.com/laurent_zw
- Buy Me a Coffee: https://buymeacoffee.com/agentionai
- Contacto: hello@agention.ai
