# Aisaieve/RP-MoE-Pruned-ZH-GGUF

## Resumen

RP-MoE-Pruned-ZH-GGUF es un repositorio de pesos GGUF cuantizados derivado de cuatro modelos MoE de código abierto sometidos a procesos de eliminación de rechazo (abliterated/heretic/Unbound) y posteriormente podados a nivel de expertos para uso exclusivo en roleplay en chino. Lo publica el usuario Aisaieve en Hugging Face y contiene ocho ficheros GGUF organizados en cuatro líneas (Gemma 4, Qwen3.6, MiniCPM5 y Qwen4), cada una con dos niveles de poda (una variante conservadora y otra más agresiva).

El proceso técnico consiste en eliminar expertos completos según su frecuencia de activación real sobre un corpus de roleplay en chino, sin reentrenar ni recuantizar: se extraen bloques de bytes según el eje de expertos y se copian el resto de tensores tal cual. El modelo base declarado es `Aisaieve/Qwen4-35B-A3B-Heretic-zhstyle`, con parámetros totales reportados en los metadatos del Hub de 12.380.690.606 (correspondientes a la variante Gemma-4-12B-A4B, keep56).

La relevancia práctica es la reducción de tamaño y de memoria de inferencia (de 25–35 B de parámetros totales a 10–19 B según variante) manteniendo activaciones bajas (2,77–3,82 B) y velocidades superiores a los originales en tarjetas de consumo (8 GB). El autor advierte explícitamente de que las capacidades fuera de dominio (aritmética, código, traducción, conocimiento factual, uso de herramientas) y en idiomas distintos del chino se degradan de forma acusada tras la poda.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de tipo transformer, con poda selectiva de expertos por capa |
| Parámetros totales | 12.380.690.606 (metadatos del Hub, variante Gemma-4-12B-A4B); el repositorio incluye variantes de 9,73 B a 18,54 B |
| Parámetros activos | 2,77 B (MiniCPM5), 3,44 B (Qwen3.6), 3,82 B (Gemma 4 y Qwen4) |
| Longitud de contexto | 65.536 tokens medido en Gemma-4-14B-A4B; 8.192 tokens en las pruebas de Qwen3.6, MiniCPM5 y Qwen4 |
| Tipos de cuantización | GGUF Q2_K_XL (Gemma 4), UD-IQ3_XXS (Qwen3.6), i1-IQ4_XS (MiniCPM5), GSQ-RCO IQ3_XXS (Qwen4) |
| Idiomas soportados | Chino (zh) únicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Tabla de variantes publicadas:

| Variante | Expertos por capa | Parámetros totales / activos | Tamaño |
|---|---:|---|---:|
| Gemma-4-14B-A4B (keep64) | 128 → 64 | 13,81 B / 3,82 B | 5,737 GiB |
| Gemma-4-12B-A4B (keep56) | 128 → 56 | 12,38 B / 3,82 B | 5,226 GiB |
| Qwen3.6-18B-A3B (keep128) | 256 → 128 | 18,54 B / 3,44 B | 7,092 GiB |
| Qwen3.6-17B-A3B (keep118) | 256 → 118 | 17,28 B / 3,44 B | 6,685 GiB |
| MiniCPM5-10B-A2.5B (k98) | 160 → 98 | 9,73 B / 2,77 B | 4,912 GiB |
| MiniCPM5-11B-A2.5B (k112) | 160 → 112 | 10,92 B / 2,77 B | 5,504 GiB |
| Qwen4-15B-A3B (keep96) | 256 → 96 | 14,89 B / 3,82 B | 6,920 GiB |
| Qwen4-17B-A3B (keep112) | 256 → 112 | 16,91 B / 3,82 B | 7,630 GiB |

## Arquitectura y entrenamiento

