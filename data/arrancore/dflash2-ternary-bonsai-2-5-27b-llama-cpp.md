# ARRANCORE/DFlash2-Ternary-Bonsai-2.5-27B-llama.cpp

## Resumen

DFlash2-Ternary-Bonsai-2.5-27B-llama.cpp es un modelo borrador (draft model) para decodificación especulativa publicado por ARRANCORE en formato GGUF y pensado para ejecutarse en llama.cpp y en las bifurcaciones derivadas de este motor. No es un modelo de chat autónomo: se acopla al modelo objetivo Ternary Bonsai 2.5 27B de Prism ML (cuantización ternaria Q2_0) y acelera su generación proponiendo varios tokens por ronda que el objetivo verifica en paralelo.

El problema técnico que resuelve es concreto: Ternary Bonsai 2.5 27B es un modelo de latente Hadamard, de modo que llama.cpp carga su tabla de embeddings rotada y los pesos que leen el flujo residual plegados (`prism.hadamard`). Un borrador DFlash2 no tiene tabla de embeddings ni cabeza de salida propias y las toma prestadas del objetivo tal cual, por lo que sobre un objetivo con latente Hadamard cada token propuesto se rechaza (aceptación de 0 sobre 5.932 tokens en 12 configuraciones). Esta ficha aporta las dos tablas en base primal (embeddings y cabeza) para que la aceptación sea efectiva sin parchear el motor.

La relevancia es práctica: permite activar decodificación especulativa sobre un objetivo ternario en llama.cpp estándar (probado en b12345, b12774 y b12845) y en builds derivados como el de Unsloth (`b12827-mix-034de92`), donde el par sostiene 240k de contexto con todas las capas en una GPU de 16 GB. El borrador procede del backbone Qwen3.8-27B-DFlash2 de Inco AI (1,9B parámetros) y el repositorio ocupa 15,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (borrador DFlash2 sobre backbone Qwen3.8-27B-DFlash2 de Inco AI), acoplado a un objetivo de latente Hadamard con tablas primales adaptadas |
| Parametros totales | 1,9B en el backbone del borrador (según la model card); el objetivo Ternary Bonsai 2.5 27B es de 27B |
| Parametros activos | no disponible |
| Longitud de contexto | No fijada por el borrador; hereda del objetivo. Se documenta una configuración de 240k con todas las capas en una GPU de 16 GB usando el build de Unsloth |
| Tipos de cuantizacion | GGUF; el objetivo de referencia es Q2_0 (ternario). Cuantizaciones concretas del borrador no disponibles |
| Idiomas soportados | Multilingüe (etiqueta `multilingual`); lista de idiomas no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / llama-cpp) |

## Arquitectura y entrenamiento

El borrador emplea el backbone DFlash2 de Inco AI (Qwen3.8-27B-DFlash2, 1,9B parámetros) adaptado para redactar contra Ternary Bonsai 2.5 27B. Un DFlash2 no dispone de tabla de embeddings ni de cabeza de salida propias: las toma prestadas del modelo objetivo y las usa tal cual. Sobre un objetivo de latente Hadamard eso implica filas de embedding rotadas y una cabeza plegada, lo que anula la aceptación. La adaptación de esta ficha consiste en reconstruir ambas tablas en base primal a partir de las del objetivo, de modo que el borrador consuma representaciones coherentes con la salida esperada.

