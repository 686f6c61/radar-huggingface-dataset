# bikramjitsarkar/Qwen4-35B-A3B-Vikram-MTP-16GB-GGUF

## Resumen

Vikram-MTP es un archivo GGUF de 1,04 GB que contiene la capa de prediccion multi-token (MTP, *multi-token prediction*) extraida de Qwen4-35B-A3B, pensada para actuar como modelo borrador en decodificacion especulativa con llama.cpp. No es un modelo completo: se carga junto al GGUF principal de Qwen4-35B-A3B y el modelo grande valida cada token propuesto, de modo que no altera la calidad de las respuestas y solo acelera la generacion.

Lo publica el desarrollador independiente Vikramjit Sarkar (bikramjitsarkar en Hugging Face) y su interes practico es que, al ser el archivo MTP mas pequeno de los comparados (1,04 GB en IQ4_XS frente a 1,58-2,01 GB de las alternativas de Unsloth), libera VRAM para una cache de expertos mayor en GPUs de 16 GB. En sus pruebas sobre una RTX 4080 SUPER 16 GB con Qwen4-35B-A3B en UD-Q4_K_M, pasa de 86,7 a 167,9 tokens/s en generacion de codigo (hasta 175,9 con grabacion desactivada) y de 88,2 a 107,3 tokens/s en conversacion.

El modelo subyacente, Qwen4-35B-A3B, es un transformer MoE de Qwen con 35B parametros totales y 3B activos, con licencia Apache 2.0 y etiqueta de idioma ingles. La relevancia actual es que permite ejecutar un modelo de 35B a velocidad interactiva en una GPU de consumo de 16 GB usando llama.cpp estandar, sin frameworks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Capa MTP (prediccion multi-token) para transformer MoE; se usa como modelo borrador en decodificacion especulativa |
| Parametros totales | No disponible (archivo de 1,04 GB; el modelo base es Qwen4-35B-A3B, 35B totales) |
| Parametros activos | No disponible para el borrador; 3B en el modelo base |
| Longitud de contexto | Hasta 55K tokens probados en las pruebas del autor; el ejemplo de arranque usa 16384 |
| Tipos de cuantizacion | IQ4_XS (archivo del borrador); el modelo principal se probo en UD-Q4_K_M y el autor indica compatibilidad teórica con otros quants |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, probado con build b13043) |
| Tamano de archivo | 1,04 GB (`Vikram-MTP.gguf`) |
| Modelo base | Qwen/Qwen4-35B-A3B (via unsloth/Qwen4-35B-A3B-GGUF) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El archivo corresponde a la capa MTP del modelo Qwen4-35B-A3B, es decir, un cabezal de prediccion multi-token que propone varios tokens futuros por paso. En llama.cpp se activa con `--spec-type draft-mtp --spec-draft-n-max 4` (o 2 en sesiones largas de codigo) y se carga con `-md Vikram-MTP.gguf`. La decodificacion especulativa funciona verificando las propuestas con el modelo principal: los tokens incorrectos se descartan y solo penalizan la velocidad, no la fidelidad. La model card reporta tasas de aceptacion de conjeturas del 81 % en codigo y del 38 % en chat, con 4 tokens borrador y contexto de 16K.

No hay informacion disponible sobre los datos de entrenamiento del modelo base ni del cabezal MTP (numero de tokens, composicion del dataset, RLHF/DPO). El autor indica que el archivo usa la misma capa MTP que el modelo original, reempaquetada y cuantizada a IQ4_XS, y que no ha sido entrenado ni ajustado por el. La configuracion de ejemplo combina el MTP con parametros de llama.cpp para offload parcial de expertos (`--n-cpu-moe 32`), cache de expertos en VRAM (`--moe-cache-mib`) y atencion flash con cache KV cuantizada (`-ctk q8_0 -ctv q8_0 -fa on`).

## Capacidades

