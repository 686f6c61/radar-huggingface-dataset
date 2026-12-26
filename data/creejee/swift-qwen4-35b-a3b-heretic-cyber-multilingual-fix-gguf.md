# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF es una recopilación de cuantizaciones GGUF distribuidas por el usuario CreeJee, construida mediante la fusión (merge) de varios derivados del modelo base Qwen4-35B-A3B: la variante Swift de ukisai, el fine-tune sin censura Heretic de OS-Software, los modelos de ciberseguridad Cyber-Frost-35B (Blackfrost-AI) y Qwen4-35B-A3B-Cyber (rezraf, versión v4) y los LoRA de corrección multilingüe y anti-fuga de idioma de Baguvics y LPFchan.

El objetivo del proyecto es combinar tres propiedades en un único paquete listo para usar con llama.cpp, LM Studio y Ollama: reducción de rechazos (denominada "abliterated" o "Heretic" en la model card), capacidades de ciberseguridad ofensiva y defensiva (red-team, blue-team, purple-team, AppSec y YARA) y corrección de fugas de caracteres CJK/coreanos en la generación multilingüe. El repositorio incluye diez niveles de cuantización pre-fusionados, un proyector multimodal en BF16 y un LoRA independiente de 227,3 MiB.

La ficha del modelo declara que la arquitectura es un transformer híbrido con módulos recurrentes de atención lineal (Gated DeltaNet, 150 módulos `linear_attn`) y atención QSA, con mezcla de expertos (MoE), soporte de visión y decodificación especulativa mediante borradores DFlash2. El modelo se publica bajo licencia Apache 2.0 y está orientado a investigación de seguridad autorizada y experimentación local controlada.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con MoE, atención QSA y 150 módulos recurrentes de atención lineal (Gated DeltaNet) |
| Parámetros totales | 35B (según la denominación del modelo; el recuento de parámetros no está verificado) |
| Parámetros activos | 3B (según la denominación A3B; no verificado) |
| Longitud de contexto | 1M tokens (declarado en la model card para la recurrencia Frozen-GDN) |
| Tipos de cuantización | GGUF: GSQ-RCO (IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S), Unsloth Dynamic (UD-IQ4_XS, UD-Q4_K_XL, UD-Q5_K_M, UD-Q5_K_XL, UD-Q6_K_XL, UD-Q8_K_XL) |
| Idiomas soportados | No disponibles explícitamente; la model card menciona corrección multilingüe y anti-fuga de CJK/coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado), proyector multimodal `mmproj-BF16.gguf`, LoRA GGUF independiente (`r=96`, 227,3 MiB) y borradores de decodificación especulativa (Q8_0: 431 MB; Q4_K_M: 240 MB) |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusión ortogonal de múltiples derivados sobre pesos BF16 de una sola pasada. La model card describe una protección de subespacios en FP64 que proyecta fuera del delta de ciberseguridad las direcciones de rechazo del componente Heretic (top-6 direcciones SVD) y las direcciones de idioma `u_lang` en 50 escritores no recurrentes, con residuos por debajo de 1e-12 de la norma. Los 150 módulos `linear_attn` permanecen 100 % congelados respecto a las ediciones de ciberseguridad (134 intactos y 16 con `out_proj` Heretic+Baguvics), lo que preserva la recurrencia de contexto largo.

Las ediciones de ciberseguridad afectan a 160 matrices no recurrentes (QSA y `shared_expert`): el componente Cyber-Frost aporta con pesos QSA de 0,35 y `shared_expert` de 0,25, mientras que el componente Cyber de rezraf v4 se aplica con escala 0,80. La corrección multilingüe combina los LoRA de Baguvics y LPFchan v3.2 sobre 190 matrices de atención (escala 1,0) y `lm_head` cuantizado en 8 bits/S8_K (escala 0,80). El tamaño relativo de la edición de ciberseguridad sobre las 160 matrices es de 0,16 % mínimo, 0,51 % mediano y 1,22 % máximo tras la proyección.

