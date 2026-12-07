# Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-Ungarbled-GSQ-RCO-GGUF es una cuantizacion GGUF de precision mixta del modelo Qwen/Qwen4-35B-A3B, publicada por Cold-Serve Labs (autor Cold-ServeLabs) sobre el trabajo previo de ISTA-DASLab. Se trata de una variante "Ungarbled" que corrige fugas de tokens entre idiomas y entre alfabetos (chino/hangul frente a latin) en aleman, frances y japones, con mejoras zero-shot en polaco y neerlandes, sin enmascaramiento de tokens en tiempo de ejecucion. Mantiene intactos (bit-identicos por SHA-256) los 690 tensores del modelo base GSQ-RCO, incluidos los expertos enrutados, el `token_embd` en BF16 residente en CPU y la cabeza de decodificacion especulativa MTP.

El modelo es un transformer de tipo mezcla de expertos (MoE) con 20.480.458.752 parametros totales segun safetensors, aunque el nombre comercial hace referencia a "35B-A3B" (aproximadamente 35 mil millones de parametros con unos 3 mil millones activos por token). Incorpora una tabla PLE de n-gramas compartida de 20,5B, un cabezal MTP para decodificacion especulativa y un proyector de vision opcional. La licencia es Apache-2.0 y los pesos se distribuyen en formato GGUF.

Es relevante ahora porque ofrece una via de despliegue en VRAM reducida (a partir de unos 15,7 GiB) con recuperacion cercana al modelo de referencia (99,6% en la cuantizacion recomendada IQ3_XXS) y soporte multilingue corregido, lo que lo hace util para entornos con GPUs de consumo o estaciones de trabajo modestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MTP (decodificacion especulativa) y tabla PLE de n-gramas |
| Parametros totales | 20.480.458.752 (segun safetensors); denominacion comercial 35B-A3B |
| Parametros activos | Aproximadamente 3B (denominacion A3B; dato no verificado en la informacion disponible) |
| Longitud de contexto | 32.768 tokens (valor de ejemplo en `llama-server`; no confirmado como maximo oficial) |
| Tipos de cuantizacion | GSQ-RCO-Q2_K_XL, GSQ-RCO-IQ3_XXS (recomendada), GSQ-RCO-IQ3_S |
| Idiomas soportados | de, fr, ja, pl, nl, en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (multi-shard, con tabla n-gram PLE separada y mmproj BF16 opcional) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con enrutamiento por capas (256 expertos enrutados por capa segun la model card), una tabla PLE de n-gramas de 20,5B compartida y una capa MTP (`blk.40`) para decodificacion especulativa. Cold-Serve Labs aplica una correccion "Ungarbled" de solo pesos sobre la cuantizacion GSQ-RCO de ISTA-DASLab: fusiona 221 tensores adaptados (251 modulos PEFT) en F16 y el `output.weight` (`lm_head`) en F32 para preservar la actualizacion quirurgica del cabezal de salida con `rho = 1.000000` sin perdida de redondeo. Los 690 tensores restantes se mantienen bit-identicos por SHA-256.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO. La innovacion tecnica destacable es la correccion de fugas de tokens entre idiomas y alfabetos sin enmascaramiento en tiempo de ejecucion, junto con la decodificacion especulativa MTP integrada y la tabla PLE residente en CPU (mapeada por mmap, sin consumo de VRAM).

## Capacidades

