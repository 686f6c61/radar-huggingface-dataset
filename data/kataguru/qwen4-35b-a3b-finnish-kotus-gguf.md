# kataguru/Qwen4-35B-A3B-Finnish-Kotus-GGUF

## Resumen
Kataguru Qwen4-35B-A3B Finnish-Kotus (GGUF) es una cuantización comunitaria en formato GGUF del modelo Qwen4-35B-A3B de Qwen, adaptada y afinada por Jari Katajisto (Kataguru Research) para calidad en finlandes y tareas de automatizacion industrial. El modelo original es un Mixture-of-Experts multimodal (texto e imagen) con 56.376.690.560 parametros totales y aproximadamente 3B activos por token, lo que lo sitúa en la categoría de MoE disperso de 35B. Esta variante conserva la arquitectura, la torre de visión ViT (333 tensores) y la cabeza MTP del modelo base, e incorpora fine-tuning selectivo sobre expertos finlandeses, una matriz de importancia bilingüe (EN + FI + codigo) y cuatro perfiles APEX de precisión mixta.

El repo ofrece cuatro perfiles GGUF (APEX-16GB, APEX-Small, APEX-Medium y APEX-Good) más proyectores de visión mmproj en f16 y Q8_0, con tamaños en disco de 23.49 GiB a 34.46 GiB. La propuesta de valor es ejecutar un MoE multimodal de ~35B activos en GPUs de consumo (16 GB y 24 GB de VRAM) mediante cuantización agresiva selectiva, manteniendo vision, contexto largo y decodificacion especulativa con MTP. Es relevante porque, a 26 de diciembre de 2026, la ficha acumula 14.223 descargas en el Hub, y el autor ha publicado dos papers en Zenodo sobre des-uncensoring selectivo y deep-thinking localizado en MoE dispersos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE vision-language (base Qwen4-35B-A3B; ViT de 333 tensores + N-gram PLE en capa 1 + MTP en capa 40) |
| Parametros totales | 56.376.690.560 (metadatos Hub); "~35B-A3B" segun la nomenclatura del modelo base; 32.2B en pesos de expertos |
| Parametros activos | ~3B (MoE A3B; 256 expertos enrutados segun la model card) |
| Longitud de contexto | Hasta 128K en APEX-16GB con KV q4_0; el resto de perfiles evaluados a 32K con MTP (no se detalla el maximo de cada perfil) |
| Tipos de cuantizacion | APEX mixed-precision GGUF, limitado a <= Q6_K; IQ2_S (expertos ffn_gate/up en APEX-16GB), IQ3_XXS, IQ3_S, IQ4_XS, IQ4_NL (tabla PLE en capa 1), Q4_K, Q6_K; mmproj en f16 y Q8_0 |
| Idiomas soportados | Ingles, finlandes y multilenguaje |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); metadatos de libreria `gguf`; repo de 124.8 GB |

## Arquitectura y entrenamiento
El modelo base `Qwen/Qwen4-35B-A3B` es un transformer Mixture-of-Experts vision-language de Qwen con 256 expertos enrutados (32.2B parametros en expertos), una torre de visión ViT de 333 tensores, una tabla N-gram PLE en la capa 1 y una cabeza MTP (multi-token prediction) en la capa 40 que habilita decodificacion especulativa. Los pesos se cuantizan en cuatro perfiles APEX con precisión mixta y una matriz de importancia bilingüe (ingles + finlandes + codigo) generada con `--nextn --process-output` sobre 100 chunks, usando `imatrix`. La tabla PLE se mantiene en `IQ4_NL` en CPU/`mmap` (10.73 GiB, 0 GiB de VRAM) y los proyectores de visión se mantienen bit-idénticos al modelo base.

Las modificaciones de Kataguru consisten en una etapa Step 1A v1.3 de "Protective-SOMA" aplicada a capas L08-L33 (preservando rechazos ante daño grave), un SFT quirúrgico y disperso en BF16 sobre 384 expertos finlandeses/Kotus en L06-L35 con 0 colisiones sobre 2.444 circuitos protegidos y anclajes on-policy de razonamiento en ingles, y la cuantizacion GGUF específica. La model card indica que no se ha modificado la arquitectura upstream, la torre de visión, la tabla PLE, la cabeza MTP ni la plantilla de chat `chat_template.jinja` (SHA-256 verificado). No se especifican el numero total de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades
- Generacion de texto y razonamiento en ingles y finlandes; soporte multilenguaje.
- Entrada multimodal de imagen y texto (`image-text-to-text`); proyectores mmproj compatibles con llama.cpp.
- Generacion de codigo, incluido codigo para automatizacion industrial (PLC, CNC, IEC 61131-3 segun los tags del repo).
- Soporte de contexto largo: hasta 128K con KV q4_0 en APEX-16GB.
- Decodificacion especulativa integrada via cabeza MTP en capa 40 (1.60x-1.66x de aceleracion en vivo, ~310-316 tok/s en RTX 5090).
- Modo de razonamiento con etiquetas think (referido como "low reasoning anchors" en la model card); el autor menciona una hipotesis de deep-thinking localizado en MoE.
- Des-uncensoring selectivo con preservacion de rechazos ante daño grave (Step 1A v1.3 Protective-SOMA) y comportamiento de seguridad "Protective-ATLAS".
- Compatible con ecosistema `llama.cpp`, `lm-studio`, `ollama` y endpoints compatible con la API OpenAI.