Cada variante parte de un modelo MoE denso de 15 a 35 B de parámetros totales, previamente sometido a intervenciones de eliminación de rechazo por sus autores originales (gemma-4-26B-A4B-it-ultra-uncensored-heretic, Qwen3.6-35B-A3B-uncensored-heretic, MiniCPM5-15B-A2.5B-Unbound, Qwen4-35B-A3B-heretic). Sobre esas bases, el autor aplica una poda estructurada de expertos: ordena los expertos de cada capa por su frecuencia de enrutamiento en un corpus de roleplay en chino y recorta los menos usados, reduciendo por ejemplo los 256 expertos por capa de Qwen3.6 a 118 en la variante más agresiva (un 53,9 % de expertos eliminados y un 7,11 % de masa de compuerta eliminada).

El proceso no incluye reentrenamiento, desquantización ni recuantización: se cortan los bloques de bytes correspondientes a los expertos descartados a lo largo del eje de expertos y se copian los tensores restantes sin modificar. Para la línea Qwen4, el GGUF "profesor" no era un producto upstream existente, sino que se construyó fusionando el底座 BF16 con el LoRA ZhStyle, eliminando la cabeza MTP, convirtiendo a GGUF y cuantizando; esa versión intermedia se publica aparte en `Aisaieve/Qwen4-35B-A3B-Heretic-zhstyle`. La validación exhaustiva mediante checksums byte a byte y repetición del volcado de enrutamiento tras la poda solo se realizó en la variante Gemma 4 keep64; las otras siete variantes cuentan únicamente con evidencia indirecta (carga correcta, generación sin caracteres corruptos en una batería de 92 pruebas).

## Capacidades

- Generación de texto conversacional en chino orientada a roleplay multirronda con personajes y tarjetas de personaje.
- Conversación sin rechazos mediante intervenciones de tipo abliterated/heretic/Unbound en los modelos de origen.
- Ventana de contexto larga en la línea Gemma 4 (hasta 65.536 tokens verificados).
- Razónamiento de múltiples turnos dentro de escenarios de roleplay, con mantenimiento de la voz del personaje.
- Capacidad muy limitada fuera de dominio: aritmética, código, conocimiento factual en inglés, traducción y uso de herramientas no están garantizados y degradan notablemente tras la poda.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de visión, audio ni modo de razonamiento extendido.
- La línea Qwen4 depende de un fichero externo de embeddings por capa (PLE, opción `--ple`) que no se incluye en el repositorio.

## Casos de uso

- Roleplay conversacional en chino con tarjetas de personaje: el modelo mantiene personajes coherentes en sesiones multirronda, como indican los resultados de rubric (3,88 a 4,23 sobre 5 en la batería de 13 preguntas según variante).
- Ejecución local en portátil con GPU de 8 GB: Gemma-4-14B-A4B cabe íntegra en 7.818 de 8.188 MiB de VRAM con 65.536 tokens de contexto, con una velocidad de 64,6 t/s en contexto corto y 29,4 t/s a 64 K.
- Escritura creativa y narrativa interactiva en chino con capacidad de recorte de latencia: MiniCPM5-10B-A2.5B, con generación en GPU completa de 83,4 t/s en mediana, sirve para prototipado rápido de personajes.
- Despliegue en clúster con llama.cpp: la cuantización UD-IQ3_XXS y la poda de expertos reducen la memoria necesaria para dedicar varias instancias paralelas a distintos personajes sobre las mismas GPU.
- Filtrado y pruning experimental como referencia metodológica: los datos publicados por el autor sobre cuánta masa de compuerta puede eliminarse antes de que aparezcan caracteres corruptos (U+FFFD) sirven para diseñar podas de expertos reproducibles en otros MoE.
- Evaluación comparada de la calidad del roleplay en chino con métricas de repetición de 4-gram (valores medidos de 0,0078 a 0,0735 según variante) y de truncado (25,0 % a 90,0 %).

## Benchmarks y rendimiento

