# kataguru/Mistral-5-Nano-95B-QuantWise-v4.1-GGUF

## Resumen
Mistral-5-Nano-95B-QuantWise-v4.1-GGUF es una cuantizacion GGUF del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por kataguru. El modelo original es un Mixture of Experts (MoE) de 95.192.439.439 parametros totales con 6.7B activos, expertos con activacion squared-ReLU en espacio latente, codificador de vision Pixtral y cabecera MTP para decodificacion especulativa. Esta variante aplica el metodo QuantWise v4.1 (variante Option D) descrito en un preprint en Zenodo: rotacion residual Paley-Hadamard de Kronecker exacta sobre las proyecciones `down_exps` enrutadas y destilacion de escalas de bloque invariantes, sin poda de expertos ni de neuronas.

La relevancia practica esta en el ahorro de memoria: el checkpoint nativo en MXFP4 ocupa 54,04 GiB y estas cuantizaciones reducen el peso a 43,11 GiB (Good), 30,05 GiB (Medium) o 25,69 GiB (Small), compatibles con llama.cpp sin modificaciones (>= b13709) y LM Studio. El repo incluye ademas un proyector de vision BF16 (3,2 GiB) y un borrador MTP opcional (4,8 GiB). Los idiomas declarados son en, fi, de, fr, it, cs y hu, con enfasis declarado en finlandes.

La licencia es mistral-5-ecosystem-open-weight-license, de tipo "other", por lo que las condiciones comerciales dependen del texto de la licencia del modelo original y no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Latent-Space MoE) con expertos squared-ReLU, codificador de vision Pixtral y cabecera MTP |
| Parametros totales | 95.192.439.439 (95,2B) |
| Parametros activos | 6,7B (A7B) |
| Longitud de contexto | 32.768 tokens (configuracion de referencia en los benchmarks; la longitud maxima del modelo base no se detalla) |
| Tipos de cuantizacion | GGUF cuantizado con QuantWise v4.1 Option D: IQ2_S/IQ3_S en `down_exps` y MXFP4 nativo en `up_exps`; tres niveles: Good (43,11 GiB), Medium (30,05 GiB), Small (25,69 GiB) |
| Idiomas soportados | en, fi, de, fr, it, cs, hu, multilingual |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta "other") |
| Formato de pesos | GGUF (llama.cpp); mmproj BF16 para vision; MTP MXFP4-BF16 para decodificacion especulativa |

## Arquitectura y entrenamiento
El modelo base es un MoE de espacio latente con 95,2B de parametros totales y 6,7B activos por token, donde los expertos usan activacion squared-ReLU. Incorpora un codificador de vision Pixtral (expuesto como `mmproj` BF16 de 3,2 GiB) y una cabecera MTP (Multi-Token Prediction) que actua como borrador para decodificacion especulativa (archivo `mtp-...-MXFP4-BF16.gguf`, 4,8 GiB). El checkpoint original de Mistral se distribuye en formato nativo MXFP4 con 54,04 GiB.

La cuantizacion de kataguru (QuantWise v4.1, Option D) aplica una rotacion de Kronecker-Hadamard exacta H_768 = H_12 (Paley q=11) ⊗ H_64 (Sylvester) sobre las proyecciones de salida `down_exps` enrutadas (Q_768 W_dn) y la pliega en las proyecciones latentes de subida; segun la model card, el error relativo del "Gate 0" es 4,59e-7 y los ceros exactos se reducen del 29,70 % al 18,16 %. Las `up_exps` en MXFP4 nativo se dejan intactas para evitar doble cuantizacion y coste adicional en tiempo de ejecucion. El autor declara 0 % de poda de expertos y 0 % de poda de neuronas, y 0-SGD de entrenamiento adicional. El proyector de vision y la cabecera MTP no se modifican. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, numero de tokens, composicion ni fases de RLHF/DPO.

