# jj90/VLX-Decide-1.0-2B-RKNN3-RK1828

## Resumen

VLX-Decide-1.0-2B-RKNN3-RK1828 es una conversión a RKNN3 del modelo multimodal VLX-Decide-1.0-2B de omlab, preparada por el usuario jj90 para ejecutarse en la NPU Rockchip RK1828. No es un modelo generativo ni conversacional: realiza una única pasada forward sobre un prompt (opcionalmente acompañado de una imagen) y emite probabilidades sobre hasta 255 candidatos (`choice`), verdadero/falso (`noul`) o niveles ordenados (`score`). Carece de `lm_head` y nunca genera tokens.

El modelo base emplea un backbone Qwen3.5-2B de 24 capas (18 de atención lineal Gated DeltaNet y 6 de atención completa, con dimensión oculta 2048) más un ViT de 0,33B para la torre de visión. La conversión divide el backbone de texto en 4 segmentos de longitud fija L=512 con atención no causal completa y exporta la torre de visión como modelo fijo de 256x256 píxeles. El resultado son pesos RKNN en fp16 sin cuantización, distribuidos en dos núcleos por modelo, con un total de repositorio de unos 4,45 GB.

Su relevancia radica en ser un ejemplo práctico de despliegue de un clasificador multimodal de decisión sobre NPU de bajo consumo (RK1828), con latencias de aproximadamente 1,4 s por petición imagen-respuesta y 1,2 s en modo solo texto, lo que lo hace apto para robótica de borde y sistemas embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: backbone Qwen3.5-2B (18 capas Gated DeltaNet de atención lineal + 6 de atención completa, hidden 2048) + ViT de 24 capas (0,33B) para visión; exportada a RKNN3 |
| Parametros totales | No disponible (el backbone de texto es de 2B y la torre de visión de 0,33B; el total exacto no se declara) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Segmentos fijos de L=512 tokens para texto; imagen fija de 256x256 (256 parches -> 64 x 2048 features) |
| Tipos de cuantizacion | fp16 sin cuantización (float_dtype='float16'); pesos host en fp16 y cabezas de decisión en fp32 |
| Idiomas soportados | Inglés (en) |
| Licencia | OmAI Model License v1.0 (descargas alojadas permitidas; uso comercial solo por debajo de 10 M USD de ingresos anuales) |
| Formato de pesos | RKNN3 (.rknn + .weight) para NPU; embed_tokens.fp16, readout.npy, pointer.npz, vision_pos_embed.npy en host |

## Arquitectura y entrenamiento

El modelo base VLX-Decide-1.0-2B se construye sobre un backbone Qwen3.5-2B con 24 capas, de las cuales 18 son de atención lineal Gated DeltaNet y 6 de atención completa, con dimensión oculta 2048. A este se añade una torre de visión ViT de 24 capas y 0,33B de parámetros. En la conversión RKNN3, el backbone de texto se parte en 4 segmentos de longitud fija L=512 (capas 0-5, 6-11, 12-17 y 18-23 más la normalización final), cada uno con entrada/salida oculta fp32 de forma [1, 512, 2048] y repartido en dos núcleos. La torre de visión se exporta como modelo fijo de 256x256 píxeles (256 parches que producen 64 features de 2048 dimensiones).

La atención no causal completa se preserva en la conversión; según la model card, causalizar el grafo cuesta aproximadamente 6,4 puntos de precisión en el conjunto oficial de prompts. El lado host (tokenizador, búsqueda de embeddings, mRoPE, cabezas de lectura y pointer) se ejecuta en Python/C++ sobre un host x86_64 Linux conectado por USB a la NPU. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO en el modelo base.

## Capacidades

- Clasificación de decisión estructurada: emite probabilidades sobre hasta 255 candidatos (`choice`), verdadero/falso (`noul`) o niveles ordenados (`score`) en una sola pasada forward.
- Procesamiento multimodal texto + imagen: la torre de visión procesa imágenes fijas de 256x256 píxeles y las fusiona con el prompt de texto.
- Decisión de acciones para robótica: evaluada en tareas de evitación de colisiones y seguimiento de línea con el robot-car JetBot de NVIDIA.
- No genera texto: carece de `lm_head` y no soporta chat ni generación de tokens.
- No se declara soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- Ejecución en NPU Rockchip RK1828 mediante la toolchain RKNN3 (runtime y firmware 1.2.0), con modo residente (`--serve` / `--serve-any`) y modo one-shot.

## Casos de uso

- Robótica de borde con evitación de colisiones: el modelo clasifica fotogramas de 224x224 en acciones de decisión (giro, avance, parada) en una sola pasada, con latencia de ~1,4 s por petición imagen-respuesta sobre RK1828, adecuado para robots de bajo consumo que no pueden alojar un VLM generativo.
- Seguimiento de línea en vehículos autónomos de juguete: integrado en el bucle de control del JetBot, el clasificador evalúa cada fotograma y selecciona la acción de seguimiento sin generar texto, reduciendo el coste computacional frente a un modelo conversacional.
- Clasificación de intenciones en asistentes de voz o texto: el modo `choice` permite mapear un prompt a una de hasta 255 etiquetas predefinidas, útil para enrutamiento de consultas o triaje en sistemas embebidos.
- Filtrado de contenido binario: el modo `noul` (verdadero/falso) sirve para moderación o validación de entradas en dispositivos sin GPU, con ~1,2 s por petición solo texto.
- Puntuación ordinal de calidad o riesgo: el modo `score` permite asignar niveles ordenados a textos o imágenes, por ejemplo en inspección visual de fabricación o priorización de incidencias.
- Prototipado de pipelines de decisión en NPU: el repositorio incluye scripts de conversión reproducibles (`convert/`) y benchmarks (`bench/`), lo que facilita evaluar el flujo completo de exportación RKNN3 antes de llevarlo a producción.
- Evaluación comparativa de cuantización y hardware: los scripts de benchmark y los resultados JSON permiten medir el impacto de fp16 frente a fp32 de referencia en CPU (82,98 % vs 80,85 % en el conjunto de pruebas de texto).

