# Laterus/LFM3-1.7B-Laterus-v0.1-GGUF

## Resumen
LFM3-1.7B-Laterus-v0.1-GGUF es un ajuste fino experimental de LiquidAI/LFM3-1.7B orientado a roleplay y prosa creativa, publicado por el usuario Laterus en formato GGUF para su uso con llama.cpp. El modelo parte de la arquitectura híbrida ShortConv + Attention del modelo base y conserva sus 1.728.801.600 parámetros, pero ha sido adaptado mediante LoRA en FP16 sobre un conjunto reducido de 100 conversaciones sintéticas multi-turno (90 de entrenamiento y 10 de validación).

Su relevancia es limitada y muy específica: se trata de un prototipo privado temprano (v0.1) destinado a evaluación interna e iteración, no a un lanzamiento de producción. Aun así, resulta interesante como ejemplo de flujo completo de ajuste fino con recursos muy modestos: el entrenamiento se realizó en una única NVIDIA Tesla T4 con un pico de 4,86 GB de VRAM, y se exportaron dos cuantizaciones (Q8_0 y Q4_K_M) con métricas de validación que muestran una reducción de perplejidad del 30,6 % frente al modelo base en los datos mantenidos fuera del entrenamiento.

El modelo está etiquetado únicamente en inglés y hereda la licencia lfm1.0 del modelo base, por lo que cualquier uso comercial debe revisarse contra los términos de dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida ShortConv + Attention (heredada de LiquidAI/LFM3-1.7B) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | No aplica (no es MoE); 16,47 M entrenables en el LoRA (0,94 %) |
| Longitud de contexto | No disponible en la ficha; el ejemplo de despliegue usa `-c 4096` |
| Tipos de cuantizacion | Q8_0 (1,85 GB) y Q4_K_M (1,10 GB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | lfm1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (generado con llama.cpp b13718) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura híbrida de LiquidAI/LFM3-1.7B, que combina capas de convolución corta (ShortConv) con capas de atención, una aproximación que busca reducir el coste computacional frente a un transformer puramente atencional manteniendo capacidad de modelado de secuencias. El ajuste se aplicó sobre la variante Instruct del modelo base.

El entrenamiento consistió en un LoRA en FP16 con rango 16, alpha 32, dropout 0,05, dirigido a los módulos q_proj, k_proj, v_proj, o_proj, gate_proj, in_proj, out_proj, w1, w2 y w3 (16,47 M de parámetros entrenables, el 0,94 % del total). Se usó una tasa de aprendizaje de 1,5e-4 con decaimiento coseno hasta 1,5e-5, grad_accum de 6 y 4 épocas (60 pasos de optimizador) sobre una sola Tesla T4. El dataset fueron 100 conversaciones sintéticas de roleplay multi-turno con 10 mensajes cada una y 100 personajes únicos, divididas 90/10 con semilla 42. La pérdida se calculó solo sobre los turnos del asistente con la plantilla de chat oficial de LFM3-1.7B y con `enable_thinking=False`, aplicando un dropout aleatorio del 50 % por época sobre la etiqueta `prose_pacing_guide` del prompt de sistema, de modo que el ritmo de prosa aprendido funcione tanto con la guía como sin ella. El checkpoint final (época 4.0) se fusionó en los pesos BF16 originales y se convirtió con llama.cpp b13718.

## Capacidades
- Generación de texto conversacional en inglés con foco en roleplay y prosa creativa.
- Escritura de narrativa multi-turno con alternancia de acción física y diálogo, y control de ritmo por párrafos (el modelo responde tanto con la guía de ritmo `prose_pacing_guide` en el prompt de sistema como sin ella).
- Mantenimiento de punto de vista (POV) y disciplina de turno: en las pruebas cualitativas se eliminaron fallos de cambio de POV y "user-puppeting" presentes en el modelo base.
- Cumplimiento de formato en salida: 8/8 aprobados estrictos en el control de formato `format_guard` con Q8_0 y 4/4 con Q4_K_M, sin fugas de XML ni marcadores.
- Capacidades generales de conocimiento preservadas: las comprobaciones rápidas de conocimiento general fuera de roleplay pasaron en ambas cuantizaciones.
- Modo "thinking" desactivable mediante `enable_thinking=False`, recomendado para salida directa de prosa de roleplay.
- No se documentan capacidades de tool calling, function calling, visión, audio ni agentes multi-paso.

## Casos de uso
- Pruebas internas de personajes de roleplay: el modelo está entrenado específicamente sobre conversaciones multi-turno de 10 mensajes con personajes distintos, por lo que sirve para prototipar diálogos de personaje y evaluar consistencia de POV antes de pasar a un modelo mayor.
- Generación de prosa narrativa con control de ritmo: la etiqueta `prose_pacing_guide` permite guiar la longitud y estructura de párrafos, útil para generar borradores de ficción o guiones conversacionales.
- Evaluación de técnicas de fine-tuning ligero: el paquete incluye `train_metrics.json` y `EVAL_REPORT.md`, de modo que puede usarse como referencia reproducible de un LoRA sobre LFM3-1.7B en GPU consumer.
- Despliegue en entornos con recursos muy limitados: la cuantización Q4_K_M de 1,10 GB permite ejecutar el modelo con llama.cpp en máquinas con poca VRAM, con unas 103 tokens/s en una T4 según el autor.
- Servidor local de chat con llama-server: el ejemplo de la ficha muestra un despliegue con `-ngl 99 -c 4096 --parallel 1` y parámetros de muestreo concretos (temperatura 0,75, top_p 0,92, top_k 50, repeat_penalty 1,08) para generar prosa coherente.
- Base para iterar hacia una versión v0.2: el estado "early prototype" y los datos de validación (val loss combinada de 2,2429 y perplejidad de 9,42 frente a 2,6079 y 13,57 del base) permiten usar esta versión como línea base cuantitativa para nuevas rondas de entrenamiento.

## Benchmarks y rendimiento
El autor no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Solo se han publicado métricas de pérdida y perplejidad en validación sobre 10 conversaciones mantenidas fuera del entrenamiento:

| Metrica | Base (ep 0.0) | Finetuned (ep 4.0) | Delta |
|---|---:|---:|---:|
| Val loss con `prose_pacing_guide` | 2,6028 | 2,2433 | -0,3595 |
| Perplejidad val con guía | 13,50 | 9,42 | -4,08 |
| Val loss sin `prose_pacing_guide` | 2,6129 | 2,2425 | -0,3704 |
| Perplejidad val sin guía | 13,64 | 9,42 | -4,22 |
| Val loss / perplejidad combinadas | 2,6079 (13,57) | 2,2429 (9,42) | -30,6 % PPL |

Resultados cualitativos del autor:
- Formato: 8/8 aprobados estrictos en `format_guard` con Q8_0 y 4/4 con Q4_K_M.
- Longitud media de turno: sube de 195,2 palabras (≈6,1 párrafos) a 231,6 palabras (≈7,5 párrafos).
- Se eliminan fallos de cambio de POV y `*asterisk*` mal formados presentes en el base.

## Requisitos de hardware
- VRAM estimada: las cuantizaciones publicadas ocupan 1,10 GB (Q4_K_M) y 1,85 GB (Q8_0) en disco; con el contexto de 4096 tokens y overhead de llama.cpp, el uso real de VRAM es ligeramente superior, sin cifra publicada por el autor.
- GPU recomendadas: el autor reporta entrenamiento en una NVIDIA Tesla T4 con 4,86 GB de VRAM pico y velocidades de inferencia de ~85 tokens/s (Q8_0) y ~103 tokens/s (Q4_K_M) en la misma T4.
- Capacidad en GPU de consumo: por tamaño de pesos (≤1,85 GB) el modelo cabe holgadamente en cualquier GPU de consumo con al menos 4 GB de VRAM (por ejemplo RTX 3060, RTX 4060/4070/4090 y equivalentes); no hay cifras de latencia publicadas para estas GPU.
- Opciones de despliegue: llama.cpp / llama-server (requiere versión b11960, v0.8.0, o posterior); el formato GGUF es compatible con el ecosistema llama.cpp, incluido Ollama y otros servidores que consuman GGUF, aunque el autor solo documenta llama-server.
- Configuración recomendada: `-ngl 99 -c 4096 --parallel 1 --no-reasoning-preserve`, con `enable_thinking=false` en la plantilla de chat.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Laterus/LFM3-1.7B-Laterus-v0.1-GGUF | 1,73 B | No disponible (ejemplo con 4096) | Val loss 2,2429 y PPL 9,42 en el conjunto propio; sin benchmarks estándar | lfm1.0 | GGUF, 0 descargas, 0 likes |
| LiquidAI/LFM3-1.7B (base) | 1,73 B | No disponible en esta ficha | Val loss 2,6079 y PPL 13,57 en el mismo conjunto | lfm1.0 | Modelo base oficial |
| Otros modelos de 1,5-2 B en GGUF (por ejemplo, familias LFM o Qwen pequeñas) | ≈1,5-2 B | No disponible | No disponible | Variable | No disponible |

El modelo base es la referencia directa más comparable: comparte arquitectura, tamaño y licencia, y el ajuste solo mejora las métricas de perplejidad en el dominio de roleplay propio del autor, sin evidencia de mejoras en capacidades generales medidas con benchmarks estándar.

## Limitaciones y advertencias
- Prototipo temprano (v0.1) entrenado con solo 90 conversaciones de entrenamiento y 10 de validación; está pensado para evaluación interna e iteración, no para producción.
- No se han publicado benchmark estándar (MMLU, HumanEval, GSM8K), por lo que no hay evidencia cuantitativa de capacidades generales más allá de las pruebas rápidas mencionadas por el autor.
- El único idioma declarado es el inglés; no se ha validado el rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinación no evaluado: las pruebas del autor se limitan a 10 conversaciones de validación y a comprobaciones rápidas de conocimiento general.
- Sesgos conocidos: no se documenta ningún análisis de sesgos; el dataset sintético de 100 personajes puede introducir sesgos de estilo y de personaje.
- La licencia lfm1.0 es etiquetada como `other` en el Hub; hay que consultar el enlace de licencia del modelo base antes de cualquier uso comercial.
- El rendimiento en herramientas de terceros solo está validado con llama.cpp b11960 (v0.8.0) o posterior; versiones anteriores pueden no funcionar correctamente.
- Las métricas de validación son muy reducidas (10 conversaciones) y provienen del propio autor, por lo que deben tomarse con cautela.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Laterus/LFM3-1.7B-Laterus-v0.1-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia lfm1.0: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Archivos incluidos en el repo: `LFM3-1.7B-Laterus-Q8_0.gguf`, `LFM3-1.7B-Laterus-Q4_K_M.gguf`, `train_metrics.json`, `EVAL_REPORT.md`
