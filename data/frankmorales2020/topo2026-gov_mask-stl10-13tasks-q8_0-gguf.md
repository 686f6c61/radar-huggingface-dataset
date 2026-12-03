# frankmorales2020/TOPO2026-gov_mask-STL10-13tasks-Q8_0-GGUF

## Resumen

TOPO2026-gov_mask-STL10-13tasks (Q8_0) es un artefacto GGUF cuantizado que empaqueta un adaptador de máscaras gobernadas ("GovMaskSTL") entrenado con la técnica Topological Continual Backpropagation (topo-cbp) sobre 13 tareas derivadas de STL-10. No es un modelo de lenguaje generativo, sino un checkpoint de clasificación visual con un backbone de extracción de características congelado y un cuello de botella enmascarado por tarea de 128 dimensiones sobre un espacio de características de 2560 dimensiones. Lo publica el usuario frankmorales2020 y se distribuye bajo licencia Apache 2.0.

El interés del artefacto es metodológico: demuestra cómo serializar adaptadores de aprendizaje continuo (una máscara por tarea, cabezas independientes A–M) en un único fichero GGUF de ~33 MB con cuantización int8 por fila y escalas float32, manteniendo paridad de predicciones del 100 % (104/104 argmax) respecto al checkpoint original. La model card reporta un error de reconstrucción de tensores con MSE de 6,762e-09 y similitud coseno de 0,99999976, lo que lo convierte en un ejemplo reproducible de compresión sin degradación de fronteras de decisión.

Es relevante ahora porque el ecosistema GGUF se ha centrado casi exclusivamente en LLMs, y este caso muestra un patrón para portar adaptadores no estándar (máscaras, estadísticas de características, cabezas múltiples) a un formato de despliegue portable, evitando los errores de arquitectura de `llama-quantize`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de máscaras gobernadas (GovMaskSTL) sobre backbone congelado; down-projection 2560→128, GELU, máscara por tarea, up-projection residual y cabeza lineal por tarea |
| Parametros totales | no disponible (no se indica recuento; el fichero pesa 32.985.248 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes, no de texto) |
| Tipos de cuantizacion | int8 por fila con escalas float32 (Q8_0-style); 16 matrices int8 + 19 tensores float32 sin cuantizar |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (51 tensores, 12 entradas de metadatos KV) |
| Backbone de referencia | unsloth/gemma-4-e4b-it-unsloth-bnb-4bit (según `gov_mask.config_json`) |
| Dimension de caracteristicas | 2560 |
| Cuello de botella | 128 dimensiones por tarea |
| Numero de tareas | 13 (cabezas A–M) |
| SHA-256 | 0ecc946d0441901e973a4d949c7ededdfc7795361075020e88fa17dbdd631264 |

## Arquitectura y entrenamiento

La arquitectura es un adaptador residual con cuello de botella: la entrada de 2560 dimensiones se normaliza con estadísticas de características (`feat_mean`, `feat_std`), se proyecta a 128 dimensiones mediante `down.weight`, pasa por una activación GELU y se multiplica por una máscara específica de tarea (`task_masks`). La salida se proyecta de vuelta a 2560 dimensiones con `up.weight` y se suma residualmente a la entrada normalizada; finalmente una cabeza lineal por tarea (A–M) produce los logits de clasificación. Las máscaras pueden ser binarias (si sus valores están en [0,1]) o aplicarse vía sigmoide.

El entrenamiento se enmarca en la técnica topo-cbp (Topological Continual Backpropagation), orientada a aprendizaje continuo sin olvido catastrófico: cada tarea mantiene su propia máscara y cabeza, mientras el backbone permanece congelado. La model card no detalla el número de tokens ni la composición del dataset de entrenamiento; solo indica que se evalúa sobre 13 tareas derivadas de STL-10. No se menciona RLHF ni DPO, lo cual es coherente con un modelo de visión supervisado. La innovación destacable es la verificación de paridad tras la cuantización: reconstrucción de tensores con MSE de 6,762e-09, MAE de 6,273e-05, error absoluto máximo de 3,609e-04 y similitud coseno de 0,99999976, además de un 100 % de acuerdo en argmax (104/104) con diferencia máxima de logits de 0,027049.

## Capacidades

