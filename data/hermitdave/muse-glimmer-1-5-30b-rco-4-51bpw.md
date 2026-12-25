# hermitdave/Muse-Glimmer-1.5-30B-RCO-4.51bpw

## Resumen

Muse-Glimmer-1.5-30B-RCO-4.51bpw es una compresión con cuantización de precisión mixta del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario hermitdave. Se trata de un artefacto VLM completo (texto, imagen y vídeo) que conserva el torreón de visión cuantizado, con un total de 52 capas, tamaño oculto de 6656 y un vocabulario de 202 048 tokens. El modelo base declara una ventana de contexto de más de 1M tokens, aunque la evaluación incluida en la model card se limita a 2048 tokens.

La relevancia de esta publicación es metodológica: aplica el asignador RCO (una receta de cuantización de precisión mixta con grupo de 64) para lograr un objetivo nominal de 4,51 bits por peso, empaquetando 401 tensores a 4 bits y 16 a 6 bits, con tensores no lineales y embeddings en BF16. El resultado ocupa unos 23,4 GB en safetensors empaquetados, lo que permite ejecutar un VLM de ~29,6B parámetros en equipos Apple Silicon con memoria unificada de 64 GB mediante MLX.

La model card incluye datos medidos de fidelidad y velocidad, pero solo para una copia solo-texto de 19,57 GB y 1459 tensores, no para el VLM completo. No hay comparación contra el modelo BF16 original porque el profesor no cabía en el host de 64 GB utilizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `muse_glimmer` / `MuseGlimmerForConditionalGeneration` (transformer multimodal con torreón de visión) |
| Parametros totales | ~29,6B (incluyendo ~1,8B del codificador de percepción) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1M+ anunciados para el modelo base; evaluación realizada a 2048 tokens |
| Tipos de cuantizacion | RCO de precisión mixta, grupo 64; 401 tensores a 4 bits y 16 a 6 bits; nominal 4,51 bpw; asignación de capas lineales del LLM 4,00 bpw |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetados (~21,8 GiB / 23,4 GB), librería MLX |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer-1.5-30B en BF16, con 52 capas, tamaño oculto de 6656 y vocabulario de 202 048 tokens. Este build conserva el VLM completo: 2268 tensores en total, de los cuales 1459 corresponden al texto y 809 al camino de visión (codificador de percepción, adaptador y proyección). Tanto el tower de texto como el de visión están cuantizados con la asignación RCO; la model card indica explícitamente que el camino de visión es de precisión mixta, no BF16.

La cuantización se generó con el asignador RCO: 401 tensores a 4 bits y 16 a 6 bits con grupo de 64, dejando los tensores no lineales, embeddings y rutas de mayor sensibilidad en BF16. El objetivo de 4,50 bpw resultó inviable (el presupuesto DP requería 45 084 unidades frente a 45 000 disponibles); 4,51 bpw se logró con un valor efectivo de 4,5022. La model card advierte de que el 4,00 bpw de las capas lineales del LLM no es comparable con el 4,51 nominal, ya que el promedio del checkpoint incluye embeddings y tensores no lineales en mayor precisión. No se documenta en la información disponible ningún proceso de entrenamiento adicional, RLHF o DPO: es una compresión con pérdida de un modelo ya entrenado.

## Capacidades

- Generación de texto conversacional y continuaciones de contexto largo (hasta 2048 tokens evaluados; el modelo base anuncia más de 1M).
- Comprensión de imagen: el pipeline declarado es `image-text-to-text` y el checkpoint mantiene el codificador de percepción, adaptador y proyección.
- Entrada de vídeo: la model card menciona explícitamente "text + image/video".
- Razonamiento y conocimiento general evaluados en cinco tareas zero-shot (ARC-Challenge, ARC-Easy, HellaSwag, WinoGrande y MMLU).
- Multilingüismo: no disponible (los idiomas no están declarados).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, thinking mode): solo visión e imagen/vídeo; no se documenta audio ni etiquetas think.

## Casos de uso

