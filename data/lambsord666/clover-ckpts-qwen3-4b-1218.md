# lambsord666/clover-ckpts-qwen3-4b-1218

## Resumen

Clover-ckpts-qwen3-4b-1218 es un repositorio de checkpoints experimentales del autor lambsord666, no un modelo base independiente. Contiene pesos en fp16 derivados de checkpoints de entrenamiento en fp32 sobre el modelo objetivo Qwen3-4B en modo sin razonamiento explicito (thinking off). El repositorio incluye tres carpetas: una línea base LoRA de rango 256 con cabezas de predicción autoregresiva, y dos variantes de un drafter oficial DFlash de Qwen3-4B entrenado con filas de slots conceptuales como contexto K/V adicional.

El interés técnico del repositorio radica en la evaluación de decodificación especulativa: las variantes 1363 y 1366 reportan mejoras de longitud aceptada del 14,1-14,6 % en T=0 y del 19,1-20,0 % en T=1 frente al drafter DFlash oficial en el mismo paso de entrenamiento, medidas sobre cinco tareas (gsm8k, math500, humaneval, mbpp y mt-bench) con 12 prompts cada una. Se trata de material de investigación privado, con cero descargas y cero likes en el momento de la consulta, y sin licencia ni idiomas declarados en los metadatos de Hugging Face.

El tamaño del repositorio es de 4,7 GB, coherente con pesos fp16 de un modelo de 4B parámetros más checkpoints auxiliares. No se proporciona información sobre arquitectura interna del modelo base, datos de entrenamiento del mismo ni resultados de benchmarks estándar de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo objetivo: Qwen3-4B; el repo contiene LoRA y drafter DFlash, no la arquitectura completa) |
| Parametros totales | No disponible (modelo objetivo de 4B; LoRA de rango 256 en todas las filas) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos almacenados en fp16; originales en fp32 en almacenamiento del autor) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | PyTorch (.pt): `final_fp16.pt`, `head_final_fp16.pt`, `step_6000_fp16.pt`, `head_step_6000_fp16.pt`, con state dict bajo `state` y ficheros `meta` / `extra` |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo desde cero: parte de Qwen3-4B con el modo de razonamiento desactivado y sobre él aplica dos aproximaciones distintas. La carpeta `1273_final` contiene una LoRA de rango 256 aplicada a todas las filas, fusionable en el modelo objetivo, más 16 filas de slots por bloque detrás de cada nodo y una cabeza autoregresiva (AR head), entrenada durante 4 épocas y 18.520 pasos. La carpeta `1363_step6000` entrena un drafter oficial DFlash de Qwen3-4B en dos fases: la fase 1 congela el drafter hasta el paso 2.500 y la fase 2 lo entrena hasta el paso 6.000, alimentándolo con filas de slots conceptuales como contexto K/V adicional. La carpeta `1366_step7500` sigue la misma receta que 1363 pero parte del paso 5.500 de la ejecución 1357 y entrena hasta el paso 7.500.

La innovación destacable es el uso de filas de slots conceptuales como contexto K/V extra para el drafter de decodificación especulativa, lo que incrementa la longitud aceptada de tokens por paso de verificación. El protocolo de medición de longitud aceptada para 1363 y 1366 emplea 5 tareas (gsm8k, math500, humaneval, mbpp, mt-bench) con 12 prompts cada una, T=1 como media de 4 semillas y el mismo decodificador para todas las filas. El código del entrenador (`tgt/cd2/*`) y los decodificadores (`b300_e2e_decode_m.py` para 1273 y `b300_e2e_decode_crL*.py` para 1363/1366) no están incluidos en el repositorio.

## Capacidades

- Generación de texto autoregresiva heredada de Qwen3-4B en modo sin razonamiento explícito (thinking off).
- Decodificación especulativa acelerada mediante drafter DFlash con contexto K/V adicional de slots conceptuales.
- Fusión de LoRA de rango 256 en el modelo objetivo para despliegue sin adaptadores separados.
- Predicción autoregresiva auxiliar mediante cabeza AR dedicada (`head_final_fp16.pt`, `head_step_6000_fp16.pt`).
- Evaluación en tareas de matemáticas (gsm8k, math500), código (humaneval, mbpp) y conversación multi-turno (mt-bench) como protocolo de medición de longitud aceptada.
- Soporte de tool calling, agentes, visión, audio y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación en decodificación especulativa: el repositorio sirve para reproducir y comparar la longitud aceptada de tokens por paso entre el drafter DFlash oficial y las variantes con slots conceptuales (6.011/5.305 frente a 5.247/4.419 en 1363; 5.986/5.264 frente a 5.247/4.419 en 1366), lo que permite cuantificar el beneficio de inyectar contexto K/V extra.
- Aceleración de inferencia de Qwen3-4B en producción: las variantes 1363 y 1366 reportan mejoras del 14,1-14,6 % en T=0 y del 19,1-20,0 % en T=1, lo que se traduce en menor latencia por token generado al reducir el número de forwards necesarios.
- Experimentos de ajuste fino con LoRA de rango alto: la carpeta 1273_final permite estudiar el efecto de una LoRA de rango 256 sobre todas las filas más 16 filas de slots por bloque, fusionable en el modelo base para despliegue sin adaptadores.
- Evaluación de cabezas AR auxiliares: los ficheros `head_final_fp16.pt` y `head_step_6000_fp16.pt` permiten analizar el comportamiento de la predicción autoregresiva acoplada al drafter.
- Reproducción de protocolos de medición: el protocolo de 5 tareas × 12 prompts con T=1 como media de 4 semillas y decodificador idéntico por fila sirve como referencia metodológica para comparar drafters.
- Estudio de checkpoints intermedios: los pasos 6.000 y 7.500 permiten analizar la curva de mejora de la longitud aceptada con el entrenamiento del drafter y comparar con la continuación pura de DFlash en el mismo paso (5.833/5.192).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K como métricas de calidad) en la información disponible. Los únicos datos numéricos son de longitud aceptada por paso en decodificación especulativa:

