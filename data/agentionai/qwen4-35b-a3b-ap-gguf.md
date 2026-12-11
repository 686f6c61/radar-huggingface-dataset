# agentionai/Qwen4-35B-A3B-AP-GGUF

## Resumen

Qwen4-35B-A3B-AP-GGUF es una colección de cuantizaciones en formato GGUF del modelo Qwen4-35B-A3B, publicada por el usuario agentionai. Se trata de un modelo de lenguaje de arquitectura mixta de expertos (MoE) con 35.896 millones de parámetros totales y aproximadamente 3.000 millones activos por token, desarrollado originalmente por el equipo Qwen y redistribuido aquí en versiones optimizadas para llama.cpp.

El repositorio resuelve un problema práctico: ofrecer pesos listos para ejecutar en el ecosistema llama.cpp sin necesidad de forks ni flags especiales, con cuantizaciones propias (prefijo AP) que el autor compara explícitamente contra Q8_0 y contra las cuantizaciones de unsloth. La licencia Apache 2.0 facilita su adopción tanto en investigación como en producción.

La relevancia actual del modelo radica en su relación entre tamaño total y parámetros activos: al activar solo unos 3.000 millones de parámetros por token, el coste computacional de inferencia se acerca al de un modelo mucho más pequeño, mientras que la capacidad de representación se acerca a la de un modelo de 35.000 millones. El repositorio incluye además una tabla de embeddings n-gram (PLE) separable, lo que permite reducir el tamaño de descarga manteniendo la misma perplejidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, con capa de predicción multi-token (MTP) y tabla de embeddings n-gram (PLE) |
| Parámetros totales | 35.896.231.808 (35,9 mil millones) |
| Parámetros activos | Aproximadamente 3 mil millones por token |
| Longitud de contexto | 32.768 tokens en la configuración de prueba documentada |
| Tipos de cuantización | Q8_0, AP-Q6_K, AP-Q5_K_M, AP-Q4_K_XL (con y sin tabla PLE) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35,9 mil millones de parámetros totales y alrededor de 3 mil millones activos por token. La model card del repositorio de cuantización menciona dos componentes técnicos destacables: una capa de predicción multi-token (MTP) incluida en los archivos GGUF pero que llama.cpp ignora salvo que se active el drafting, y una tabla de embeddings n-gram (PLE) que ocupa más de un tercio del tamaño del archivo y que puede separarse en un fichero independiente cargado con el flag `--ple`.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF, DPO u otras). El autor de la cuantización documenta el proceso de conversión y medición de divergencia KL respecto a Q8_0, pero no el entrenamiento del modelo original.

## Capacidades

- Generación de texto conversacional y de propósito general, con modo de razonamiento (thinking) activado por defecto según la model card del modelo base.
- Soporte de tool calling y function calling, con formato de plantilla Jinja (`--jinja`) y transcripciones de llamadas a herramientas usadas como conjunto de evaluación.
- Razonamiento multi-paso y uso en agentes, gracias a la capa MTP y al modo thinking.
- Decodificación especulativa mediante la capa MTP cuando se activa el drafting en llama.cpp.
- Capacidades multilingües: no disponible en detalle.
- Sin capacidades de visión o audio documentadas en la información disponible.

## Casos de uso

- Asistente conversacional multi-turno: el modelo puede mantener diálogos largos apoyándose en una ventana de contexto de 32.768 tokens, suficiente para historiales extensos o documentos adjuntos en la conversación.
- Automatización de soporte técnico con herramientas: gracias al soporte de tool calling y a la plantilla Jinja, puede invocar APIs de consulta de estado, tickets o bases de conocimiento dentro de un flujo de atención al cliente.
- Generación de código en pipelines de CI/CD: las mediciones del autor muestran una divergencia KL de 0,0127 en texto de código para AP-Q4_K_XL, lo que indica que la cuantización conserva bien la distribución del modelo original en esta tarea.
- Agentes autónomos de múltiples pasos: la combinación de modo thinking y MTP permite planificar y ejecutar secuencias de acciones con verificación intermedia, adecuado para tareas de investigación o automatización de escritorio.
- Despliegue en hardware de gama alta con llama.cpp: la versión Q8_0 en dos ficheros (55,86 GiB) o la AP-Q4_K_XL en un solo fichero (41,78 GiB) permiten servir el modelo con `llama-server` en estaciones con suficiente VRAM.
- Evaluación comparativa de cuantizaciones: el repositorio incluye mediciones de divergencia KL frente a Q8_0 en cinco tipos de texto, útil para investigadores que necesiten elegir el compromiso tamaño-calidad adecuado.
- Reducción de huella en disco mediante PLE separable: cargando el fichero `-noPLE` junto con la tabla Q8_0 se obtiene la misma perplejidad que el fichero completo, lo que facilita distribuir el modelo en entornos con límites de tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica mediciones de fidelidad de cuantización frente a Q8_0 mediante divergencia KL de la distribución del siguiente token:

