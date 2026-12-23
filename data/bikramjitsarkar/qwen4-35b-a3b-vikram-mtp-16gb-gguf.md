# bikramjitsarkar/Qwen4-35B-A3B-Vikram-MTP-16GB-GGUF

## Resumen

Vikram-MTP es un fichero GGUF de 1,04 GB (cuantización IQ4_XS) que implementa una capa de multi-token prediction (MTP) para Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos. No es un modelo completo, sino un modelo borrador (draft model) que se carga junto al GGUF principal de Qwen4-35B-A3B y se utiliza como mecanismo de decodificación especulativa en llama.cpp: el modelo principal verifica cada token propuesto y descarta los incorrectos, de modo que la calidad de las respuestas no debería verse alterada.

El autor, Vikramjit Sarkar, lo publica bajo licencia Apache 2.0 con el objetivo de acelerar la inferencia en tarjetas de 16 GB de VRAM (en concreto una RTX 4080 SUPER), donde cada gigabyte de memoria cuenta. Según sus mediciones, con este fichero el modelo pasa de 86,7 tokens/s a 167,9 tokens/s en código y de 88,2 a 107,3 tokens/s en chat, porque al ocupar menos memoria libera espacio para una caché de expertos mayor (5,5 GB frente a 4,5-5,0 GB de los ficheros MTP de Unsloth, de 1,58 y 2,01 GB). El repositorio acumula 321 descargas y fue creado el 20 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Capa de multi-token prediction (draft model) para un transformer MoE subyacente |
| Parametros totales | No disponible (el recuento de parámetros del repositorio no se ha verificado; no debe inferirse el tamaño del modelo a partir del tamaño de los pesos) |
| Parametros activos | No disponible (la etiqueta qwen4-35b-a3b denomina al modelo base) |
| Longitud de contexto | No disponible en el fichero MTP; el ejemplo de despliegue usa `-c 16384` y el autor reporta pruebas con 55K tokens de contexto |
| Tipos de cuantizacion | IQ4_XS (fichero de 1,04 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), fichero único `Vikram-MTP.gguf` |

## Arquitectura y entrenamiento

El fichero contiene la capa MTP de Qwen4-35B-A3B cuantizada en IQ4_XS (1,04 GB). Se utiliza como modelo borrador en decodificación especulativa: con `--spec-type draft-mtp` y `--spec-draft-n-max N`, llama.cpp propone hasta N tokens por paso y Qwen4-35B-A3B, que es un modelo de mezcla de expertos (MoE), verifica cada propuesta. Una propuesta incorrecta solo penaliza la velocidad, no la salida final.

El autor no detalla datos de entrenamiento, composición del dataset, número de tokens ni si hubo RLHF o DPO: la ficha describe una cuantización del modelo base Qwen/Qwen4-35B-A3B, relacionada con unsloth/Qwen4-35B-A3B-GGUF. La innovación práctica es el tamaño reducido del fichero, que deja más VRAM para `--moe-cache-mib` y acelera la inferencia con MoE offloading (`--n-cpu-moe 32`, `--moe-cache-mib 4608` o 5632, `--moe-cache-cpu-share 0.5`). Pruebas realizadas con llama.cpp build b13043 en Windows 11, RTX 4080 SUPER 16 GB, Core Ultra 7 265KF y 32 GB de DDR5-4800.

## Capacidades

- Decodificación especulativa (draft model) para Qwen4-35B-A3B en llama.cpp: `llama-server` y `llama-cli`.
- Aceptación de propuestas reportada: 81% en código y 38% en chat (mediana de 5 ejecuciones, 1.000 tokens, 4 tokens draft, contexto de 16K).
- Integración vía API compatible con OpenAI (`http://127.0.0.1:8097/v1`) para clientes como OpenCode.
- No es un modelo generativo autónomo: no genera respuestas por sí mismo fuera del flujo de decodificación especulativa.
- No disponible: tool calling, agentes, visión, audio o modos de razonamiento propios del fichero MTP.

## Casos de uso

- Aceleración de código local en 16 GB: cargar Qwen4-35B-A3B en UD-Q4_K_M con este MTP y `--moe-cache-mib 5632` para obtener hasta 167,9 tokens/s en tareas de autocompletado y edición de código, frente a 86,7 sin MTP.
- Sustitución de la capa MTP integrada en descargas antiguas: los GGUF descargados antes del 7 de diciembre de 2026 rendían 107 tokens/s; con Vikram-MTP el autor reporta 167,9 tokens/s en código.
- Despliegue en RTX 4080 SUPER/RTX 4080 16 GB con 32 GB de RAM: configuración de llama-server con offloading de expertos a CPU y caché de expertos parcial en GPU.
- Chat interactivo local: 107,3 tokens/s en chat en lugar de 88,2 sin MTP, para asistentes conversacionales de un solo usuario.
- Sesiones de programación largas: con 55K tokens de contexto usar `--spec-draft-n-max 2` (81 tokens/s frente a 70 con 4 propuestas).
- Comparación de estrategias de cuantización MTP: benchmarking reproducible con el script y los ficheros de inicio en GitHub (mediana de 5 ejecuciones, 1.000 tokens).
- Integración en aplicaciones con API OpenAI-compatible (por ejemplo, OpenCode) en entornos de desarrollo local sin GPU de 24 GB o superior.

## Benchmarks y rendimiento

