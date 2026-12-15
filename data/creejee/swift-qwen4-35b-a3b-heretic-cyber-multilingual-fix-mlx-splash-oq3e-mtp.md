# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ3e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ3e-mtp es un checkpoint derivado de la familia Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Lo publica el usuario CreeJee en Hugging Face como fusión de múltiples fine-tunes: la base Swift-Qwen4-35B-A3B de ukisai, una variante "Heretic" sin censura de OS-Software, dos fine-tunes orientados a ciberseguridad (Cyber-Frost-35B de Blackfrost-AI y Qwen4-35B-A3B-Cyber de rezraf) y dos LoRA de corrección multilingüe y de fuga de idioma (Baguvics y LPFchan).

El modelo está empaquetado en formato MLX con cuantización de 3 bits en los expertos (etiqueta oQ3e-mtp) y pensado para ejecutarse en Apple Silicon con 24-32 GB de memoria unificada mediante la herramienta Splash. Incorpora además capacidades de visión (pipeline image-text-to-text) y un modo de razonamiento conciso heredado de la línea Swift.

Su relevancia radica en que combina en un solo checkpoint tres propiedades poco habituales simultáneamente: reducción de rechazos para investigación de seguridad autorizada, corrección de fuga de idioma en contextos multilingües (con atención especial al coreano) y un empaquetado MLX de bajo peso que permite inferencia local en portátiles Mac. La licencia es Apache 2.0, lo que facilita su uso comercial, aunque el propio autor advierte de que no debe exponerse sin filtros a usuarios finales no confiables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) tipo Qwen4, con capas de atención lineal GDN (linear_attn) congeladas y componentes de visión |
| Parametros totales | 35B (35.000 millones, según nomenclatura del modelo) |
| Parametros activos | ~3B (A3B, según nomenclatura del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits en expertos (oQ3e-mtp); KV cache en int8 (opción --kv-format int8) |
| Idiomas soportados | Multilingüe (con corrección específica para coreano); lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (7 shards, ~28,9 GiB en disco) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos basada en Qwen4 con 35B parámetros totales y ~3B activos por token. La arquitectura incluye 150 capas de atención lineal GDN (linear_attn) que, según la model card, se mantienen congeladas durante la fusión de los fine-tunes de ciberseguridad, de modo que las ediciones de comportamiento ofensivo/defensivo no alteran esas capas. El checkpoint incorpora además un componente de visión (pipeline image-text-to-text) y un modo de razonamiento conciso ("Swift") heredado de la base ukisai.

El entrenamiento es una fusión multi-etapa: parte de Swift-Qwen4-35B-A3B, aplica la reducción de rechazos de la variante Heretic, suma dos fine-tunes de ciberseguridad (Cyber-Frost-35B con resta de rango 32 en Arm-1, y rezraf Cyber v2 con scale=0.80 sobre 160 módulos QSA y de expertos compartidos) y añade dos LoRA de corrección multilingüe y anti-fuga de idioma. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. La cuantización final es de 3 bits en los expertos con un esquema denominado oQ3e-mtp (multi-token prediction), empaquetado para MLX y con soporte de offload SSD de PLE.

## Capacidades

- Generación de texto y razonamiento conciso (modo Swift).
- Capacidades de visión: entrada image-text-to-text.
- Razonamiento multi-paso y soporte de conversación multi-turno.
- Capacidades multilingües con corrección específica de fuga de idioma (especialmente coreano).
- Comportamiento "uncensored" (reducción de rechazos) orientado a investigación autorizada.
- Conocimiento y asistencia en ciberseguridad: red-team, blue-team y purple-team (detección, análisis de vulnerabilidades, reglas de detección).
- Multi-token prediction (MTP) para decodificación acelerada.
- No se documenta explícitamente soporte de tool calling ni function calling en la información disponible.

## Casos de uso

- Análisis de vulnerabilidades en laboratorio autorizado: el modelo puede asistir en la revisión de código y configuración para identificar debilidades, gracias a su fine-tune de ciberseguridad y a la reducción de rechazos que evita bloqueos en consultas técnicas legítimas.
- Generación de reglas de detección blue-team: útil para redactar firmas, reglas SIEM o lógica de detección a partir de descripciones de amenazas, aprovechando el componente Cyber-Frost.
- Ejercicios CTF y red-team: el checkpoint está orientado explícitamente a labs de seguridad y competiciones, donde la reducción de rechazos permite explorar técnicas ofensivas en entornos controlados.
- Asistente local en Apple Silicon: con ~18 GiB residentes y offload SSD, puede desplegarse en Macs de 24-32 GB para investigación sin depender de la nube, usando `splash serve` con KV cache int8.
- Procesamiento multimodal de documentación técnica: al soportar image-text-to-text, puede extraer información de capturas, diagramas de red o informes escaneados en flujos de análisis de seguridad.
- Investigación multilingüe: la corrección anti-fuga de idioma y el soporte de coreano lo hacen adecuado para tareas en las que se requiere mantener el idioma de respuesta sin mezclas indeseadas.
- Evaluación comparativa de modelos sin censura: sirve como referencia para estudiar el efecto de la fusión Heretic y de los fine-tunes de ciberseguridad sobre el comportamiento del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: ~18 GiB residentes con offload SSD de PLE; ~28,9 GiB en disco (7 shards).
- GPU recomendadas: Apple Silicon con memoria unificada de 24-32 GB (requisito indicado por el autor para el formato MLX).
- No está pensado para GPU NVIDIA consumer; el empaquetado es MLX (Apple Silicon). No se documenta compatibilidad con CUDA.
- Opciones de despliegue: `splash serve` (herramienta Splash) con `--kv-format int8`; formato MLX safetensors.
- Latencia y throughput: no disponibles. El esquema oQ3e-mtp y el multi-token prediction están orientados a acelerar la decodificación, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ3e-mtp | 35B totales / ~3B activos | no disponible | Apache 2.0 | MLX safetensors (3-bit) | Fusion Heretic + doble Cyber + fix multilingüe |
| CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp | 35B / ~3B activos | no disponible | Apache 2.0 | MLX safetensors | Modelo base directo, sin capa Cyber/Heretic |
| ukisai/Swift-Qwen4-35B-A3B | 35B / ~3B activos | no disponible | no disponible | no disponible | Base Swift concisa |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / ~3B activos | no disponible | no disponible | no disponible | Variante sin censura |
| Blackfrost-AI/Cyber-Frost-35B | 35B / ~3B activos | no disponible | no disponible | no disponible | Fine-tune de ciberseguridad |
| rezraf/Qwen4-35B-A3B-Cyber | 35B / ~3B activos | no disponible | no disponible | no disponible | Fine-tune de ciberseguridad v2 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": la reducción de rechazos puede producir respuestas inapropiadas o peligrosas si se expone a usuarios finales no confiables; el autor recomienda uso estrictamente en investigación de seguridad autorizada.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados que lo evalúen.
- La fusión de múltiples fine-tunes puede degradar capacidades generales del modelo base; no se documenta evaluación de regresión.
- Longitud de contexto no disponible, lo que dificulta planificar tareas de contexto largo.
- Lista completa de idiomas no disponible; solo se menciona corrección específica para coreano y multilingüe genérico.
- Empaquetado exclusivo MLX: no es directamente usable en ecosistemas CUDA/vLLM/llama.cpp sin conversión.
- Cuantización de 3 bits en expertos: posible pérdida de precisión frente a versiones de mayor bit-width; no se publican métricas de degradación.
- Licencia Apache 2.0 permite uso comercial, pero el propio modelo arrastra las restricciones de sus bases (algunas sin licencia declarada en la información disponible).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria ni mantenimiento comprobado.
- No se documenta soporte de tool calling, lo que limita su integración en pipelines de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Modelo base directo: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Cyber-Frost: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Qwen4-Cyber: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- LoRA fix de idioma: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