- Inferencia local en Apple Silicon: el empaquetado MLX y el tamaño de 23,4 GB permiten cargar el VLM en un Mac con 64 GB de memoria unificada (medido con la copia solo-texto: 19,55 GB activos al cargar, 34,35 GB de pico).
- Análisis de documentos con imágenes: el checkpoint conserva el codificador de percepción, de modo que puede procesar capturas, diagramas o páginas escaneadas junto con instrucciones de texto en una única llamada.
- Descripción y etiquetado de vídeo: la entrada de vídeo declarada en la model card lo hace apto para pipelines de anotación automática de clips en lotes.
- Evaluación comparativa de recetas de cuantización: la model card aporta resultados pareados (McNemar) frente a MACaQ refined con las mismas 400 muestras por tarea, útil como referencia reproducible para investigar asignadores de bits.
- Prototipado de asistentes visuales conversacionales: el pipeline `conversational` y la ventana declarada de más de 1M tokens en el base permiten mantener historial largo en entornos de demo.
- Recuperación aumentada sobre texto e imágenes: la ventana de contexto nominal amplia permite inyectar múltiples documentos e imágenes en un único prompt, aunque la evaluación disponible solo cubre 2048 tokens.

## Benchmarks y rendimiento

Los datos siguientes corresponden únicamente a la **copia solo-texto** (19,57 GB, 1459 tensores), no al VLM completo. Protocolo: WikiText-2 test, contexto de 2048 tokens, 199 902 tokens puntuados en 98 fragmentos; zero-shot con 5 tareas y 400 ejemplos por tarea, temperatura 0 y resultados pareados por ítem. No se ejecutó línea base BF16.

| Metrica | RCO 4.51 solo-texto | MACaQ refined | Diferencia |
|---|---:|---:|---:|
| PPL (WikiText-2, 2048 ctx, 199 902 tokens) | 6,7781 | 6,8433 | −0,0652 (−0,95%) |
| ARC-Challenge (400) | 0,5525 | 0,5200 | +3,25 pp |
| ARC-Easy (400) | 0,8350 | 0,8250 | +1,00 pp |
| HellaSwag (400) | 0,4825 | 0,4900 | −0,75 pp |
| WinoGrande (400) | 0,5400 | 0,5525 | −1,25 pp |
| MMLU (400) | 0,5175 | 0,5125 | +0,50 pp |
| Media de cinco tareas | 0,5855 | 0,5800 | +0,55 pp |

Prueba de McNemar pareada sobre ítems discordantes (n=400 por tarea):

| Tarea | RCO | MACaQ | Δ | Solo RCO | Solo MACaQ | p nominal |
|---|---:|---:|---:|---:|---:|---:|
| ARC-Challenge | 0,5525 | 0,5200 | +3,25 pp | 20 | 7 | 0,0192 |
| ARC-Easy | 0,8350 | 0,8250 | +1,00 pp | 11 | 7 | 0,4807 |
| HellaSwag | 0,4825 | 0,4900 | −0,75 pp | 5 | 8 | 0,5811 |
| WinoGrande | 0,5400 | 0,5525 | −1,25 pp | 38 | 43 | 0,6570 |
| MMLU | 0,5175 | 0,5125 | +0,50 pp | 14 | 12 | 0,8450 |
| Agrupado | — | — | — | 88 | 77 | 0,4364 |

Solo ARC-Challenge es nominalmente significativa (p=0,0192); con corrección de Bonferroni sobre cinco tareas queda p=0,096. No hay diferencia estadísticamente establecida entre RCO y MACaQ con este tamaño de muestra. La PPL absoluta está sesgada a la baja porque WikiText-2 aparece probablemente en el preentrenamiento.

Velocidad y memoria medidas en la copia solo-texto con `mlx_lm.generate`, 128 tokens nuevos, segunda de dos ejecuciones, temperatura 0, en Apple M3 Max con 64 GB de memoria unificada:

| Modelo | Decodificacion | Memoria activa al cargar | Memoria pico |
|---|---:|---:|---:|
| RCO 4.51 solo-texto | 8,13 tok/s | 19,55 GB | 34,35 GB |
| MACaQ refined | 17,24 tok/s | 14,80 GB | 14,80 GB |