- Clasificación de imágenes en 13 tareas derivadas de STL-10 (cabezas A–M).
- Adaptación multitarea mediante máscaras por tarea sobre un espacio de características de 2560 dimensiones.
- Inferencia standalone sin dependencia de framework de LLM: el ejemplo de la model card carga el GGUF con la librería `gguf` y ejecuta el forward en PyTorch puro.
- Verificación de integridad mediante SHA-256 incluida en el flujo de carga.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No se documentan capacidades de visión más allá de la clasificación (sin detección, segmentación ni VQA).

## Casos de uso

- Investigación en aprendizaje continuo: reproducir el experimento de 13 tareas STL-10 con un artefacto de 33 MB, útil para comparar estrategias contra olvido catastrófico sin necesidad de reentrenar el backbone.
- Despliegue en dispositivos con recursos limitados: el fichero cabe holgadamente en CPU y en GPUs de gama baja, permitiendo clasificación visual en entornos edge donde un modelo completo no cabría.
- Docencia y divulgación: ejemplo didáctico de cuantización int8 por fila con escalas float32 y de verificación de paridad de predicciones sobre un checkpoint no estándar.
- Auditoría de artefactos GGUF: el patrón de 51 tensores con 16 matrices int8 y 19 tensores float32 sirve como referencia para validar herramientas de lectura de GGUF fuera del ecosistema LLM.
- Prototipado de clasificadores multitarea: reutilizar el esquema down-mask-up-cabeza para añadir nuevas tareas manteniendo las existentes congeladas.
- Pipeline de CI para modelos: el script de la model card, con comprobación de SHA-256 y aserción de hash, se puede integrar en pruebas automáticas de integridad de artefactos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de paridad tras la cuantización:

| Metrica | Valor |
|---|---|
| MSE de reconstruccion de tensores | 6,762e-09 |
| MAE de reconstruccion | 6,273e-05 |
| Error absoluto maximo | 3,609e-04 |
| Similitud coseno | 0,99999976 |
| Acuerdo argmax (13 cabezas) | 100 % (104/104) |
| Diferencia maxima de logits | 0,027049 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el artefacto en sí (~33 MB), más el backbone de referencia si se carga completo; el adaptador solo requiere decenas de MB en float32 tras de-cuantizar.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas GTX 1650, RTX 3060 o superiores; el forward es una MLP pequeña (2560→128→2560) más una cabeza lineal.
- Cabe en cualquier GPU consumer e incluso en CPU; el ejemplo de la model card selecciona `cuda` si está disponible y cae a `cpu` en caso contrario.
- Opciones de despliegue: carga directa con la librería `gguf` de Python y PyTorch; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (adaptadores de aprendizaje continuo cuantizados en GGUF sobre STL-10).

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta chat, tool calling ni agentes; cualquier uso en esos escenarios es inadecuado.
- El backbone de referencia indicado (`unsloth/gemma-4-e4b-it-unsloth-bnb-4bit`) no se distribuye en este repositorio; el artefacto contiene solo el adaptador y las cabezas, por lo que la reproducibilidad completa depende de disponer de ese backbone.
- El preprocesado de entrada en el ejemplo (`adaptive_avg_pool2d` a 8×8 y repetición hasta 2560 dimensiones) es una simplificación de la model card; no se garantiza que coincida con el preprocesado usado en el entrenamiento original.
- No se documentan sesgos, composición del dataset de entrenamiento ni evaluación de robustez; STL-10 es un dataset de investigación con clases limitadas y posible sesgo de dominio.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea fuera de la distribución de STL-10.
- La licencia Apache 2.0 permite uso comercial, pero el backbone subyacente puede tener su propia licencia que debe verificarse por separado.
- El repositorio tiene 0 likes y un tamaño reportado de 0.0 GB pese a que el fichero pesa ~33 MB; conviene verificar la integridad con el SHA-256 antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/frankmorales2020/TOPO2026-gov_mask-STL10-13tasks-Q8_0-GGUF
- Cuaderno de código: https://github.com/frank-morales2020/AST/blob/main/TOPO2026_gov_mask_STL10_13tasks_GGUF.ipynb
- Artículo: https://medium.com/ai-simplified-in-plain-english/from-frozen-subspaces-to-portable-binaries-the-full-story-of-task-m-text-and-stl-10-gguf-continual-e52410060e8b
