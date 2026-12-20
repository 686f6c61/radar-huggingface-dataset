# bikramjitsarkar/Qwen4-35B-A3B-Vikram-MTP-16GB-GGUF

## Resumen

Vikram-MTP es un archivo de borrador (draft model) en formato GGUF de 1,04 GB diseñado para acelerar la inferencia de Qwen4-35B-A3B mediante decodificación especulativa con predicción multi-token (MTP). No es un modelo completo: se carga junto al GGUF principal de Qwen4-35B-A3B y el modelo principal valida cada token propuesto, descartando los incorrectos. Su autor es Vikramjit Sarkar, que lo publica bajo licencia Apache 2.0.

El archivo está optimizado para tarjetas gráficas de 16 GB de VRAM (como la RTX 4080 SUPER) con 32 GB de RAM de sistema, donde cada gigabyte de memoria cuenta. Al ocupar menos espacio que las alternativas MTP de Unsloth (1,58 GB y 2,01 GB), libera memoria para la caché de expertos del modelo MoE, lo que se traduce en un mayor rendimiento efectivo.

Según las mediciones del autor en una RTX 4080 SUPER 16 GB con llama.cpp, el uso de Vikram-MTP eleva la velocidad de generación de código de 87,5 a 162,8 tokens/s (hasta 175,9 con el grabador desactivado) y la de chat de 87,6 a 107,5 tokens/s, con tasas de aceptación de propuestas del 80 % en código y del 38 % en chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Capa MTP (multi-token prediction) de borrador para Qwen4-35B-A3B (modelo base MoE) |
| Parametros totales | No disponible (archivo de 1,04 GB en IQ4_XS; el modelo base se denomina 35B-A3B pero el recuento no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica al borrador; probado con 16K y 55K tokens de contexto en el modelo principal |
| Tipos de cuantizacion | IQ4_XS (archivo Vikram-MTP.gguf de 1,04 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Vikram-MTP es una capa de predicción multi-token extraída y cuantizada a IQ4_XS del modelo Qwen4-35B-A3B, pensada para actuar como modelo borrador en decodificación especulativa. El modelo principal (un MoE de la familia Qwen4) propone y verifica los tokens generados por el borrador, de modo que la calidad de las respuestas no se ve alterada: las propuestas incorrectas se descartan y solo penalizan la velocidad.

No se dispone de información sobre el proceso de entrenamiento del modelo base Qwen4-35B-A3B (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada. La innovación destacable de este artefacto es su tamaño reducido: al ocupar 1,04 GB frente a 1,58 GB (Q4_K) y 2,01 GB (Q8_0) de las alternativas de Unsloth, deja más VRAM libre para la caché de expertos del MoE, lo que compensa una tasa de aceptación ligeramente inferior y produce un rendimiento neto superior en GPUs de 16 GB.

## Capacidades

- Decodificación especulativa con predicción multi-token (MTP) en llama.cpp (`llama-server` y `llama-cli`), probado en el build b13043.
- Aceleración de generación de texto y código del modelo principal Qwen4-35B-A3B (hasta 175,9 tokens/s en código y 95-107 tokens/s en chat según el autor).
- Compatible con servidores OpenAI-compatible (`http://127.0.0.1:8097/v1`), lo que permite conectarlo a clientes como OpenCode.
- No es un modelo autónomo: no genera respuestas por sí mismo, solo propone tokens que el modelo principal valida.
- Capacidades del modelo base (razonamiento, código, tool calling, agentes, multilingüismo) no están detalladas en la información proporcionada; los tags del repositorio mencionan "coding", "conversational" y "text-generation".

## Casos de uso

- Aceleración de asistentes de código en local: cargando Vikram-MTP junto a Qwen4-35B-A3B en llama-server con `--spec-type draft-mtp`, se obtienen entre 155 y 175 tokens/s en tareas de código en una RTX 4080 16 GB, lo que hace viable un flujo de autocompletado o generación de código interactivo sin GPU de gama alta.
- Chat conversacional en estación de trabajo: con una tasa de aceptación del 38 % en chat, el modelo mantiene 95-107 tokens/s, suficiente para conversaciones multi-turno fluidas en local con 16 GB de VRAM y 32 GB de RAM.
- Sesiones largas de programación con contexto extendido: el autor recomienda `--spec-draft-n-max 2` para sesiones con 55K tokens de contexto, donde se midieron 81 tokens/s frente a 70 con 4 propuestas, útil para asistentes que mantienen repositorios enteros en contexto.
- Integración en pipelines de CI/CD o herramientas de desarrollo: al exponer una API OpenAI-compatible, puede conectarse a clientes como OpenCode u otras herramientas que consuman endpoints `/v1`, sirviendo como backend local de generación de código.
- Despliegue en hardware de consumo para prototipado: el objetivo declarado del autor es ejecutar un modelo de 35B en una única GPU de 16 GB, lo que permite experimentar con modelos grandes sin infraestructura de servidor.
- Evaluación comparativa de técnicas de decodificación especulativa: el repositorio de GitHub del autor incluye scripts de prueba y resultados brutos que sirven para reproducir y comparar configuraciones MTP en GPUs de 16 GB.
- Ajuste de caché de expertos en MoE: el archivo permite tunear `--moe-cache-mib` (por ejemplo 5632 para máxima velocidad o valores menores si la VRAM se llena) para equilibrar velocidad y memoria en distintas cargas de trabajo.

## Benchmarks y rendimiento

Mediciones del autor en una RTX 4080 SUPER 16 GB, Core Ultra 7 265KF, 32 GB DDR5-4800, Windows 11, llama.cpp b13043; mediana de 3 ejecuciones, 1.000 tokens, 4 tokens de borrador, contexto de 16K:

| Fuente MTP | Caché de expertos | Código (tok/s) | Chat (tok/s) | Aceptación (código / chat) | VRAM |
|---|---|---|---|---|---|
| Sin MTP | 6,5 GB | 87,5 | 87,6 | – | 15,4 GB |
| MTP integrado en UD-Q4_K_M (capa antigua) | 5,5 GB | 107,2 | 86,3 | 46 % / 30 % | 15,1 GB |
| Unsloth Q8_0 (2,01 GB) | 4,5 GB | 151,7 | 98,5 | 83 % / 39 % | 15,2 GB |
| Unsloth Q4_K (1,58 GB) | 5,0 GB | 154,2 | 95,7 | 82 % / 36 % | 15,2 GB |
| Vikram-MTP (1,04 GB) | 5,5 GB | 162,8 | 107,5 | 80 % / 38 % | 15,3 GB |

Según el autor, Vikram-MTP es un 6 % más rápido en código y un 12 % más rápido en chat que el archivo MTP más pequeño de Unsloth, gracias a la memoria liberada para la caché de expertos. Con `--moe-cache-mib 5632` y el grabador desactivado se alcanzaron 175,9 tokens/s en código. En sesiones de 55K tokens de contexto, 2 propuestas dieron 81 tokens/s frente a 70 con 4 propuestas.

## Requisitos de hardware

- VRAM estimada para el borrador: 1,04 GB (archivo IQ4_XS); el modelo principal UD-Q4_K_M ocupa 35 GB en disco y requiere repartir capas MoE entre GPU y CPU.
- Configuración de referencia del autor: RTX 4080 SUPER 16 GB + 32 GB de RAM DDR5, con `-ngl 99 --n-cpu-moe 32 --moe-cache-mib 4608 --moe-cache-cpu-share 0.5`.
- GPUs recomendadas: RTX 4080 / 4080 SUPER de 16 GB (probado); el autor no ha probado tarjetas de 12 GB ni de 24 GB, aunque sugiere que en 12 GB se reduzca mucho `--moe-cache-mib` y que en 24 GB cabe un archivo MTP mayor.
- Ajuste de memoria: si la velocidad cae a 70 tokens/s o menos, la VRAM está llena; el autor recomienda bajar `--moe-cache-mib` de 512 en 512 (en su tarjeta, 5632 dio 162-176 tokens/s y 6144 dio 70).
- Despliegue: llama.cpp (`llama-server` y `llama-cli`, build b13043), con flags `--spec-type draft-mtp`, `--spec-draft-n-max 4`, `-fa on`, `-ctk q8_0`, `-ctv q8_0`, `-c 16384`, `-b 512`, `-ub 512`, `-np 1`, `--jinja`.
- Throughput medido: 162,8 tokens/s en código y 107,5 tokens/s en chat (mediana de 3 ejecuciones); pico de 175,9 tokens/s en código con el grabador desactivado.
- No se proporcionan datos de latencia ni de otros backends (vLLM, TGI, Ollama).

## Comparativa con modelos similares

| Modelo / archivo | Tamaño | Código (tok/s) | Chat (tok/s) | Aceptación (código / chat) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Vikram-MTP (IQ4_XS) | 1,04 GB | 162,8 | 107,5 | 80 % / 38 % | Apache 2.0 | Hugging Face (este repo) |
| Unsloth MTP Q4_K | 1,58 GB | 154,2 | 95,7 | 82 % / 36 % | Apache 2.0 (heredada) | Hugging Face |
| Unsloth MTP Q8_0 | 2,01 GB | 151,7 | 98,5 | 83 % / 39 % | Apache 2.0 (heredada) | Hugging Face |
| MTP integrado en UD-Q4_K_M (capa antigua) | Incluido en el GGUF principal | 107,2 | 86,3 | 46 % / 30 % | Apache 2.0 | Incluido en el quant de Unsloth |

Todas las cifras corresponden a la misma máquina de prueba (RTX 4080 SUPER 16 GB) y a la misma configuración de llama.cpp. El autor advierte de que Unsloth reemplazó la capa MTP integrada el 7 de diciembre de 2026, por lo que los GGUF descargados después podrían rendir mejor sin archivo separado; recomienda probar ambas opciones y quedarse con la más rápida.

## Limitaciones y advertencias

- No es un modelo completo: no puede usarse de forma autónoma; requiere el GGUF principal de Qwen4-35B-A3B (probado con UD-Q4_K_M de 35 GB).
- Solo se ha probado con el quant UD-Q4_K_M de Unsloth y en llama.cpp build b13043; el autor indica que debería funcionar con otros quants por ser la misma capa MTP, pero no lo ha verificado.
- No se ha probado en GPUs de 12 GB ni de 24 GB; el rendimiento en esas configuraciones es desconocido.
- La tasa de aceptación en chat es baja (38 %), por lo que la aceleración en conversación es menor que en código.
- Si la VRAM se llena, la velocidad puede desplomarse (de 162-176 a 70 tokens/s), lo que exige ajustar `--moe-cache-mib`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.
- Los datos de benchmarks son del propio autor y de una única máquina; no hay evaluación independiente.
- El modelo base solo declara inglés como idioma soportado.
- Riesgo de alucinación y sesgos: no hay información específica en la model card; al ser un borrador, la calidad final depende del modelo principal Qwen4-35B-A3B.
- Licencia Apache 2.0, permisiva para uso comercial, heredada del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bikramjitsarkar/Qwen4-35B-A3B-Vikram-MTP-16GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF principal recomendado: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- GitHub con resultados y scripts: https://github.com/VikramjitSarkar/qwen4-35b-16gb-llamacpp
- YouTube del autor: https://youtube.com/@IamVikramjit
- X del autor: https://x.com/VikramjitSarkar
- Discord del autor: https://discord.gg/C2HHMeweh9
