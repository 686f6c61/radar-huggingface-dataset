# nanpuhaha/Qwen4-35B-A3B-abliterated-UD-Q4_K_XL-KoLangFix-GGUF

## Resumen

Esta ficha cubre `nanpuhaha/Qwen4-35B-A3B-abliterated-UD-Q4_K_XL-KoLangFix-GGUF`, una distribucion en formato GGUF derivada de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) desarrollado por Alibaba Qwen. El paquete combina tres modificaciones sobre el modelo original: una variante "abliterated" (guardrails de rechazo relajados) partida de `SC117/Qwen4-35B-A3B-abliterated-UD-GGUF`, una cuantizacion UD v3.5 `UD-Q4_K_XL` generada por Unsloth y un adaptador LoRA coreano de rango 1 (`jaymunsh/qwen4-35b-a3b-ko-langfix`, componente `c19` de `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA`) fusionado unicamente en la matriz `lm_head.weight`.

El objetivo declarado es corregir la contaminacion linguistica observada en el modelo abliterated original al generar en coreano (caracteres hanja y vietnamitas mezclados en respuestas en hangul), asi como anadir capacidades de vision mediante el proyector multimodal `mmproj-BF16.gguf` que se conserva sin cambios del upstream. El repo ocupa 37,5 GB y se publica bajo licencia Apache-2.0, con soporte de inference via `llama.cpp` y el runtime Splash 1.9.3.

Es relevante para desarrolladores que necesitan desplegar un MoE grande en hardware consumer (por ejemplo, Apple Silicon sin CUDA) con pesos pre-cuantizados y un comportamiento linguistico corregido en coreano, aunque las implicaciones eticas y legales de la variante abliterated deben evaluarse antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) basada en transformer, con MTP (`blk.40.*`) y modulo de vision via `mmproj-BF16.gguf` |
| Parametros totales | 56.376.690.560 (~56,4 B) segun metadatos del Hub |
| Parametros activos | ~3 B (segun la nomenclatura `35B-A3B`; no confirmado en la info proporcionada) |
| Longitud de contexto | no disponible en la model card; la validacion local usa `--max-context 16K` |
| Tipos de cuantizacion | `UD-Q4_K_XL` (capa `output.weight` en Q8_0), `mmproj-BF16.gguf` en BF16 |
| Idiomas soportados | coreano (`ko`), ingles (`en`) declarados; el modelo base Qwen4 es multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF en 2 shards (`00001-of-00002.gguf` y `00002-of-00002.gguf`) + `mmproj-BF16.gguf` |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen4-35B-A3B, un modelo MoE con 56,4 mil millones de parametros totales segun los metadatos del repo y una fraccion activa por token que da nombre al modelo (`A3B`, aproximadamente 3 B). El GGUF incluye tensores `blk.40.*` correspondientes a MTP (multi-token prediction) y un proyector multimodal separado (`mmproj-BF16.gguf` de ~903 MB), lo que indica capacidad image-text-to-text. El campo `pipeline_tag` es `image-text-to-text`.

El proceso de construccion esta documentado con detalle inusual: sobre el BF16 original `lm_head.weight` de `Qwen/Qwen4-35B-A3B` se aplica en FP32 el adaptador LoRA `jaymunsh` (`r=1, alpha=1, scale=1.0`, componente `c19` del LoRA multilingue de `LPFchan`) y se re-cuantiza con `llama-quantize --pure ... Q8_0`. El delta de fusion presenta `min=-0.03069`, `max=+0.02658`, `rms=0.00204` y 214.724 filas no nulas de 248.320 (86,5%). El error de cuantizacion Q8_0 frente a FP32 es `rmse=0.000099` (0,56 % relativo, `max|err|=0.001480`). En la verificacion tensor a tensor del shard 1 (911 tensores), 910 son identicos byte a byte y solo cambia `output.weight` (`[2048, 248320]`, 540.344.320 B); el shard 2 y el `mmproj` son copias exactas del upstream `SC117`. No hay informacion sobre dataset de entrenamiento, RLHF/DPO ni detalles de la etapa abliteration.

## Capacidades

