# CBNCBN/DeepSeek-V4.1-Flash-1214-oQ2.5h-lessthink-lora

## Resumen

DeepSeek-V4.1-Flash-1214-oQ2.5h-lessthink-lora es un adaptador LoRA de rango 1 (146 MB) publicado por CBNCBN que aplica una edicion de pesos sobre la cuantizacion oQh v2 (trellis) del modelo DeepSeek-V4.1-Flash, alojada en el repositorio `Jundot/DeepSeek-V4.1-Flash-1214-oQ2.5h-ngram-mtp`. El objetivo no es mejorar la precision del modelo base, sino reducir el "sobrepensamiento" (overthinking): elimina una direccion concreta del espacio de activaciones residuales que corresponde al patron de "espera, dejame comprobarlo otra vez", de modo que el modelo mantiene su rendimiento con menos tokens de salida.

La relevancia practica esta en que demuestra una tecnica de edicion de pesos compatible con cuantizaciones trellis, donde no se pueden ajustar pesos individualmente: como la edicion es exactamente de rango 1, se puede representar como un LoRA con A = rᵀW y B = −r, aplicado sobre `attn.wo_b`, `ffn.shared_experts.w2` y los `w2` de los 384 expertos enrutados en 40 capas. El adaptador no funciona en oMLX estandar todavia: requiere el PR abierto jundot/omlx#6510 y, ademas, un paso de "bake" que modifica tres tensores que un LoRA no alcanza (el embedding de tokens y dos proyecciones de valor de Engram).

El modelo esta pensado para ejecucion local en Apple Silicon mediante MLX/oMLX, con el modelo base cuantizado a oQ2.5h. La licencia del adaptador es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 1) sobre modelo base transformer MoE DeepSeek-V4.1-Flash (etiqueta `deepseek_v41`) |
| Parametros totales | Adaptador: 146 MB (rango 1, 120 proyecciones); modelo base: no disponible |
| Parametros activos | No disponible (el modelo base es MoE con 384 expertos enrutados por capa en 40 capas, segun la model card) |
| Longitud de contexto | No disponible (la model card menciona evaluacion con prompts de hasta 26K tokens) |
| Tipos de cuantizacion | Modelo base en oQ2.5h (trellis, oQh v2); adaptador en safetensors sin cuantizar |
| Idiomas soportados | No disponibles (benchmarks ejecutados solo en ingles) |
| Licencia | MIT (adaptador); modelo base MIT (DeepSeek); parches Apache-2.0 (oMLX) |
| Formato de pesos | safetensors (PEFT `adapter_model.safetensors` + `adapter_config.json`), `direction_r.npy`, scripts `bake.py` y `build_adapter.py` |

## Arquitectura y entrenamiento

El adaptador no es un modelo entrenado con datos, sino una edicion de pesos derivada del metodo SEAL (Chen et al., 2025). Se identifica una direccion `r` en el espacio residual que representa el comportamiento de doble comprobacion excesiva y se proyecta fuera de todas las matrices que escriben en el flujo residual mediante W ← W − r rᵀ W. Como las cuantizaciones trellis no permiten modificar pesos individuales, la edicion se expresa como un LoRA de rango 1 con A = rᵀW y B = −r, que se coloca junto a los codigos trellis.

