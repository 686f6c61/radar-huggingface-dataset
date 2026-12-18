# carry-looped-diffusion/ldlm-1.3b-control-anneal-s1337

## Resumen

LDLM 1.3B r8 control-anneal-s1337 es un modelo de lenguaje de difusión enmascarada (masked diffusion LM) con arquitectura de transformer recurrente en profundidad (looped transformer), desarrollado por el usuario carry-looped-diffusion. Se trata del brazo de control de un experimento de ablación sobre self-conditioning: parte del mismo checkpoint padre que su modelo gemelo `ldlm-1.3b-scmdm-concat-anneal-s1337` y entrena exactamente los mismos 5.851 pasos adicionales con la misma semilla, diferenciándose únicamente en que este no incorpora SCMDM self-conditioning.

El modelo tiene 1.339.869.696 parámetros únicos en fp32 y una profundidad efectiva de 24 capas organizadas en 8 de preludio, 8 recurrentes y 8 de coda, con recurrencia media de 8. El ajuste final (anneal) se realizó sobre un corpus con un 50,1 % de tokens de matemáticas (OpenMathInstruct-2 intercalado con FineWeb-Edu y Nemotron), lo que eleva su rendimiento en GSM8K-CoT de 5,00 a 16,60 puntos (carry off) y de 6,52 a 23,58 (carry on).

Es relevante como artefacto de investigación para estudiar el efecto del self-conditioning en modelos de difusión con profundidad recurrente, y como referencia cuantitativa del impacto de un anneal de dominio matemático. No es un modelo de producto: carece de instruction tuning, alineamiento o trabajo de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (masked diffusion LM), 8 preludio / 8 recurrentes / 8 coda, recurrencia media 8 |
| Parametros totales | 1.339.869.696 (únicos, fp32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32) |
| Idiomas soportados | No disponible |
| Licencia | MIT (con obligaciones de atribución por los datos de entrenamiento) |
| Formato de pesos | `pytorch_model.bin` (fp32) + `config.json` + tokenizer (`tokenizer.json`, `token_bytes.pt`, vocab 32769, padded a 32832) |

Especificaciones adicionales de arquitectura: `parcae-xlarge-1_3b`, `n_embd` 1536, 12 cabezas, dimensión intermedia 6144, RMSNorm, activación ReLU², RoPE, QK-norm activado, embeddings atados, sin biases, profundidad media de backprop 4, muestreo `poisson-truncated-full`, inyección `diagonal` y estado `like-init`. `causal` es `False`.

## Arquitectura y entrenamiento

El modelo es un transformer con profundidad recurrente (looped) que opera como modelo de difusión enmascarada, no como LM causal de izquierda a derecha. La red se divide en tres bloques de 8 capas (preludio, recurrente y coda); el bloque recurrente se ejecuta repetidamente hasta una profundidad media de 8 iteraciones, con una profundidad media de retropropagación de 4. La inyección de estado es diagonal y el estado inicial sigue el esquema `like-init`. No hay normalización en la ruta recurrente, por lo que el radio del estado es un punto fijo emergente y crece con las iteraciones.

El preentrenamiento se hereda sin cambios del padre `ldlm-1.3b-r8-mix2-packed` hasta el paso 192.512. El anneal de este modelo cubre 5.851 pasos (192.512 → 198.363), 3,07 B de tokens, con semilla 1337, batch de 256 secuencias (micro 8), optimizador Muon + AdamW (AdamW lr 6e-3, Muon lr 8e-3 en pico), schedule trapezoidal con 50 % de cooldown y 0 pasos de warmup, y schedule de recurrencia lineal. El corpus `midtrain-premix-omi50` intercala 5 documentos mix2 por cada 3 de OpenMathInstruct-2 (1.817.210 y 1.090.326 documentos respectivamente), con un 50,1 % de tokens de matemáticas sobre unos 4,0 B de tokens; OpenMathInstruct-2 se repite aproximadamente 8 veces sobre sus documentos únicos. `mix2` es `mix2-fwe80-nem20-195b`: 80 % FineWeb-Edu y 20 % Nemotron. No se ha documentado RLHF ni DPO.

## Capacidades

