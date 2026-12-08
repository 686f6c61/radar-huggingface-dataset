# gawadx1/Mustashar-Almarai-Qwen3.5-4B

## Resumen

Mustashar-Almarai-Qwen3.5-4B es una distribucion en formato GGUF del modelo Qwen3.5-4B, publicada por el usuario gawadx1 bajo licencia Apache 2.0. Se trata de una conversion realizada con las herramientas de Unsloth a partir de los pesos originales de la familia Qwen3.5, orientada a su ejecucion local mediante llama.cpp. El repositorio incluye tanto los pesos cuantizados del modelo de lenguaje como el proyector multimodal (mmproj) necesario para el procesamiento de imagenes.

El modelo cuenta con 4.326.350.848 parametros (aproximadamente 4,3 mil millones), lo que lo situa en la gama de modelos compactos aptos para hardware de consumo. La etiqueta vision-language-model y la presencia del fichero mmproj confirman que se trata de una variante multimodal capaz de procesar entradas de imagen ademas de texto. El nombre "Mustashar-Almarai" (asesor de Almarai) sugiere un posible ajuste fino orientado a consultoria o asistencia conversacional, aunque la model card no documenta dicho proceso.

La relevancia de esta publicacion radica en que facilita el despliegue local de un modelo multimodal de ~4B parametros mediante llama.cpp, con soporte para plantillas de chat Jinja y compatibilidad con el ecosistema de endpoints. Para desarrolladores que necesitan un modelo pequeno capaz de razonar sobre imagenes y texto sin depender de infraestructura en la nube, esta distribucion ofrece una via directa de integracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5); detalles internos no disponibles |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16 (proyector multimodal mmproj), Q4_K_M (modelo de lenguaje) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base Qwen3.5-4B ni el proceso de entrenamiento. Por los tags y el contenido de la model card, se trata de un transformer de la familia Qwen3.5 con capacidades de vision-lenguaje, distribuido en formato GGUF. El repositorio incluye un fichero `Qwen3.5-4B.F16-mmproj.gguf` (proyector multimodal en precision F16) y un fichero `Qwen3.5-4B.Q4_K_M.gguf` (pesos del modelo de lenguaje cuantizados a 4 bits con el esquema K-quant M).

La conversion a GGUF fue realizada con Unsloth, herramienta que agiliza la exportacion de modelos a formatos optimizados para llama.cpp. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documenta si "Mustashar-Almarai" implica un ajuste fino adicional sobre el modelo base Qwen3.5-4B; la model card se limita a describir la conversion de formato y los comandos de uso.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante llama.cpp con plantilla Jinja (`--jinja`).
- Procesamiento de imagenes y texto (vision-language) a traves de `llama-mtmd-cli` y el proyector mmproj incluido.
- Compatibilidad con el ecosistema de endpoints (tag `endpoints_compatible`), lo que facilita su integracion en servicios de inferencia.
- Soporte de plantillas de chat Jinja, necesario para el formato conversacional de la familia Qwen.
- Capacidad de razonamiento y codigo presumiblemente heredada del modelo base Qwen3.5-4B, aunque no se documenta explicitamente.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistencia conversacional local en escritorio: el modelo puede ejecutarse con `llama-cli` en un equipo personal y gestionar dialogos multi-turno con plantilla Jinja, util para prototipos de asistentes sin conexion a la nube.
- Analisis de imagenes en local: mediante `llama-mtmd-cli` y el proyector mmproj, permite describir imagenes, responder preguntas sobre capturas o extraer informacion de fotografias en entornos sin acceso a APIs externas.
- Integracion en pipelines de inferencia con endpoints: la compatibilidad con endpoints permite desplegarlo tras una API compatible con OpenAI en servidores propios, facilitando su uso en aplicaciones web existentes.
- Prototipado rapido de aplicaciones multimodales: al ser un modelo de ~4B en Q4_K_M, cabe en GPUs de consumo y permite iterar sobre casos de uso de vision-lenguaje sin grandes inversiones en hardware.
- Educacion e investigacion: sirve como modelo de referencia para estudiar el comportamiento de la familia Qwen3.5 en tareas de vision-lenguaje con recursos limitados.
- Despliegue en dispositivos con memoria restringida: la cuantizacion Q4_K_M reduce el peso del modelo de lenguaje, lo que posibilita su ejecucion en portatiles con GPU modesta o incluso en CPU con llama.cpp.
- Generacion de codigo asistida en local: si hereda las capacidades del modelo base, podria integrarse en editores como asistente de autocompletado sin enviar codigo a servidores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_K_M de un modelo de ~4,3B parametros ocupa aproximadamente 2,5-3 GB; con el proyector mmproj en F16 y el contexto adicional, se recomienda reservar 4-6 GB de VRAM.
- GPU recomendadas: NVIDIA RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4090 (24 GB) y superiores; tambien funciona en GPUs con 8 GB de VRAM usando el fichero Q4_K_M.
- Cabe en GPU de consumo: si, en la mayoria de GPUs con 8 GB o mas de VRAM; en CPU funciona mediante llama.cpp aunque con mayor latencia.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`, `llama-server`), Ollama (previa importacion del GGUF), y servidores compatibles con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mustashar-Almarai-Qwen3.5-4B | ~4,3B | No disponible | Apache 2.0 | GGUF | Vision-lenguaje, conversion Unsloth |
| Qwen2.5-VL-3B | ~3,8B | 32K (tipico en la familia) | Apache 2.0 | Safetensors, GGUF | Modelo multimodal de referencia de tamano similar |
| Llama 3.2 3B Vision | ~3,2B | 128K | Llama 3.2 Community | Safetensors, GGUF | Multimodal compacto de Meta |
| Phi-3.5-vision | ~4,2B | 128K | MIT | Safetensors | Vision-lenguaje de Microsoft |

Nota: los datos de contexto y rendimiento de los modelos comparables corresponden a sus especificaciones publicas habituales; no se dispone de benchmarks del modelo evaluado para una comparacion cuantitativa directa.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de seguridad del modelo.
- Riesgo de alucinacion inherente a los modelos de ~4B parametros, especialmente en tareas de razonamiento complejo o vision detallada.
- La model card no especifica los idiomas soportados; el nombre sugiere posible orientacion al arabe, pero no esta confirmado.
- No se documenta la longitud de contexto, lo que impide planificar aplicaciones que requieran ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero al derivar del modelo base Qwen3.5 conviene verificar las condiciones de la licencia original de Qwen.
- El repositorio solo incluye dos ficheros (F16 mmproj y Q4_K_M); no hay opciones de cuantizacion adicionales (Q5, Q8, etc.).
- El autor del repositorio no es el desarrollador original del modelo base; la trazabilidad del ajuste fino "Mustashar-Almarai" no esta documentada.
- Para produccion, la ausencia de benchmarks y de evaluaciones de calidad supone un riesgo que requiere validacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gawadx1/Mustashar-Almarai-Qwen3.5-4B
- Unsloth (herramienta de conversion): https://github.com/unslothai/unsloth
- llama.cpp (runtime de inferencia): https://github.com/ggml-org/llama.cpp