## Benchmarks y rendimiento

| Tarea | Conjunto de datos | Metrica | Valor |
|---|---|---|---|
| Clasificación de texto (decisión estructurada choice / noul / score) | VLX-Decide handcrafted text probes (47 muestras, test) | Accuracy (RK1828, fp16 RKNN) | 0,8085 |
| Clasificación de texto (decisión estructurada choice / noul / score) | VLX-Decide handcrafted text probes (47 muestras, test) | Accuracy (referencia oficial fp32, CPU) | 0,8298 |
| Clasificación de imagen (decisión de acción robot-car: evitación de colisiones + seguimiento de línea) | NVIDIA JetBot public datasets (44 fotogramas 224x224 muestreados, test) | Accuracy (RK1828, zero-shot) | 0,5682 |
| Clasificación de imagen (decisión de acción robot-car: evitación de colisiones + seguimiento de línea) | NVIDIA JetBot public datasets (44 fotogramas 224x224 muestreados, test) | Accuracy (referencia oficial fp32, CPU, zero-shot) | 0,5682 |

Los resultados están declarados por el autor y marcados como no verificados (`verified: false`). No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el repositorio ocupa ~4,45 GB; los pesos RKNN suman 2,75 GB (texto, 4 segmentos) + 0,66 GB (torre de visión) en fp16, repartidos en dos núcleos por modelo. Los pesos host incluyen `embed_tokens.fp16` (1,02 GB), `readout.npy` (2,1 MB), `pointer.npz` (4,2 MB) y `vision_pos_embed.npy` (9,4 MB).
- Hardware objetivo: NPU Rockchip RK1828, probada por USB desde un host x86_64 Linux con `librknn3_api`. También se menciona compatibilidad con RK1820 en las etiquetas.
- GPU: no aplica; el modelo está exportado para NPU, no para GPU convencional. La referencia fp32 se ejecuta en CPU.
- Toolchain: RKNN3 toolkit, runtime y firmware 1.2.0, `target_platform='rk1828'`, `float_dtype='float16'`, sin cuantización, `core_num=2`.
- Despliegue: runner C++ en placa (`host/vlx_board_runner.cpp`) con modos one-shot y residente (`--serve` / `--serve-any`); CLI de inferencia en Python (`host/vlx_infer.py`); script de bring-up USB (`host/rk1828_usb_bringup.sh`).
- Latencia: ~1,4 s por petición imagen-respuesta en RK1828 en modo residente (visión 115 ms + texto 1,05 s en NPU + sincronización/IO); ~1,2 s en modo solo texto. No se declara throughput.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para construir una comparativa con alternativas de la misma categoría (clasificadores multimodales de decisión exportados a NPU). El modelo base `omlab/VLX-Decide-1.0-2B` es la referencia directa, pero no se han facilitado sus especificaciones completas ni resultados comparativos con otros modelos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VLX-Decide-1.0-2B-RKNN3-RK1828 | Backbone 2B + ViT 0,33B (total no disponible) | L=512 fijo; imagen 256x256 | OmAI Model License v1.0 | Hugging Face (jj90) |
| VLX-Decide-1.0-2B (base) | No disponible | No disponible | OmAI Model License v1.0 | Hugging Face (omlab) |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo generativo ni conversacional: no tiene `lm_head` y no produce texto libre; solo clasifica entre candidatos predefinidos.
- La precisión en la tarea de decisión de acción con imágenes JetBot es baja (56,82 % zero-shot), insuficiente para aplicaciones de robótica en producción sin ajuste o validación adicional.
- El conjunto de evaluación de texto es muy pequeño (47 muestras), por lo que las métricas tienen alta incertidumbre estadística.
- Los resultados están declarados por el autor y no verificados (`verified: false`).
- Solo soporta inglés; no se declara capacidad multilingüe.
- La licencia OmAI Model License v1.0 restringe el uso comercial a empresas con ingresos anuales inferiores a 10 M USD; el uso comercial por encima de ese umbral requiere autorización.
- La conversión preserva atención no causal completa; causalizar el grafo degrada la precisión en ~6,4 puntos, lo que limita optimizaciones de despliegue.
- Requiere hardware específico (NPU Rockchip RK1828/RK1820) y la toolchain RKNN3 1.2.0; no es desplegable directamente en GPU convencional sin reconversión.
- La longitud de contexto está fijada a segmentos de L=512 tokens y la imagen a 256x256 píxeles, sin soporte de entradas variables.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en entradas fuera de la distribución de entrenamiento.
- No se dispone de información sobre sesgos conocidos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/jj90/VLX-Decide-1.0-2B-RKNN3-RK1828
- Modelo base: https://huggingface.co/omlab/VLX-Decide-1.0-2B
- Licencia: https://huggingface.co/omlab/VLX-Decide-1.0-2B/blob/main/LICENSE