Mediciones del autor en RTX 4080 SUPER 16 GB, medianas de 5 ejecuciones, 1.000 tokens generados, 4 tokens draft, contexto de 16K, cada MTP con la mayor caché de expertos que cabe en 16 GB:

| Fuente MTP | Caché de expertos | Código (tok/s) | Chat (tok/s) | Aciertos (código / chat) | VRAM |
|---|---|---|---|---|---|
| Sin MTP | 6,5 GB | 86,7 | 88,2 | – | 15,0 GB |
| Integrado en UD-Q4_K_M (actualizado 7 dic) | 6,0 GB | 164,7 | 104,5 | 84% / 38% | 15,2 GB |
| Unsloth Q8_0 (2,01 GB) | 4,5 GB | 152,6 | 97,6 | 84% / 39% | 15,1 GB |
| Unsloth Q4_K (1,58 GB) | 5,0 GB | 155,3 | 98,5 | 81% / 38% | 15,1 GB |
| Vikram-MTP (1,04 GB) | 5,5 GB | 167,9 | 107,3 | 81% / 38% | 15,3 GB |

El autor también reporta hasta 155,9 tokens/s con el ajuste seguro y 175,9 tokens/s en una ejecución filmada con el grabador desactivado (en otro punto de la ficha se cita 155 con el ajuste seguro y 170,5 filmado: los valores varían entre ejecuciones, del 2 al 3%). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: el fichero MTP ocupa 1,04 GB en disco; el GGUF principal UD-Q4_K_M pesa 35 GB. El ejemplo del autor usa 15,3 GB de VRAM con `--moe-cache-mib 5632` y `--n-cpu-moe 32`.
- RAM del sistema: 32 GB de DDR5-4800 en el equipo de pruebas, necesario por el offloading de expertos a CPU.
- GPU objetivo: RTX 4080 SUPER 16 GB (también etiquetado para RTX 4080 16 GB). No se proporcionan pruebas en 12 GB ni en 24 GB; el autor no confirma compatibilidad.
- Opciones de despliegue: llama.cpp (`llama-server` y `llama-cli`, build b13043 probada), API compatible con OpenAI en el puerto 8097. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 167,9 tok/s en código y 107,3 tok/s en chat (16K de contexto); 81 tok/s con `--spec-draft-n-max 2` y 55K de contexto.
- Ajuste fino de memoria: si la velocidad cae a ~70 tok/s, reducir `--moe-cache-mib` en pasos de 512; 6144 dio resultados inestables (70 y 155 tok/s en pruebas distintas).

## Comparativa con modelos similares

| Opción MTP | Tamaño | Cuantización | Caché de expertos | Código (tok/s) | Chat (tok/s) | Licencia |
|---|---|---|---|---|---|---|
| Vikram-MTP | 1,04 GB | IQ4_XS | 5,5 GB | 167,9 | 107,3 | Apache 2.0 |
| Unsloth Q4_K | 1,58 GB | Q4_K | 5,0 GB | 155,3 | 98,5 | Apache 2.0 (según modelo base) |
| Unsloth Q8_0 | 2,01 GB | Q8_0 | 4,5 GB | 152,6 | 97,6 | Apache 2.0 (según modelo base) |
| MTP integrado (descarga ≥ 7 dic 2026) | 0 GB extra | – | 6,0 GB | 164,7 | 104,5 | Apache 2.0 |
| MTP integrado (descarga antigua) | 0 GB extra | – | no disponible | 107 (reportado el 13 dic) | no disponible | Apache 2.0 |

Frente a los ficheros MTP de Unsloth, Vikram-MTP es el más pequeño y logra un 8-9% más de velocidad porque deja más VRAM para la caché de expertos; frente al MTP integrado actualizado la diferencia (2-3%) está dentro de la variabilidad entre ejecuciones.

## Limitaciones y advertencias

- No es un modelo completo: no puede usarse de forma autónoma, solo junto a un GGUF de Qwen4-35B-A3B (probado con UD-Q4_K_M de 35 GB).
- Solo se ha probado con UD-Q4_K_M; el autor indica que debería funcionar con otras cuantizaciones por ser la misma capa MTP, pero no lo ha verificado.
- Solo ha sido probado en RTX 4080 SUPER 16 GB con 32 GB de RAM; no hay resultados en 12 GB ni 24 GB.
- Rendimiento variable: entre ejecuciones la velocidad oscila; valores de `--moe-cache-mib` cerca del límite (6144) provocan caídas a ~70 tok/s por saturación de VRAM.
- Solo en inglés, según los metadatos.
- No hay datos sobre sesgos, alucinación ni calidad de las respuestas finales; el autor afirma que no debería cambiar la calidad porque el modelo principal verifica cada propuesta.
- En contextos largos (55K tokens) conviene reducir las propuestas draft a 2 para mantener la velocidad.
- Licencia Apache 2.0 (la misma que el modelo original), por lo que no se reportan restricciones de uso comercial específicas adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bikramjitsarkar/Qwen4-35B-A3B-Vikram-MTP-16GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF principal de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Directorio MTP de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/MTP
- GitHub con resultados y scripts: https://github.com/VikramjitSarkar/qwen4-35b-16gb-llamacpp
- YouTube del autor: https://youtube.com/@IamVikramjit
- X del autor: https://x.com/VikramjitSarkar
- Discord: https://discord.gg/C2HHMeweh9
