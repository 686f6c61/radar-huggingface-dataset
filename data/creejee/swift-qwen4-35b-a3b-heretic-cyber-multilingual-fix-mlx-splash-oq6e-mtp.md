# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ6e-mtp

## Resumen

Modelo derivado de la familia Qwen4-35B-A3B en formato MLX, publicado por CreeJee el 13 de diciembre de 2026. Se trata de un checkpoint de fusión (merge) que combina siete modelos y LoRA base para obtener un modelo de arquitectura MoE con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos, orientado a razonamiento conciso, ciberseguridad ofensiva y defensiva, y capacidades multilingües reforzadas. El modelo conserva la torre de visión del tronco base (pipeline image-text-to-text) y emplea cuantización oQ6e de 6 bits con Multi-Token Prediction (MTP) en formato splash.

Su relevancia radica en que agrupa en un único checkpoint tres modificaciones habitualmente conflictivas: eliminación direccional de refusals (técnica Heretic), ajuste fino de dominio de ciberseguridad en doble dirección (red-team/reversing y blue-team/YARA) y corrección de fugas lingüísticas en coreano y CJK. Todo ello sin re-cuantizar beneficio sobre los expertos enrutados y manteniendo congeladas las capas recurrentes Gated DeltaNet para preservar el comportamiento de contexto largo.

El repositorio ocupa 48,7 GB en disco, con aproximadamente 45,4 GiB de pesos en 10 shards y un uso residente estimado de 28,7 GiB cuando se activa el offload a SSD de PLE. Está pensado para ejecutarse en Apple Silicon mediante MLX, y declara licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4, tag qwen4_moe) con capas recurrentes Gated DeltaNet (GDN) y atención QSA; torre de visión (image-text-to-text) |
| Parametros totales | ~35.000 millones (35B-A3B, segun nombre del repositorio) |
| Parametros activos | ~3.000 millones (A3B, segun nombre del repositorio) |
| Longitud de contexto | hasta 1M tokens (referencia a contexto de 1M en la model card; no se detalla configuracion) |
| Tipos de cuantizacion | oQ6e de 6 bits en expertos (oQ6e-mtp/splash); 8-bit en lm_head; mezcla de pesos BF16/FP32 en el merge |
| Idiomas soportados | no disponible (la model card menciona correccion multilingüe, coreano/CJK anti-fuga, pero no lista idiomas oficiales) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (10 shards, ~45,4 GiB); repo total 48,7 GB |

## Arquitectura y entrenamiento

El checkpoint no es un entrenamiento desde cero, sino una fusión ortogonal de siete modelos base y LoRA: tronco de razonamiento conciso `ukisai/Swift-Qwen4-35B-A3B`, eliminación de refusals `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic`, ciberseguridad red-team `Blackfrost-AI/Cyber-Frost-35B`, ciberseguridad blue-team/AppSec `rezraf/Qwen4-35B-A3B-Cyber` (v3 en v4), corrección multilingüe `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA`, y el esqueleto MLX `mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp`.

La técnica de merge descrita por el autor aplica proyección ortogonal en codificación FP64 sobre subespacios duales (`max_orth_res = 1.53e-16`), combinando los ajustes de ciberseguridad únicamente en las 160 matrices no recurrentes (módulos QSA y shared_expert), con pesos de mezcla de 0.35 para Cyber-Frost y 0.80 para rezraf v3, y manteniendo las 30 capas Gated DeltaNet recurrentes completamente congeladas frente a las ediciones de ciberseguridad (16/16 `linear_attn.out_proj` byte-idénticas). La eliminación de refusals se aplica sobre 44 writers BF16 en las capas L18..L39 protegiendo las top-6 direcciones SVD Heretic mediante `(I - Q Q^T)`. La corrección lingüística usa proyección FP64 `u_lang` sobre 50 writers no recurrentes. El autor reporta que la norma combinada ortogonal `rel_L2` de los 160 módulos Dual-Cyber queda en un envolvente de 0.091%–0.721% (mediana 0.303%), dentro del envolvente anti-loop de rezraf v3.

## Capacidades

- Generación de texto conversacional multi-turno con modo de razonamiento conciso (el autor menciona trazas short think menos verbosas).
- Razonamiento de varios pasos y ejecución de agentes, heredado de los ajustes Fable-5 Coding/Tool-Use + Dr. GRPO del base rezraf v3.
- Generación de código y uso de herramientas (tool calling / function calling), según la referencia Fable-5 Coding/Tool-Use.
- Ciberseguridad ofensiva (red-team, reversing, bug-hunting) y defensiva (blue-team, AppSec, reglas YARA, análisis de logs de seguridad).
- Multimodalidad imagen-texto (pipeline image-text-to-text) heredada del tronco Swift-Qwen4-35B.
- Capacidades multilingües con corrección anti-fuga enfocada en coreano y CJK.
- Contexto largo de hasta 1M tokens con recurrencia Gated DeltaNet.
- Modo Heretic: reducción direccional de refusals (contenido menos rechazado cuando las políticas lo permiten).

## Casos de uso