Cubre `attn.wo_b`, `ffn.shared_experts.w2` y los `w2` de los 384 expertos enrutados en las 40 capas del modelo base. Las capas MTP (multi-token prediction) no se editan. Tres tensores que un LoRA no puede alcanzar (el embedding de tokens y dos proyecciones de valor de Engram) se modifican mediante el script `bake.py`, que genera una nueva carpeta de modelo clonando los shards sin cambios en APFS (unos 5 GB de disco adicional). La model card indica que la direccion `r` se reduce del 1–5 % tipico de cada salida a como maximo el 0,06 %, con el resto de valores coincidiendo hasta el redondeo bf16, verificado en las 40 capas y en los caminos de decode, verify y prefill.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" con presupuesto de tokens configurable (evaluado con presupuesto de 16K y razonamiento alto).
- Reduccion del sobrepensamiento: mantiene la precision del modelo base con menos tokens de salida.
- Codigo: evaluado con LiveCodeBench v6 en su subconjunto hard.
- Matematicas: evaluado con AIME 2025 y 2026.
- Conocimiento cientifico: evaluado con GPQA-Diamond.
- Tool calling / function calling: evaluado con BFCL (30 casos).
- Soporte de MTP (multi-token prediction) heredado del modelo base.
- Capacidades multilingues: no disponibles (solo se han publicado mediciones en ingles).
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Razonamiento local en Apple Silicon con menos coste de tokens: el adaptador reduce entre un 18 % y un 42 % los tokens de salida en tareas de razonamiento y conocimiento, lo que abarata y acelera la inferencia en equipos con memoria unificada (probado en un M5 Ultra de 256 GB).
- Agentes con tool calling: el modelo mantiene el rendimiento en BFCL (26 frente a 27 sobre 30) con menos tokens, lo que reduce la latencia y el coste en bucles de varios pasos donde el modelo tiende a re-verificar sus propias llamadas.
- Generacion de codigo asistida: en LiveCodeBench v6 hard mantiene 32 frente a 33 con un 20 % menos de tokens, adecuado para asistentes de programacion locales donde el presupuesto de contexto y tiempo es limitado.
- Evaluacion de tecnicas de edicion de pesos: el repositorio incluye `direction_r.npy`, `bake.py` y `build_adapter.py` (que reconstruye el adaptador bit a bit), lo que lo convierte en una referencia reproducible para investigar edicion de comportamiento en modelos cuantizados con trellis.
- Despliegue en oMLX con cuantizacion oQh v2: para usuarios que ya ejecutan el modelo base `Jundot/DeepSeek-V4.1-Flash-1214-oQ2.5h-ngram-mtp` en oMLX y quieren aplicar la edicion sin duplicar los 422 GB del checkpoint.
- Investigacion sobre sobrepensamiento en modelos de razonamiento: permite comparar el mismo checkpoint con y sin la direccion `r` eliminada, con presupuesto de thinking fijo (16K) y MTP activado.

## Benchmarks y rendimiento

Resultados publicados en la model card (una ejecucion por modelo, razonamiento alto, presupuesto de thinking 16K, MTP activado, T 1.0 / top_p 1.0; solo en ingles):

| Benchmark | oQ2.5h | + este adaptador | Variacion de tokens de salida |
|---|---|---|---|
| AIME 2025 + 2026 (60) | 59 | 59 | −18 % |
| GPQA-Diamond (198) | 180 | 183 | −42 % |
| LiveCodeBench v6, hard (40) | 33 | 32 | −20 % |
| BFCL (30) | 26 | 27 | No disponible |

La model card advierte que las diferencias de puntuacion son ruido entre ejecuciones y que la afirmacion es "misma precision con menos tokens, no un modelo mas inteligente". En LiveCodeBench, el checker original de upstream falla en algunos programas correctos que usan `sys.stdin.buffer.readline()` y `sys.stdout.buffer`; ambas columnas usan un checker con solo ese fallo corregido. Con el checker original las puntuaciones son 32 y 29.

Rendimiento en un M5 Ultra de 256 GB: 62 frente a 65 tok/s en prompts cortos y 71 frente a 69 tok/s a 26K tokens. El consumo de memoria es el mismo que el de la cuantizacion base.

## Requisitos de hardware

