# DefaultDF/Qwen4-35B-A3B-heretic-uncensored-i1-IQ4_XS-multilingual-fix-GGUF

## Resumen

Este repositorio contiene una cuantización GGUF IQ4_XS del modelo Qwen4-35B-A3B en su variante heretic-uncensored (abliterada), con un LoRA de corrección multilingüe fusionado directamente en la capa de salida. El autor, DefaultDF, parte de la cuantización de mradermacher y le incorpora el adaptador Multilingual Fix v3.2 de LPFchan para eliminar la fuga de tokens Hanzi y fragmentos en inglés en texto cirílico. El resultado es un único fichero GGUF de 29,8 GiB que conserva el rendimiento del cuantizado original sin el coste en VRAM ni la penalización de velocidad que supone aplicar el LoRA en tiempo de ejecución.

El modelo subyacente es un transformer MoE de la familia Qwen4, con arquitectura `qwen4exp`, 40 bloques y una cabeza MTP (multi-token prediction) integrada para decodificación especulativa. Los parámetros totales reales son 56.376.690.560 (56,4 mil millones), aunque la nomenclatura comercial del modelo lo etiqueta como 35B-A3B, indicando 35 mil millones de parámetros totales y 3 mil millones activos por token en el enrutamiento MoE.

La relevancia de este repositorio es práctica: resuelve un problema concreto de calidad en generación de texto en ruso (roleplay, conversación) sin sacrificar velocidad de decodificación, y lo hace con verificación técnica detallada del proceso de fusión. Está orientado a despliegues locales en GPUs de consumo con 16 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4exp`), 40 bloques + cabeza MTP integrada, 912 tensores |
| Parametros totales | 56.376.690.560 (56,4 B) |
| Parametros activos | Aproximadamente 3 B por token (etiqueta A3B del modelo base) |
| Longitud de contexto | 131.072 tokens (128K), configurado en los ejemplos de uso |
| Tipos de cuantizacion | IQ4_XS (imatrix) para el cuerpo; `output.weight` en Q6_K |
| Idiomas soportados | Ruso (ru), inglés (en); multilingüe con corrección aplicada a texto no inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero único, 31.945.418.016 bytes / 29,8 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen4, identificado internamente como `qwen4exp`, con 40 bloques y una cabeza MTP (multi-token prediction) incorporada como bloque 40 (`blk.40`). Esta cabeza MTP permite decodificación especulativa nativa, compartiendo la matriz `output.weight` con el modelo principal, de modo que la corrección multilingüe fusionada se hereda también en el borrador especulativo. El tokenizador es un BPE a nivel de byte, que según la model card puede filtrar tokens Hanzi aislados en texto cirílico de forma intermitente.

El proceso de fusión es el elemento técnico central: se toma el cuantizado IQ4_XS de mradermacher, se dequantiza únicamente `output.weight` (forma `[2048, 248320]`) de Q6_K a FP32, se suma el delta del LoRA (`ΔW = B · A`, rank 37, alpha 37, escala 1.0) y se recuantiza con el cuantizador de referencia de llama.cpp b13043 (`make_qx_quants(16, 32, rmse_type=1)` + `quantize_row_q6_K_impl`), con 256 valores por bloque y 210 bytes por bloque. El autor verifica que el dequantizador es bit-idéntico a la referencia de `gguf-py`, que la recodificación de un tensor intacto reproduce el 97,58 % de los bytes originales (el resto es la ponderación imatrix) y que el error de ida y vuelta es ≤ 0,3–1,6 % de `max|W|` por grupo de filas, dentro de la precisión de Q6_K. El resto de tensores es byte-idéntico al cuantizado original.

No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, ni si hubo RLHF o DPO. La model card solo documenta el proceso de fusión del adaptador, no el entrenamiento original.

## Capacidades

- Generación de texto conversacional multi-turno, con especial orientación a roleplay en ruso e inglés.
- Razonamiento con modo thinking activado: el modelo genera bloques de razonamiento en inglés (típicamente 300–1500 caracteres en prompts de roleplay en ruso) antes de responder en el idioma del usuario.
- Decodificación especulativa mediante cabeza MTP integrada (`--spec-type draft-mtp`, `--spec-draft-n-max 2`), que acelera la generación.
- Capacidades multilingües con corrección de fuga de tokens: el LoRA fusionado amortigua tokens Hanzi y fragmentos en inglés cuando detecta texto cirílico.
- Generación sin censura: al ser un finetune heretic/abliterated, produce contenido explícito u ofensivo si se le solicita, sin moderación ni ajuste de seguridad.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el ecosistema llama.cpp (soporte `--jinja` para plantillas de chat).
- No se documentan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Roleplay conversacional en ruso: el modelo está específicamente corregido para evitar la inserción de caracteres chinos en diálogos en cirílico, un problema visible en SillyTavern con `frequency_penalty` alto. Se usaría con `frequency_penalty = 0` y `repeat_penalty = 1.0` como recomienda el autor.
- Despliegue local en GPU de consumo: con 16 GB de VRAM (RTX 4060 Ti) y descarga parcial de expertos a CPU (`--n-cpu-moe 18`), el modelo decodifica a 47–56 tokens por segundo, lo que lo hace viable para uso interactivo en estaciones de trabajo modestas.
- Generación de ficción y narrativa multilingüe: la fusión del LoRA garantiza que el texto en ruso, inglés y otras lenguas no inglesas mantenga coherencia lingüística sin coste de rendimiento en tiempo de ejecución.
- Experimentación con modelos sin censura: investigadores que estudian comportamiento de modelos abliterated pueden desplegar esta variante con la corrección multilingüe ya integrada, evitando la doble aplicación del LoRA.
- Servicio de chat autoalojado: mediante `llama-server` con contexto de 128K y KV cache en q8_0, se puede montar un endpoint compatible con clientes tipo OpenAI para conversación de contexto largo.
- Pruebas de decodificación especulativa: la cabeza MTP integrada permite evaluar el rendimiento de draft-mtp en llama.cpp o RustingStrata sin necesidad de un modelo borrador separado.
- Generación de contenido creativo sin restricciones: para casos donde se requiere texto explícito o sin filtros (ficción adulta, guiones), el modelo no aplica moderación, con las advertencias legales y éticas correspondientes.

## Benchmarks y rendimiento

La model card incluye mediciones de velocidad de decodificación realizadas en Windows con RTX 4060 Ti 16 GB, Ryzen 7 5700X, 32 GB DDR4-3200, RustingStrata 1.7.0, contexto 128K, KV q8, `--cache-ram 4096`, `--mtp 1`, thinking activado (presupuesto 8192), mismos prompts y petición estilo SillyTavern (prompt principal en inglés, ficha en ruso, historial en ruso):

| Variante | Expertos en GPU | Decodificación | CJK en contenido | Deslices en latín |
|---|---:|---:|---:|---:|
| IQ4_XS base, sin LoRA | 5518 / 10496 | 55–58 t/s | 0/3 en una ejecución, 2/6 muestras con `fp=1.0` | 4–5 por 8 muestras |
| IQ4_XS base + `--lora` en runtime | 4575 / 10496 | 32–37 t/s | 0 | 1–2 por 8 muestras |
| Este repositorio (fusionado) | 5518 / 10496 | 47–56 t/s | 0 | 0 en 5 muestras (2898 caracteres) |

El autor advierte que las muestras son pequeñas y que los datos de fuga deben interpretarse como "la cola ha desaparecido", no como una garantía. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF ocupa 29,8 GiB, pero con descarga de expertos a CPU (`--n-cpu-moe 18`) cabe en 16 GB de VRAM, manteniendo 5518 de 10496 expertos en GPU.
- GPU recomendadas: RTX 4060 Ti 16 GB (medida por el autor); GPUs con 24 GB o más (RTX 3090, RTX 4090, A100, H100) permitirían mantener más expertos en VRAM y aumentar el throughput.
- Cabe en GPU de consumo: sí, en RTX 4060 Ti 16 GB con descarga parcial de expertos a CPU y `--cache-ram 4096`.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`, `-ctk q8_0 -ctv q8_0`, `--spec-type draft-mtp`) y RustingStrata 1.7.0 (`rustingstrata serve --gpu --kv q8 --mtp 1`). No se documentan otros motores (vLLM, TGI, Ollama) para este fichero GGUF concreto.
- Latencia y throughput: 47–56 t/s de decodificación en la configuración medida; el LoRA en runtime cae a 32–37 t/s, por lo que la fusión recupera prácticamente el rendimiento del cuantizado base.
- Memoria del sistema: 32 GB DDR4-3200 en la configuración de referencia, suficiente para la descarga de expertos a RAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este repositorio (Qwen4-35B-A3B heretic-uncensored + Multilingual Fix) | 56,4 B totales, ~3 B activos | 128K | Apache 2.0 | GGUF IQ4_XS | Sin censura, corrección multilingüe fusionada, MTP integrada |
| mradermacher/Qwen4-35B-A3B-heretic-uncensored-i1-GGUF | 56,4 B totales, ~3 B activos | 128K | Apache 2.0 | GGUF IQ4_XS | Base sin corrección multilingüe; fuga de Hanzi en ruso |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | Adaptador sobre el mismo base | 128K | Apache 2.0 | LoRA (safetensors) | Requiere aplicación en runtime: 1,9 GB de VRAM y −40 % de velocidad |
| Qwen4-35B-A3B (modelo original) | 56,4 B totales, ~3 B activos | 128K | Apache 2.0 | safetensors, GGUF | Con ajuste de seguridad; sin las modificaciones heretic |

