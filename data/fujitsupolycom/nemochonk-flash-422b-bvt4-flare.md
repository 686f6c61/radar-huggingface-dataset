# FujitsuPolycom/NemoChonk-Flash-422B-BVT4-FLARE

## Resumen

NemoChonk-Flash-422B-BVT4-FLARE es una compilación preparada por FujitsuPolycom del modelo base multimodal NemoChonk-Flash-422B-A24B-Preview (Mistral) y de su cuantización intermedia BVT v4 HYB-E4M3 de eidonix, orientada a ejecución en dos clústeres de hardware Blackwell: dos RTX PRO 6000 Blackwell 96 GB (SM120 / gb202) y dos DGX Spark 128 GB (SM121 / gb10). El paquete no es un modelo entrenado desde cero, sino un artefacto de despliegue listo para el runtime flare v0.8.0+ con dos ramas de kernels específicas por arquitectura de GPU.

El modelo combina texto y visión (núcleo Pixtral) con una arquitectura Mixture-of-Experts de 422.000 millones de parámetros totales y 24.000 millones activos, cuantizada a 2,75 bits por peso mediante BVT v4 (`hyb_n32k64`, `hash_msb_d2`, PTQ puro sin QAD). La pieza diferencial es la gestión de memoria: con 82,72 GiB cargados por GPU en la rama @gb202 queda una caché KV en VRAM pura de 2,52 millones de tokens, lo que habilita contextos de cientos de miles de tokens sin derrame a RAM del host.