- Generacion de texto multilingue en aleman, frances, japones, polaco, neerlandes, ingles y chino.
- Correccion de fugas de tokens entre alfabetos (chino/hangul frente a latin) y dentro del mismo alfabeto en aleman, frances y japones.
- Razonamiento con modo thinking (Thinking-OFF y Thinking-HIGH con presets de muestreo diferenciados).
- Decodificacion especulativa MTP integrada para acelerar la generacion.
- Soporte de vision mediante el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf` (opcional).
- Compatibilidad con plantillas Jinja (`--jinja`) en `llama.cpp`.
- No se confirma en la informacion disponible soporte explicito de tool calling, function calling ni razonamiento multi-paso para agentes.

## Casos de uso

- Atencion al cliente multilingue en Europa: el modelo cubre aleman, frances, neerlandes y polaco con fugas de tokens corregidas, adecuado para conversaciones multi-turno con contexto de hasta 32.768 tokens.
- Generacion de contenido en japones: la correccion reduce la densidad de fugas en japones hasta 13,8 veces frente al preset por defecto, util para redaccion y localizacion.
- Despliegue en estaciones de trabajo con VRAM limitada: la cuantizacion IQ3_XXS ocupa unos 16,7 GiB de VRAM con el `token_embd` en CPU, lo que permite ejecucion en GPUs de consumo de gama alta.
- Procesamiento de documentos con vision: con el proyector mmproj se pueden analizar imagenes junto a texto, por ejemplo para extraccion de datos de capturas o formularios.
- Traduccion y adaptacion cultural entre los siete idiomas soportados, aprovechando la tabla PLE de n-gramas para coherencia terminologica.
- Investigacion sobre cuantizacion: sirve como referencia para estudiar el impacto de GSQ-RCO y de las correcciones de solo pesos en la calidad multilingue, con tensores verificables por SHA-256.
- Servicio local con `llama-server` y API compatible con OpenAI, integrable en prototipos y pipelines internos con `presence_penalty=0.0`.

## Benchmarks y rendimiento

La model card proporciona metricas de recuperacion de la cuantizacion frente al modelo base GSQ-RCO, no benchmarks estandar (MMLU, HumanEval, GSM8K).

| Cuantizacion | Tamano shard 1 | VRAM estimada | Recuperacion GSQ-RCO | rho cuerpo (min/media) | rho lm_head |
|---|---:|---:|---:|---:|---:|
| GSQ-RCO-Q2_K_XL | 16,74 GiB | ~15,7 GiB | 97,7% | 0,9860 / 0,9976 | 1,0000 |
| GSQ-RCO-IQ3_XXS (recomendada) | 17,70 GiB | ~16,7 GiB | 99,6% | 0,9860 / 0,9976 | 1,0000 |
| GSQ-RCO-IQ3_S | 18,64 GiB | ~17,6 GiB | 99,1% | 0,9860 / 0,9976 | 1,0000 |

Ademas, la model card reporta que pasar `presence_penalty` de 0,0 a 1,5 eleva la tasa de fuga en aleman del 25% al 70% (2,85 veces la densidad de fuga) y multiplica por 13,8 la densidad de fuga en japones (de 0,56 a 7,77 palabras por cada 1000). No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 15,7 GiB (Q2_K_XL), 16,7 GiB (IQ3_XXS) y 17,6 GiB (IQ3_S), con el `token_embd` en CPU.
- La tabla n-gram PLE (20,27 GiB en Q8_0) se mapea por mmap en CPU y no consume VRAM; existe version BF16 de 38,15 GiB.
- GPU recomendadas: no especificadas en la informacion disponible; por el rango de VRAM encajan GPUs de consumo de gama alta (24 GB) y GPUs de datacenter (A100, H100) para mayor contexto y throughput.
- Cabe en GPUs de consumo con 24 GB o mas, segun las cifras de VRAM estimada.
- Despliegue mediante `llama.cpp` (build b12973 o superior) con `llama-server`; compatible con LM Studio y Ollama segun la model card.
- Latencia y throughput: no disponibles; la decodificacion especulativa MTP con `--spec-type draft-mtp --spec-draft-n-max 3` esta pensada para acelerar la generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-GSQ-RCO-GGUF | 20,48B totales (35B-A3B comercial) | 32.768 (ejemplo) | Apache-2.0 | GGUF | Correccion Ungarbled, MTP integrado, VRAM desde ~15,7 GiB |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | Mismo base | No disponible | Apache-2.0 | GGUF | Base de la cuantizacion; sin correccion Ungarbled |
| Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-GGUF | Mismo base | No disponible | Apache-2.0 | GGUF (Q4-Q8) | Variante estandar, requiere 24-48 GB de VRAM |
| Qwen/Qwen4-35B-A3B | Mismo base | No disponible | Apache-2.0 | safetensors | Modelo original sin cuantizar |

## Limitaciones y advertencias

- Riesgo de fuga de tokens si se usa el preset oficial de Qwen4 (`presence_penalty=1.5`); es obligatorio fijar `presence_penalty=0.0` para salida limpia en idiomas europeos y japones.
- La correccion se centra en aleman, frances y japones; el resto de idiomas puede presentar comportamientos no evaluados.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de veracidad.
- Sesgos conocidos: no documentados en la informacion disponible.
- La longitud de contexto de 32.768 tokens aparece como valor de ejemplo en la configuracion de `llama-server`, no como maximo oficial confirmado.
- Requiere `llama.cpp` b12973 o superior; versiones anteriores pueden no soportar MTP ni el flag `--ple`.
- La tabla PLE debe descargarse por separado (20,27 GiB) y enlazarse como shard 2; sin ella el modelo no funciona correctamente.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion de referencia: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Variante estandar Q4-Q8: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-GGUF
- LoRA PEFT: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-LoRA
- Web del autor: https://coldservelabs.com
- Investigacion: https://coldservelabs.com/research
- GitHub: https://github.com/Cold-Serve-Labs
- X: https://x.com/Coldservelabs
- Ko-fi: https://ko-fi.com/coldservelabs
- Paper referenciado: arxiv:2604.18556
- Paper referenciado: arxiv:2605.00649
