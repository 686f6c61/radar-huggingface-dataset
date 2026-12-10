# iamVOLSHi/sane-ai-nemotron-3.5-bolt-e2b

## Resumen

SANE AI Nemotron 3.5 Bolt E2B es una reimplementación del modelo NVIDIA Nemotron 3.5 Bolt E2B (5.123 millones de pesos en BF16) sobre una arquitectura que el autor denomina "state-addressed": en lugar de almacenar cada peso de forma independiente, todos los valores se resuelven desde una tabla compartida de 16.633 valores BF16 distintos, indexados por el estado que ocupa cada neurona. El resultado es un paquete de 9,6 GB frente a los 10,25 GB del checkpoint denso original (un 6,25% menos), con logits declarados bit-idénticos en la ruta BF16 de referencia. Lo desarrolla Darren Hall (VOLSHi) bajo la etiqueta SANE AI y se publica con licencia OpenMDW 1.1.

La relevancia de esta ficha no está en el modelo base, sino en la técnica de compresión sin pérdida que propone: el autor publica una cadena de recibos (`receipts/`) con hashes SHA-256, revisión de commit y verificación adversarial para respaldar cada cifra. Es, por tanto, un artefacto interesante para quienes investigan representaciones de pesos, compresión exacta y trazabilidad de artefactos, más que un modelo nuevo de propósito general.

Conviene leerlo con cautela: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, el tamaño del repo figura como 0.0 GB (los pesos se sirven aparte), y la paridad solo se ha medido en cuatro prompts con decodificación greedy. El modo híbrido, que es el que ofrece la velocidad de decodificación cercana al original, requiere una clave de wrapper VOLSHi que no se distribuye en el paquete público.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base NVIDIA Nemotron 3.5 Bolt E2B) reempaquetado en representación state-addressed con tabla compartida de estados |
| Parametros totales | 5.123.178.979 pesos (2.011 tensores) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (representación de pesos empaquetada); no se documentan otras cuantizaciones |
| Idiomas soportados | inglés (`en`) |
| Licencia | OpenMDW 1.1 (`openmdw-1.1`) |
| Formato de pesos | `states.bin` (estados empaquetados) + `table.npy` (tabla compartida) + `manifest.json`; no usa safetensors ni GGUF |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16, revisión a72c56a |
| Tamano almacenado | 9.605.993.972 bytes (9,6 GB) frente a 10.246.357.958 bytes del denso BF16 |
| Memoria residente (modo hybrid) | 16.932.374.528 bytes (16,9 GB) |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

No hay entrenamiento nuevo: el paquete es una transformación de representación del checkpoint NVIDIA Nemotron 3.5 Bolt E2B. La innovación consiste en sustituir el almacenamiento denso de los 5.123 millones de pesos por un esquema en el que cada valor se resuelve desde una tabla compartida de 16.633 valores BF16 distintos, indexada por el estado que mantiene cada neurona. El paquete incluye `manifest.json` con forma, offset, número de bytes y SHA-256 por tensor, además de la procedencia del checkpoint (modelo y revisión), lo que permite reconstruir el modelo sin cargar los pesos originales.

El runtime se distribuye como módulos propios (`sana/`) con tres modos de carga: hybrid (por defecto, con caché perezosa y hoja de ruta sellada), preload (carga completa anticipada) y tile (estado residente pequeño). El modo hybrid desbloquea la hoja de ruta con una clave de wrapper (`SANA_WRAPPER_KEY` o `--wrapper-key-file`) que no se incluye en el paquete público; preload y tile no requieren clave. Existe además un kernel fusionado opcional que depende de Triton.