Es relevante ahora porque demuestra que un MoE de 422B y perfil multimodal puede servirse íntegramente en VRAM en workstations de 192 GB agregados (2×96 GB) y en clústeres de DGX Spark, con decodificación especulativa MTP-5 en NVFP4 y kernels de prefill sin spill (`M96/M192`, `STACK=0, LOCAL=0` en los 22 kernels MoE auditados). El repo, de 343,7 GB, se publicó el 29 de diciembre de 2026 y no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal texto + visión; runtime HyperFlare con tensor parallel TP=2 |
| Parámetros totales | 422B (según nomenclatura del modelo base y del repo) |
| Parámetros activos | 24B (denominación A24B del modelo base) |
| Longitud de contexto | No se declara una ventana nominal; la caché KV en VRAM pura medida alcanza 2.523.136 tokens (@gb202) y 1,64–1,81M tokens (@gb10), con pruebas NIAH frías de 17K a 545K |
| Tipos de cuantización | BVT v4 `hyb_n32k64` / `hyb_e4m3` a 2,75 bpw en expertos MoE; MXFP8 en densos, GDP y LM head; NVFP4 en cabeza draft MTP-5; Dual-NVFP4 decode en @gb10 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `license: other`) |
| Formato de pesos | Paquete nativo flare (núcleo de 156,22 GiB con 4 firmas verificadas y 114 ficheros compañeros), no safetensors ni GGUF |
| Biblioteca | flare v0.8.0+ |
| Pipeline | image-text-to-text |
| Modelo base | mistralai/NemoChonk-Flash-422B-A24B-Preview y eidonix/NemoChonk-Flash-422B-BVT-HYB-E4M3-2.75bpw |
| Tamaño del repo | 343,7 GB |
| Hardware objetivo | @gb202: 2× RTX PRO 6000 Blackwell 96 GB (SM120); @gb10: 2× DGX Spark 128 GB (SM121) |
| Publicador | FujitsuPolycom (publisher.json, `development: false`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con capas MoE de gran escala (422B totales, 24B activos) al que se ha añadido un núcleo de visión Pixtral para entrada image-text-to-text. Sobre esa base, el artefacto FLARE es un paquete exclusivamente de cuantización y compilación de kernels: BVT v4 con esquema `hyb_n32k64` y `hash_msb_d2`, PTQ puro con 0 QAD (sin ajuste tras cuantización), que fija los expertos MoE en 2,75 bpw mientras mantiene densos, GDP y LM head en MXFP8. Las potencias de 2 asignadas a la cuantización (2,75 bpw) y los kernels de prefill no bloqueados `M96/M192` con `STACK=0, LOCAL=0` son las innovaciones centrales del artefacto.

En la rama @gb202 se configura `TP=2`, `DCP=2`, `max_active=16` y chunk de prefill de 4096 tokens, con visión Pixtral a concurrencia de imagen 2 y cabeza draft MTP-5 en NVFP4 (`speculative_token_capacity=64`, anchos [1,2,3,4,5,6]) para decodificación especulativa. En @gb10 se usa `TP=2`, `DCP=1`, `max_active=32`, chunk de 8192 tokens, visión Pixtral a 4 vías, Dual-NVFP4 decode y selección en tiempo de ejecución de MTP=5/2/0 (`--include-no-mtp`). Los datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada; la model card solo reporta métricas de calidad heredadas del upstream Eidonix y una divergencia KL agrupada de 0,038492 respecto al original.

## Capacidades

- Generación de texto multilingüe dentro de las capacidades del modelo base (el listado de idiomas no se detalla).
- Razonamiento matemático de nivel competición: el upstream reporta 59/60 en AIME y 98,33% en AIME 24+25.
- Razonamiento científico: 176/198 en GPQA y 88,89% en GPQA Diamond según el upstream.
- Comprensión de imagen y texto (pipeline image-text-to-text) con núcleo Pixtral, validado con una prueba de OCR de Pixtral Vision.
- Contexto masivo verificado: recuperación tipo NIAH con 6/6 aciertos en configuraciones frías entre 17K y 545K tokens, sin CJK.
- Decodificación especulativa MTP-5 en NVFP4 integrada en el runtime, con verificación adaptativa.
- Concurrencia alta: hasta 16 peticiones simultáneas en @gb202 y 32 en @gb10 con política de scheduler balanceada.
- Ejecución por tensor parallel TP=2 en un driver que selecciona automáticamente la rama (`@gb202` o `@gb10`) según la GPU detectada.
- No se documentan en la información disponible ni tool calling ni function calling, ni soporte de audio.

## Casos de uso

- Análisis de documentos extensos: con una caché KV en VRAM de 2,52 millones de tokens en @gb202, el modelo puede ingerir libros completos, expedientes o contratos de cientos de miles de tokens y responder preguntas sin fragmentación ni RAG obligatorio; los 220,2 tok/s de decodificación a 545K tokens mantienen la interactividad.
- Procesamiento batch de alto rendimiento: con 16 flujos concurrentes y 1.032,14 tok/s E2E agregados (@gb202), es apto para generar descripciones, resúmenes o clasificaciones sobre corpus masivos en una workstation dual-GPU.
- Visión aplicada a producción: el núcleo Pixtral con concurrencia de imagen 2 en @gb202 y 4 en @gb10 permite digitalizar documentos escaneados (OCR validado) y enriquecer texto a partir de capturas o formularios.
- Razonamiento matemático y científico asistido: las cifras del upstream (98,33% AIME, 88,89% GPQA Diamond) justifican su uso en pipelines de verificación de derivaciones, tutoría avanzada o preevaluación de hipótesis antes de revisión humana.
- Servicio de chat de contexto largo por sesión: la caché KV pura en VRAM sin derrame a host RAM evita los picos de latencia por swap, útil para asistentes que acumulan historiales de cientos de miles de tokens.
- Despliegue en clúster de escritorio con DGX Spark: la rama @gb10 (87,30 GiB por GPU, MTP seleccionable en tiempo de ejecución) permite servir 422B activando 24B en dos equipos de 128 GB, con 8K de chunk de prefill para cargas mixtas.
- Evaluación de cuantización y kernels: investigadores pueden comparar BVT v4 HYB-E4M3 con el base sin cuantizar usando la métrica KL reportada (0,038492) y los recuentos de correctitud (7/7, 6/6 NIAH).

## Benchmarks y rendimiento

| Métrica | Resultado auditado | Notas |
|---|---|---|
| Decode C=1, T=0.0, 512 tok | 225,83 tok/s (prosa) | Rust 208,31 tok/s; Python 209,57 tok/s; JSON 374,83 tok/s (@gb202) |
| Escalado C=4 (agregado / E2E) | 531,28 / 480,68 tok/s | 256 tok/flujo, T=0.0, 1.024/1.024 tokens |
| Escalado C=8 (agregado / E2E) | 890,97 / 781,59 tok/s | 256 tok/flujo, T=0.0 |
| Escalado C=16 (agregado / E2E) | 1.352,85 / 1.032,14 tok/s | 256 tok/flujo, T=0.0 |
| Prefill NIAH en frío (17K–545K) | 9.371–9.913 tok/s | 9.555 @ 17K; 9.913 @ 70K; 9.371 @ 545K |
| Decode C=1 en contexto profundo | 220,2–266,1 tok/s | 266,1 @ 133K; 220,2 @ 259K; 220,2 @ 545K |
| Correctitud y auditoría de kernels | 7/7 + 6/6 | 7/7 calidad + OCR con Pixtral Vision; 6/6 NIAH frío; 22/22 kernels MoE con STACK=0, LOCAL=0 |
| AIME (modelo upstream Eidonix) | 59/60 | 98,33% en AIME 24+25 |
| GPQA (modelo upstream Eidonix) | 176/198 | 88,89% GPQA Diamond |
| Divergencia KL agrupada | 0,038492 | Medida respecto al base, con 0 QAD |

No hay datos de MMLU, HumanEval ni GSM8K en la información disponible, ni mediciones de la rama @gb10 más allá de sus cifras de carga de memoria (87,30 GiB/GPU y 1,64–1,81M tokens de KV).

## Requisitos de hardware

- Rama @gb202: 2× NVIDIA RTX PRO 6000 Blackwell Workstation Edition de 96 GB (SM120), con PCIe Gen5 P2P; 82,72 GiB cargados por GPU y 29,3 s de arranque en frío. Medidas tomadas con límite de potencia de 600 W y reloj de memoria de 17.001 MHz (+6000 de offset).
- Rama @gb10: 2× NVIDIA DGX Spark de 128 GB (SM121); 87,30 GiB cargados por GPU, con TP=2, DCP=1 y hasta 32 peticiones activas.
- El paquete no cabe en GPU de consumo (RTX 4090/5090): el núcleo ocupa 156,22 GiB y está compilado para SM120/SM121 Blackwell, sin kernels para Ada/Ampere.
- Almacenamiento: SSD NVMe local de al menos ~156,22 GiB (el repo completo ocupa 343,7 GB).
- Despliegue: exclusivo mediante `flare run` (v0.8.0+), que autoselecciona la rama según la GPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos no es GGUF ni safetensors.
- Límites recomendados: `--memory-limit -512M`, `--kv-cache-limit memory`, `--scheduler-policy balanced`, `--mtp-draft-tokens 5 --mtp-adaptive-verification`, más `--publisher-keys publisher.json` para verificar firmas.
- Rendimiento esperado: prefill de ~9,4–9,9K tok/s en contextos de 17K a 545K y decode C=1 de ~220–266 tok/s con MTP-5; latencia y throughput de @gb10 no publicados.

## Comparativa con modelos similares

| Modelo | Parámetros (total / activos) | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-BVT4-FLARE | 422B / 24B | Caché KV de 2,52M tokens (@gb202), NIAH hasta 545K | mistral-5-ecosystem-open-weight-license | HF, runtime flare v0.8.0+ | Cuantización 2,75 bpw, multimodal Pixtral, solo Blackwell SM120/SM121, 0 descargas |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B / 24B | No disponible | No disponible | HF (modelo base) | Sin cuantización BVT ni kernels de despliegue; referencia de calidad del upstream |
| eidonix/NemoChonk-Flash-422B-BVT-HYB-E4M3-2.75bpw | 422B / 24B | No disponible | No disponible | HF (base cuantizado) | Misma cuantización BVT v4, pero sin los núcleos FLARE ni las ramas @gb202/@gb10 |
| Modelos de rango ~400–500B MoE de otros proveedores | No disponible | No disponible | No disponible | No disponible | Sin datos en la información proporcionada para comparar cifras de benchmarks |

## Limitaciones y advertencias

- Licencia `other` (mistral-5-ecosystem-open-weight-license): hay que revisar el fichero LICENSE.md del repo antes de cualquier uso comercial; las condiciones concretas no se detallan en la información disponible.
- Bloqueo efectivo a Blackwell SM120/SM121: dependencia de `flare v0.8.0+` y de kernels compilados por arquitectura (`gb202-tp2`, `gb10-tp2-cluster`), sin rutas alternativas documentadas.
- La cuantización a 2,75 bpw introduce divergencia respecto al modelo original (KL agrupada 0,038492); las métricas de AIME y GPQA citadas provienen del upstream Eidonix y no avalan el rendimiento degradado en todos los dominios.
- El idioma de las pruebas NIAH se restringe a configuraciones sin CJK; el rendimiento en otros idiomas no está verificado y los idiomas soportados no se listan.
- Es un artefacto de cuantización y empaquetado, no un modelo entrenado: hereda los sesgos, el riesgo de alucinación y las limitaciones del modelo base, sin datos de mitigación en la model card.
- Efecto de confianza: instalarlo desde el repo exige verificar las 4 firmas y los 114 ficheros compañeros mediante `--publisher-keys publisher.json`; sin esa comprobación, el artefacto de 156,22 GiB queda sin garantía de integridad.
- Sin detalles sobre seguridad frente a contenido dañino, uso dual ni modo de razonamiento explícito; la información disponible no cubre esas garantías.
- Repo de reciente publicación (29–30 de diciembre de 2026) con 0 descargas y 0 likes: no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FujitsuPolycom/NemoChonk-Flash-422B-BVT4-FLARE
- Modelo base sin cuantizar: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Cuantización base BVT v4: https://huggingface.co/eidonix/NemoChonk-Flash-422B-BVT-HYB-E4M3-2.75bpw
- Licencia: LICENSE.md dentro del repositorio de Hugging Face (no se ofrece URL directa en la información disponible)
- Publicador y claves de firma: publisher.json dentro del repositorio de Hugging Face
- No se han encontrado en la información disponible papers, blogs, repositorios de código ni demos adicionales.