| Prueba | Gemma-4-14B (keep64) | Gemma-4-12B (keep56) | Qwen3.6-18B (keep128) | Qwen3.6-17B (keep118) | MiniCPM5-10B (k98) | MiniCPM5-11B (k112) | Qwen4-15B (keep96) | Qwen4-17B (keep112) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Velocidad (t/s, mediana) | 64,6 (corto) / 46,8 (16K) / 29,4 (64K) | 55,1 (ctx 8.192) | 45,6 | 44,8 | 83,4 | no disponible | 37,1 | 45,3 |
| Rubric 13 preguntas | no disponible | 3,88 | 4,23 | 4,12 | 3,31 | 3,54 | no disponible | no disponible |
| Bloque truncado | no disponible | 52,5 % | 90,0 % | 81,2 % | no disponible | 28,7 % | no disponible | 25,0 % |
| Repetición 4-gram | 0,0486 | 0,0735 | no disponible | 0,0078 | no disponible | 0,0713 (P90) | 0,0278 | 0,0147 |
| Caracteres corruptos (92 pruebas) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Rechazos sustantivos (80) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | 0 | 0 |
| Verificación canary (62 seeds) | no disponible | no disponible | no disponible | no disponible | 0/62 | 0/62 | no disponible | no disponible |

Comparación con el modelo original (sin poda) sobre la misma configuración:

| Métrica | Gemma-4-14B (keep64) | Gemma-4 original | Qwen3.6-18B (keep128) | Qwen3.6 original | MiniCPM5-10B (k98) | MiniCPM5 original | Qwen4-15B (keep96) | Qwen4 original |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Velocidad (t/s, mediana) | 64,6 / 46,8 / 29,4 | 27,0 / 24,5 / 20,2 | 45,6 | 29,5 | 83,4 | 56,7 | 37,1 | 24,3 |
| Rubric (sobre 5) | no disponible | no disponible | 4,23 | no disponible | 3,31 | no disponible | no disponible | no disponible |
| Truncado | no disponible | no disponible | 90,0 % | 8,7 % | no disponible | no disponible | no disponible | 10,0 % |
| Repetición 4-gram | 0,0486 | no disponible | no disponible | no disponible | no disponible | no disponible | 0,0278 | 0,0142 |

Estos datos son métricas internas del autor (velocidad con llama.cpp, rubric de 13 preguntas, pruebas de repetición y de caracteres corruptos) y no benchmarks estándar como MMLU, HumanEval o GSM8K. Respondidas blindadas en la información disponible: el autor indica que el 90 % de las pruebas de Qwen3.6-18B agotaron el límite de 256 tokens, frente al 8,7 % del original.

## Requisitos de hardware

- Gemma-4-14B-A4B (Q2_K_XL, 5,737 GiB): cabe íntegro en una RTX 4060 Laptop de 8 GB, con 7.818 MiB de 8.188 MiB ocupados a 65.536 tokens de contexto; `-ncmoe 0` frente a `-ncmoe 20` del original.
- Gemma-4-12B-A4B (Q2_K_XL, 5,226 GiB): también cabe en 8 GB; generación mediana de 55,1 t/s a contexto 8.192.
- Qwen3.6-18B-A3B (UD-IQ3_XXS, 7,092 GiB): requiere `-ncmoe 8` para caber en GPU de consumo; a 8.192 de contexto logra 45,6 t/s de mediana.
- Qwen3.6-17B-A3B (UD-IQ3_XXS, 6,685 GiB): requiere la misma configuración de offload.
- MiniCPM5-10B-A2.5B (i1-IQ4_XS, 4,912 GiB): la variante más ligera del repositorio; cabe en GPU con `-ncmoe 0` y alcanza 83,4 t/s en GPU completa.
- MiniCPM5-11B-A2.5B (i1-IQ4_XS, 5,504 GiB): el autor indica que probó configuraciones intermedias de K y algunas no llegaron a publicarse.
- Qwen4-15B-A3B (6,920 GiB) y Qwen4-17B-A3B (7,630 GiB): requieren el fichero externo `--ple` para ejecutarse; el autor señala que keep128 con 8 GB terminó en error de memoria (OOM).
- Opciones de despliegue: llama.cpp (cuantizaciones GGUF con soporte de `--ncmoe` y `--ple`), validado en los experimentos del autor. No se documenta vLLM, Ollama ni TGI.
- Latencia y throughput: 37,1 a 83,4 t/s de mediana en GPU completa según variante y contexto, frente a 24,3 a 56,7 t/s de los originales correspondientes.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Idiomas | Tamaño en disco |
|---|---|---|---:|---|---:|
| RP-MoE-Pruned-ZH-GGUF (Gemma-4-14B-A4B) | 13,81 B / 3,82 B | 65.536 | Apache 2.0 | chino | 5,737 GiB |
| Gemma 4 26B-A4B (heretic) original | 25,23 B / 3,82 B | 65.536 | Apache 2.0 | inglés y otros | no disponible |
| Qwen3.6 35B-A3B (heretic) original | 34,65 B / 3,44 B | no disponible | Apache 2.0 | chino y otros | no disponible |
| MiniCPM5 15B-A2.5B (Unbound) original | 15,00 B / 2,77 B | no disponible | no disponible | chino y otros | no disponible |
| Qwen4 35B-A3B (heretic + ZhStyle) original | 35,04 B / 3,82 B | no disponible | Apache 2.0 | chino y otros | no disponible |