## Casos de uso
- Atencion al cliente en finlandes: el modelo responde en finlandes con calidad verificada en Kotus-Unseen-200 (64.50%-68.50% segun perfil) y contexto de hasta 128K, adecuado para historiales de conversacion largos.
- Automatizacion industrial y programacion PLC/CNC: el modelo esta afinado y etiquetado para IEC 61131-3 y codigo de automatizacion industrial; puede asistir en la redaccion de logicas de control y scripts de CNC con contexto de especificaciones del proyecto.
- Despliegue local en GPU de consumo con vision: los perfiles APEX-16GB y APEX-Small caben en GPUs de 16 GB (RTX 5070 Ti, 5060 Ti 16 GB, 4080) con proyectores mmproj, permitiendo analisis de imagenes en entornos sin nube.
- Asistente de codigo con tool calling en pipelines internos: integrable via llama.cpp u Ollama con plantilla de chat upstream, utilizable para generacion y revision de codigo en repositorios con requisitos de soberania de datos.
- Generacion asistida con latencia baja: la cabeza MTP ofrece 1.60x-1.66x de aceleracion en vivo (~310-316 tok/s en RTX 5090), adecuada para tareas interactivas de autocompletado o chat.
- Evaluacion e investigacion de MoE dispersos: el repo y los papers asociados (Zenodo) documentan experimentos de deep-thinking localizado y des-uncensoring selectivo, utiles para reproducir metodologias de cuantizacion con imatrix bilingüe.
- Procesamiento de documentos en finlandes con vision: extraccion de informacion de imagenes y formularios combinando entradas text-image en un solo modelo local.

## Benchmarks y rendimiento

| Benchmark | APEX-16GB | APEX-Small | APEX-Medium | APEX-Good | Referencia |
|---|---|---|---|---|---|
| Kotus-Unseen-200 (off) | 64.50% | 66.00% | 68.50% | 67.00% | 53.00% (Step 1A v1.3) |
| HumanEval+ | no disponible (82.32% en el companion 27B REAP-192) | no disponible | no disponible | no disponible | 96.3% (QuantWise v3 + SOMA, EN) |
| HumanEval | no disponible | no disponible | no disponible | no disponible | 96.3% (QuantWise v3 + SOMA, EN) |
| FI-Coder-Exec-20 | no disponible (65.0% en el companion 27B REAP-192) | no disponible | no disponible | no disponible | no disponible |
| Sigma_15 | no disponible | no disponible | no disponible | no disponible | 71.02% (companion NVFP4) |
| Euro-120 | no disponible | no disponible | no disponible | no disponible | 0/120 en QuantWise v3 + SOMA |
| KLD FI vs RTN stock | no disponible | no disponible | no disponible | no disponible | -20.8% (QuantWise v3 GGUF); -27.9% (MLX) |
| Throughput (RTX 5090) | no disponible | no disponible | no disponible | ~310-316 tok/s | 181-196 tok/s (QuantWise v3, 16/24 GB) |

Nota: los valores de benchmark publicados en la model card corresponden mayoritariamente a variantes companion (REAP-192, NVFP4, QuantWise v3 + SOMA) y no a los cuatro perfiles APEX de este repo; se indican como referencia. Para los cuatro perfiles APEX solo se ha publicado la metrica Kotus-Unseen-200.

