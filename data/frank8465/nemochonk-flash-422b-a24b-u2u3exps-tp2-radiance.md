# frank8465/Nemochonk-Flash-422B-A24B-u2u3exps-tp2-Radiance

## Resumen

Nemochonk-Flash-422B-A24B-u2u3exps-tp2-Radiance es una cuantización mixta en formato `.rad` del modelo `mistralai/NemoChonk-Flash-422B-A24B-Preview`, publicada por el usuario frank8465. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 422.000 millones de parámetros totales y 24.000 millones activos por token, orientado a tareas de imagen-texto (pipeline `image-text-to-text`) e inglés. La cuantización está diseñada específicamente para el motor radiance 2.12.0 sobre GPU AMD RDNA4 (`gfx1201`), y no es compatible con GGUF ni safetensors.

El contenedor ocupa 167,43 GiB (frente a los 240,52 GiB del checkpoint nativo), lo que supone una reducción de aproximadamente el 30 %. La atención, la torre de visión y las normas permanecen en BF16/F32, mientras que los expertos enrutados se comprimen con pesos trellis de 2 y 3 bits, con seis bloques elevados a 4 bits como "keystones". La capa de drafting MTP se ha reparado a partir de un donante calibrado.

El modelo es experimental: la calibración GPTQ de los expertos del tronco se ejecutó sin fichero Hessian (redondeo al más cercano), y la puerta de calidad completa de 50.235 posiciones no se ha ejecutado. Solo hay una prueba de humo de 768 posiciones con KL medio de 0,015111 y top-1 del 98,958 %, que debe interpretarse como comprobación direccional y no como veredicto final.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con torre de visión y capa MTP de drafting |
| Parámetros totales | 422B |
| Parámetros activos | 24B |
| Longitud de contexto | 16K (configuración probada en la smoke) |
| Tipos de cuantización | Mixta: trellis u2/u3/u4, IQ8R int8 rotado, int8, BF16, F32 |
| Idiomas soportados | Inglés (en) |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | `.rad` (contenedor Radiance; no GGUF, no safetensors) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE con 422B de parámetros totales y 24B activos, acompañado de una torre de visión (pipeline `image-text-to-text`) y una capa MTP (multi-token prediction) para decodificación especulativa. El checkpoint base es `mistralai/NemoChonk-Flash-422B-A24B-Preview` (revisión `5941d164…`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación principal de esta publicación es el esquema de cuantización mixta: los pesos de atención, la torre de visión, las normas y los tensores conservados permanecen en BF16/F32; las lineales no de atención se rotan a int8 (IQ8R con transformada FWHT128); los expertos enrutados usan trellis u2 para `gate_up` y u3 para `down`, con seis bloques elevados a u4 (`blk.5.ffn_down_exps`, `blk.77`, `blk.79`, `blk.81`, `blk.84`, `blk.86`). La capa MTP se reparó copiando `mtp.blk.92` y `mtp.eh_proj` desde un contenedor donante calibrado, y añadiendo un `draft_head` u2 de 385 MiB. La calibración GPTQ de los expertos del tronco se ejecutó con `EXPCALIB` vacío, lo que provocó un fallback a redondeo al más cercano.

## Capacidades

- Generación de texto y razonamiento en inglés.
- Comprensión de imagen y texto combinados (pipeline `image-text-to-text`), gracias a la torre de visión conservada en BF16.
- Decodificación especulativa mediante la capa MTP reparada: en la smoke se aceptaron 90/129 drafts a 33,5 tok/s frente a 27/296 a 16,9 tok/s antes de la reparación.
- Capacidad MoE con 24B de parámetros activos por token, lo que reduce el coste computacional frente a un modelo denso de 422B.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal en hardware AMD RDNA4: el formato `.rad` está optimizado para `gfx1201` y el motor radiance, por lo que es adecuado para despliegues en GPU Radeon AI PRO R9700 donde no se dispone de CUDA.
- Servicio de chat con imágenes en inglés: el modelo acepta entrada imagen-texto y puede gestionar conversaciones multi-turno con hasta 16K tokens de contexto, suficiente para descripciones de imagen y preguntas de seguimiento.
- Decodificación especulativa de baja latencia: la capa MTP reparada permite acelerar la generación en entornos con presupuesto de latencia ajustado, como asistentes interactivos.
- Evaluación de cuantizaciones MoE: el contenedor sirve como referencia para estudiar el impacto de trellis u2/u3/u4 en modelos de 422B con 24B activos, comparando KL y top-1 frente al checkpoint nativo.
- Investigación en formatos de pesos: útil para desarrolladores que trabajan con el contenedor `.rad` y quieren validar la carga de 39.176 entradas de pesos en radiance 2.12.0.
- Prototipado de pipelines imagen-texto en inglés: para tareas de captioning, VQA o descripción de documentos donde el contexto de 16K es suficiente.
- Reproducción de experimentos de cuantización mixta: el censo de codificaciones y los parámetros de trellis permiten replicar el esquema en otros checkpoints MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única evidencia de precisión es una prueba de humo de KL con 768 posiciones:

| Slice | Posiciones | KL medio | Top-1 |
|---|---:|---:|---:|
| all | 768 | 0,015111 | 98,958 % |
| code+prose | 256 | 0,000628 | 100,00 % |
| code+prose+tools | 256 | 0,001444 | 100,00 % |
| prose+tools | 256 | 0,043259 | 96,875 % |

Colas de todas las slices: mediana 0,000024, p99 0,2352, p99.9 1,9104, máximo 3,7124; ratio de PPL 1,0067. La puerta completa de 197 documentos y 50.235 posiciones no se ha ejecutado.

## Requisitos de hardware

- VRAM estimada para inferencia: el contenedor pesa 167,43 GiB, por lo que se necesita al menos esa cantidad de VRAM más overhead de KV cache y activaciones. Con KV en BF16 y contexto de 16K, el requisito real supera los 170 GiB.
- GPU recomendadas: 2× AMD Radeon AI PRO R9700 (configuración TP2 probada). No hay datos de rendimiento en NVIDIA A100, H100 ni RTX 4090.
- ¿Cabe en GPU de consumo? No: 167,43 GiB excede la VRAM de cualquier GPU consumer individual.
- Opciones de despliegue: exclusivamente el motor radiance 2.12.0 (imagen `localhost/radiance:e7980833`, `2.12.0-pr1564`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.rad` no es GGUF ni safetensors.
- Latencia y throughput estimados: en la smoke, 33,5 tok/s con 90/129 drafts aceptados tras la reparación MTP, y 27,5 tok/s con 11/23 drafts en una petición de `17 * 23`. Son observaciones de peticiones individuales en reposo, no un benchmark.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Nemochonk-Flash-422B-A24B-u2u3exps-tp2-Radiance | 422B | 24B | 16K | mistral-5-ecosystem-open-weight-license | `.rad` |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 422B | 24B | no disponible | mistral-5-ecosystem-open-weight-license | safetensors |
| nemochonk-flash-422b-iq3r-s-pruned.rad (contenedor donante) | 422B | 24B | no disponible | no disponible | `.rad` |

El modelo base es el mismo checkpoint sin cuantizar; esta versión reduce el tamaño de 240,52 GiB a 167,43 GiB. El contenedor donante `iq3r-s-pruned` sirvió para reparar la capa MTP. No se dispone de comparativas de rendimiento frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- Estado experimental: la puerta de calidad completa (197 documentos, 50.235 posiciones) no se ha ejecutado; la smoke de 768 posiciones es solo una comprobación direccional.
- Calibración incompleta: los expertos del tronco se cuantizaron con `EXPCALIB` vacío, lo que implica GPTQ con redondeo al más cercano en lugar de calibración con Hessian. Esto puede degradar la precisión en dominios no cubiertos por la smoke.
- Sin expertos protegidos: todos los expertos enrutados están cuantizados; no se conservó ningún experto en BF16.
- Formato propietario: `.rad` solo carga en radiance 2.12.0; no hay soporte en vLLM, llama.cpp, Ollama ni TGI.
- Hardware restringido: probado solo en AMD RDNA4 (`gfx1201`) con 2× Radeon AI PRO R9700; no hay evidencia de funcionamiento en NVIDIA.
- Idioma: solo inglés declarado; no se garantiza rendimiento en castellano ni en otros idiomas.
- Licencia: `mistral-5-ecosystem-open-weight-license` con restricciones de uso comercial; es necesario revisar el fichero `LICENSE.md` antes de desplegar en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación.
- Contexto limitado: 16K tokens en la configuración probada, insuficiente para documentos largos o conversaciones extensas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/frank8465/Nemochonk-Flash-422B-A24B-u2u3exps-tp2-Radiance
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