RCO es aproximadamente 2,12 veces más lento que MACaQ en esta prueba, con unos 4,75 GB adicionales de memoria activa.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: el repositorio completo ocupa 23,4 GB (21,8 GiB); la copia solo-texto medida usa 19,55 GB activos al cargar y 34,35 GB de pico en una ejecución de 128 tokens.
- Memoria medida en el host de referencia: Apple M3 Max con 64 GB de memoria unificada, mediante `mlx_vlm` para el VLM completo y `mlx_lm` para la copia solo-texto.
- GPU recomendadas: no disponible; el runtime publicado es MLX (Apple Silicon), y la model card no documenta despliegue en CUDA.
- Cabe en GPU de consumo: no confirmado; según la model card, el profesor BF16 no cabía en un host de 64 GB, lo que descarta configuraciones de menos de ~64 GB para el VLM cuantizado completo.
- Opciones de despliegue: `mlx_vlm` (recomendado por el autor, con imagen y vídeo); `mlx_lm` solo funciona con una copia solo-texto porque el cargador de texto rechaza los tensores de visión. La model card indica que el soporte oMLX Muse se conoce para la diana QAD del espacio de trabajo, y pide verificar este build RCO contra el runtime antes de depender de una ruta de servicio concreta.
- Latencia y throughput estimados: 8,13 tok/s en decodificación (128 tokens, copia solo-texto, M3 Max, 64 GB) y 17,24 tok/s para MACaQ refined en las mismas condiciones. No se midió la latencia del VLM completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-RCO-4.51bpw | ~29,6B totales (RCO 4,51 bpw, ~22 GB) | 1M+ anunciados en base; 2048 evaluados | Media de 0,5855 en cinco tareas (solo-texto, 400 ejemplos) | apache-2.0 | Hugging Face, MLX |
| Muse-Glimmer-1.5-30B-RCO-4.51 (copia solo-texto) | 1459 tensores, 19,57 GB | 2048 evaluados | Mismos resultados de texto; 8,13 tok/s | apache-2.0 | Exportación de evaluación, no es el artefacto VLM |
| MACaQ refined (referencia de la model card) | no disponible (14,80 GB activos) | 2048 evaluados | PPL 6,8433; media 0,5800; 17,24 tok/s | no disponible | Referencia interna del autor |
| Muse-Glimmer-1.5-30B BF16 (base) | ~29,6B | 1M+ anunciados | no disponible (sin baseline BF16 ejecutado) | apache-2.0 | meta-models/Muse-Glimmer-1.5-30B |

## Limitaciones y advertencias

- No es un fine-tune: es una compresión con pérdida del modelo base. Cualquier degradación de calidad respecto a BF16 no se ha cuantificado en esta model card.
- Todos los números de PPL, zero-shot y velocidad corresponden a la copia solo-texto, no al VLM completo; no deben extrapolarse a memoria o latencia de despliegue multimodal.
- La calidad y precisión del camino de visión no se han medido; el tower está cuantizado en precisión mixta, no en BF16.
- No hay línea base BF16, de modo que la PPL absoluta (6,7781) no es un dato de recuperación relativa.
- WikiText-2 está probablemente contaminado por el preentrenamiento; la PPL real sería peor.
- La única diferencia estadísticamente significativa (ARC-Challenge, p=0,0192) no sobrevive a la corrección de Bonferroni; no hay evidencia de superioridad frente a MACaQ con estas muestras.
- El objetivo de 4,50 bpw no es reproducible con la opción actual de configuraciones (presupuesto DP insuficiente); no reintentar sin cambiar objetivo, resolución o anchos de bits permitidos.
- La ventana de 1M+ tokens es una declaración del modelo base, sin evaluación en este build; la evaluación se hizo a 2048 tokens.
- El tamaño de parámetros etiquetado está sin verificar y no debe inferirse de él memoria ni tamaño de pesos.
- El perfil medido es Apple Silicon (MLX); el rendimiento en GPU NVIDIA, vLLM o TGI no está documentado.
- Sin datos declarados sobre sesgos, idiomas o riesgo de alucinación más allá de los benchmarks de razonamiento zero-shot.
- La licencia Apache 2.0 permite uso comercial, pero hereda las restricciones del modelo base; verificar los términos de meta-models/Muse-Glimmer-1.5-30B antes de producción.
- Ausencia total de validación en la librería oMLX para este build RCO según la propia model card: comprobar con pruebas propias antes de depender de un runtime concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hermitdave/Muse-Glimmer-1.5-30B-RCO-4.51bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Librería MLX: https://github.com/ml-explore/mlx
- Repositorio MLX-VLM: https://github.com/Blaizzy/mlx-vlm
- Kaggle (perfil del autor): https://www.kaggle.com/hermitdave
- Documentación de MLX-LM: https://github.com/ml-explore/mlx-lm
- Papers o blogs adicionales sobre Muse-Glimmer: no disponibles en la búsqueda web proporcionada.
