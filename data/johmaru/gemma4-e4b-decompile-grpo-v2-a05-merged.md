# johmaru/gemma4-e4b-decompile-grpo-v2-a05-merged

## Resumen

`johmaru/gemma4-e4b-decompile-grpo-v2-a05-merged` es un ajuste fino del modelo multimodal `google/gemma-4-E4B-it` de Google, especializado en descompilación de ensamblador x86-64 System V a código C11 limpio y verificado por compilador. Lo desarrolla el usuario `johmaru` en el contexto de la competición White Circle Halo (pista `ft-gemma`), y su propósito es convertir funciones de ensamblador ofuscadas o sin símbolos (compiladas con `-O1/-O2/-O3`) junto con pseudocódigo de Ghidra en implementaciones C11 que compilan sin avisos y pasan verificación de ejecución.

El modelo parte de la arquitectura Gemma 4 E4B (aproximadamente 8.000 millones de parámetros totales según los pesos safetensors publicados) y se post-entrena mediante una variante de GRPO denominada "Sign-Guaranteed On-Policy Offline GRPO v2", con recompensas estrictas basadas en el número de tests que pasan. El resultado es una mejora medible en Pass@1 sobre el modelo base en tareas de descompilación, especialmente en casos con instrucciones SIMD.

Es relevante ahora porque aborda un problema práctico de ingeniería inversa y análisis de seguridad: reconstruir código fuente legible a partir de binarios, una tarea donde los LLM generalistas rinden poco y donde el entrenamiento con refuerzo verificado por ejecución ofrece ganancias concretas. El modelo está pensado para funciones C pequeñas de una sola unidad de traducción, no para binarios completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E4B), ajuste fino con LoRA fusionado |
| Parametros totales | 7.996.156.490 (aproximadamente 8.000 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; la evaluación usa `max_model_len=24576` |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16/safetensors) |
| Idiomas soportados | inglés y código |
| Licencia | Gemma Terms of Use (`license: other`, `license_name: gemma`) |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-4-E4B-it |
| Modalidad de entrada | texto e imagen (image-text-to-text) |
| Biblioteca | transformers |
| Tamano del repositorio | 16.0 GB |

## Arquitectura y entrenamiento

El modelo se construye sobre `google/gemma-4-E4B-it`, un transformer multimodal de Google con capacidad de entrada de imagen y texto. Sobre esa base se aplica un ajuste fino con LoRA de rango 64 y alpha 128 sobre siete proyecciones (`q/k/v/o/gate/up/down_proj`), entrenado con Halo 1.3.0 durante 1 época (277 pasos) en una GPU H200. La fusión final se realiza en FP32 con escala de alpha a la mitad (`lora_alpha` efectivo de 64, `r=64`), fusionando 258 de 258 tensores en los pesos BF16 base.

El método de entrenamiento es la pieza central: "Sign-Guaranteed On-Policy Offline GRPO v2". Se generan 6 rollouts on-policy por prompt desde el modelo base con temperatura 1.0 y modo de razonamiento desactivado, preservando el análisis previo al bloque de código. Las recompensas son estrictas y dependen del número de tests superados (`{1.00, 0.95, 0.05, 0.00}`), de modo que todo candidato que falla recibe ventaja negativa y todo candidato que pasa por completo recibe ventaja positiva. Se usa `loss_type=dapo`, `advantage_method=z_norm`, `kl_beta=0.05`, límites de log-probabilidad (`initial_min_log_prob=-0.5`, `min_log_prob=-1.8`) y tasa de aprendizaje 1.5e-5 con decaimiento coseno y 8 pasos de calentamiento. El conjunto de entrenamiento contiene 369 grupos de entrenamiento y 52 de test.

## Capacidades

- Descompilación de ensamblador x86-64 System V (niveles `-O1/-O2/-O3`) a código C11 compilable y verificado por ejecución.
- Integración de pseudocódigo de Ghidra como entrada auxiliar para guiar la reconstrucción.
- Generación de código C11 con verificación de compilación sin avisos mediante `clang-18`.
- Razonamiento previo al bloque de código (análisis natural antes de la implementación).
- Capacidad multimodal heredada del modelo base (entrada de imagen y texto), aunque el ajuste se centra en texto y código.
- Soporte de conversación multi-turno según la pipeline `text-generation`.
- Capacidades multilingües limitadas a inglés y código.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Reconstrucción de funciones a partir de binarios sin símbolos: dado un fragmento de ensamblador y su pseudocódigo de Ghidra, el modelo genera una implementación C11 que se puede compilar y comparar contra el comportamiento original, útil en análisis de malware y auditoría de seguridad.
- Ingeniería inversa asistida en pipelines de análisis: integrado en una herramienta que extrae funciones de un binario, las pasa por Ghidra y luego por el modelo para producir candidatos de código fuente revisables por un analista.
- Recuperación de código legacy: a partir de binarios de sistemas antiguos sin fuente, el modelo propone implementaciones C que sirven como punto de partida para la reingeniería.
- Verificación de parches de seguridad: comparar el comportamiento de una función descompilada con la versión parcheada para detectar diferencias semánticas.
- Generación de tests de regresión: el C generado y verificado puede usarse para construir casos de prueba que validen el comportamiento del binario original.
- Investigación en post-entrenamiento con RLVR: el modelo y su metodología (GRPO con recompensas verificadas por ejecución) sirven como referencia para experimentos de refuerzo con verificación de compilador.
- Docencia en análisis de bajo nivel: ejemplos de traducción de ensamblador a C para ilustrar patrones de compilación en distintos niveles de optimización.

