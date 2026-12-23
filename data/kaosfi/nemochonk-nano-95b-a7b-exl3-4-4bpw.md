# Kaosfi/NemoChonk-Nano-95B-A7B-exl3-4.4bpw

## Resumen

NemoChonk-Nano-95B-A7B-exl3-4.4bpw es una cuantizacion EXL3 del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario Kaosfi. Se trata de un modelo de tipo Mixture-of-Experts (MoE) con aproximadamente 95B parametros totales y 7B activos por token, segun la nomenclatura del checkpoint base. La cuantizacion mantiene los expertos enrutados en el formato nativo MXFP4 de Mistral (sin modificar, ~95% de los pesos) y comprime el resto de componentes (attention, shared experts, MLPs densos, LM head) a EXL3 de 6.0 bpw, con embeddings en fp16, alcanzando una media de ~4.4 bpw y reduciendo el total descargable de 63.3 GB a 55.8 GB.

El modelo resuelve el problema de servir un MoE de gran tamano en hardware con VRAM limitada, manteniendo una calidad practicamente identica al original (perplejidad 6.377 frente a 6.371 en wikitext-2, KLD 0.0026 y 97.7% de acuerdo top-1). Incluye ademas un cabezal MTP (Multi-Token Prediction) para decodificacion especulativa y un encoder de vision cuantizado.