- Generacion de texto y conversacion multirropo en ingles con el modelo base Qwen4-35B-A3B.
- Generacion de codigo acelerada: el autor reporta 155-175 tokens/s en pruebas de codigo.
- Aceleracion de inferencia mediante decodificacion especulativa en llama.cpp (draft MTP).
- Compatibilidad con servidor OpenAI-compatible (`llama-server`, endpoint `/v1`) para integrarse en clientes como OpenCode.
- Chat asistido con tasas de aceptacion menores (38 %) pero aun asi con ganancia frente a no usar MTP (107,3 frente a 88,2 tokens/s).
- Escritura de codigo asistido y ejecucion en local sin dependencia de la nube.
- No se documentan capacidades de tool calling, agentes, vision ni audio especificas de este archivo.

## Casos de uso

- Autocompletado de codigo en local: usar `llama-server` con `--spec-type draft-mtp` y 4 tokens borrador para obtener 155-175 tokens/s en una RTX 4080 SUPER 16 GB, suficiente para completar lineas en menos de un segundo.
- Sesiones largas de programacion asistida: con `--spec-draft-n-max 2` y contexto de 55K el autor medira 81 tokens/s frente a 70 con 4 conjeturas, adecuado para repositorios medianos y agentes que mantienen contexto extenso.
- Chatbot local de proposito general en ingles: con 107,3 tokens/s y 16K de contexto en el arranque recomendado, sirve para atencion a usuarios o asistencia interna sin salida a Internet.
- Integracion en pipelines de CI/CD para revision de diffs y generacion de tests: al exponer una API compatible con OpenAI en `http://127.0.0.1:8097/v1`, se conecta a clientes existentes sin cambios en el codigo.
- Prototipado de agentes y flujos multi-paso en una sola GPU consumer: el MoE de 3B activos reduce el coste por token y el MTP reduce la latencia, lo que hace viable la iteracion rapida.
- Evaluacion de despliegues en estaciones de trabajo con 16 GB de VRAM: el archivo de 1,04 GB deja hasta 5,5 GB de cache de expertos frente a 4,5-5,0 GB de las alternativas, y sirve como benchmark reproducible con el script publicado en GitHub.

## Benchmarks y rendimiento

Pruebas del autor sobre RTX 4080 SUPER 16 GB, Core Ultra 7 265KF, 32 GB DDR5-4800, Windows 11, llama.cpp b13043. Mediana de 5 ejecuciones, 1000 tokens, 4 tokens borrador, contexto de 16K, actualizado el 21 de diciembre de 2026.

| Fuente MTP | Cache de expertos | Codigo (tok/s) | Chat (tok/s) | Aceptacion codigo/chat | VRAM |
|---|---|---|---|---|---|
| Sin MTP | 6,5 GB | 86,7 | 88,2 | - | 15,0 GB |
| MTP integrado en UD-Q4_K_M (actualizado 7 dic) | 6,0 GB | 164,7 | 104,5 | 84 % / 38 % | 15,2 GB |
| Unsloth Q8_0 (2,01 GB) | 4,5 GB | 152,6 | 97,6 | 84 % / 39 % | 15,1 GB |
| Unsloth Q4_K (1,58 GB) | 5,0 GB | 155,3 | 98,5 | 81 % / 38 % | 15,1 GB |
| Vikram-MTP (1,04 GB) | 5,5 GB | 167,9 | 107,3 | 81 % / 38 % | 15,3 GB |