La validación se apoya en una cadena de recibos: Gate A (`receipts/gate-a-all-tensors.json`) certifica 5.123.178.979 de 5.123.178.979 valores asentados exactos en 2.011 de 2.011 tensores, sin discrepancias; `receipts/abc-arms-dec9.json` y `receipts/box-full-model-corrected.json` cubren paridad de logits y generaciones greedy; `receipts/final-report-dec9.md` recoge el informe final. La certificación se vincula al commit c93a4e41dc8751f311664ad816003aaa353b9355 con revisión adversarial PASS (Cain delta 11, 9 de diciembre de 2026) y hash `states.bin` sha256 db76aa035229241040d18c3f614a43681079c8a06682af050d1b0bc2082a61a0.

## Capacidades

- Generación de texto en inglés, heredada del modelo base NVIDIA Nemotron 3.5 Bolt E2B.
- Paridad de comportamiento declarada con el original en decodificación greedy sobre cuatro prompts de prueba (logits con diferencia exactamente 0.0 en la ruta BF16 de referencia).
- Tres modos de ejecución: hybrid (caché perezosa, requiere clave de wrapper), preload (carga completa, sin clave) y tile (estado residente pequeño, sin clave).
- Carga standalone: `loader.py` construye el esqueleto desde la configuración, asienta cada capa Linear y Embedding desde los estados del paquete y genera texto sin cargar pesos del checkpoint original.
- Verificación de integridad por tensor mediante `manifest.json` (forma, offset, bytes y SHA-256).
- Capacidades multimodales (visión y audio) presentes en el modelo base pero no verificadas: las secciones correspondientes permanecen perezosas y no se resolvieron sobre texto.
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación en compresión de pesos sin pérdida: el paquete sirve como caso reproducible para estudiar representaciones state-addressed con tabla compartida, comparando el binario de 9,6 GB con el denso de 10,25 GB y auditando los recibos de Gate A.
- Auditoría de artefactos de modelos: `manifest.json` y la cadena de hashes permiten verificar tensor a tensor que un despliegue reconstruido coincide con el checkpoint declarado, útil en pipelines de cumplimiento.
- Despliegue de inferencia en inglés con requisitos de integridad: usar el modo preload, que no necesita clave y decodifica a 15,53 tokens/s (100,1% del original), en servicios donde la trazabilidad del artefacto sea un requisito.
- Reproducción de experimentos de paridad: los cuatro prompts de referencia y los recibos de generaciones greedy permiten replicar la comparación entre el modelo original y el reempaquetado en una A100.
- Docencia y divulgación sobre formatos de pesos: el par `states.bin` + `table.npy` ilustra de forma tangible la diferencia entre tamaño almacenado y memoria residente en ejecución.
- Evaluación de trade-offs de memoria: el modo tile, con 2,53 tokens/s frente a 14,42 del original (17,5%), sirve para medir el coste real de mantener un estado residente pequeño en escenarios con VRAM limitada.
- Integración en entornos de investigación con transformers: al declarar `library_name: transformers` y `pipeline_tag: text-generation`, el paquete puede envolverse en flujos existentes para pruebas controladas de generación de texto.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de paridad y velocidad del propio autor, no benchmarks de calidad estándar (MMLU, HumanEval, GSM8K). Se presentan tal cual, sin extrapolación.

