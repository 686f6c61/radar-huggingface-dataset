# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF

## Resumen

Swift-Qwen4-35B-A3B Heretic-Cyber-Multilingual-Fix-GGUF es un paquete de cuantizaciones GGUF publicado por CreeJee que fusiona sobre el tronco Qwen4-35B-A3B una combinación de ajustes orientados a ciberseguridad ofensiva y defensiva, reducción de negativas (abliteration), corrección multilingüe y corrección de fuga entre idiomas. El resultado es una mezcla ortogonal en la que los módulos recurrentes `linear_attn` (denominados Frozen-GDN) permanecen congelados al 100 % y los cambios se concentran en 44 matrices no recurrentes y en el experto compartido.

El repositorio se distribuye como 10 niveles de cuantización pre-fusionados que abarcan desde GSQ-RCO (`IQ2_S`, `Q2_K_XL`, `IQ3_XXS`, `IQ3_S`) hasta Unsloth Dynamic (`UD-IQ4_XS`, `UD-Q4_K_XL`, `UD-Q5_K_M`, `UD-Q5_K_XL`, `UD-Q6_K_XL`, `UD-Q8_K_XL`), junto con un `mmproj-BF16.gguf` para entrada de imagen y una LoRA independiente de 227,3 MiB con rango r=96. La licencia es Apache 2.0 y la pipeline declarada es `image-text-to-text`.

Su relevancia práctica reside en que empaqueta en un único conjunto de archivos GGUF capacidades que normalmente exigen varios modelos separados: razonamiento conciso con trazas think reducidas, generación de reglas YARA y análisis de vulnerabilidades, y soporte multilingüe corregido, todo ejecutable con llama.cpp, LM Studio u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) Qwen4 con módulos recurrentes `linear_attn` congelados (Frozen-GDN), módulos QSA y `shared_expert`; pipeline `image-text-to-text` |
| Parametros totales | No disponible de forma verificada; el identificador indica 35B totales y A3B activos, pero el recuento de parámetros aparece sin verificar en el repositorio |
| Parametros activos | No disponible de forma verificada (la nomenclatura A3B sugiere aproximadamente 3B activos) |
| Longitud de contexto | Hasta 1M tokens según la model card (recurrencia sin bucle de los módulos Frozen-GDN) |
| Tipos de cuantizacion | GGUF en 10 niveles: IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S, UD-IQ4_XS, UD-Q4_K_XL, UD-Q5_K_M, UD-Q5_K_XL, UD-Q6_K_XL, UD-Q8_K_XL; proyector `mmproj-BF16.gguf`; LoRA independiente en GGUF |
| Idiomas soportados | No disponible (el nombre indica corrección multilingüe y las etiquetas mencionan coreano, sin listado oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shards, con cuantizaciones dinámicas); LoRA `r=96` en GGUF; borradores especulativos MTP en GGUF (`Q8_0` y `Q4_K_M`) |

## Arquitectura y entrenamiento

El modelo parte de `ukisai/Swift-Qwen4-35B-A3B`, un Qwen4 MoE con 150 módulos `linear_attn` recurrentes que habilitan la recurrencia de contexto de 1M tokens y trazas de razonamiento concisas. Sobre esa base se aplica una fusión ortogonal que combina: `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` para la eliminación de direcciones de rechazo mediante 44 escritores 2D BF16 (32 no recurrentes más 16 `linear_attn.out_proj`), con las 6 direcciones principales de Heretic protegidas mediante proyección FP64 `(I - Q Q^T)`; `Blackfrost-AI/Cyber-Frost-35B` para red-team, ingeniería inversa y caza de bugs, aplicado con rango 32 SVD tras sustracción Arm-1 (ratio mediano Arm-1 de 0,28852 y mediana `s[31]/s[32]` de 2,5972x); y `rezraf/Qwen4-35B-A3B-Cyber` v4 para blue-team, AppSec y YARA. Los pesos de mezcla indicados son QSA 0,35, `shared_expert` 0,25 y `linear_attn` 0,0, es decir, congelado.

Los módulos recurrentes se mantienen al 100 % congelados frente a las ediciones de ciberseguridad (134 intactos en la rama Clean y 16 `out_proj` con Heretic más Baguvics), lo que preserva la estabilidad de la recurrencia de contexto largo bajo modificaciones de estilo. La corrección multilingüe procede de `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` y la fuga entre idiomas se corrige con `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA`. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con trazas think concisas.
- Redacción y ajuste de reglas YARA para detección.
- Tareas de ingeniería de seguridad ofensiva: red-team, ingeniería inversa y búsqueda de vulnerabilidades.
- Tareas de blue-team y AppSec: análisis defensivo, triaje y revisión de superficie de ataque.
- Entrada de imagen junto a texto mediante el proyector `mmproj-BF16.gguf`.
- Decodificación especulativa mediante borradores DFlash2 empaquetados en `MTP/`.
- Soporte de LoRA independiente (`r=96`) aplicable en tiempo de inferencia con `--lora`.
- Corrección multilingüe y mitigación de fuga entre idiomas.
- Modo sin rechazo (abliterated): el modelo no aplica las negativas originales del Qwen4 base.
- Compatibilidad declarada con llama.cpp, LM Studio y Ollama.

## Casos de uso