| Texto | AP-Q5_K_M | AP-Q4_K_XL | unsloth UD-Q4_K_XL |
|---|---:|---:|---:|
| Texto reservado | 0,0250 | 0,0364 | 0,0391 |
| Código | 0,0080 | 0,0127 | 0,0130 |
| Transcripciones de tool calls | 0,1133 | 0,1258 | 0,1466 |
| Web | 0,0167 | 0,0256 | 0,0278 |
| Fuera de dominio | 0,0206 | 0,0330 | 0,0346 |
| Mismo token superior que Q8_0 (reservado) | 92,8 % | 91,7 % | no disponible |
| Fichero de pesos sin tabla n-gram | 27,3 GB | 23,1 GB | ~24,7 GB |

| Texto | AP-Q6_K | unsloth UD-Q6_K_XL |
|---|---:|---:|
| Texto reservado | 0,0219 | 0,0220 |
| Código | 0,0065 | 0,0068 |
| Transcripciones de tool calls | 0,1059 | 0,1077 |
| Web | 0,0147 | 0,0147 |
| Fuera de dominio | 0,0183 | 0,0185 |
| Mismo token superior que Q8_0 (reservado) | 93,2 % | 93,1 % |
| Fichero de pesos sin tabla n-gram | 30,2 GB | ~30,5 GB |

## Requisitos de hardware

- VRAM estimada: Q8_0 completo ocupa 55,86 GiB en disco; AP-Q6_K 48,43 GiB; AP-Q5_K_M 45,70 GiB; AP-Q4_K_XL 41,78 GiB. Para inferencia con contexto de 32.768 tokens hay que sumar la caché KV, por lo que se recomienda al menos 64-80 GB de VRAM para las versiones de mayor precisión.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para Q8_0 y Q6_K; una RTX 4090 (24 GB) no es suficiente para el modelo completo, pero puede servir para las variantes `-noPLE` con la tabla PLE cargada por separado, aunque con margen muy ajustado.
- Cabe en GPU de consumo: no de forma holgada; solo las variantes `-noPLE` (21,5-28,2 GiB) junto con la tabla PLE de 20,27 GiB superan los 24 GB de una RTX 4090, por lo que se requiere reparto entre VRAM y RAM o GPUs con más memoria.
- Opciones de despliegue: llama.cpp (versión v1.1.1 o superior, obligatoria), `llama-server` con flags `--jinja -ngl 999 -fa on -c 32768`, y descarga mediante `hf download`. El autor probó también strix-llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35,9 mil M | ~3 mil M | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-AP-GGUF | 35,9 mil M | ~3 mil M | 32.768 en pruebas | Apache 2.0 | Hugging Face |
| Cuantizaciones unsloth UD del mismo modelo | 35,9 mil M | ~3 mil M | no disponible | Apache 2.0 | Hugging Face |

La comparación directa se limita a las cuantizaciones de unsloth del mismo modelo base, sobre las que el autor reporta una divergencia KL ligeramente menor en AP-Q4_K_XL y AP-Q6_K. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al tratarse de un modelo de lenguaje entrenado con datos web, es previsible que herede sesgos de esos corpus.
- Riesgo de alucinación: inherente a los modelos generativos; no se han publicado evaluaciones específicas de factualidad.
- Limitaciones de contexto: la configuración probada es de 32.768 tokens; no se documenta soporte para ventanas mayores en esta cuantización.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento equilibrado fuera del inglés y el chino sin datos adicionales.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B por si impone condiciones adicionales.
- Requiere llama.cpp v1.1.1 o superior; versiones anteriores no reconocen la arquitectura Qwen4.
- El modo thinking está activado por defecto, lo que incrementa la latencia y el consumo de tokens si no se ajusta la configuración de muestreo.
- La capa MTP solo se aprovecha si se activa el drafting; de lo contrario se ignora.
- La tabla PLE ocupa más de un tercio del archivo; obviarla sin cargarla por separado degrada el modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/agentionai/Qwen4-35B-A3B-AP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del autor: https://www.agention.ai/
- llama.cpp: https://github.com/ggerganov/llama.cpp
