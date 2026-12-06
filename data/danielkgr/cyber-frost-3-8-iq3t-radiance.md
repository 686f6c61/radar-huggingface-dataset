# Danielkgr/CYBER-FROST-3.8-iq3t-radiance

## Resumen

CYBER-FROST 3.8 IQ3T Radiance es un contenedor de inferencia cuantizado en formato `.rad` (RAD2) del modelo Blackfrost-AI/CYBER-FROST-3.8-BF16, un ajuste de seguridad (security tune) del modelo Qwen/Qwen3.8-Flash-Next. Lo publica el usuario Danielkgr y emplea el motor Radiance 2.5.0, un runtime propietario que no es compatible con llama.cpp, Ollama, LM Studio, vLLM ni transformers. El contenedor empaqueta un modelo de arquitectura `qwen4exp` con 180.000 millones de parametros, 48 capas, 512 expertos enrutados (10 activos por token) y una cabeza de decodificacion especulativa MTP con 3 tokens de borrador, servido con una ventana de contexto de 262.144 tokens.

El proposito del modelo es el analisis de seguridad: revision de codigo, tareas de red team, blue team y purple team, y uso de herramientas, todo ello en un unico fichero de 101,12 GiB que cabe en dos tarjetas AMD Radeon AI PRO R9700 de 32 GB cada una mediante tensor parallel, con una tasa de decodificacion declarada de aproximadamente 240 tokens por segundo. Frente a los 335 GiB del checkpoint BF16 original repartido en 131 shards, el contenedor reduce el peso a menos de un tercio.

La relevancia actual del modelo radica en su estrategia de cuantizacion: expertos enrutados codificados con trellis de 3 bits calibrados con GPTQ sobre Hessianos registrados especificamente en este ajuste, capas troncales en int8 rotado y una tabla n-gram en FP8 E4M3. Es, por tanto, un caso de estudio de cuantizacion agresiva de un MoE de gran tamano orientada a hardware de consumo profesional AMD con arquitectura RDNA4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (transformer MoE con mezcla de expertos enrutados, expertos compartidos, capa n-gram y capa MTP de decodificacion especulativa) |
| Parametros totales | 180.000 millones (180B) |
| Parametros activos | 10 expertos enrutados de 512 por token, mas 1 experto compartido |
| Longitud de contexto | 262.144 tokens (contexto servido) |
| Tipos de cuantizacion | Trellis de 3 bits (expertos enrutados), int8 rotado (lineales troncales y proyecciones n-gram), FP8 E4M3 (tabla n-gram, mixers de hiperconexion, proyecciones de entrada MTP), BF16 (diez expertos de alta energia en capas 34, 44, 46 y 47, y resto del modelo), trellis de 3 y 4 bits junto a codebook de 4 bits (bloque MTP) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | `.rad` (formato RAD2, contenedor propietario del motor Radiance); no es GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de tipo mezcla de expertos con 48 capas, 512 expertos enrutados de los que se activan 10 por token y un experto compartido adicional. Incorpora una capa n-gram con proyecciones de clave y valor propias, mixers de hiperconexion y una capa MTP (multi-token prediction) que actua como cabeza de borrador para decodificacion especulativa con 3 tokens candidatos. El checkpoint original en BF16 ocupa 335 GiB distribuidos en 131 shards.

El proceso de cuantizacion, documentado en el fichero `cyber-frost-3.8-iq3t.recipe` del repositorio, parte de la receta IQ3 de alphamason para Flash-Next (a su vez derivada de la receta IQR-V4 de StillDeadcode) con los expertos enrutados movidos a 3 bits. La calibracion GPTQ se realizo sobre este ajuste concreto y no se heredo del modelo base: se registraron Hessianos con 1.000.983 tokens procesados a traves de un contenedor bootstrap (tronco en BF16, expertos en 4 bits) sobre un corpus compuesto por material OWASP, MITRE ATT&CK, codigo fuente de la biblioteca estandar de Python y codigo fuente de un motor en C++. Los expertos enrutados se codifican con trellis de 3 bits, mientras que los lineales del tronco (atencion, delta net, experto compartido) y las proyecciones n-gram usan int8 rotado con redondeo al mas cercano. La model card menciona un atajo respecto a la receta original, pero el texto proporcionado queda truncado en ese punto.

## Capacidades