- Revisión de reglas de detección: generar y depurar reglas YARA a partir de muestras descritas o de indicadores, aprovechando el componente blue-team de la fusión y la capacidad de tool calling en bucles de validación.
- Laboratorio de red-team en entorno controlado: elaboración de hipótesis de explotación, análisis de binarios y reconocimiento sobre rangos autorizados, con las negativas reducidas que habitualmente bloquean este tipo de consultas.
- Análisis de vulnerabilidades en código propio: revisión de fragmentos fuente con el componente AppSec y generación de informes de impacto y remediación.
- Asistente de operaciones SOC: correlación de alertas de multiple paso con contexto largo (hasta 1M tokens declarados) para sostener cadenas de evidencia extensas sin truncar.
- Documentación técnica multilingüe: redacción de informes de incidentes en varios idiomas aprovechando el ajuste Multilingual-Fix y la corrección de fuga entre idiomas.
- Análisis de capturas y diagramas: ingestión de imagen junto a texto con `mmproj-BF16.gguf` para describir topologías de red o capturas de interfaces de herramientas de seguridad.
- Despliegue local en estaciones de trabajo: uso de las variantes `IQ2_S` o `UD-Q4_K_XL` en llama.cpp u Ollama para pruebas sin exponer datos fuera de la máquina.
- Ajuste específico sobre la base: aplicar la LoRA pública `r=96` con `--lora` para reproducir el comportamiento Heretic-Cyber sobre otros pesos Qwen4 de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas internas del proceso de fusión: ratio mediano Arm-1 de 0,28852 y mediana `s[31]/s[32]` de 2,5972x para el rango 32 SVD del componente Cyber-Frost.

## Requisitos de hardware

- VRAM: la model card no publica cifras de VRAM. El repositorio ocupa 300,2 GB en total por incluir los 10 niveles de cuantización; el nivel mayor (`UD-Q8_K_XL`) exige el mayor presupuesto y los niveles `IQ2_S` y `UD-Q4_K_XL` los menores. El recuento de parámetros está sin verificar, por lo que no se ofrecen estimaciones derivadas.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; el rango de cuantizaciones desde `IQ2_S` a `UD-Q4_K_XL` está pensado para hardware limitado, pero sin datos oficiales de VRAM no puede afirmarse qué tarjeta concreta lo soporta.
- Opciones de despliegue: llama.cpp, LM Studio y Ollama (declaradas en las etiquetas); los borradores DFlash2 de `MTP/` (431 MB en Q8_0, 240 MB en Q4_K_M) permiten decodificación especulativa en llama.cpp.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Notas |
|---|---|---|---|---|
| CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF | Qwen4-35B-A3B MoE congelado GDN, fusión de 9 bases | 1M tokens (declarado) | Apache 2.0 | 10 niveles GGUF, LoRA r=96, proyector de imagen |
| CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF | Misma base sin los componentes Cyber | 1M tokens (declarado) | Apache 2.0 | Hermano del mismo autor; sin ajustes Cyber-Frost ni Cyber |
| ukisai/Swift-Qwen4-35B-A3B | Base Qwen4-35B-A3B con razonamiento conciso y Frozen-GDN | 1M tokens | No disponible | Modelo base directo de esta fusión |
| rezraf/Qwen4-35B-A3B-Cyber (v4) | Especialización en blue-team y AppSec | No disponible | No disponible | Uno de los componentes integrados; rango 32, alpha 32 |
| Blackfrost-AI/Cyber-Frost-35B | Especialización en red-team | No disponible | No disponible | Otro componente integrado; aplicado con peso QSA 0,35 y `shared_expert` 0,25 |

## Limitaciones y advertencias

- Modelo explícitamente abliterated: se eliminan las direcciones de rechazo, por lo que puede producir contenido que el Qwen4 base rechazaría; los usuarios asumen la responsabilidad de sus salidas.
- Fusión de nueve modelos base con pesos de mezcla manuales (QSA 0,35, `shared_expert` 0,25): el comportamiento puede degradarse de forma no uniforme en tareas no relacionadas con seguridad o idiomas, especialmente fuera del dominio cubierto por las LoRA de corrección.
- Riesgo de alucinación inherente a modelos de tamaño medio con decodificación especulativa; las trazas think son concisas y la información disponible no cuantifica tasas de error.
- Los requisitos de hardware no están documentados y el recuento de parámetros está sin verificar, lo que complica el dimensionamiento en producción.
- Los pesos se actualizan con frecuencia: la revisión del 25 de diciembre sustituye rezraf v3 por v4 y solo cambia el shard 1, lo que puede dejar copias locales inconsistentes si se descargan archivos de fechas distintas.
- El modelo se distribuye bajo Apache 2.0 y el autor declara uso previsto para seguridad autorizada, análisis de vulnerabilidades, reglas de detección de blue-team y laboratorios controlados, pero la licencia no exime de la normativa aplicable al uso de herramientas ofensivas.
- La compatibilidad declarada se limita a llama.cpp, LM Studio y Ollama; no hay constancia de integración con servidores de inferencia como vLLM o TGI.
- Los idiomas soportados no están listados de forma oficial; el nombre menciona multilingüismo y las etiquetas citan coreano, sin cobertura documentada.

## Enlaces

- Repositorio principal: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- Rama de la versión rezraf v3: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF/tree/rezraf-v3
- Apple Silicon oMLX: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- Multilingual-Fix GSQ-RCO: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Multilingual-Fix Unsloth UD: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Heretic GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Basalt: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Base principal: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante GGUF base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Variante GSQ-RCO base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- ISTA-DASLab GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Heretic sin censura: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Cyber-Frost: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Qwen4-35B-A3B-Cyber v4: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- LoRA de corrección de fuga entre idiomas: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA de corrección multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
