# bikramjitsarkar/Qwen4-35B-A3B-Vikram-MTP-16GB-GGUF

## Resumen

Vikram-MTP es un fichero de borrador (draft) de predicción multi-token (MTP) en formato GGUF de 1,04 GB, publicado por Vikramjit Sarkar y diseñado para acelerar la inferencia de Qwen4-35B-A3B en llama.cpp mediante decodificación especulativa. No es un modelo completo: es una capa auxiliar que propone varios tokens por paso y que el modelo principal valida, de modo que no altera la calidad de las respuestas y solo sacrifica velocidad cuando una propuesta es incorrecta.

Su relevancia radica en el ahorro de memoria: al ser el fichero MTP más pequeño de los comparados (1,04 GB, cuantización IQ4_XS), deja más VRAM libre para la caché de expertos del modelo MoE principal. En una RTX 4080 SUPER de 16 GB alcanza 167,9 tok/s en código y 107,3 tok/s en chat con contexto de 16K, frente a los 86,7 tok/s sin MTP, y supera en un 8-9% a los ficheros MTP separados de Unsloth (Q8_0 de 2,01 GB y Q4_K de 1,58 GB).

El modelo base Qwen4-35B-A3B es un MoE de 35B parámetros totales con 3B activos. La ficha se centra en el componente MTP y en su integración con llama.cpp; los datos de arquitectura del modelo base no detallan más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Capa de predicción multi-token (MTP) para decodificación especulativa sobre un modelo base MoE (Qwen4-35B-A3B) |
| Parametros totales | No disponible para el fichero MTP; el modelo base se denomina 35B-A3B (35B totales, 3B activos) |
| Parametros activos | 3B (modelo base, según nomenclatura A3B) |
| Longitud de contexto | No disponible en la model card; los benchmarks se ejecutaron con 16K y hay una prueba con 55K |
| Tipos de cuantizacion | IQ4_XS para el fichero MTP (1,04 GB); el modelo base se probó en UD-Q4_K_M (35 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El fichero Vikram-MTP implementa una capa de predicción multi-token (MTP) que actúa como modelo borrador en un esquema de decodificación especulativa. En cada paso, la capa MTP propone hasta N tokens candidatos (configurable con `--spec-draft-n-max`, valor recomendado 4, o 2 en sesiones largas) y el modelo principal Qwen4-35B-A3B verifica cada propuesta, descartando las incorrectas. El modelo base es un Mixture of Experts con 35B parámetros totales y 3B activos por token, lo que permite mantener el modelo completo en cuantización Q4_K_M (35 GB) descargando parte de los expertos a CPU y caché.

La model card no detalla el proceso de entrenamiento del fichero MTP (número de tokens, composición del dataset, RLHF/DPO) ni innovaciones adicionales más allá de la propia decodificación especulativa. Sí se indica que el fichero MTP debe usarse junto con el GGUF principal de unsloth/Qwen4-35B-A3B-GGUF y que se probó con llama.cpp build b13043. La capa MTP es la misma que la incorporada en el modelo base; la diferencia es el tamaño y la cuantización del fichero.

## Capacidades

- Generación de texto y conversación multi-turno mediante llama-server y llama-cli.
- Aceleración de inferencia por decodificación especulativa con hasta 4 tokens propuestos por paso.
- Compatibilidad con servidor OpenAI-compatible (`/v1`), integrable en clientes como OpenCode.
- Soporte de tool calling y flujos de agente a través del modelo base (no del fichero MTP).
- Razonamiento y generación de código (el rendimiento se midió en tareas de código y chat).
- Capacidades multilingües limitadas al inglés según la model card.
- No altera la calidad de las respuestas: el modelo principal valida cada token propuesto.

## Casos de uso

- **Generación de código local en una GPU de 16 GB**: con UD-Q4_K_M y Vikram-MTP se alcanzan 155-175 tok/s en código, adecuado para autocompletado y asistencia de programación en un equipo de escritorio con RTX 4080.
- **Asistente de chat en local con contexto de 16K**: el modelo mantiene unas 95-107 tok/s en conversación, suficiente para sesiones interactivas sin latencia perceptible elevada.
- **Integración en flujos de CI/CD con servidor OpenAI-compatible**: se puede desplegar llama-server en el puerto 8097 y conectar herramientas que consuman la API `/v1` para revisiones o generación de código en pipelines.
- **Sesiones largas de programación**: con `--spec-draft-n-max 2` y 55K tokens de contexto se obtienen 81 tok/s, útil para refactorizaciones o análisis de repositorios extensos.
- **Prototipado de agentes con tool calling**: el modelo base soporta function calling y el fichero MTP acelera la generación de cadenas de razonamiento y llamadas a herramientas en loop multi-paso.
- **Evaluación comparativa de esquemas de decodificación especulativa**: el repositorio de GitHub incluye resultados y scripts para reproducir los benchmarks en RTX 4080 SUPER, útil para investigadores que comparan MTP integrado frente a ficheros externos.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en una RTX 4080 SUPER 16 GB, Core Ultra 7 265KF, 32 GB DDR5-4800, Windows 11, llama.cpp b13043; mediana de 5 ejecuciones, 1.000 tokens, 4 tokens de borrador, contexto de 16K:

| Fuente MTP | Caché de expertos | Código (tok/s) | Chat (tok/s) | Aciertos código / chat | VRAM |
|---|---|---|---|---|---|
| Sin MTP | 6,5 GB | 86,7 | 88,2 | – | 15,0 GB |
| Integrado en UD-Q4_K_M (actualizado 7 dic) | 6,0 GB | 164,7 | 104,5 | 84% / 38% | 15,2 GB |
| Unsloth Q8_0 (2,01 GB) | 4,5 GB | 152,6 | 97,6 | 84% / 39% | 15,1 GB |
| Unsloth Q4_K (1,58 GB) | 5,0 GB | 155,3 | 98,5 | 81% / 38% | 15,1 GB |
| Vikram-MTP (1,04 GB) | 5,5 GB | 167,9 | 107,3 | 81% / 38% | 15,3 GB |

Además, la model card indica 175,9 tok/s como máximo con el grabador de pantalla desactivado y 170,5 tok/s filmado, y 155 tok/s con la configuración considerada segura.

## Requisitos de hardware

- **VRAM**: los pruebas se hicieron con un fichero MTP de 1,04 GB y el modelo base UD-Q4_K_M (35 GB) con caché de expertos de 4,5-6,5 GB, ocupando entre 15,0 y 15,3 GB de VRAM en total en una GPU de 16 GB.
- **GPU recomendadas**: RTX 4080 SUPER 16 GB para la configuración probada; el fichero está etiquetado para 16 GB de VRAM. GPU de mayor VRAM permitirían caché de expertos más grande, aunque no se han publicado pruebas.
- **Consumer GPU**: sí, cabe en una RTX 4080 SUPER 16 GB con cuantización UD-Q4_K_M del modelo base; el autor no ha publicado pruebas en otras GPUs.
- **Opciones de despliegue**: llama.cpp (llama-server y llama-cli), probado en build b13043. No se mencionan vLLM, Ollama ni TGI.
- **Latencia y throughput**: hasta 175,9 tok/s en código y 95-107 tok/s en chat en la configuración de referencia; con 55K de contexto, 81 tok/s con 2 tokens de borrador y 70 tok/s con 4.
- **Ajuste de memoria**: el autor advierte de que si la velocidad cae a 70 tok/s o menos, la VRAM está llena y debe reducirse `--moe-cache-mib` en pasos de 512. Valores de 5632 dieron 162-176 tok/s; 6144 dio 70 en una prueba y 155 en otra.

## Comparativa con modelos similares

| Modelo o fichero | Tamaño | Uso | Código (tok/s) | Chat (tok/s) | Licencia |
|---|---|---|---|---|---|
| Vikram-MTP (IQ4_XS) | 1,04 GB | Fichero MTP para Qwen4-35B-A3B | 167,9 | 107,3 | Apache 2.0 |
| MTP integrado en UD-Q4_K_M (7 dic) | incluido en el modelo | Fichero MTP integrado | 164,7 | 104,5 | Apache 2.0 |
| Unsloth Q8_0 MTP | 2,01 GB | Fichero MTP para Qwen4-35B-A3B | 152,6 | 97,6 | Apache 2.0 (heredada del modelo base) |
| Unsloth Q4_K MTP | 1,58 GB | Fichero MTP para Qwen4-35B-A3B | 155,3 | 98,5 | Apache 2.0 (heredada del modelo base) |
| Sin MTP | – | Inferencia estándar | 86,7 | 88,2 | Apache 2.0 |

No hay comparativas con modelos MTP de otras familias en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargarse junto con un GGUF de Qwen4-35B-A3B; no funciona solo.
- Solo se ha probado con la cuantización UD-Q4_K_M del modelo base; el autor indica que debería funcionar con otras, pero no lo ha verificado.
- La decodificación especulativa no cambia la calidad y un borrador incorrecto solo penaliza la velocidad; aun así, el rendimiento depende de la tasa de aciertos (81% en código, 38% en chat).
- Si se descargó el modelo base después del 7 de diciembre de 2026, ya incorpora un MTP integrado igual de rápido y este fichero no es necesario; en descargas antiguas, el MTP integrado era mucho más lento (107 tok/s el 13 de diciembre).
- Sensible a la VRAM disponible: si la GPU se queda sin memoria, el rendimiento puede caer a 70 tok/s o menos; hay que ajustar `--moe-cache-mib` manualmente.
- Idioma soportado únicamente inglés según la model card; la calidad en otros idiomas no está garantizada.
- Licencia Apache 2.0, la misma que el modelo original; no se reportan restricciones adicionales de uso comercial.
- No se han publicado datos de sesgos ni de tasas de alucinación específicos para este fichero; al ser una capa MTP, hereda las del modelo base Qwen4-35B-A3B.

## Enlaces

- Hugging Face: https://huggingface.co/bikramjitsarkar/Qwen4-35B-A3B-Vikram-MTP-16GB-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF del modelo base (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio de resultados y scripts: https://github.com/VikramjitSarkar/vikram-mtp
- Canal de YouTube del autor: https://youtube.com/@IamVikramjit
- Perfil de X: https://x.com/VikramjitSarkar
- Discord: https://discord.gg/C2HHMeweh9
- Buy Me a Coffee: https://buymeacoffee.com/vikramjit
- Script de actualización MTP de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/MTP
