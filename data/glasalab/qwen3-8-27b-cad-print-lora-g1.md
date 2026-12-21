# glasalab/qwen3.8-27b-cad-print-lora-g1

## Resumen

`glasalab/qwen3.8-27b-cad-print-lora-g1` es un adaptador LoRA (PEFT) para el modelo base `Qwen/Qwen3.8-27B`, desarrollado por Eray Baydemir en Glasa Lab. Su tarea es concreta y poco habitual: recibe una imagen raster de un plano de ingenieria (un "print" de una pieza mecanica) junto con texto de tarea y devuelve un programa CadQuery en Python que construye la pieza en milimetros. El pipeline declarado es `image-text-to-text`, por lo que el modelo consume imagen y texto y produce codigo.

El adaptador se entrena sobre 349 respuestas del propio modelo base que el grader del entorno acepto (IoU volumetrico >= 0.95 frente a la pieza real, IoU medio 0.978), repartidas en 224 tareas distintas con un maximo de dos respuestas por tarea. Forma parte de un experimento pre-registrado de cuatro adaptadores (dos semillas en el brazo G con respuestas aceptadas y dos en el brazo E de control con respuestas rechazadas) para medir si el grader del entorno aporta senal de entrenamiento mas alla de la que contiene el propio dataset de CadQuery.