- Generación de texto mediante denoising iterativo (difusión enmascarada), no mediante decodificación autorregresiva.
- Razonamiento matemático y resolución de problemas aritméticos de varios pasos, reforzado por el anneal sobre OpenMathInstruct-2.
- Relleno de huecos (pipeline `fill-mask`), al ser un modelo de difusión enmascarada.
- Ejecución con profundidad de recurrencia configurable por llamada (`S`), con puntos de operación distintos según se active o no el *carry* de estado entre pasos de denoising.
- No dispone de tool calling ni function calling documentados.
- No dispone de soporte de agentes ni de razonamiento multi-paso con herramientas.
- Capacidades multilingües no documentadas (idiomas no disponibles en la ficha).
- No dispone de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación sobre self-conditioning en modelos de difusión: este checkpoint es el brazo de control exacto para comparar el efecto de SCMDM frente a `ldlm-1.3b-scmdm-concat-anneal-s1337`, ambos derivados del mismo paso 192.512 del padre y entrenados con la misma semilla y datos.
- Evaluación del impacto de un anneal de dominio matemático: comparar sus 16,60 / 23,58 puntos en GSM8K-CoT frente a los 5,00 / 6,52 del padre no annealed permite cuantificar el efecto del anneal (aproximadamente 12–17 puntos) en un protocolo fijo.
- Estudio de la convención de *carry* y de la profundidad `S`: como `S` y el carry se fijan por llamada y no están grabados en el checkpoint, sirve para medir la sensibilidad del modelo a estos hiperparámetros de inferencia (unos 7 puntos de diferencia entre carry on y carry off).
- Banco de pruebas de infraestructura de inferencia para modelos de difusión: permite validar pipelines de denoising iterativo, integración con `parcae_lm` y manejo correcto de `causal=False` en configuraciones de despliegue.
- Análisis de estabilidad de estado recurrente: al no existir normalización en la ruta recurrente, es útil para estudiar el crecimiento del radio de estado a lo largo de las iteraciones y sus efectos en la calidad de la generación.
- Generación de soluciones matemáticas en modo few-shot (8-shot, 256 pasos de generación) como referencia de línea base para experimentos posteriores de alineamiento o instruction tuning sobre esta familia de modelos.

## Benchmarks y rendimiento

GSM8K-CoT, 8-shot, 1.319 ítems, 256 pasos de generación, S=8 (profundidad entrenada):

| Modelo | Carry off | Carry on |
|---|---|---|
| Este modelo (control) | 16,60 | 23,58 |
| scmdm-concat, misma semilla | 21,15 | 25,02 |
| Δ (scmdm − control) | +4,55 | +1,44 |
| Padre sin anneal (referencia) | 5,00 | 6,52 |

No se adjunta test de significación al Δ: los ficheros de resultados solo registran precisión agregada, no corrección por ítem, por lo que no puede calcularse un test pareado. Los valores +4,55 y +1,44 son estimaciones puntuales de una sola semilla. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 5,4 GB solo para pesos (1.339.869.696 parámetros × 4 bytes), más overhead de activaciones y del bucle recurrente; el tamaño del repositorio es de 5,4 GB.
- No se han publicado requisitos de VRAM para cuantizaciones (no hay versiones GGUF ni cuantizadas en el repositorio).
- GPU recomendadas: no disponible en la documentación; el ejemplo de carga usa `device="cuda"`.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño de pesos en fp32 cabría en GPUs con 8 GB o más, pero no hay datos publicados de latencia ni de memoria pico.
- Opciones de despliegue: exclusivamente mediante el codebase `parcae_lm` (`parcae_lm.from_pretrained`). No es un modelo de `transformers`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K-CoT (carry off / on) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ldlm-1.3b-control-anneal-s1337 (este) | 1,34 B | No disponible | 16,60 / 23,58 | MIT | Hugging Face, librería `parcae_lm` |
| ldlm-1.3b-scmdm-concat-anneal-s1337 | 1,34 B (misma familia) | No disponible | 21,15 / 25,02 | MIT | Hugging Face, librería `parcae_lm` |
| ldlm-1.3b-r8-mix2-packed (padre, sin anneal) | 1,34 B (misma familia) | No disponible | 5,00 / 6,52 | MIT | Hugging Face, librería `parcae_lm` |

No se dispone de comparativas con modelos de difusión enmascarada de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación, no un producto: sin instruction tuning, sin trabajo de seguridad y sin alineamiento.
- Anneal intensivo en dominio matemático con OpenMathInstruct-2 repetido unas 8 veces; las mejoras son estrechas y el comportamiento en dominio general no se ha medido ampliamente.
- Una sola semilla: la ventaja del brazo gemelo con SCMDM no está demostrada como significativa con los ficheros disponibles.
- No hay normalización en la ruta recurrente; el radio del estado es un punto fijo emergente y se espera que crezca con las iteraciones.
- Riesgo de configuración silenciosa: construir la config por nombre en lugar de cargar el `config.json` publicado deja `causal=True` por defecto, carga con 0 claves faltantes y 0 inesperadas, y ejecuta el modelo como LM causal, degradándolo sin lanzar error. Hay que cargar siempre con `from_pretrained`.
- Los números de rendimiento dependen de `S` y del modo *carry*: sin declarar ambos, cualquier cifra carece de sentido. Ninguno de los brazos tiene embedding carry entrenado, por lo que ese interruptor es un no-op.
- Obligaciones de atribución por datos: OpenMathInstruct-2 (NVIDIA) es CC-BY-4.0 y FineWeb-Edu es ODC-By 1.0; quien redistribuya los pesos o derivados debe mantener ese crédito. El componente Nemotron está sujeto a los términos de NVIDIA.
- La arquitectura procede del codebase Parcae (MIT, (c) 2026 Hayden Prairie), pero estos pesos no son una release oficial de Parcae.
- Riesgo de alucinación y sesgos: no evaluados en la documentación disponible.

## Enlaces

- Hugging Face: https://huggingface.co/carry-looped-diffusion/ldlm-1.3b-control-anneal-s1337
- Modelo gemelo con SCMDM: https://huggingface.co/carry-looped-diffusion/ldlm-1.3b-scmdm-concat-anneal-s1337
- Checkpoint padre: https://huggingface.co/carry-looped-diffusion/ldlm-1.3b-r8-mix2-packed