- Análisis de vulnerabilidades en laboratorio autorizado: el modelo puede revisar fragmentos de código, identificar patrones de debilidad y proponer exploits de prueba en entornos de CTF o pentest, gracias al ajuste Cyber-Frost + rezraf orientado a reversing y bug-hunting.
- Generación y depuración de reglas YARA/Sigma y detección en SIEM: el ajuste blue-team con GRPO anti-loop y YARA permite proponer firmas para detección de malware y analizar logs de seguridad con respuestas estructuradas.
- Automatización de AppSec en pipelines CI/CD: integrado como servicio de inferencia MLX, puede revisar PRs y emitir diagnósticos de seguridad con tool calling, reduciendo falsos positivos por las trazas concisas del tronco Swift.
- Asistente de desarrollo con modo razonamiento: para tareas de código y depuración multi-paso con contexto largo, aprovechando el contexto de hasta 1M tokens para repositorios extensos.
- Atención técnica multilingüe: conversaciones de soporte en coreano y otros idiomas CJK donde la corrección langleak evita mezclas de idioma en respuestas (Han content leak = 0 según el autor).
- Análisis de imágenes con contexto textual: al conservar la torre de visión, el modelo puede describir capturas de pantalla de terminales o diagramas de red en tareas de soporte técnico y documentación de seguridad.
- Investigación de seguridad sin filtros: como base para investigación local no alineada (análisis de muestras, explicación de técnicas ofensivas) siempre bajo autorización expresa y en entornos aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor cita métricas de los modelos base (SecBench EN 83,0% Q4 / 78,0% BF16, Rook-SecOps 96,1%, SecLog-Bench 36,1% con 0 loops para rezraf v3) pero no presenta evaluaciones propias del checkpoint fusionado.

## Requisitos de hardware

- VRAM/unified memory estimada: ~28,7 GiB residentes con offload PLE a SSD según el autor; ~45,4 GiB de pesos completos en disco (10 shards).
- Plataforma objetivo: Apple Silicon con MLX (no hay versión instructiva anunciada en esta card para CUDA; el autor enlaza variantes GGUF/Strata/Basalt separadas).
- GPU de Apple recomendadas: equipos con 32 GiB de memoria unificada o más (M2/M3/M4 Max/Ultra) para carga completa; con offload a SSD puede funcionar en configuraciones de 32 GiB ajustadas.
- No cabe en GPU consumer con VRAM dedicada en formato MLX; para NVIDIA, usar las variantes GGUF/Strata/Basalt enlazadas por el autor con llama.cpp o vLLM.
- Opciones de despliegue: MLX (mlx-lm / MLX server) en Apple Silicon; llama.cpp, vLLM o Ollama solo mediante los repositorios GGUF enlazados (no este formato MLX).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ6e-mtp (esta ficha) | ~35B totales, ~3B activos | hasta 1M (referencia) | Apache 2.0 | MLX safetensors 6-bit | Merge Heretic + Cyber + Multilingual en Apple Silicon |
| ukisai/Swift-Qwen4-35B-A3B (base) | ~35B totales, ~3B activos | no disponible | no disponible | safetensors | Razonamiento conciso, sin ediciones Cyber ni Heretic |
| Blackfrost-AI/Cyber-Frost-35B (base) | ~35B totales, ~3B activos | no disponible | no disponible | safetensors | Ciberseguridad red-team / reversing |
| rezraf/Qwen4-35B-A3B-Cyber (base v3) | ~35B totales, ~3B activos | no disponible | no disponible | safetensors | Blue-team / AppSec + GRPO anti-loop |

La ventaja del checkpoint fusionado es la integración en un único modelo de las tres especializaciones sin re-cuantizar, mientras que los modelos base cubren solo una de ellas. La contrapartida es un linaje de fusión más complejo y una superficie de riesgos mayor al combinar contenido sin censura con ajustes de seguridad ofensiva.

## Limitaciones y advertencias

- El modelo es un derivado "uncensored/abliterated": la eliminación direccional de refusals puede incrementar respuestas a solicitudes sensibles o peligrosas fuera de laboratorios autorizados. El autor advierte explícitamente: "Do not expose unfiltered to untrusted end users".
- Riesgo de alucinación estándar en modelos de 35B-A3B; las trazas concisas de razonamiento pueden reducir explicitud pero no eliminar errores factuales.
- Sesgos desconocidos: no se han publicado evaluaciones de sesgo del modelo fusionado; los modelos base provienen de ajustes especializados y LoRA comunitarias sin auditoría pública detallada.
- Idiomas oficiales no declarados: la model card no enumera idiomas soportados, aunque menciona correcciones específicas para coreano y CJK.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero hereda las condiciones de atribución y obligaciones de los modelos base y LoRA de terceros (conviene revisar cada licencia base por separado).
- El formato es exclusivamente MLX; para producción en servidores NVIDIA o Linux CUDA es necesario recurrir a las variantes GGUF/Strata/Basalt del autor, que no están cubiertas por esta ficha.
- Las métricas de ortogonalidad y "zero-loop" son internas al autor y no están verificadas por terceros; tómese como información orientativa.
- El pipeline es image-text-to-text; las pruebas de visión no están documentadas con resultados numéricos en la información disponible.
- Tamaño y consumo dependen del offload PLE a SSD; en Apple Silicon sin SSD NVMe rápido la latencia puede degradarse significativamente.

## Enlaces

- Repositorio principal: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Portafolio MLX unificado: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- Variante Multilingual-Fix GSQ-RCO GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Variante Multilingual-Fix Unsloth UD GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Variante Heretic GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- Variante Heretic-Cyber GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- Variante Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Variante Basalt: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Base Swift-Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Base Cyber-Frost: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Base Cyber v3: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Base MLX oQ6e-mtp: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix (LPFchan): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