- Generacion de texto y razonamiento con modo de esfuerzo de razonamiento configurable (la captura de ejemplo usa esfuerzo bajo).
- Revision de codigo orientada a seguridad: identificacion de vulnerabilidades con numeracion CWE y propuesta de version corregida.
- Tareas de ciberseguridad ofensiva y defensiva: red team, blue team y purple team, segun las etiquetas del repositorio.
- Uso de herramientas (tool use) y function calling, segun las etiquetas del modelo.
- Decodificacion especulativa mediante cabeza MTP con 3 tokens de borrador, integrada en el motor Radiance.
- Ventana de contexto de 262.144 tokens, adecuada para analisis de ficheros y repositorios extensos.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Revision de seguridad de codigo en pipelines de CI/CD: el modelo puede recibir funciones o parches y devolver hallazgos con CWE asociado y version corregida, como demuestra el ejemplo de la model card con una funcion C de lectura de paquetes; su contexto de 262.144 tokens permite analizar modulos completos en una sola pasada.
- Analisis de material OWASP y MITRE ATT&CK: el corpus de calibracion incluye estas fuentes, por lo que el modelo esta expuesto a terminologia y tacticas de ataque, lo que lo hace util para mapear hallazgos a tecnicas ATT&CK o a categorias OWASP.
- Asistencia en ejercicios de red team: generacion de hipotesis de ataque, revision de configuraciones y apoyo a la fase de reconocimiento en entornos autorizados.
- Triaje y respuesta en blue team: clasificacion de alertas, resumen de indicadores y propuesta de contramedidas sobre registros y trazas extensas gracias al contexto largo.
- Analisis de codigo fuente de motores en C++ y biblioteca estandar de Python: el modelo fue calibrado con este tipo de codigo, lo que reduce el riesgo de degradacion de calidad en ese dominio respecto a una cuantizacion generica.
- Despliegue en estaciones de trabajo con GPU AMD RDNA4: al caber en dos Radeon AI PRO R9700 de 32 GB con 31,6 GiB de pico por tarjeta y un pool de 12,4 GiB de expertos frios en RAM del sistema, permite ejecutar un modelo de 180B en hardware de escritorio.
- Integracion como servicio compatible con la API de chat completions de OpenAI: el servidor Radiance expone el puerto 8000 con ese contrato, lo que facilita conectarlo a herramientas existentes que hablen dicho protocolo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta una medicion de inferencia del ejemplo: 1.091 tokens generados en 4,49 segundos, equivalentes a 243,2 tokens por segundo con esfuerzo de razonamiento bajo, sobre dos Radeon AI PRO R9700.

## Requisitos de hardware

- VRAM estimada: 101,12 GiB de pesos en disco, distribuidos en tensor parallel sobre dos GPU; pico medido de 31,6 GiB por tarjeta sobre 32 GB en cada una de las dos Radeon AI PRO R9700, mas un pool de 12,4 GiB de expertos frios en RAM del sistema.
- GPU recomendadas: dos AMD Radeon AI PRO R9700 (32 GB, RDNA4) es la configuracion probada; no hay datos de otras GPU en la informacion disponible.
- Cabe en GPU de consumo: si, en el sentido de dos tarjetas profesionales de escritorio de 32 GB; no se documenta su funcionamiento en una unica GPU de consumo.
- Opciones de despliegue: exclusivamente el motor Radiance 2.5.0 (`stilldeadcode/radiance:2.5.0`) mediante Docker; no carga en llama.cpp, Ollama, LM Studio, vLLM ni transformers.
- Latencia y throughput: aproximadamente 243,2 tokens por segundo en la configuracion de dos R9700 con esfuerzo de razonamiento bajo, segun la captura de la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CYBER-FROST 3.8 IQ3T Radiance | 180B (10 de 512 expertos activos) | 262.144 | `.rad` (Radiance) | qwen-community-license-1.0 | Repositorio con 0 descargas; requiere motor propietario |
| Blackfrost-AI/CYBER-FROST-3.8-BF16 (modelo base) | 180B | no disponible | BF16, 131 shards, 335 GiB | no disponible | Referenciado como origen de la cuantizacion |
| Danielkgr/Cyber-Frost-35B-iq8r-radiance (hermano) | 35B | no disponible | `.rad` (Radiance) | Apache (segun la model card) | Mismo autor; alternativa mas ligera |
| Qwen/Qwen3.8-Flash-Next (modelo raiz) | no disponible | no disponible | no disponible | no disponible | Modelo original del que deriva el ajuste |

## Limitaciones y advertencias

- El fichero solo carga en el motor Radiance; no es compatible con el ecosistema habitual de inferencia (llama.cpp, Ollama, LM Studio, vLLM, transformers), lo que limita su portabilidad y crea dependencia de un runtime concreto.
- La licencia es qwen-community-license-1.0, etiquetada como `other` en Hugging Face; es necesario revisar sus terminos antes de cualquier uso comercial.
- La cuantizacion a 3 bits en los expertos enrutados puede degradar la calidad respecto al checkpoint BF16; no se han publicado evaluaciones comparativas que cuantifiquen esa perdida.
- El repositorio registra 0 descargas y 0 likes, y el tamano declarado del repo es de 0.0 GB pese a que la model card describe un fichero de 101,12 GiB; conviene verificar la integridad con el SHA-256 publicado antes de usarlo.
- No hay informacion sobre idiomas soportados, sesgos conocidos ni tasas de alucinacion.
- El ajuste esta orientado a seguridad ofensiva y defensiva; su uso en red team exige autorizacion explicita y marcos legales adecuados.
- La calibracion se realizo sobre un corpus especifico (OWASP, ATT&CK, stdlib de Python, codigo C++), por lo que el rendimiento fuera de esos dominios no esta documentado.
- El texto de la model card proporcionado esta truncado en la seccion de notas de conversion, por lo que puede haber advertencias adicionales no recogidas aqui.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Danielkgr/CYBER-FROST-3.8-iq3t-radiance
- Modelo base: https://huggingface.co/Blackfrost-AI/CYBER-FROST-3.8-BF16
- Modelo raiz: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Contenedor hermano (35B IQ8R): https://huggingface.co/Danielkgr/Cyber-Frost-35B-iq8r-radiance
- Motor Radiance (Docker Hub): https://hub.docker.com/r/stilldeadcode/radiance
- Receta de cuantizacion: `cyber-frost-3.8-iq3t.recipe` (incluida en el repositorio)