| Metrica | SANE AI (reempaquetado) | Original NVIDIA | Modo |
|---|---|---|---|
| Logits (diferencia) | 0.0 exacta, 4 de 4 prompts | referencia | BF16 |
| Generacion greedy 48 tokens | idéntica, 4 de 4 | referencia | BF16 |
| Fidelidad via loader.py | igual en 4 prompts (longitudes 12, 12, 12 y 3 tokens) | referencia | producción |
| Decodificacion (tokens/s, mediana de 3, A100) | 15,27 (98,0%) | 15,58 | hybrid |
| Decodificacion (tokens/s, mediana de 3, A100) | 15,53 (100,1%) | 15,51 | preload |
| Decodificacion (tokens/s, mediana de 3, A100) | 2,53 (17,5%) | 14,42 | tile |
| Pesos asentados exactos | 5.123.178.979 de 5.123.178.979 (2.011 de 2.011 tensores, 0 discrepancias) | no aplica | Gate A |
| Tamano almacenado | 9.605.993.972 bytes (6,25% menor) | 10.246.357.958 bytes | BF16 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- GPU NVIDIA con CUDA; el autor indica Linux como sistema soportado (el loader lee `/proc` en las rutas hybrid y preload).
- PyTorch con CUDA y transformers; Triton solo para la ruta fusionada opcional.
- VRAM estimada: no se publica una cifra de VRAM de inferencia. La memoria residente en modo hybrid medida es de 16,9 GB (16.932.374.528 bytes), lo que la sitúa por encima de GPUs de consumo de 16 GB y dentro de una RTX 4090 de 24 GB, una A100 o una H100.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) por la cifra de memoria residente; no se confirma para RTX 4080 o inferiores.
- Opciones de despliegue: `loader.py` propio del repositorio (modos hybrid, preload y tile). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido en una A100: 15,27 tokens/s en hybrid, 15,53 en preload y 2,53 en tile (mediana de 3 ejecuciones).
- Requisito adicional: el modo hybrid necesita la clave de wrapper VOLSHi, no incluida en el paquete público; para uso sin clave debe emplearse preload o tile.
- El checkpoint base nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16 en revisión a72c56a es necesario únicamente para configuración y tokenizador; los pesos nunca se cargan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| SANE AI Nemotron 3.5 Bolt E2B (este) | 5,12 B | no disponible | OpenMDW 1.1 | states.bin + table.npy | Público en HF; hybrid requiere clave privada |
| NVIDIA Nemotron 3.5 Bolt E2B BF16 (base) | 5,12 B | no disponible | no disponible en la información | BF16 denso (10,25 GB) | Público en HF (nvidia) |
| Alternativas de compresión sin pérdida de pesos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La paridad está demostrada únicamente en cuatro prompts con decodificación greedy; la equivalencia de calidad en un rango más amplio de entradas no se ha medido.
- La paridad de comportamiento multimodal no está verificada: solo se probaron prompts de texto y las secciones de visión y audio no se resolvieron.
- El modo hybrid, el único con velocidad de decodificación cercana al original (98,0%), requiere una clave de wrapper VOLSHi que no se distribuye en el paquete público.
- El modo tile pierde aproximadamente el 82,5% de velocidad de decodificación (2,53 frente a 14,42 tokens/s), por lo que no es apto para producción interactiva.
- La cifra de 6,25% de reducción corresponde al tamaño almacenado de los pesos; el autor no reclama ninguna ventaja de memoria residente, que en hybrid es de 16,9 GB.
- El modelo solo declara inglés; no se documenta soporte multilingüe.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; al heredarse el comportamiento del modelo base, aplican los del original, que no se detallan aquí.
- Restricciones de licencia: OpenMDW 1.1 remite a https://openmdw.ai/license/1-1/; deben revisarse sus términos antes de uso comercial. El campo `license: other` en las etiquetas de Hugging Face exige consultar el texto enlazado.
- Trazabilidad: el repositorio muestra 0 descargas y 0 likes, y el tamaño del repo figura como 0.0 GB; conviene verificar los recibos y hashes antes de cualquier despliegue.
- El paquete exige Linux y GPU NVIDIA; no se documenta funcionamiento en CPU ni en macOS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamVOLSHi/sane-ai-nemotron-3.5-bolt-e2b
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Recibos de validación: `receipts/gate-a-all-tensors.json`, `receipts/abc-arms-dec9.json`, `receipts/box-full-model-corrected.json`, `receipts/consolidated-dec9.json`, `receipts/loader-fidelity-dec9.json`, `receipts/hybrid-measure-dec9.json`, `receipts/preload-measure-dec9.json`, `receipts/final-report-dec9.md`, `receipts/first-run-20261209-1045Z/`, `receipts/first-sampled-token.json` (incluidos en el repositorio)
- Commit de certificación: c93a4e41dc8751f311664ad816003aaa353b9355
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
