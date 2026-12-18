# IteraCompute/Magistral-Small-2506-MXFP4

## Resumen

IteraCompute/Magistral-Small-2506-MXFP4 es una cuantizacion en punto flotante de 4 bits (OCP MXFP4) del modelo mistralai/Magistral-Small-2506, un transformer denso de 40 capas orientado a razonamiento con cadena de pensamiento, matematicas, codigo y logica multilingue. Lo desarrolla IteraCompute, un tercero que publica builds cuantizados reproducibles de modelos abiertos bajo licencia Apache-2.0. El checkpoint reduce el peso en safetensors de 43,91 GiB en BF16 a 13,50 GiB (-69,2 %), lo que permite desplegar el modelo en una unica GPU de 16-24 GB.

La cuantizacion emplea el formato OCP MXFP4 con `group_size=32` y escalas E8M0 (potencias de dos) seleccionadas mediante busqueda MSE entre tres candidatos por bloque, aplicada a 280 proyecciones lineales elegibles. Las capas sensibles se mantienen en BF16 nativo: los embeddings no atados (`embed_tokens` y `lm_head`, 131K entradas), las 81 RMSNorms y el tokenizador Tekken v7. El resultado declarado es un SQNR medio de 18,958 dB (minimo 18,01 dB) y un RMSE aproximado del 11,27 %.

Es relevante porque combina un modelo de razonamiento de 24B parametros con un formato de cuantizacion estandarizado por la Open Compute Project, compatible con kernels Marlin (Ampere/Hopper), Blackwell y AMD ROCm a traves de vLLM y `compressed-tensors`. Frente a su hermano NVFP4 (14,15 GiB, 20,453 dB), MXFP4 sacrifica algo de fidelidad de pesos a cambio de portabilidad entre fabricantes de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (MistralForCausalLM), 40 capas |
| Parametros totales | 24B (modelo base; el repo no verifica el recuento) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | OCP MXFP4 (`group_size=32`, escalas E8M0), BF16 nativo en embeddings y norms |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (4 shards, 643 tensores), libreria vLLM / `compressed-tensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 40 capas con atencion causal y tokenizador Tekken v7 (`tekken.json`), entrenado por Mistral AI con refuerzo (RL) sobre matematicas, codigo y logica multilingue, y equipado con modo de razonamiento mediante etiquetas think. El checkpoint cuantizado conserva la estructura completa del modelo original: 280 proyecciones lineales cuantizadas a MXFP4 (11,00 GiB) y 2,50 GiB de modulos en BF16/FP32 sin tocar (embeddings, `lm_head` y las 81 RMSNorms). El proceso de cuantizacion es reproducible por streaming desde el commit fijado `ad2fce5b4113139e1877dcadfd826c9262ad8e8c`, con validacion estructural (`scripts/validate_artifact.py`), `SHA256SUMS` y `quantization-run.json`.

La innovacion tecnica principal es el uso de MXFP4 con escalas E8M0 compartidas por bloques de 32 elementos, un formato abierto de la OCP que evita escalas en FP8 y facilita kernels portables. Se declara compatibilidad con Marlin (Ampere/Hopper), Blackwell y ROCm. No se dispone de datos sobre el dataset de entrenamiento del modelo base ni sobre el numero de tokens utilizados.

## Capacidades

- Generacion de texto y razonamiento multi-paso con cadena de pensamiento (etiquetas think).
- Razonamiento matematico y resolucion de problemas cuantitativos.
- Generacion y comprension de codigo.
- Logica multilingue, con soporte declarado de ingles, chino y otros idiomas.
- Capacidad de seguir instrucciones con prompt de sistema (`SYSTEM_PROMPT.txt` incluido).
- Compatible con inferencia en vLLM mediante `compressed-tensors`.
- No se declara soporte de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas paso a paso en modo thinking y devolver la solucion final, util en herramientas educativas o de validacion de ejercicios.
- Generacion de codigo en local: al caber en una GPU de 16-24 GB, permite autocompletado y generacion de funciones en estaciones de trabajo sin depender de la nube.
- Analisis de codigo y revision tecnica: con 24B parametros y modo de razonamiento, puede explicar fragmentos de codigo y proponer correcciones en pipelines de desarrollo.
- Asistente multilingue en ingles y chino: adecuado para atencion al cliente o documentacion tecnica en entornos bilingues.
- Despliegue en servidores con GPU AMD ROCm: el formato MXFP4 con kernels ROCm permite servir el modelo en infraestructura no NVIDIA.
- Prototipado de agentes de razonamiento: el modo thinking y el prompt de sistema facilitan cadenas de razonamiento en tareas de planificacion, aunque sin tool calling declarado.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de MXFP4 frente a NVFP4 o BF16 en tareas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de calidad proporcionada es la fidelidad de cuantizacion: SQNR medio de 18,958 dB, minimo de 18,01 dB y RMSE aproximado del 11,27 % en las 280 proyecciones cuantizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 13,50 GiB de pesos en MXFP4; con overhead de KV cache y activaciones, encaja en GPUs de 16-24 GB.
- GPU recomendadas: RTX 5090, RTX 4090, L4 (16-24 GB); el modelo base BF16 requiere 48 GB (L40S) o 80 GB (A100).
- Cabe en GPU consumer: si, en RTX 4090 y RTX 5090.
- Opciones de despliegue: vLLM con `compressed-tensors`; kernels Marlin para Ampere/Hopper; Blackwell; AMD ROCm.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | SQNR | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| IteraCompute/Magistral-Small-2506-MXFP4 | 24B denso | No disponible | MXFP4, 13,50 GiB | 18,958 dB | Apache-2.0 | Hugging Face |
| IteraCompute/Magistral-Small-2506-NVFP4 | 24B denso | No disponible | NVFP4, 14,15 GiB | 20,453 dB | Apache-2.0 | Hugging Face |
| mistralai/Magistral-Small-2506 (BF16) | 24B denso | No disponible | BF16, 43,91 GiB | Referencia | Apache-2.0 | Hugging Face |

MXFP4 ofrece menor tamano y mayor portabilidad entre fabricantes; NVFP4 ofrece mayor fidelidad de pesos pero esta orientado a Blackwell.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de precision (SQNR medio 18,958 dB, RMSE ~11,27 %), que puede degradar tareas sensibles de razonamiento o matematicas frente al modelo BF16.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad.
- La longitud de contexto no esta documentada en la informacion disponible.
- El soporte multilingue declarado se centra en ingles y chino; el rendimiento en castellano no esta verificado.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar los terminos del modelo base.
- El checkpoint cuantizado lo publica un tercero (IteraCompute); la calidad depende de su pipeline de cuantizacion.
- No se declara soporte de tool calling ni de vision, lo que limita su uso en pipelines de agentes con herramientas.
- El recuento de parametros del repo no esta verificado; no deben inferirse tamanos de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Magistral-Small-2506-MXFP4
- Modelo base: https://huggingface.co/mistralai/Magistral-Small-2506
- Hermano NVFP4: https://huggingface.co/IteraCompute/Magistral-Small-2506-NVFP4
- Coleccion de cuantizaciones FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