## Capacidades
- Generacion de texto conversacional en siete idiomas declarados (en, fi, de, fr, it, cs, hu) y multilingue.
- Razonamiento científico de nivel graduado (evaluado con GPQA-Diamond en 198 items).
- Generacion de codigo (evaluada con FI-Coder-20) y cumplimiento de instrucciones (Ind80).
- Entrada image-text-to-text mediante el codificador Pixtral: descripcion de imagenes y OCR; la model card reporta 613 caracteres extraidos correctamente sin contaminacion CJK en 6,7 s.
- Decodificacion especulativa mediante cabecera MTP (opcional).
- Especial enfasis en morfologia y lexico finlandes (benchmark Kotus-200).
- Soporte de llama.cpp sin modificar (>= b13709) y LM Studio.
- No se menciona soporte de tool calling, function calling ni comportamiento de agente en la informacion disponible.

## Casos de uso
- Asistente conversacional multilingue en europa del norte: el modelo cubre en, fi, de, fr, it, cs y hu con un contexto de 32.768 tokens, adecuado para conversaciones multi-turno en atencion al cliente donde el finlandes es idioma principal.
- OCR y extraccion de texto de documentos: con el proyector `mmproj` BF16 el modelo procesa imagenes y extrae texto, verificado con 613 caracteres sin caracteres CJK espurios; util en digitalizacion de facturas o formularios.
- Generacion de codigo asistida en IDE: el nivel Small de 25,69 GiB cabe en una GPU de 32 GB con margen para KV cache, y la model card reporta 87,65 % top-1 en codigo para el nivel Medium.
- Despliegue en estaciones de trabajo con GPU de consumo: el nivel Medium corre a 211,5 tok/s en una RTX 5090 y el Small a 208-222 tok/s, lo que permite servir un modelo de 95B totales en hardware de gama alta de consumo.
- Modo hibrido GPU+RAM para servidores con poca VRAM: con 12-24 GiB de VRAM y 32-64 GB de RAM se puede ejecutar el modelo repartiendo capas, util en entornos con GPU modesta.
- Traduccion y generacion de contenido en finlandes y checo/hungaro: el benchmark Kotus-200 (69,50 % en Good frente a 65,00 % del MXFP4 nativo) indica que la cuantizacion conserva la fidelidad morfologica en finlandes.
- Procesamiento por lotes con paralelismo: la configuracion de referencia usa `n_parallel = 4` con 32.768 tokens de contexto, adecuada para servir varias peticiones concurrentes en llama-server.

## Benchmarks y rendimiento
Mediciones publicadas en la model card con `llama-server b13709`, 2× RTX 5090 (`-ts 24,24`), contexto 32.768 y `n_parallel = 4`. KLD medido con `llama-perplexity` sobre 12×512 tokens frente a los logits del MXFP4 nativo.

| Modelo | Tamano | EN KLD | Code KLD | FI KLD | Kotus-200 (FI) | GPQA-198 | Ind80 | FI-Coder-20 | Euro-120 (CI bleed) | Velocidad sin MTP |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MXFP4 nativo oficial | 54,04 GiB | — | — | — | 65,00 % | 75,76 % (26 vacios) | 81,25 % | 100,0 % | 0/120 | 122,9 tok/s |
| QuantWise v2 | 43,11 GiB | 0,0432 | 0,0470 | 0,0533 | 56,50 % | 75,25 % (33 vacios) | 75,00 % | 100,0 % | 0/120 | 170,8 tok/s |
| QuantWise v4.1 Good (Option D) | 43,11 GiB | 0,0451 | 0,0432 | 0,0532 | 69,50 % | 75,76 % (24 vacios) | 75,00 % | 90,0 % (18/20) | 0/120 | 169,6 tok/s |
| QuantWise v4.1 Medium | 30,05 GiB | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | 211,5 tok/s (1× RTX 5090) |
| QuantWise v4.1 Small | 25,69 GiB | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | 208-222 tok/s |

Otros datos reportados: MTP draft a 144,6 tok/s en 2× RTX 5090; Medium con top-1 de 82,55 % en FI, 84,44 % en EN y 87,65 % en Code; Small con mejora de +21,1 a +25,1 puntos porcentuales top-1 sobre RTN-Small.

