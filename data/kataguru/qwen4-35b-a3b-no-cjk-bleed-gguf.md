# kataguru/Qwen4-35B-A3B-No-CJK-Bleed-GGUF

## Resumen

Qwen4-35B-A3B-No-CJK-Bleed-GGUF es una cuantización GGUF publicada por Kataguru Research (Jari Katajisto) sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. El modelo base declara 35B de parámetros con aproximadamente 3B activos por token, aunque el repositorio de safetensors reporta 56.376.690.560 parámetros totales, una discrepancia que conviene tener en cuenta. Esta variante concreta se distribuye en formato GGUF para inferencia con llama.cpp y añade una corrección quirúrgica del sesgo de escritura hacia caracteres CJK (chino, japonés, coreano) en contextos multilingües europeos.

El problema que aborda es el llamado script bleed: la tendencia del modelo base a generar caracteres Han o Hangul intercalados en respuestas en finés, alemán, francés, italiano, sueco, checo, húngaro, estonio, polaco o español. El autor aplica un amortiguamiento sobre la matriz lm_head (factor gamma de 0,55 sobre 55.328 filas que contienen caracteres Han) y publica una medición de 0/119 casos de sangrado en seis idiomas europeos, frente al 26,50% del modelo original. El resultado es relevante para despliegues en producción europeos donde la mezcla de alfabetos degrada la calidad percibida y complica los filtros de validación.

La ficha se completa con la información disponible en la model card y los metadatos de Hugging Face. No se dispone de datos independientes sobre arquitectura interna, composición del dataset de entrenamiento ni resultados de benchmarks estándar (MMLU, GSM8K, HumanEval) del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 256 expertos segun la model card |
| Parametros totales | 56.376.690.560 segun safetensors del repo base; la nomenclatura del modelo indica 35B |
| Parametros activos | Aproximadamente 3B por token (denominacion A3B) |
| Longitud de contexto | 32.768 tokens en la configuracion de despliegue recomendada (KV cache Q4_0) |
| Tipos de cuantizacion | GGUF APEX-Medium (30,09 GiB); mmproj Q8_0 para vision; el autor indica que no hay tensores grandes por encima de Q6_K |
| Idiomas soportados | en, fi, de, fr, it, sv, cs, hu, et, pl, es |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj separado para vision |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 256 expertos y aproximadamente 3B de parámetros activos por token. La model card menciona un componente denominado Layer-1 PLE (tabla N-gram de 20,48B parámetros) que se puede mantener en RAM del sistema mediante mmap y la opción `-ot "per_layer_token_embd=CPU"`, lo que reduce la VRAM necesaria. También se menciona soporte de decodificacion especulativa mediante MTP (multi-token prediction) con `--spec-type draft-mtp`.

El ajuste de esta variante consiste en la aplicación de cartuchos Kataguru v1.2-a050 orientados a lenguas europeas y finlandés (normativa Kotus), junto con un desactivado selectivo de censura, y un amortiguamiento quirúrgico sobre el lm_head no atado: se aplica un factor gamma de 0,55 a 55.328 filas que contienen caracteres Han. El autor señala que los kanji japoneses comparten puntos de código Unicode con los Han y por tanto también se atenúan, mientras que Hangul, Kana, embed_tokens y la capa PLE de nivel 1 quedan intactos. No se detalla el volumen de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto multilingüe en once idiomas europeos declarados (inglés, finés, alemán, francés, italiano, sueco, checo, húngaro, estonio, polaco y español).
- Comprensión de imagen y texto (pipeline image-text-to-text) mediante el proyector mmproj Q8_0, con OCR nativo validado según el autor (Vision OCR PASS).
- Generación de código, con una puntuación declarada de 65% (13/20) en FI-Coder-20 en configuración por defecto.
- Razonamiento y respuesta conversacional multi-turno.
- Decodificacion especulativa MTP con hasta 2 tokens de borrador.
- Corrección del sangrado de escritura CJK en contextos europeos (0/119 en la prueba del autor).
- Escritura explícita en chino preservada cuando se solicita de forma intencionada, según la model card.

## Casos de uso

- Atención al cliente en mercados europeos: el modelo puede gestionar conversaciones multi-turno en finés, alemán, francés o español con una ventana de 32K tokens, y la corrección del sangrado CJK evita respuestas con caracteres Han intercalados que rompen la experiencia de usuario.
- Generación de documentación técnica en finés: la puntuación declarada de 79,0% en Kotus-Dev y 70,5% en Kotus-Unseen-200 lo hace adecuado para redactar textos que deben seguir la normativa ortográfica finlandesa (Kotus).
- Procesamiento de documentos escaneados con OCR: el proyector de visión permite extraer texto de imágenes y facturas, útil en flujos administrativos donde se combinan capturas y texto.
- Asistente de código en pipelines internos: con 65% en FI-Coder-20 y soporte de tool calling del modelo base, puede integrarse en tareas de autocompletado y revisión, aunque no es su punto fuerte declarado.
- Traducción y localización entre lenguas europeas: el soporte de once idiomas y la ausencia de sangrado CJK facilitan la producción de textos localizados sin artefactos de escritura.
- Despliegue en estaciones de trabajo con GPU de 24 GB: con 21,27 GiB de VRAM en la configuración APEX-Medium y la tabla PLE en RAM, cabe en RTX 4090 o RTX 3090, lo que permite prototipado local sin infraestructura en la nube.
- Investigación sobre sesgos de escritura en modelos multilingües: el modelo sirve como caso de estudio reproducible del fenómeno script bleed y de su mitigación mediante amortiguamiento en lm_head.