- VRAM/memoria: el adaptador ocupa 146 MB; el modelo base oQ2.5h requiere el mismo consumo de memoria que la cuantizacion base (no se publica la cifra exacta). El paso de `bake.py` necesita unos 5 GB de disco adicional en APFS.
- Hardware recomendado: Apple Silicon con MLX/oMLX; la model card reporta mediciones en un M5 Ultra de 256 GB.
- GPU consumer: no disponible para CUDA; el adaptador esta en formato MLX y no se ha probado en GPUs NVIDIA.
- Opciones de despliegue: oMLX (requiere el PR jundot/omlx#6510, aun en borrador, con parches para oMLX 0.8.6 a 0.8.8 en `patches/`); no se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 62–65 tok/s en prompts cortos y 69–71 tok/s a 26K tokens en M5 Ultra 256 GB.
- Estado de validacion: benchmarks ejecutados en oMLX main `b7997456` (2026-12-18) con el parche 0.8.6–0.8.7. El parche 0.8.8 pasa las mismas comprobaciones de pesos en 8 capas y los tests propios de oMLX de LoRA/oQh/V4.1 salvo uno que tambien falla en 0.8.8 sin parchear en su entorno; no han servido el modelo completo en 0.8.8.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este adaptador (lessthink-lora) | LoRA rango 1 sobre oQ2.5h | 146 MB de adaptador | No disponible | Misma precision que base, −18 % a −42 % tokens | MIT | Hugging Face, requiere parche de oMLX |
| oQ2.5h base (`Jundot/DeepSeek-V4.1-Flash-1214-oQ2.5h-ngram-mtp`) | Cuantizacion trellis del modelo | No disponible | No disponible | Referencia de la tabla anterior | MIT (base DeepSeek) | Hugging Face |
| oQ2.5e + lessthink (`CBNCBN/DeepSeek-V4.1-Flash-1214-oQ2.5e-mtp-lessthink`) | Edicion equivalente sobre la cuantizacion oQ2.5e | No disponible | No disponible | No publicado en esta ficha | MIT | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No funciona en oMLX estandar: requiere el PR jundot/omlx#6510 (borrador abierto) y aplicar un parche manual sobre una copia de la aplicacion. Si no se esta dispuesto a parchear, hay que esperar a que se fusione el PR.
- Requiere ejecutar `bake.py` para modificar tres tensores (embedding de tokens y dos proyecciones de valor de Engram); no basta con cargar el LoRA.
- El nombre de la carpeta generada debe conservar `1214`, porque oMLX lo usa para activar su correccion de prompts cortos para este checkpoint.
- Los benchmarks se han ejecutado una sola vez por modelo y solo en ingles; las diferencias de puntuacion son ruido entre ejecuciones. No hay datos multilingues.
- La edicion no toca las capas MTP; el comportamiento de estas no esta evaluado.
- El modelo base no se ha servido completo con el parche 0.8.8; solo se han verificado pesos en 8 capas y tests parciales.
- El checker de LiveCodeBench de upstream tiene un fallo conocido con `sys.stdin.buffer.readline()` y `sys.stdout.buffer`; las cifras publicadas usan un checker corregido.
- Riesgo de alucinacion, sesgos y comportamiento en dominios fuera de los benchmarks evaluados: no disponibles.
- Restricciones de licencia: el adaptador es MIT, el modelo base es MIT (DeepSeek) y los parches en `patches/` son Apache-2.0 (derivados de oMLX). El metodo SEAL se cita como referencia (Chen et al., 2025).

## Enlaces

- Hugging Face: https://huggingface.co/CBNCBN/DeepSeek-V4.1-Flash-1214-oQ2.5h-lessthink-lora
- Modelo base: https://huggingface.co/Jundot/DeepSeek-V4.1-Flash-1214-oQ2.5h-ngram-mtp
- Version previa de la edicion (oQ2.5e): https://huggingface.co/CBNCBN/DeepSeek-V4.1-Flash-1214-oQ2.5e-mtp-lessthink
- PR de oMLX para LoRA sobre DeepSeek V4.1 oQh: https://github.com/jundot/omlx/pull/6510
- Repositorio de oMLX: https://github.com/jundot/omlx