| Variante | Longitud aceptada T=0 | Longitud aceptada T=1 | Referencia DFlash oficial (T=0 / T=1) | Mejora |
|---|---|---|---|---|
| 1273_final (LoRA + slots + AR head) | 7,374 (un forward) / 8,611 (dos forwards) | No disponible | No aplica | No aplica |
| 1363_step6000 (slots + drafter) | 6,011 | 5,305 | 5,247 / 4,419 | +14,6 % / +20,0 % |
| 1366_step7500 (slots + drafter) | 5,986 | 5,264 | 5,247 / 4,419 | +14,1 % / +19,1 % |
| Continuación pura DFlash, mismo paso | 5,833 | 5,192 | No aplica | No aplica |

Protocolo para 1363 y 1366: 5 tareas (gsm8k, math500, humaneval, mbpp, mt-bench) × 12 prompts, T=1 como media de 4 semillas, mismo decodificador para todas las filas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con pesos fp16 de un modelo de 4B parámetros, la inferencia requiere aproximadamente 8 GB solo para pesos, más overhead de contexto K/V y del drafter; el repositorio ocupa 4,7 GB en disco.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; por tamaño de pesos fp16 (4B parámetros) sería viable en GPUs de 12-16 GB o superiores, pero el autor no lo especifica.
- Opciones de despliegue: no disponible. El repositorio contiene ficheros `.pt` de PyTorch, no formatos GGUF ni safetensors, y los decodificadores propios (`b300_e2e_decode_m.py`, `b300_e2e_decode_crL*.py`) no están incluidos.
- Latencia y throughput estimados: no disponible. Las métricas de longitud aceptada (6,011 frente a 5,247 en T=0) implican una reducción proporcional del número de forwards por token generado, pero no se reportan latencias absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clover-ckpts-qwen3-4b-1218 | No disponible (objetivo 4B) | No disponible | Longitud aceptada 6,011/5,305 (1363) | No disponible | Público en HF, 0 descargas, 0 likes |
| Qwen3-4B (modelo base) | 4B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Público en HF |
| DFlash drafter oficial (Qwen3-4B) | No disponible | No disponible | Longitud aceptada 5,247/4,419 | No disponible en esta ficha | Referenciado en la model card |

La comparativa se limita a los elementos citados en la model card; no se dispone de datos de otros drafters especulativos ni de modelos de 4B comparables en la información proporcionada.

## Limitaciones y advertencias

- Repositorio marcado como "Private" en la model card: el autor indica que los pesos fp32 originales se conservan en su almacenamiento y que el código de entrenamiento y decodificación no está incluido ("ask Yumo for it"), lo que impide reproducir los resultados sin acceso al código.
- Sin licencia declarada: no se especifican términos de uso comercial ni restricciones; cualquier uso en producción requiere contactar con el autor.
- Sin idiomas declarados: se desconoce el soporte multilingüe efectivo más allá de lo heredado de Qwen3-4B.
- Cero descargas y cero likes: no hay validación comunitaria ni evidencia de uso en producción.
- Los checkpoints son copias fp16 de pesos fp32, con posible pérdida de precisión respecto a los originales.
- Los datos de longitud aceptada provienen de un protocolo reducido (5 tareas × 12 prompts) y no sustituyen a benchmarks de calidad estándar; no se reportan métricas de precisión en gsm8k, math500, humaneval, mbpp ni mt-bench.
- La variante 1273_final reporta longitudes aceptadas (7,374 / 8,611) no directamente comparables con las de 1363/1366 porque emplea un protocolo distinto (60 prompts, LoRA fusionada) y no se midió T=1.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; dependen del modelo base Qwen3-4B y de los datos de entrenamiento del drafter, no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/lambsord666/clover-ckpts-qwen3-4b-1218
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