El arreglo reside en la model card y en los pesos, no en el motor, por lo que funciona en llama.cpp estándar y en cualquier build derivado sin parche propio. Los datos de entrenamiento del borrador (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. Como innovación técnica destacable, la model card documenta un criterio de detección basado en la cabecera GGUF del objetivo (una petición HTTP Range de los primeros 16 MiB, sin descarga completa): se inspeccionan `prism.hadamard.version`, `prism.hadamard.inverse_weight_names` y `prism.hadamard.weight_names` para decidir si el objetivo necesita carta adaptada. De los 41 repositorios que llevan la clave `prism.hadamard`, 10 solo plegaban pesos de bloque y no requieren adaptación.

## Capacidades

- Generación de tokens en modo borrador para decodificación especulativa: propone varios tokens por ronda que el objetivo verifica en paralelo.
- Aceptación efectiva sobre objetivos de latente Hadamard tras la adaptación (sin ella, la aceptación es de 0 sobre 5.932 tokens en 12 configuraciones; corregir solo el embedding sigue dando 0 sobre 8.358 tokens porque la cabeza prestada está plegada).
- Compatibilidad con llama.cpp estándar (b12345, b12774, b12845) y con builds derivados (Unsloth `b12827-mix-034de92`), sin necesidad de parches.
- Preservación de las salidas del objetivo: la decodificación especulativa no altera la distribución final verificada.
- Soporte multilingüe heredado del par borrador-objetivo (etiqueta `multilingual`).
- Compatibilidad con endpoints (`endpoints_compatible`) y uso conversacional según las etiquetas del repositorio.
- No es un modelo de instrucciones ni de razonamiento autónomo: no se le deben asignar tareas de tool calling, agentes o visión, que corresponden al objetivo.

## Casos de uso

- Aceleración de inferencia local sobre Ternary Bonsai 2.5 27B: emparejar este borrador con el objetivo Q2_0 en llama.cpp para reducir el coste por token generado, manteniendo idénticas las salidas verificadas.
- Despliegue en GPU de consumo: con el build de Unsloth (`b12827-mix-034de92`) el par sostiene 240k de contexto con todas las capas en una GPU de 16 GB, escenario en el que llama.cpp estándar b12345 agota la memoria.
- Servidores de generación de texto de larga duración: integrar el par en un endpoint compatible con la API de llama.cpp para cargas conversacionales donde la latencia por token es el cuello de botella.
- Evaluación de decodificación especulativa en investigación: usar el par como banco de pruebas reproducible para medir aceptación, tokens por ronda y ganancia de decodificación sobre objetivos cuantizados en ternario.
- Pipelines de código en local: la familia documenta ganancias notables en código con cartas hermanas (Bonsai 2 9B: +21…+32 % en código; Bonsai 2 4B: +27…+46 % en código en inglés), lo que hace del emparejamiento una opción para asistentes de programación autoalojados con el objetivo de 27B.
- Auditoría de cabeceras GGUF en un registro de modelos: aplicar el criterio de la model card (HTTP Range de 16 MiB) para clasificar objetivos de la familia Bonsai y decidir qué carta de borrador corresponde a cada uno antes de descargar pesos.
- Inferencia por lotes en estaciones de trabajo con una sola GPU: sustituir el head MTP del objetivo por este borrador cuando se busque mayor rendimiento por ronda de verificación (en la carta hermana de Bonsai 2 27B se reportan 2,38 tokens por ronda frente a 2,04 del MTP propio del objetivo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento proporcionados son métricas de decodificación especulativa de la propia carta y de sus cartas hermanas:

| Metrica | Resultado | Contexto |
|---|---|---|
| Aceptación sin adaptación | 0 de 5.932 tokens (12 configuraciones) | Objetivo de latente Hadamard, borrador sin tablas primales |
| Aceptación corrigiendo solo el embedding | 0 de 8.358 tokens | Cabeza prestada plegada |
| Tokens por ronda de verificación | 2,38 frente a 2,04 del head MTP propio del objetivo | Carta hermana Bonsai 2 27B, mismo motor |
| Ganancia de decodificación | +37 % sobre el objetivo desnudo | Carta hermana Bonsai 2 27B, llama.cpp b12345 |
| Tokens por ronda (Bonsai 2 9B) | 2,79; +16 % agrupado, +21…+32 % en código | Carta hermana Bonsai 2 9B |
| Ganancia en código (Bonsai 2 4B) | +27…+46 % en código en inglés; sin mejora en prosa en builds estándar | Carta hermana Bonsai 2 4B, medida no publicada |

Para el objetivo concreto de esta ficha (Ternary Bonsai 2.5 27B) no se publican cifras de aceptación ni de ganancia en la información disponible.

## Requisitos de hardware

- VRAM del borrador: 1,9B parámetros en GGUF; el tamaño exacto de los ficheros y la VRAM resultante no están disponibles (el repositorio completo ocupa 15,1 GB, pero no se desglosa por fichero).
- VRAM del conjunto: depende del objetivo Ternary Bonsai 2.5 27B en Q2_0 y del contexto configurado. Se documenta una configuración de 240k de contexto con todas las capas en una GPU de 16 GB usando el build de Unsloth `b12827-mix-034de92`.
- GPU recomendadas: no disponibles de forma explícita. Por el perfil de memoria documentado, el emparejamiento es viable en GPU de consumo de 16 GB con el build de Unsloth; llama.cpp estándar b12345 agota la memoria en ese mismo escenario.
- Cabe en GPU de consumo: sí, al menos en el escenario de 16 GB citado, con el build de Unsloth.
- Opciones de despliegue: llama.cpp (b12345, b12774, b12845) y builds derivados (Unsloth `b12827-mix-034de92`). No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles como valores absolutos; las métricas relativas son las de la sección de benchmarks (tokens por ronda y porcentaje de mejora de decodificación).

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DFlash2-Ternary-Bonsai-2.5-27B-llama.cpp (este) | Borrador DFlash2 para Bonsai 2.5 27B | 1,9B (backbone) | Heredado del objetivo (240k en build Unsloth, 16 GB) | Sin cifras publicadas para este objetivo; aceptación 0 sin adaptación | Apache 2.0 | Hugging Face, GGUF |
| DFlash2-Ternary-Bonsai-2-27B-llama.cpp | Borrador DFlash2 para Bonsai 2 27B | 1,9B (backbone) | Heredado del objetivo | 2,38 tokens/ronda frente a 2,04 del MTP propio; +37 % de decodificación en b12345 | Apache 2.0 | Hugging Face, GGUF |
| DFlash2-Ternary-Bonsai-2-9B-llama.cpp | Borrador DFlash2 para Bonsai 2 9B | no disponible | Heredado del objetivo | 2,79 tokens/ronda; +16 % agrupado, +21…+32 % en código | Apache 2.0 | Hugging Face, GGUF |
| Head MTP propio de Ternary Bonsai 2 27B | Verificación especulativa integrada en el objetivo | no disponible | El del objetivo | 2,04 tokens/ronda en el mismo motor | La del objetivo | Incluido en el objetivo |

No se dispone de comparación con borradores de otras familias (EAGLE, Medusa u otros) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el objetivo Ternary Bonsai 2.5 27B no genera texto utilizable. No debe evaluarse como modelo de chat ni de instrucciones.
- Acoplamiento estricto a la familia: las tablas se construyen a partir de las del objetivo concreto. Las tablas de Bonsai 2 y Bonsai 2.5 coinciden solo hasta un coseno de 0,978, por lo que cada familia requiere su propia carta; usar la carta equivocada devuelve aceptación cercana a cero.
- Si el objetivo no pliega las dos tablas (solo pesos de bloque), esta adaptación no es necesaria y un borrador DFlash2 sin adaptar funciona.
- La clave `prism.hadamard` por sí sola no determina la necesidad de la carta: 10 de 41 repositorios con esa clave solo pliegan pesos de bloque.
- Rendimiento dependiente del motor: en builds estándar, una ronda de borrador puede costar unas 2,6 veces los pasos del objetivo (dato de la carta hermana de 4B), de modo que la ganancia no está garantizada en todos los objetivos ni en prosa.
- En el build de Unsloth se documenta ventaja de memoria frente a llama.cpp b12345 para 240k de contexto; en builds estándar ese contexto no cabe en 16 GB.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al preservarse las salidas del objetivo, el comportamiento de calidad y sesgo es el del objetivo Ternary Bonsai 2.5 27B.
- Idiomas: la etiqueta `multilingual` no viene acompañada de lista de idiomas ni de evaluaciones por idioma.
- Licencia Apache 2.0: permite uso comercial, pero el objetivo tiene su propia licencia que debe verificarse por separado.
- El proyecto se mantiene sin patrocinio ni financiación según la model card; la sostenibilidad y el soporte a largo plazo no están garantizados.
- El recuento de parámetros del repositorio no está verificado; no deben inferirse tamaños de pesos ni VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ARRANCORE/DFlash2-Ternary-Bonsai-2.5-27B-llama.cpp
- Modelo objetivo (Ternary Bonsai 2.5 27B GGUF): https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Código de build y mediciones (GitHub): https://github.com/vmfu/DFlash2-Ternary-Bonsai-2.5-27B-llama.cpp
- Carta hermana Bonsai 2 27B: https://huggingface.co/ARRANCORE/DFlash2-Ternary-Bonsai-2-27B-llama.cpp
- Carta hermana Bonsai 2 9B: https://huggingface.co/ARRANCORE/DFlash2-Ternary-Bonsai-2-9B-llama.cpp
- Backbone del borrador (Inco AI): https://huggingface.co/incoai
- Perfil del autor del objetivo (Prism ML): https://huggingface.co/prism-ml
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentación de GGUF: https://huggingface.co/docs/hub/gguf