En cuanto al entrenamiento, la model card no documenta datos de preentrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO para los componentes fusionados. Se menciona el uso de etiquetas think para trazas de razonamiento concisas y la inclusión de borradores MTP/DFlash2 para decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento con trazas concisas mediante etiquetas think.
- Conocimiento de ciberseguridad ofensiva y defensiva: red-team, blue-team, purple-team, AppSec, análisis de vulnerabilidades y reglas YARA.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`, proyector `mmproj-BF16.gguf`).
- Corrección multilingüe con mitigación de fuga de caracteres CJK y coreanos.
- Modo sin censura ("uncensored", "abliterated") con reducción de rechazos en dominios de seguridad.
- Decodificación especulativa mediante borradores DFlash2 (MTP) para acelerar la inferencia.
- Compatibilidad declarada con llama.cpp, LM Studio y Ollama.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Análisis de vulnerabilidades en laboratorios autorizados: el modelo incorpora ajustes específicos de bug-hunting y reversing que permiten discutir cadenas de explotación y mitigaciones en un entorno local controlado.
- Generación de reglas YARA y firmas de detección: la fusión incluye el componente blue-team/AppSec pensado para producir detección defensiva en pipelines de seguridad.
- Ejercicios de red-team y CTF: el modo sin censura y las capacidades de razonamiento con etiquetas think facilitan el análisis de retos y la planificación de ataques simulados dentro de marcos autorizados.
- Experimentación local con contexto largo: la recurrencia Gated DeltaNet con contexto declarado de 1M tokens permite procesar documentos extensos de seguridad o registros de auditoría en una sola pasada.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones IQ2_S o Q4_K_XL reducen el peso del modelo para ejecutarlo con llama.cpp u Ollama sin infraestructura de servidor.
- Análisis de capturas o documentación con componente visual: el proyector multimodal permite incluir imágenes (por ejemplo, diagramas de red o pantallazos) en tareas de análisis de seguridad.
- Evaluación comparativa de derivados Qwen4: el paquete agrega diez niveles de cuantización y un LoRA independiente, útil para medir el efecto de la cuantización y de la fusión en tareas multilingües.

## Benchmarks y rendimiento

La model card menciona una sección de "Test results (rezraf v4)" y métricas de fusión (por ejemplo, `med_arm1_ratio = 0.28852`, `median s[31]/s[32] = 2.5972x`), pero no se han proporcionado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) con valores numéricos comparables.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No se dispone de cifras oficiales de VRAM en la información proporcionada; la model card solo detalla tamaños de archivo de las cuantizaciones.
- Tamaño del repositorio completo: 300,2 GB, distribuido entre diez niveles de cuantización y archivos auxiliares.
- Ejemplos de tamaños citados en la model card: `GSQ-RCO-IQ2_S` con shard 1 de 13,19 GiB y `UD-Q5_K_M` con 27,02 + 15,36 GB (parche de tronco Q8_0 en una pasada).
- Los borradores de decodificación especulativa ocupan 431 MB (Q8_0) y 240 MB (Q4_K_M); el proyector multimodal es `mmproj-BF16.gguf`; el LoRA independiente pesa 227,3 MiB.
- Opciones de despliegue documentadas: llama.cpp, LM Studio y Ollama; la model card cita también los formatos GSQ-RCO y Unsloth Dynamic.
- GPU recomendadas, latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF | 35B (A3B, no verificado) | 1M declarado | Apache 2.0 | Fusión con ciberseguridad, modo sin censura y corrección multilingüe; 10 cuantizaciones GGUF |
| ukisai/Swift-Qwen4-35B-A3B | 35B (A3B, no verificado) | 1M declarado | No disponible en la información | Base de la fusión; razonamiento conciso y recurrencia Gated DeltaNet |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B (A3B, no verificado) | No disponible | No disponible en la información | Aporte de eliminación de rechazos (Heretic) |
| Blackfrost-AI/Cyber-Frost-35B | 35B (A3B, no verificado) | No disponible | No disponible en la información | Aporte red-team, reversing y bug-hunting |

Los datos de rendimiento comparativo entre estos modelos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin censura ("uncensored", "abliterated"): la reducción de rechazos implica un mayor riesgo de generar contenido ofensivo o peligroso; la model card restringe su uso a investigación de seguridad autorizada, análisis de vulnerabilidades, laboratorios CTF y experimentación local controlada.
- La model card declara que el modelo se distribuye "AS IS" y que el usuario asume toda la responsabilidad sobre las salidas.
- Riesgo de alucinación no evaluado: no hay benchmarks publicados que permitan estimar la fiabilidad en tareas generales.
- La corrección multilingüe se centra en fugas de CJK y coreano; el comportamiento en otros idiomas no está documentado.
- El recuento de parámetros (35B totales, 3B activos) no está verificado y no debe usarse para inferir VRAM.
- Los archivos pueden cambiar entre versiones (la model card advierte de sustituciones de shards entre rezraf v3 y v4); conviene verificar los SHA-256 al descargar.
- El LoRA independiente y los borradores especulativos tienen licencias y avisos propios (`DFLASH_LICENSE`, `DFLASH_NOTICE`) que deben revisarse además de la licencia Apache 2.0 del repositorio.
- La fusión aplica proyecciones ortogonales y escalas sobre pesos de terceros; el efecto combinado sobre el rendimiento general no está cuantificado en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- Rama con la versión anterior rezraf v3: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF/tree/rezraf-v3
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante sin censura Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Componente Cyber-Frost: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Componente Cyber de rezraf: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- LoRA anti-fuga de idioma: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Base GSQ-RCO GGUF de ukisai: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Base GSQ-RCO GGUF de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