- Generacion de texto conversacional multilingue (coreano e ingles declarados).
- Comprension de imagenes y texto combinados (pipeline `image-text-to-text`), con el proyector `mmproj-BF16.gguf`.
- Razonamiento con modo `reasoning` (la validacion local audita los caracteres en bloque de razonamiento).
- Codigo y explicaciones tecnicas (los prompts de test incluyen dos casos de explicacion de codigo).
- Resumen de documentos.
- Comportamiento "uncensored" derivado de la variante abliterated (rechazos reducidos).
- Correccion de contaminacion linguistica en coreano: 0/10 respuestas con hanja o caracteres extranjeros frente a 2/10 del modelo abliterated original en la muestra medida.
- Decodificacion especulativa con el draft model DFlash2 (`incoai/Qwen4-35B-A3B-DFlash2`), seleccionable automaticamente por Splash.
- Soporte de KV cache en `int8` en el runtime de pruebas.

## Casos de uso

- **Asistentes conversacionales en coreano**: el patron de 10 prompts (2 conversacion cotidiana, 2 explicacion de codigo, 2 resumenes, 2 nombres propios, 2 mezcla coreano-ingles) muestra 0 caracteres hanja y 0 contaminacion extranjera con 100,75 tok/s de velocidad media en Mac mini M5 Pro 64 GB; adecuado para chatbots que requieran calidad linguistica alta en coreano sin infraestructura CUDA.
- **Atencion al cliente en coreano e ingles**: el modelo mantiene contexto multi-turno con ventana de 16K configurada en pruebas, suficiente para historicos de conversacion y CRM; la ausencia de rechazos innecesarios (abliterated) reduce friccion en temas sensibles bien gestionados por politicas externas.
- **Procesamiento de imagenes con instrucciones en coreano**: el soporte `mmproj-BF16.gguf` permite OCR asistido, descripcion de capturas y extraccion de campos de documentos en coreano; util para digitalizar formularios en ese idioma.
- **Generacion de codigo con explicaciones en coreano**: los prompts de prueba cubren explicaciones de codigo con codigos limpios y velocidad >100 tok/s; funcional en entornos de prototipado sobre Apple Silicon.
- **Investigacion academica sobre alineacion y abliteration**: la variante abliterated permite estudiar el efecto de relajar guardrails sobre la distribucion linguistica y los sesgos, y comparar contra el modelo original en el mismo hardware.
- **Resumen de documentacion tecnica mixta coreano-ingles**: probado con 2 casos de resumen en la validacion local; adecuado para corpus donde el ingles y el coreano conviven, sin caracteres chinos o vietnamitas.
- **Despliegue offline en Apple Silicon**: el repo incluye instrucciones de verificacion SHA-256 y ejecucion via Splash 1.9.3 en macOS; el binario `Splash.app` permite uso aislado de red con `--offline --draft-model <snapshot>`.

## Benchmarks y rendimiento

No se han publicado benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye una validacion empirica local en Mac mini M5 Pro 64 GB con Splash 1.9.3:

| Modelo | Respuestas con hanja (de 10) | Caracteres hanja | Otros caracteres extranjeros | Hanja en reasoning | Tokens / tiempo | Velocidad media | Velocidad por item |
|---|---:|---:|---:|---:|---:|---:|---:|
| Original `SC117 UD v3.5` | 2/10 | 4 | 1 (`tâm`) | 73 (4/10) | 8.444 / 85,96 s | 98,24 tok/s | 103,88 tok/s |
| Referencia `MultilingualFix` v3.2 | 0/10 | 0 | 0 | 16 (2/10) | 8.358 / 84,23 s | 99,23 tok/s | 106,06 tok/s |
| Este build `KoLangFix` c19 | 0/10 | 0 | 0 | 12 (1/10) | 8.295 / 82,33 s | 100,75 tok/s | 107,20 tok/s |

Ejemplos reales de contaminacion en el original reportados por el autor: `"tâm리적으로"`, `"家具를 조금 옮겨도"` y `"受损됩니다"`; el build corrige ese comportamiento en la muestra ensayada.

## Requisitos de hardware