Conclusiones del autor: Vikram-MTP y el MTP integrado actualizado rinden de forma equivalente (2-3 % de diferencia, dentro de la variacion entre ejecuciones), y Vikram-MTP es entre un 8 y un 9 % mas rapido que los archivos MTP separados de Unsloth porque su menor tamano permite una cache de expertos mayor. Con el contexto en 55K, 2 conjeturas dieron 81 tokens/s y 4 conjeturas 70 tokens/s. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 15,3 GB en la configuracion medida por el autor con UD-Q4_K_M (35 GB de pesos en disco), 16K de contexto y `--moe-cache-mib 5632`; no cabe en GPUs de 12 GB sin reducir cache de expertos o contexto.
- GPUs recomendadas: RTX 4080 SUPER 16 GB (probada por el autor) y, en general, cualquier GPU de 16 GB o mas; el arranque usa `--n-cpu-moe 32`, que descarga parte de los expertos a CPU, por lo que se recomienda RAM de sistema abundante (32 GB en el equipo de prueba).
- Cabida en GPU consumer: si, en modelos de 16 GB como RTX 4080, 4080 SUPER, 4090/5090 (estas ultimas con margen amplio). No cabe en GPUs de 8-12 GB con esta configuracion.
- Opciones de despliegue: llama.cpp (`llama-server` y `llama-cli`, build b13043); servidor compatible con OpenAI en `/v1`; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 155 tok/s con la configuracion segura, 170,5 grabado en video y 175,9 con grabacion desactivada en codigo; 95-107 tok/s en chat; 81 tok/s con contexto de 55K y 2 conjeturas.
- Ajustes de memoria: si la velocidad cae a 70 tok/s o menos, el autor indica bajar `--moe-cache-mib` de 512 en 512; 5632 dio 162-176 y 6144 dio 70 en una prueba y 155 en otra.

## Comparativa con modelos similares

| Opcion | Tamano del archivo MTP | Cache de expertos en 16 GB | Codigo (tok/s) | Chat (tok/s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Vikram-MTP | 1,04 GB (IQ4_XS) | 5,5 GB | 167,9 | 107,3 | Apache 2.0 | Hugging Face |
| Unsloth Q4_K | 1,58 GB | 5,0 GB | 155,3 | 98,5 | Apache 2.0 (heredada) | Hugging Face |
| Unsloth Q8_0 | 2,01 GB | 4,5 GB | 152,6 | 97,6 | Apache 2.0 (heredada) | Hugging Face |
| MTP integrado en UD-Q4_K_M (desde 7 dic 2026) | Sin archivo extra | 6,0 GB | 164,7 | 104,5 | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base; no hay informacion disponible sobre modelos borrador alternativos de otras familias para Qwen4-35B-A3B.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el GGUF principal de Qwen4-35B-A3B no genera texto; se carga con `-md Vikram-MTP.gguf`.
- Idiomas: solo ingles segun la model card; no hay garantia de rendimiento en castellano.
- Solo se ha probado con el quant UD-Q4_K_M de unsloth/Qwen4-35B-A3B-GGUF y la arquitectura de llama.cpp build b13043; el autor indica que deberia funcionar con otros quants, pero no esta verificado.
- Riesgo de alucinacion: el MTP no introduce errores, pero los hereda del modelo base; la calidad de las respuestas no debe evaluarse a partir de este archivo.
- Consumo de VRAM muy ajustado: 15,3 GB en una tarjeta de 16 GB; cualquier proceso extra puede degradar la velocidad hasta 70 tok/s o provocar caidas de memoria.
- Las cifras de rendimiento dependen del contexto (55K reduce la velocidad de 81 a 70 tok/s con 2 y 4 conjeturas respectivamente), del cierre de otras aplicaciones y de un calentamiento inicial.
- Licencia Apache 2.0 permisiva para uso comercial, heredada del modelo base; no se han documentado restricciones adicionales por parte del autor.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Sin datos sobre rendimiento en tareas de razonamiento o matematicas, ni sobre compatibilidad con tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/bikramjitsarkar/Qwen4-35B-A3B-Vikram-MTP-16GB-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Script de actualizacion MTP de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/MTP
- GitHub con resultados y scripts: https://github.com/VikramjitSarkar/vikram-mtp
- YouTube del autor: https://youtube.com/@IamVikramjit
- X del autor: https://x.com/VikramjitSarkar
- Discord del autor: https://discord.gg/C2HHMeweh9
- Discusiones del modelo: https://huggingface.co/bikramjitsarkar/Qwen4-35B-A3B-Vikram-MTP-16GB-GGUF/discussions