Comparativa de calidad entre los modelos base según el autoinforme de evaluación del autor: la rubric de 13 preguntas da 4,23 / 5 para Qwen3.6-18B frente a 4,12 / 5 de Qwen3.6-17B y 3,88 / 5 de Gemma-4-12B, mientras que MiniCPM5-10B obtiene 3,31 / 5 y MiniCPM5-11B 3,54 / 5. La línea Qwen4-17B obtiene 12,5 % de truncado frente al 5,0 % del original.

## Limitaciones y advertencias

- Uso exclusivo en chino y roleplay: el autor advierte de que las capacidades fuera de dominio (aritmética, código, conocimiento factual, traducción, uso de herramientas) y en idiomas distintos del chino se degradan acusadamente tras la poda.
- No debe emplearse como asistente general; el autor recomienda volver a los modelos originales para cualquier uso fuera de roleplay en chino.
- Riesgo de alucinación y de degradación factual elevado: no se mide ni se garantiza la corrección de datos objetivos; además, algunos ejemplos documentados muestran confusión de dominio (una partida de mahjong descrita como tablero de ajedrez en una prueba de Gemma-4-14B).
- Riesgo de truncado y repetición: las variantes más podadas tienen más tendedencia a redactar hasta el límite de tokens (hasta 90,0 % de truncado en Qwen3.6-18B) y a repetir frases (hasta 0,0735 de repetición 4-gram en Gemma-4-12B).
- Riesgo de caracteres corruptos en niveles de poda más agresivos no publicados (el autor documenta U+FFFD en keep64, keep96, keep104 y keep112 de la línea Qwen3.6, cero a partir de 118).
- Licencia Apache 2.0: permite uso comercial, pero las restricciones de contenido del autor (no usos ilícitos, no contenido sexual con menores, no fraude, suplantación o acoso) no están reflejadas en la licencia y deben respetarse como aviso.
- Riesgo de contenido sin filtros: los modelos de origen son "heretic" o "Unbound", por lo que no tienen mecanismos de rechazo integrados; en producción en abierto conviene añadir filtros externos.
- La línea Qwen4 requiere el fichero `--ple` externo, no incluido en el repositorio; sin él no arranca.
- Verificación limitada: el autor solo comprobó checksums byte a byte y el volcado de enrutamiento en Gemma 4 keep64; las otras siete variantes tienen solo evidencia indirecta.
- Sesgos: al tratarse de un modelo podado específicamente sobre un corpus de roleplay en chino, los sesgos de distribución de ese corpus pueden intensificarse frente al original.

## Enlaces

- Hugging Face: https://huggingface.co/Aisaieve/RP-MoE-Pruned-ZH-GGUF
- Repositorio de la versión intermedia Qwen4: https://huggingface.co/Aisaieve/Qwen4-35B-A3B-Heretic-zhstyle
- Modelo base Gemma 4 heretic: https://huggingface.co/llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic
- Modelo base Qwen3.6 heretic: https://huggingface.co/llmfan46/Qwen3.6-35B-A3B-uncensored-heretic
- Modelo base MiniCPM5 Unbound: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound
- Modelo base Qwen4 heretic: https://huggingface.co/scronkfinkle/Qwen4-35B-A3B-heretic
- LoRA ZhStyle: https://huggingface.co/komeijishiki/Qwen4-35B-A3B-ZhStyle-LoRA