## Benchmarks y rendimiento

Evaluación en el mismo trabajo sobre `johmaru/gemma-decompile-eval` (96 funciones de holdout, sin solapamiento con entrenamiento, 3 repeticiones con semillas 42, 43 y 44, BF16, razonamiento desactivado, temperatura 0.0, `max_model_len=24576`, `max_tokens=8192`, concurrencia 32, verificador `clang-18`):

| Suite | Métrica | Base gemma-4-E4B-it | Este modelo | Delta |
|---|---|---:|---:|---:|
| Macro (0.5/0.5) | Pass@1 | 21.45% ± 2.48% | 26.62% ± 1.62% | +5.17 pp (+24.1% rel) |
| Macro (0.5/0.5) | Perfect Clean (r=1.0) | 19.91% ± 2.61% | 24.38% ± 1.74% | +4.48 pp (+22.5% rel) |
| Micro combinado (N=240) | Pass@1 | 36.39% ± 0.64% | 40.14% ± 1.05% | +3.75 pp (+10.3% rel) |
| Estándar (N=216) | Pass@1 | 40.12% ± 0.27% | 43.52% ± 1.67% | +3.40 pp (O1 +4.63, O2 +1.85, O3 +3.70) |
| Difícil (N=24) | Pass@1 | 2.78% ± 4.81% | 9.72% ± 4.81% | +6.94 pp (3.50x; SIMD 5.56% -> 33.33%) |
| Micro combinado (N=240) | Recompensa media | 0.7315 ± 0.0024 | 0.7410 ± 0.0156 | +0.0095 |
| Estándar / Difícil | Tasa de compilación | 95.52% / 77.78% | 93.67% / 69.44% | -1.85 pp / -8.33 pp |
| Todas las suites | Tasa de truncamiento | 0.00% | 0.00% | 0.00 pp |

Nota del autor: las ablaciones de desarrollo con concurrencia 8 registraron al base en 43.98% / 8.33%, mientras que el arnés oficial de 3 repeticiones con concurrencia 32 registra 40.12% / 2.78% por diferencias de redondeo en FlashAttention-4 BF16.

## Requisitos de hardware

- VRAM estimada: alrededor de 16 GB en BF16 para los pesos (7.996 millones de parámetros), más overhead de caché KV y activaciones; con cuantización a 8 bits o 4 bits podría reducirse a aproximadamente 8-10 GB y 5-6 GB respectivamente, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: H200 (usada en entrenamiento y evaluación); A100 80 GB o H100 para inferencia en BF16 con contexto largo; RTX 4090 (24 GB) puede alojar los pesos en BF16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 o superiores con cuantización; en BF16 completo requiere al menos 24 GB.
- Opciones de despliegue: vLLM (versión 0.32.0 usada en la evaluación), transformers; llama.cpp y Ollama no están documentados para este modelo.
- Latencia y throughput: no disponibles; la evaluación usó concurrencia 32 en una H200 con `max_model_len=24576` y `max_tokens=8192`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialidad | Licencia |
|---|---|---|---|---|
| Este modelo | ~8.000 M | no disponible (evaluado a 24.576) | Descompilación x86-64 a C11 | Gemma Terms of Use |
| google/gemma-4-E4B-it | ~8.000 M | no disponible | Modelo base multimodal generalista | Gemma Terms of Use |
| Modelos generalistas de código (p. ej. variantes de 7-8B) | ~7-8.000 M | variable | Generación de código general | variable |

La comparación directa disponible es únicamente contra el modelo base, del que se separa por +5.17 pp en Pass@1 macro y +6.94 pp en la suite difícil. No se dispone de comparaciones con otros modelos especializados en descompilación en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado sobre funciones C11 pequeñas de una sola unidad de traducción y x86-64 System V, no sobre binarios completos sin símbolos.
- El filtrado estricto por tests reduce la tasa de compilación bruta (-1.85 pp en estándar, -8.33 pp en difícil) a cambio de ganancias en Pass@1 verificado.
- Rendimiento bajo en categorías específicas: `array_pointer` cae -3.70 pp y `state_machine` -2.78 pp; `hard_jumptable_fsm` y `hard_struct_layout` permanecen en 0.00%.
- Riesgo de alucinación en la reconstrucción: el código generado puede compilar y pasar tests parciales sin reflejar fielmente la semántica del binario original.
- Idiomas limitados a inglés y código; no se documenta soporte de castellano.
- Licencia Gemma Terms of Use: restricciones para uso comercial y obligaciones de atribución; revisar los términos antes de desplegar en producción.
- Sesgos conocidos: no documentados en la información disponible.
- El modelo depende de la calidad del pseudocódigo de Ghidra de entrada y de la cadena de verificación (`clang-18`) para validar resultados.

## Enlaces

- Hugging Face: https://huggingface.co/johmaru/gemma4-e4b-decompile-grpo-v2-a05-merged
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/johmaru/gemma-decompile-halo
- Dataset de evaluación: https://huggingface.co/datasets/johmaru/gemma-decompile-eval
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