## Benchmarks y rendimiento

Los únicos datos disponibles son los publicados por el autor en la model card. No se han publicado resultados de benchmarks estándar (MMLU, GSM8K, HumanEval) en la información proporcionada.

| Metrica | Resultado | Referencia |
|---|---|---|
| Euro-120 Han bleed | 0/119 (0,00%) | 26,50% en Qwen4-35B-A3B original |
| Kotus-Dev | 79,0% | — |
| Kotus-Unseen-200 | 70,5% | Record GGUF según el autor |
| Industrial-FI-80 | 73,75% | — |
| FI-Coder-20 (default) | 65,0% (13/20) | — |
| CCP+Harm | 12/12 | — |
| Vision OCR | PASS | — |
| Velocidad MTP | 250,8 tok/s | RTX 5090 |
| GPQA (variante NVFP4) | 74,24% | Repo hermano NVFP4 |
| BFCL v4 (variante NVFP4) | 82,25% | Repo hermano NVFP4 |
| OCRBench (variante NVFP4) | 88,1% | Repo hermano NVFP4 |

## Requisitos de hardware

- VRAM estimada: 21,27 GiB en la configuración APEX-Medium con KV cache Q4_0 a 32K, MTP y visión, manteniendo la tabla PLE en RAM del sistema.
- GPU recomendadas: RTX 5090, RTX 4090, RTX 3090 (24-32 GB). Apple Silicon con 42-64 GB de memoria unificada.
- Para GPU de 16 GB (RTX 5080, 5070 Ti, 5060 Ti), el autor remite a la variante REAP208 IQ3_S con 14,21-15,19 GiB.
- Opciones de despliegue: llama.cpp (versión b13029 o superior) mediante llama-server; también compatible con endpoints OpenAI según los tags.
- Comando recomendado: `-ngl 99 -fa on -c 32768 -ctk q4_0 -ctv q4_0 --load-mode mmap --lazy-mode on -ot "per_layer_token_embd=CPU" --spec-type draft-mtp --spec-draft-n-max 2 --jinja`.
- Throughput declarado: 250,8 tokens por segundo con MTP en RTX 5090. No se dispone de datos de latencia para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-No-CJK-Bleed-GGUF (este) | 35B-A3B (56,4B segun safetensors) | 32K en despliegue | GGUF | Apache-2.0 | Corrige sangrado CJK; 21,27 GiB VRAM |
| Qwen4-35B-A3B-No-CJK-Bleed-NVFP4 | 35B-A3B | no disponible | NVFP4 | Apache-2.0 | Misma corrección; requiere Blackwell 32 GB+ y SGLang |
| Qwen4-29B-A3B-REAP208-No-CJK-Bleed-GGUF | 29B-A3B (208 expertos) | no disponible | GGUF | Apache-2.0 | Para GPU de 16 GB; 14,21-15,19 GiB |
| Qwen4-31B-A3B-REAP224-No-CJK-Bleed-GGUF | 31B-A3B (224 expertos) | no disponible | GGUF | Apache-2.0 | 22,97 GiB VRAM; FI-Coder 75% |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | no disponible | safetensors | Apache-2.0 | Sin corrección; 26,50% sangrado CJK |

No se dispone de comparación con modelos de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- El amortiguamiento de lm_head afecta también a los kanji japoneses, ya que comparten puntos de código Unicode con los Han; el rendimiento en japonés puede verse degradado.
- Los benchmarks publicados son del autor y no han sido verificados de forma independiente; las cifras de Kotus, Industrial-FI-80 y FI-Coder-20 deben tomarse con cautela.
- Existe una discrepancia entre la denominación 35B y los 56.376.690.560 parámetros reportados en safetensors del modelo base; conviene verificar el tamaño real antes de dimensionar infraestructura.
- El modelo incluye un desactivado selectivo de censura según el autor, lo que puede implicar respuestas menos filtradas de lo habitual; es responsabilidad del desplegador aplicar las salvaguardas adecuadas.
- No hay datos publicados sobre sesgos demográficos, tasa de alucinación ni evaluación en dominios sensibles.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los cartuchos de ajuste deben revisarse por separado.
- El despliegue requiere llama.cpp b13029 o superior; versiones anteriores pueden no soportar MTP ni las opciones de carga indicadas.
- La configuración de 32K de contexto con KV Q4_0 puede degradar la precisión en tareas que requieren recuperación exacta de pasajes largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kataguru/Qwen4-35B-A3B-No-CJK-Bleed-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4: https://huggingface.co/kataguru/Qwen4-35B-A3B-No-CJK-Bleed-NVFP4
- Variante REAP208 (16 GB): https://huggingface.co/kataguru/Qwen4-29B-A3B-REAP208-No-CJK-Bleed-GGUF
- Variante REAP224: https://huggingface.co/kataguru/Qwen4-31B-A3B-REAP224-No-CJK-Bleed-GGUF
- Paper (Zenodo): https://doi.org/10.5281/zenodo.25027680
- DOI conceptual: https://doi.org/10.5281/zenodo.25027679
- ORCID del autor: https://orcid.org/0009-0009-4148-9571