## Requisitos de hardware
- VRAM para inferencia: 28-48 GiB para carga 100 % en GPU segun el nivel de cuantizacion; modo hibrido con 12-24 GiB de VRAM y 32-64 GB de RAM.
- GPU recomendadas: 1× RTX 5090 (32 GB) para el nivel Medium (211,5 tok/s); 2× RTX 5090 para benchmarks de referencia y MTP; no se detallan resultados con A100, H100 u otras GPUs.
- GPU de consumo: el nivel Small (25,69 GiB) y Medium (30,05 GiB) caben en una RTX 5090 de 32 GB; no se indica compatibilidad con GPUs de 24 GB en modo 100 % GPU.
- Opciones de despliegue: llama.cpp sin modificar (>= b13709) con `llama-server`, y LM Studio. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 122,9 tok/s (MXFP4 nativo), 169,6 tok/s (Good), 211,5 tok/s (Medium), 208-222 tok/s (Small), 144,6 tok/s con MTP en 2× RTX 5090.
- Espacio en disco: 43,11 GiB (Good), 30,05 GiB (Medium), 25,69 GiB (Small), mas 3,2 GiB de proyector de vision y 4,8 GiB de MTP opcionales. Tamano total del repo: 114,6 GB.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MXFP4 nativo (mistralai/NemoChonk-Nano-95B-A7B-Preview) | 95,2B / 6,7B | no disponible | Kotus-200 65,00 %; GPQA-198 75,76 %; 122,9 tok/s | mistral-5-ecosystem-open-weight-license | Hugging Face (oficial) |
| QuantWise v2 (42 GiB) | 95,2B / 6,7B | no disponible | Kotus-200 56,50 %; FI-Coder-20 100 %; 170,8 tok/s | mistral-5-ecosystem-open-weight-license | Hugging Face (kataguru) |
| QuantWise v4.1 Good (Option D) | 95,2B / 6,7B | 32.768 (config. de prueba) | Kotus-200 69,50 %; GPQA-198 75,76 %; 169,6 tok/s | mistral-5-ecosystem-open-weight-license | Hugging Face (kataguru) |
| RTN-Small (referencia citada por el autor) | 95,2B / 6,7B | no disponible | Top-1 entre 21,1 y 25,1 pp inferior al Small de v4.1 | no disponible | no disponible |

No se dispone de datos de modelos comparables de otros autores (mismo tamano o misma tarea) en la informacion proporcionada.

## Limitaciones y advertencias
- FI-Coder-20: el nivel Good obtiene 18/20 (90,0 %) frente a 20/20 del QuantWise v2 y del MXFP4 nativo, segun la propia model card.
- KLD en ingles ligeramente superior al de QuantWise v2 (0,0451 frente a 0,0432).
- La model card menciona un aviso sobre la seccion de limitaciones relativa al KLD en ingles, pero el texto disponible esta truncado.
- No se ha publicado informacion sobre sesgos del modelo base ni sobre riesgo de alucinacion.
- La licencia es "other" (mistral-5-ecosystem-open-weight-license); las restricciones de uso comercial deben consultarse en LICENSE.md del modelo base.
- La cuantizacion es una modificacion de terceros: la calidad ha sido medida por el autor con su propio harness; no hay validacion independiente en la informacion disponible.
- Algunos benchmarks presentan un numero de items vacios en GPQA-198 (24 en v4.1 Good, 26 en MXFP4 nativo, 33 en v2), lo que reduce la base efectiva de evaluacion.
- El contexto de 32.768 tokens corresponde a la configuracion de pruebas, no a un limite documentado del modelo.
- No se menciona soporte de tool calling ni de agentes; si se requiere, debe verificarse antes de usarlo en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/kataguru/Mistral-5-Nano-95B-QuantWise-v4.1-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Preprint Zenodo (DOI): https://doi.org/10.5281/zenodo.25700661
- Registro Zenodo: https://zenodo.org/record/25700661
