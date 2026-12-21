# Atlas3D/Qwen3.8-27B-atlas-17g-ingine

## Resumen

Qwen3.8-27B-atlas-17g-ingine es un checkpoint cuantizado de Qwen3.8-27B (27.000 millones de parametros, familia Qwen3.5/Qwen3.8, arquitectura transformer densa) publicado por Atlas3D para su motor de inferencia propio, `atlas-ingine`. Se trata de una cuantizacion elastica mixta derivada del checkpoint NVFP4 de NVIDIA (`nvidia/Qwen3.8-27B-NVFP4`), no de los pesos BF16 originales, y esta empaquetada en cuatro shards safetensors que suman 16,45 GB (15,32 GiB en disco).

El objetivo declarado es servir el modelo en una GPU NVIDIA de 24 GB manteniendo la atencion en FP8 en las 64 capas, con las cuatro capas MLP de frontera y las proyecciones de embedding y salida en NVFP4 y las 56 capas MLP centrales en ATLAS3 (3,5 bits por peso). El autor reporta 15,33 GiB de pesos cargados y 15,97 GiB de pico a 4K de contexto en una Tesla V100-PCIE-32GB, lo que supone unos 3,45 GiB menos que la linea base NVFP4 (19,42 GiB).

Su relevancia es acotada pero practica: es una opcion de despliegue local en GPUs de 24 GB con una precision de atencion superior a la habitual en cuantizaciones agresivas, a costa de depender de un runtime no estandar (`atlas-ingine`) y de una verificacion experimental limitada. El repositorio tiene 300 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5/Qwen3.8), derivado de Qwen/Qwen3.8-27B; 64 capas |
| Parametros totales | 27B (segun denominacion del modelo base; recuento no verificado) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens configurados; solo medido a 4K |
| Tipos de cuantizacion | Cuantizacion elastica mixta: atencion FP8 (64 capas), MLP de frontera (4) NVFP4, MLP central (56) ATLAS3 (3,5 b/w), embed_tokens y lm_head NVFP4 (grupo 16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, 16.451.453.828 bytes; 16,45 GB decimales / 15,32 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de Qwen (familia Qwen3.5/Qwen3.8) con 64 capas y una ventana de contexto configurada de 262.144 tokens. No se ha publicado informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF/DPO en la informacion disponible; el checkpoint hereda las caracteristicas del modelo base de Qwen sin cambios de arquitectura.

La innovacion tecnica reside en la cuantizacion, no en el entrenamiento. Atlas3D aplico `tools/quantize_elastic_qwen38.py` sobre el checkpoint NVFP4 de NVIDIA para producir una asignacion de precision por bloques: atencion en FP8 en todas las capas, MLP de las cuatro primeras y cuatro ultimas capas en NVFP4, y MLP de las 56 capas centrales en el formato propietario ATLAS3 a 3,5 bits por peso. El checkpoint es solo texto: los tensores de vision y de prediccion multi-token (`mtp`) se excluyeron de los shards, aunque `config.json` conserva los campos heredados de vision y MTP. La configuracion de precision esta en `hf_quant_config.json` y la lista de tensores en `model.safetensors.index.json`.

## Capacidades

- Generacion de texto conversacional en modo solo texto (pipeline `text-generation`, tags `conversational`).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3.8-27B, sin evaluacion especifica publicada para este checkpoint cuantizado.
- Soporte multilingue: no disponible en la informacion proporcionada (el campo de idiomas del repositorio figura como no disponible).
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision: no soportada en este checkpoint; los tensores visuales se omitieron explicitamente de los shards.
- Prediccion multi-token (MTP): no incluida en los pesos empaquetados.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en GPU de 24 GB: el caso principal del checkpoint. Permite servir un modelo de 27B en una unica GPU de consumo o profesional de 24 GB (RTX 3090/4090, RTX PRO 6000) con atencion en FP8, usando `ingine-serve` con `--max-ctx 4096` como punto de partida medido.
- Sustitucion de la linea base NVFP4 en hardware con poca VRAM: en una V100 de 32 GB el autor reporta 3,45 GiB menos de pico a 4K de contexto respecto a `nvidia/Qwen3.8-27B-NVFP4`, lo que libera margen para cache KV o lotes mayores.
- Servicio de chat compatible con OpenAI: `ingine-serve` expone un endpoint OpenAI-compatible en `127.0.0.1:8003`, lo que permite integrarlo en clientes existentes sin adaptar la capa de aplicacion.
- Entornos con requisitos de verificacion de integridad: el motor `atlas-ingine` incluye comprobaciones `PinnedVerified` sobre config, tokenizer, plantilla de chat y shards de pesos, con SHA-256 fijados en `qwen38_manifest.cpp`; util en despliegues donde se exige trazabilidad del artefacto.
- Prototipado e investigacion de cuantizacion elastica: el checkpoint sirve como referencia reproducible de asignacion mixta FP8/NVFP4/ATLAS3 por bloques para estudiar el compromiso entre precision de atencion y memoria.
- Evaluacion de motores alternativos: como caso de prueba para comparar `atlas-ingine` frente a vLLM o llama.cpp en el mismo modelo base, siempre que se disponga de conversiones compatibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de calidad reportado por el autor es una prueba de acuerdo de siguiente token: con un prompt de 139 tokens y los mismos tokens precedentes en cada paso, el checkpoint y la fuente NVFP4 de NVIDIA eligieron el mismo siguiente token en 24 de 32 posiciones (75 %). No se aportan logs brutos, comparacion con los pesos BF16 originales ni resultados de tareas de contexto largo.

## Requisitos de hardware

- VRAM para inferencia: 15,33 GiB de pesos cargados y 15,97 GiB de pico a 4K de contexto, medidos por el autor en una Tesla V100-PCIE-32GB (`sm_70`, ruta de computo FP16). El objetivo nominal es una GPU de 24 GB, pero el autor indica que ese objetivo de 24 GB no esta verificado.
- GPU recomendadas: el repositorio incluye instrucciones de compilacion para Ampere, Ada, Hopper y Blackwell (`-DCMAKE_CUDA_ARCHITECTURES="86;89;120a"`), es decir RTX 30/40/50, A100, H100 y RTX PRO 6000. Para V100 (`sm_70`) se usa el preset `legacy-fp16` con CUDA 12.9.
- GPU de consumo: cabe en tarjetas de 24 GB (RTX 3090, RTX 4090) segun el calculo de pesos, aunque no hay mediciones publicadas en esas tarjetas; el margen a 4K seria de unos 8 GB para cache KV y overhead del runtime.
- Opciones de despliegue: exclusivamente `atlas-ingine` (`ingine-serve`, `ingine-bench`) desde la rama `main` con soporte ATLAS3 y `PinnedVerified`. No se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor advierte que las mediciones carecen de una revision fijada del motor y que `--max-ctx 8192` es un ejemplo no medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision / tamano | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen3.8-27B-atlas-17g-ingine | 27B | 262.144 configurados (medido a 4K) | Mixta FP8/NVFP4/ATLAS3, 16,45 GB | Apache 2.0 | atlas-ingine |
| nvidia/Qwen3.8-27B-NVFP4 | 27B | no disponible | NVFP4, 19,42 GiB de pico a 4K en V100 | no disponible | no disponible |
| Qwen/Qwen3.8-27B (BF16) | 27B | no disponible | BF16 (referencia sin cuantizar) | no disponible | no disponible |

La comparativa se limita a los tres artefactos citados en la model card. Frente al checkpoint NVFP4 de NVIDIA, el pack de Atlas3D reduce el pico de VRAM en 3,45 GiB a 4K de contexto a cambio de una precision de atencion en FP8 y de un formato propietario (ATLAS3) en el 87,5 % de las capas MLP. No hay datos publicados que permitan comparar calidad frente a los pesos BF16 originales.

## Limitaciones y advertencias

- Verificacion experimental debil: la unica metrica de calidad es un acuerdo de 24/32 tokens frente a la fuente NVFP4, sin logs brutos, sin comparacion con BF16 y sin tareas de contexto largo.
- El objetivo de 24 GB de VRAM no esta verificado; la unica medicion reportada se hizo en una V100 de 32 GB.
- Las mediciones no fijan una revision concreta de `atlas-ingine`, por lo que la reproducibilidad depende de la rama `main` en el momento de la ejecucion.
- Dependencia de un runtime no estandar: sin soporte declarado en vLLM, llama.cpp, Ollama o TGI, el modelo no es portable a los stacks de inferencia habituales.
- Contexto real no establecido: los 262.144 tokens configurados no garantizan contexto utilizable en una GPU dada; el autor recomienda empezar en 4K y medir el pico de VRAM antes de ampliar.
- Solo texto: los tensores de vision y de prediccion multi-token se excluyeron de los shards, aunque `config.json` conserve campos de vision y MTP que pueden confundir a herramientas de carga.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada; se heredan los del modelo base Qwen3.8-27B, sin evaluacion especifica publicada para este checkpoint.
- Integridad de ficheros: `SHA256SUMS` contiene una entrada obsoleta de `README.md`; la verificacion debe omitir esa entrada y esperar 18 ficheros en estado OK.
- Licencia Apache 2.0 en el repositorio, pero sin informacion sobre los terminos del checkpoint NVFP4 de NVIDIA del que deriva.
- Adopcion muy baja (300 descargas, 1 like) y sin historial de mantenimiento mas alla de las fechas de creacion (27-11-2026) y actualizacion (20-12-2026).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Atlas3D/Qwen3.8-27B-atlas-17g-ingine
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Motor de inferencia atlas-ingine: https://github.com/Atlas3DSS/atlas-ingine