Su relevancia es doble: por un lado, demuestra una mejora medible en generacion de CAD a partir de planos (8,0% a 21,8% de respuestas aceptadas en 300 tareas nuevas, +13,8 puntos); por otro, publica los intervalos de confianza, los resultados por item y un script de reproduccion, algo poco frecuente en adaptadores publicados en Hugging Face. El repo ocupa 1,9 GB y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.8-27B; el modelo base combina capas de atencion completa y capas de atencion lineal, mas un codificador de vision |
| Parametros totales | 466.911.232 parametros en el adaptador (992 tensores, float32, 1,87 GB); parametros del modelo base: no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en float32; el modelo base se usa en bf16) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`) + `adapter_config.json` de PEFT |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64, alpha 128, dropout 0, sin bias y sin DoRA ni rsLoRA. Los modulos objetivo son, en el modelo de lenguaje: `q/k/v/o_proj` de las capas de atencion completa; `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj` de las capas de atencion lineal; y `gate/up/down_proj` de todos los MLP. El codificador de vision no se adapta. El modo de razonamiento se mantiene desactivado: el adaptador se entreno y evaluo con `enable_thinking=False`, es decir, sin etiquetas think activas.

Los datos de entrenamiento son completamente sinteticos. Un generador con semilla construye una pieza parametrica en CadQuery, un pipeline de delineacion dibuja su plano acotado (A3 raster de 4960 x 3507 px, con vistas, secciones y cajetin con tolerancias generales DIN 7168-m) y la tarea pide reconstruir la pieza como programa CadQuery. No se usan datos de clientes ni geometria de datasets CAD publicos. Hay dos familias (bloques prismaticos y piezas torneadas) y dos niveles de dificultad por numero de features (nivel 1: 3-6; nivel 2: 7-11). El reparto del brazo G es de 168 filas de bloques prismaticos de nivel 1, 31 de nivel 2, 146 de torneadas de nivel 1 y 4 de nivel 2. Las respuestas son muestras del propio modelo base de rondas anteriores; el grader construye el solido de cada respuesta y lo compara con la pieza real mediante IoU volumetrico en el sistema de coordenadas de la tarea, sin alineamiento. El brazo E de control usa 349 respuestas que ejecutaron pero puntuaron IoU < 0.95 (IoU medio 0.536, mediana 0.678), muestreadas con semilla fija para igualar los conteos familia x nivel del brazo G. El entrenamiento se realizo entre el 15 y el 16 de diciembre de 2026.

## Capacidades

- Lectura de planos de ingenieria en raster: interpreta vistas, secciones, cotas y cajetin de un plano acotado de una pieza mecanica.
- Generacion de codigo CadQuery: produce un bloque Python cercado que construye la pieza en milimetros.
- Reconstruccion geometrica evaluada por IoU volumetrico frente a la pieza de referencia.
- Manejo de dos familias de pieza: bloques prismaticos (agujeros roscados, puertos, agujeros pasantes, avellanados, cajeras, chaflanes) y piezas torneadas (perfiles escalonados, ranuras internas y externas, agujeros axiales y radiales, pasadores, planos, ajustes).
- Capacidad multimodal heredada del modelo base: entrada de imagen mas texto.
- Modo de razonamiento desactivado en entrenamiento y evaluacion (`enable_thinking=False`).
- Soporte de tool calling, agentes, multi-step reasoning o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Reconstruccion de CAD a partir de planos heredados: digitalizar planos en papel o PDF rasterizados de piezas mecanicas y obtener un programa CadQuery editable que reconstruye la geometria en milimetros, util cuando no se conserva el modelo CAD original.
- Generacion automatica de scripts parametricos: usar el codigo CadQuery generado como punto de partida de una biblioteca de piezas parametricas, donde las dimensiones del plano se convierten en variables reutilizables.
- Verificacion de planos en flujo de ingenieria: ejecutar el programa generado en un entorno con CadQuery y comparar el solido resultante con el modelo de referencia mediante IoU volumetrico, como hace el grader del entorno de entrenamiento, para detectar planos incompletos o incoherentes.
- Prototipado rapido de utillaje: para piezas de utillaje y calibracion (bloques con taladros y cajeras) reconstruir la geometria desde el plano y exportar a STEP para fabricacion o impresion 3D.
- Integracion en pipelines de CI de diseno mecanico: servir el adaptador fusionado en vLLM y exponer un endpoint que reciba la imagen del plano y devuelva el script, con tests automaticos de ejecucion y de IoU como puerta de calidad.
- Investigacion en RL con entornos: el adaptador y su contraparte de control permiten reproducir el experimento sobre senal de grader en entornos CAD, reutilizando el codigo y los resultados por item publicados.
- Formacion y documentacion tecnica: generar ejemplos comentados de CadQuery a partir de planos reales para manuales internos de modelado parametrico.

## Benchmarks y rendimiento

Resultados publicados en la model card (intervalos del 95% por bootstrap emparejado sobre los items de test):

| Comparacion | Base | Adaptador | Diferencia [IC 95%] |
|---|---|---|---|
| Respuestas aceptadas en 300 tareas nuevas | 8,0% | 21,8% | +13,8 pts [+10,5, +17,3] |
| Ortho2CAD, IoU medio | 0,448 | 0,473 | +0,025 [-0,024, +0,065] |
| BenchCAD, IoU medio | 0,176 | 0,196 | +0,020 [+0,001, +0,039] |
| Brazo G vs brazo E (2 semillas cada uno), tareas nuevas aceptadas | — | — | +8,3 pts [+5,7, +10,9] |
| Brazo G vs brazo E, Ortho2CAD IoU medio | — | — | +0,029 [+0,003, +0,056] |
| Brazo G vs brazo E, BenchCAD IoU medio | — | — | +0,014 [+0,002, +0,027] |

## Requisitos de hardware

- El adaptador en si ocupa 1,87 GB en float32 (repo de 1,9 GB), pero la inferencia requiere cargar el modelo base `Qwen/Qwen3.8-27B` en bf16, cuyo peso en VRAM no esta detallado en la informacion disponible.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base y de la cuantizacion aplicada.
- GPU recomendadas: no disponible; el autor incluye `merge_lora.py` para fusionar el adaptador en el modelo base y servirlo con vLLM.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: PEFT sobre el modelo base, o fusion del adaptador con `merge_lora.py` y servicio con vLLM. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `glasalab/qwen3.8-27b-cad-print-lora-g1` (este) | 466,9 M en adaptador sobre Qwen3.8-27B | no disponible | 21,8% aceptadas en 300 tareas nuevas; Ortho2CAD IoU 0,473; BenchCAD IoU 0,196 | Apache-2.0 | Hugging Face, 39 descargas |
| `glasalab/qwen3.8-27b-cad-print-lora-g2` | mismo esquema, semilla 2 | no disponible | resultados por semilla en `eval/per_seed.json` | Apache-2.0 | Hugging Face |
| `glasalab/qwen3.8-27b-cad-print-lora-e1-control` | mismo esquema, brazo E | no disponible | control con respuestas rechazadas; resultados por semilla en `eval/per_seed.json` | Apache-2.0 | Hugging Face |
| `glasalab/qwen3.8-27b-cad-print-lora-e2-control` | mismo esquema, brazo E | no disponible | control con respuestas rechazadas; resultados por semilla en `eval/per_seed.json` | Apache-2.0 | Hugging Face |
| `Qwen/Qwen3.8-27B` (base) | no disponible | no disponible | 8,0% aceptadas; Ortho2CAD IoU 0,448; BenchCAD IoU 0,176 | Apache-2.0 | Hugging Face |

No se dispone de datos de otros adaptadores o modelos de drawing-to-CAD comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo esta entrenado y evaluado para planos de piezas mecanicas sinteticas de dos familias (bloques prismaticos y piezas torneadas); no hay evidencia de generalizacion a otros dominios de plano ni a geometria real de clientes.
- El reparto de datos esta muy desequilibrado hacia el nivel 1: solo 4 filas de piezas torneadas de nivel 2 y 31 de bloques prismaticos de nivel 2, por lo que el rendimiento en piezas complejas es incierto.
- El modo de razonamiento esta desactivado en entrenamiento y evaluacion; activarlo en produccion puede alterar el comportamiento respecto a lo medido.
- La mejora en Ortho2CAD (+0,025) tiene un intervalo de confianza que incluye el cero ([-0,024, +0,065]), por lo que no es concluyente en ese benchmark.
- El idioma de entrenamiento es unicamente ingles; no hay garantia de comportamiento con prompts en castellano.
- Riesgo de alucinacion geometrica: el modelo puede generar codigo CadQuery que ejecuta sin error pero produce una pieza con IoU bajo; se recomienda validar siempre ejecutando el script y comparando con la referencia.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.8-27B impone sus propias condiciones, que deben revisarse.
- Las filas de entrenamiento no se publican (solo una en `examples/`), lo que limita la reproduccion exacta del entrenamiento.
- El codificador de vision no se adapta, por lo que la calidad de lectura del plano depende por completo del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-g1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de codigo y resultados: https://github.com/erikcik/cad-print-lora
- Web de Glasa Lab: https://glasalab.com
- Adaptador G, semilla 2: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-g2
- Adaptador E, semilla 1 (control): https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-e1-control
- Adaptador E, semilla 2 (control): https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-e2-control
- Ejemplo de dibujo: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-g1/resolve/main/examples/drawing-preview.jpg
- Referencias arXiv citadas en los tags: arxiv:2607.08891 y arxiv:2605.10865 (contenido no disponible)
