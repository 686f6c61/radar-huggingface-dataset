# en0002/Qwen4-35B-A3B-ja-clean-GGUF

## Resumen

Qwen4-35B-A3B-ja-clean-GGUF es una cuantización en formato GGUF del modelo satost112/Qwen4-35B-A3B-ja-clean, que a su vez deriva del Qwen4-35B-A3B desarrollado por Alibaba Cloud / Qwen Team. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parámetros nominales y aproximadamente 3.000 millones de parámetros activos por token, especializado en japonés mediante un proceso de ajuste ("clean") realizado por la empresa Skill Bridge (satost112). Esta versión GGUF la publica el usuario en0002 para su uso con llama.cpp.

El interés de esta ficha radica en que permite ejecutar un modelo MoE de gran tamaño en hardware de consumo mediante cuantización Q4_K_M (36,1 GB) o Q5_K_M (41,0 GB), descargando las capas de expertos a CPU y manteniendo en GPU únicamente las partes densas. El repositorio acumula más de 20.000 descargas, lo que indica una adopción notable pese a no tener likes registrados.

La relevancia actual es doble: por un lado, ofrece una vía práctica de desplegar un MoE de 56.376 millones de parámetros reales (según safetensors) en estaciones de trabajo con 16 GB de VRAM y 32 GB de RAM; por otro, está afinado específicamente para japonés, un idioma con cobertura limitada en muchos modelos abiertos. La licencia Apache-2.0 facilita su uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun tags del modelo |
| Parametros totales | 56.376.690.560 (dato real de safetensors); denominacion comercial 35B-A3B |
| Parametros activos | Aproximadamente 3.000 millones (segun el sufijo A3B del nombre) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de llama.cpp usa -c 16384 |
| Tipos de cuantizacion | Q6_K (47,8 GiB / 51,3 GB), Q5_K_M (38,2 GiB / 41,0 GB), Q4_K_M (33,6 GiB / 36,1 GB) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts: de los 56.376 millones de parametros totales, solo unos 3.000 millones se activan por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representacion propia de un modelo mucho mayor. La variante "ja-clean" fue producida por Skill Bridge (satost112) mediante un proceso de ajuste orientado a japones que la model card no detalla; no se especifican tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

La innovacion practica de esta publicacion es la cuantizacion GGUF con soporte de offloading selectivo de expertos: el ejemplo de llama.cpp usa `-ot "blk\.(1[6-9]|2[0-9]|3[0-9])\.ffn_.*_exps\.=CPU"` para enviar a CPU las capas de expertos de los bloques 16 a 39, y `-ot ".*ngram.*=CPU"`. Esto permite mantener en GPU las partes densas y la atencion mientras los expertos residen en RAM. Ademas, la model card documenta un modo de razonamiento controlable mediante `--reasoning on/off` y `--reasoning-effort low`, con etiquetas think internas, y recomienda cache KV en q8_0 para reducir memoria.

## Capacidades

- Generacion de texto conversacional en japones, segun el tag "conversational" y el idioma declarado.
- Razonamiento con modo thinking activable y desactivable, y nivel de esfuerzo configurable (bajo en el ejemplo).
- Arquitectura MoE con activacion dispersa: capacidad de un modelo de 56.000 millones con coste de inferencia de aproximadamente 3.000 millones de parametros activos.
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que facilita su integracion en servicios tipo API.
- Ejecucion local mediante llama.cpp (version b13115 verificada por el autor de la cuantizacion).
- Soporte de cache KV cuantizada (q8_0 en K y V) para reducir huella de memoria.
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistencia conversacional en japones: el modelo esta afinado especificamente para este idioma y su naturaleza conversacional lo hace adecuado para chatbots de atencion al cliente en japones, desplegables en servidores modestos.
- Despliegue en estaciones de trabajo sin GPU de datacenter: con Q4_K_M (36,1 GB) y el esquema de offloading de expertos a CPU, se puede servir el modelo con 16 GB de VRAM y 32 GB de RAM, segun la recomendacion del autor.
- Prototipado e investigacion local: investigadores que necesiten evaluar un MoE de gran tamano en japones sin acceso a clusters pueden usar las cuantizaciones Q5_K_M o Q6_K para mayor fidelidad.
- Generacion de texto en japones con control de razonamiento: el flag `--reasoning-effort low` permite equilibrar latencia y calidad en tareas de resumen o redaccion donde no se requiere cadena de pensamiento extensa.
- Integracion en pipelines llama.cpp: al ser GGUF compatible con llama-server, encaja en arquitecturas de servicio existentes basadas en llama.cpp sin necesidad de convertir pesos.
- Experimentacion con cuantizacion y offloading: util como referencia para estudiar el rendimiento de MoE con expertos en CPU frente a GPU en distintos ratios de offload.
- Uso comercial en producto japones: la licencia Apache-2.0 permite incorporar el modelo a productos propietarios sin obligaciones de apertura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM recomendada por el autor: 16 GB; RAM recomendada: 32 GB o mas.
- Cuantizacion Q4_K_M: 33,6 GiB (36,1 GB) de pesos; Q5_K_M: 38,2 GiB (41,0 GB); Q6_K: 47,8 GiB (51,3 GB).
- GPU recomendadas: no especificadas por el autor; por el perfil de 16 GB de VRAM encajan RTX 4080, RTX 4090, RTX 5080, A4000 y A5000. Para Q6_K sin offload harian falta GPUs de 48 GB o mas (A6000, L40S, A100 80 GB).
- Cabe en GPU de consumo con offloading parcial de expertos a CPU; sin offload, Q4_K_M no cabe en GPUs de 24 GB.
- Opciones de despliegue: llama.cpp (llama-server, version b13115 verificada), y por formato GGUF es compatible con el ecosistema llama.cpp en general (Ollama, LM Studio y similares, aunque no verificados por el autor).
- Latencia y throughput: no disponibles. El ejemplo usa 8 hilos (-t 8) y contexto de 16.384 tokens, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ja-clean-GGUF (esta ficha) | 56,4 B | ~3 B | No disponible | Apache-2.0 | GGUF |
| Modelo base satost112/Qwen4-35B-A3B-ja-clean | No disponible | No disponible | No disponible | Apache-2.0 | No disponible |
| Qwen4-35B-A3B (original) | 35 B (nominal) | ~3 B | No disponible | Apache-2.0 | No disponible |

No se dispone de datos de rendimiento ni de contexto de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo esta afinado exclusivamente para japones; su rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- No se publican benchmarks, por lo que la calidad real del ajuste "ja-clean" no puede verificarse con datos objetivos.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluaciones de fidelidad en la informacion disponible.
- La model card no detalla el proceso de entrenamiento ni los datos usados, lo que impide evaluar sesgos conocidos.
- El offloading de expertos a CPU reduce velocidad de inferencia de forma significativa; el throughput no esta medido.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo original; para produccion sensible conviene evaluar Q5_K_M o Q6_K.
- Aunque la licencia es Apache-2.0, el autor remite a los ficheros LICENSE y NOTICE del repositorio, que deben revisarse antes de uso comercial.
- El repositorio tiene 0 likes pese a mas de 20.000 descargas, lo que sugiere que la validacion por la comunidad es limitada.
- Solo se ha verificado el funcionamiento con llama.cpp b13115; otras versiones o backends pueden presentar incompatibilidades.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/en0002/Qwen4-35B-A3B-ja-clean-GGUF
- Modelo base (ajuste japones): https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