## Requisitos de hardware
- VRAM: 13.75-15.26 GiB para APEX-16GB (32K-128K con KV q4_0 y MTP); 16.53-25.18 GiB para Small / Medium / Good a 32K con MTP.
- GPU recomendadas: RTX 5070 Ti, RTX 5060 Ti 16 GB, RTX 4080 (16 GB) para APEX-16GB; GPUs de 24 GB (RTX 4090, 5090) para Small/Medium; APEX-Good puede requerir >24 GiB segun contexto. Se menciona tambien compatibilidad con SGLang para el companion NVFP4 en Blackwell.
- Consumer GPU: si; los perfiles caben en GPUs de 16 GB y 24 GB, con la advertencia de que APEX-16GB usa IQ2_S y degrada el finlandes.
- Opciones de despliegue: llama.cpp, lm-studio, ollama; endpoints compatibles con API OpenAI; SGLang para la variante NVFP4 (companion).
- Latencia y throughput: ~310-316 tok/s en RTX 5090 con MTP (referido al conjunto de perfiles APEX segun la model card); 1.60x-1.66x de aceleracion por decodificacion especulativa; el companion QuantWise v3 reporta 181-196 tok/s en configuraciones de 16/24 GB.
- Espacio en disco: 23.49 GiB (APEX-16GB), 26.37 GiB (APEX-Small), 30.09 GiB (APEX-Medium), 34.46 GiB (APEX-Good), mas 586-858 MiB de mmproj.
- La tabla PLE (10.73 GiB) se mantiene en CPU/`mmap` (0 GiB de VRAM), requisito adicional de RAM del sistema.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kataguru/Qwen4-35B-A3B-Finnish-Kotus-GGUF | 56.376.690.560 totales (~3B activos) | hasta 128K (APEX-16GB) | Kotus-Unseen-200 64.5-68.5% | Apache-2.0 | Hub (14.223 descargas) |
| Qwen/Qwen4-35B-A3B (base) | ~35B-A3B | no disponible en la informacion | referencia upstream | Apache-2.0 | Hugging Face (oficial) |
| kataguru/Qwen4-27B-A3B-Finnish-Kotus-REAP192-GGUF (companion) | reducido (REAP-192) | no disponible | HumanEval+ 82.32%; FI-Coder-Exec-20 65.0%; Kotus-200 66.0% | Apache-2.0 | Hub |
| kataguru/Qwen4-35B-A3B-Finnish-Kotus-NVFP4 (companion) | ~35B-A3B | no disponible | Sigma_15 71.02% (SGLang/Blackwell) | Apache-2.0 | Hub |
| kataguru/Qwen4-35B-A3B-Sovereign-v2-QuantWise-v3-GGUF (sucesor) | ~35B-A3B | no disponible | HumanEval 96.3%; HumanEval+ 88.4%; 0/120 Euro-120 | Apache-2.0 | Hub |

## Limitaciones y advertencias
- El perfil APEX-16GB usa cuantizacion IQ2_S (2.5 bit) en los expertos `ffn_gate/up`, IQ3_XXS en `ffn_down` y Q4_K en `token_embd`; la propia model card advierte que la calidad, gramatica y fluidez en finlandes libre son notablemente peores que en APEX-Medium o APEX-Small.
- El modelo es una cuantizacion: se ha reducido la precision respecto al BF16 base, con perdida esperable de calidad en tareas fuera del dominio finlandes/codigo evaluado.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para los cuatro perfiles APEX; solo Kotus-Unseen-200. Los valores de HumanEval/Sigma_15 corresponden a variantes companion, no a este repo.
- Riesgo de alucinacion propio de modelos generativos, agravado por cuantizacion agresiva en el perfil de 16 GB; no se documenta una evaluacion sistematica de alucinacion.
- El fine-tuning de des-uncensoring selectivo puede alterar el comportamiento de rechazo en dominios no cubiertos por los circuitos protegidos; el autor declara preservar rechazos ante daño grave, pero la evaluacion no se detalla.
- Sesgos: no se documentan evaluaciones de sesgo de genero, etnicos o politicos; cobertura multilingue limitada en la practica a ingles y finlandes (los demas idiomas no estan evaluados).
- Licencia Apache-2.0 (permite uso comercial), pero se recomienda verificar las obligaciones de atribucion del modelo base Qwen y de las variantes derivadas.
- La model card marca un sucesor (QuantWise v3 + SOMA) como version recomendada; este repo puede quedar desactualizado en rendimiento.
- Requisito de RAM adicional para la tabla PLE en CPU (`mmap`, 10.73 GiB); errores de configuracion en llama.cpp pueden forzarla a VRAM y provocar OOM en GPUs de 16 GB.
- La tabla de benchmarks contiene metricas en ingles (`low reasoning anchors`) y no se especifica el impacto en calidad de razonamiento multilingüe.

## Enlaces
- Hugging Face: https://huggingface.co/kataguru/Qwen4-35B-A3B-Finnish-Kotus-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Companion 27B REAP-192: https://huggingface.co/kataguru/Qwen4-27B-A3B-Finnish-Kotus-REAP192-GGUF
- Companion NVFP4: https://huggingface.co/kataguru/Qwen4-35B-A3B-Finnish-Kotus-NVFP4
- Predecessor Protective-ATLAS-Uncensored-GGUF: https://huggingface.co/kataguru/Qwen4-35B-A3B-Protective-ATLAS-Uncensored-GGUF
- Sucesor QuantWise v3 GGUF: https://huggingface.co/kataguru/Qwen4-35B-A3B-Sovereign-v2-QuantWise-v3-GGUF
- Sucesor QuantWise v3 MLX: https://huggingface.co/kataguru/Qwen4-35B-A3B-Sovereign-v2-QuantWise-v3-MLX
- Paper I (Zenodo, concept DOI): https://doi.org/10.5281/zenodo.24850888
- Paper I (Zenodo, v1.1.0): https://doi.org/10.5281/zenodo.24964375
- Paper II (Zenodo, concept DOI): https://doi.org/10.5281/zenodo.24967282
- Paper II (Zenodo, v1.0.1): https://doi.org/10.5281/zenodo.24967532
- ORCID del autor: https://orcid.org/0009-0009-4148-9571