No se dispone de datos de benchmarks de calidad para establecer comparaciones de rendimiento entre estas variantes.

## Limitaciones y advertencias

- Modelo sin censura: al ser un finetune heretic/abliterated, genera contenido explícito, ofensivo o potencialmente dañino si se le solicita. No hay ajuste de seguridad ni moderación; su uso en producción requiere filtros externos y evaluación legal.
- La fusión se realizó a escala 1.0, como recomienda el autor del LoRA. No es posible "des-fusionar" en runtime; para otra intensidad habría que usar el LoRA con el cuantizado original.
- No se debe añadir `--lora` al desplegar este fichero, ya que la corrección se aplicaría dos veces.
- La corrección multilingüe está verificada principalmente en ruso; su comportamiento en otras lenguas no inglesas no está documentado.
- Las mediciones de fuga de tokens se basan en muestras pequeñas (3–8 muestras); no constituyen una garantía estadística.
- El modelo base puede alucinar y presenta los sesgos propios de su entrenamiento original, no documentados en la información disponible.
- El contexto de 128K con KV cache en q8_0 consume VRAM adicional; en GPUs de 16 GB puede requerir ajustes de `--cache-ram` y descarga de capas KV a RAM.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado sin censura puede infringir normativas locales o términos de servicio de plataformas; la responsabilidad recae en el desplegador.
- La fecha de creación del repositorio (2026-12-08) y el modelo base Qwen4 indican que se trata de un modelo experimental; la madurez del ecosistema de herramientas (RustingStrata 1.7.0) es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DefaultDF/Qwen4-35B-A3B-heretic-uncensored-i1-IQ4_XS-multilingual-fix-GGUF
- Modelo base cuantizado: https://huggingface.co/mradermacher/Qwen4-35B-A3B-heretic-uncensored-i1-GGUF
- LoRA Multilingual Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