Es relevante ahora porque demuestra que es posible reducir ~12% el peso de un MoE de 95B sin degradacion medible, aunque con una advertencia importante: el repo no carga en exllamav3 publico (ni en su rama dev) y requiere un build privado del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (NemoChonkForCausalLM), con MTP draft head y vision encoder |
| Parametros totales | ~95B (segun nomenclatura del modelo base; recuento sin verificar) |
| Parametros activos | ~7B (segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible (el autor reporta pruebas hasta 650-760k tokens) |
| Tipos de cuantizacion | EXL3 4.4 bpw (media), expertos enrutados MXFP4 nativo, resto EXL3 6.0 bpw, LM head 6 bits, embeddings fp16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors (EXL3) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con expertos enrutados almacenados en MXFP4 nativo. La cuantizacion de Kaosfi preserva los nombres de tensor consolidados de Mistral y genera un `config.json` a partir de `params.json` de Mistral (`NemoChonkForCausalLM`). Los componentes cuantizados a EXL3 6.0 bpw incluyen GDP, atencion, expertos compartidos y MLPs densos; el LM head usa 6 bits y los embeddings se mantienen en fp16. Adicionalmente, el repo incluye un `model-indexer.safetensors` en fp16 (DSA indexer), un `model-mtp.safetensors` en EXL3 6 bpw (cabezal MTP) y un `model-vision.safetensors` en EXL3 6 bpw (encoder de vision y adapter).

La eleccion de fp16 en lugar de bf16 para el DSA indexer y los embeddings responde a que GPUs sin aritmetica bf16 nativa (MI50/gfx906, V100, Apple M1) ejecutan fp16 de forma nativa, y el indexer se ejecuta en cada token en contexto largo. La conversion es exacta para el 99.92% de los valores; el resto son menores que 6e-5 y cambian menos que 3e-8. No se dispone de informacion sobre datos de entrenamiento del modelo base (tokens, composicion, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation).
- Razonamiento y codigo: capacidades heredadas del modelo base, no detalladas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Decodificacion especulativa mediante cabezal MTP (MTP-3 drafting reportado por el autor).
- Vision: incluye encoder de vision y adapter cuantizados, aunque el autor indica que no se ha probado aun (el build usado es solo texto).
- Contexto largo: el autor reporta pruebas a 650-760k tokens.

## Casos de uso

- Servicio de inferencia de un MoE de 95B en hardware con VRAM limitada: la cuantizacion a ~4.4 bpw permite cargar el modelo en configuraciones multi-GPU consumer (el autor lo ejecuta en 2x MI50 32 GB + RX 7900 XTX) manteniendo calidad practicamente identica al original.
- Generacion de texto a largo contexto: el modelo mantiene throughput de ~95-145 tok/s a 650-760k tokens, adecuado para tareas de resumen de documentos extensos o analisis de repositorios completos.
- Decodificacion especulativa con MTP: el cabezal MTP incluido permite acelerar la generacion en entornos donde el throughput es critico.
- Investigacion sobre cuantizacion de MoE: el repo sirve como referencia de como combinar MXFP4 nativo en expertos con EXL3 en el resto de componentes sin degradacion medible.
- Evaluacion de calidad de cuantizaciones: los datos de perplejidad, KLD y acuerdo top-1 publicados permiten comparar tecnicas de cuantizacion sobre el mismo modelo base.
- Despliegue en GPUs sin bf16 nativo (MI50, V100, Apple M1): la conversion a fp16 del indexer y embeddings permite ejecutar el modelo en estas plataformas.
- Vision (experimental): el encoder de vision cuantizado esta incluido, aunque el autor no lo ha probado; podria usarse en tareas multimodal una vez validado.

## Benchmarks y rendimiento

Calidad frente a los pesos originales (mismo motor; wikitext-2 test, 64 x 2048 tokens):

| Metrica | Original | Esta cuantizacion |
|---|---|---|
| Perplejidad | 6.371 | 6.377 |
| KLD | - | 0.0026 |
| Acuerdo top-1 | - | 97.7% |

Velocidad (build privado, 2x MI50 32 GB + RX 7900 XTX, single stream, MTP-3 drafting):

| Metrica | Valor |
|---|---|
| Decode (contexto corto) | ~95-170 tok/s |
| Decode (650-760k contexto) | ~95-145 tok/s |
| Prefill (prompt 6k) | ~1,900 tok/s |
| Prefill (prompt 17k) | ~3,400 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo pesa 55.8 GB en descarga (52.7 GB texto + 1.8 GB MTP + 1.3 GB vision), por lo que la inferencia requiere al menos ~56 GB de VRAM en el formato actual.
- GPU recomendadas: el autor lo ejecuta en 2x MI50 32 GB + RX 7900 XTX (total 96 GB). No se reportan pruebas en A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no en una sola; requiere configuracion multi-GPU.
- Opciones de despliegue: exllamav3, pero unicamente con el build privado del autor; no carga en exllamav3 publico ni en su rama dev. El autor sugiere que un agente de codigo IA podria adaptar el repo a exllamav3 publico remapeando nombres de tensor y config.
- Latencia y throughput estimados: ~95-170 tok/s decode, ~1,900-3,400 tok/s prefill segun los datos del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-exl3-4.4bpw | ~95B totales / ~7B activos | no disponible (probado a 650-760k) | mistral-5-ecosystem-open-weight-license | HF, requiere build privado de exllamav3 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original) | ~95B totales / ~7B activos | no disponible | mistral-5-ecosystem-open-weight-license | HF, 63.3 GB |
| Otras cuantizaciones EXL3 del mismo base | ~95B totales / ~7B activos | no disponible | depende del cuantizador | no disponible |

No se dispone de informacion sobre modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- No carga en exllamav3 publico (incluida su rama dev): requiere un build privado del autor. El layout de tensores y config difiere del esperado por exllamav3 upstream (`NemoChonkForConditionalGeneration`, nombres HF-style).
- El encoder de vision no ha sido probado: el build usado es solo texto.
- Los parametros totales y activos provienen de la nomenclatura del modelo base y el recuento no esta verificado.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni datos de entrenamiento del modelo base.
- Licencia: mistral-5-ecosystem-open-weight-license (other), con restricciones que deben consultarse en LICENSE.md antes de uso comercial.
- El modelo base es una preview, lo que implica posible inestabilidad o cambios en versiones futuras.
- La cuantizacion depende de un build privado no publico, lo que limita la reproducibilidad y el soporte en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Kaosfi/NemoChonk-Nano-95B-A7B-exl3-4.4bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: LICENSE.md incluido en el repo