- **VRAM / memoria unificada estimada**: no publicada; el shard 1 pesa 25,1 GB y el shard 2 11,5 GB, con `mmproj-BF16.gguf` 0,9 GB, por lo que se requiere al menos ~40-50 GB de memoria en el equipo durante inferencia con KV cache int8 y contexto 16K.
- **Hardware de referencia validado**: Mac mini M5 Pro 64 GB (Apple Silicon unificado), con `--max-context 16K --kv-format int8`, `temperature=0.6`, `top_p=0.95`, `max_tokens=1024`.
- **GPU recomendadas**: no disponibles en la informacion; por tamano del modelo y cuantizacion Q4, se espera que requiera GPUs de 48 GB o superiores (por ejemplo, A6000/A100 80 GB/H100). No cabe en RTX 4090 24 GB ni 3090 24 GB con este shard de ~37 GB.
- **Despliegue**: `llama.cpp` (`llama-quantize` para re-cuantizar), runtime Splash 1.9.3 (command `splash serve --model local/qwen4-ko --model-dir ./UD-Q4_K_XL --mmproj ./mmproj-BF16.gguf --port 8000`), opcion `--language-only` para uso sin vision, `--draft-model`/`--offline` para DFlash2 en local. No se menciona vLLM, Ollama ni TGI.
- **Latencia y throughput medidos**: 100,75 tok/s de media y 82,33 s para 8.295 tokens con la configuracion anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Vision | Abliterated | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este build `nanpuhaha/...KoLangFix-GGUF` | 56,4 B totales (~3 B activos) | ko, en | si (`mmproj-BF16`) | si | Apache-2.0 | GGUF 2 shards + mmproj |
| `SC117/Qwen4-35B-A3B-abliterated-UD-GGUF` | 56,4 B | ko, en | si | si | Apache-2.0 | GGUF (base de este) |
| `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` | LoRA sobre Qwen4-35B-A3B | multilingue | hereda del base | no | Apache-2.0 | adaptador PEFT |
| `unsloth/Qwen4-35B-A3B-GGUF` | 56,4 B | multilingue | si | no | Apache-2.0 | GGUF UD v3.5 |

Las diferencias clave frente al original `SC117`: el build anade la fusion del adaptador `c19` para suprimir contaminacion hanja y vietnamita en coreano. Frente a `LPFchan` completo, este build solo incorpora el componente coreano y evita el resto del adaptador multilingue.

## Limitaciones y advertencias

- **Modelo abliterated (uncensored)**: los guardrails de rechazo estan deliberadamente relajados; la responsabilidad de validar seguridad y precision es del usuario. No recomendado para atencion al cliente sin filtros externos.
- **Muestra de evaluacion muy pequena**: 10 prompts, una unica ejecucion en Mac mini M5 Pro; el autor advierte que las cifras no generalizan a conversaciones largas ni a cargas de codigo o de otros idiomas.
- **Solo coreano corregido**: la correccion linguistica es especifica del coreano (`c19`); si el uso requiere otros idiomas (europeo, sudeste asiatico), debe usarse el build `MultilingualFix`.
- **Riesgo de alucinacion**: inherente a Qwen4-35B-A3B y acentuado por la abliteration; no hay benchmarks academicos en la informacion disponible para cuantificarlo.
- **Contexto de prueba limitado a 16K**: la ventana maxima oficial de Qwen4-35B-A3B no se indica en la model card; conviene verificar antes de usar en escenarios de contexto largo.
- **Tamano y hardware**: ~37,5 GB en pesos requiere equipos de >=48-64 GB de memoria; no cabe en GPUs consumer estandar de 24 GB.
- **Integridad verificable**: uses `SHA256SUMS.txt` o los hashes publicados; el `output.weight` es el unico tensor modificado en shard 1 (hash original `c0bd8d53…` → modificado `bc2cb51f…`).
- **Version de runtime**: la ejecucion documentada usa Splash 1.9.3; otros runtimes no han sido probados oficialmente.

## Enlaces

- Repo Hugging Face: https://huggingface.co/nanpuhaha/Qwen4-35B-A3B-abliterated-UD-Q4_K_XL-KoLangFix-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Quantizacion UD v3.5 (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Base abliterated: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- LoRA multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- LoRA coreano `c19`: https://github.com/jaymunsh/qwen4-35b-a3b-ko-langfix
- Herramienta de patch GGUF: https://huggingface.co/tooltd/Qwen4-35B-A3B-Multilingual-Fix-LoRA-patch-all-gguf
- Draft model DFlash2: `incoai/Qwen4-35B-A3B-DFlash2` (referenciado por nombre en la model card)
