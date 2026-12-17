# glasalab/qwen3.8-27b-cad-print-lora-e2-control

## Resumen

`glasalab/qwen3.8-27b-cad-print-lora-e2-control` es un adaptador LoRA (PEFT) desarrollado por Glasa Lab sobre el modelo base `Qwen/Qwen3.8-27B`. Su tarea concreta es leer un plano tecnico raster de una pieza mecanica (un "print") y generar un programa CadQuery que reconstruya esa pieza en milimetros. El adaptador no modifica el codigo del modelo base: se aplica sobre el y anade 466.911.232 parametros entrenables en 992 tensores float32 (1,87 GB), con rango 64 y alpha 128.

Lo relevante de esta publicacion no es el rendimiento, sino su diseno experimental. Se trata de un **control** dentro de un test pre-registrado de cuatro adaptadores (dos por brazo, dos semillas) que responde a una pregunta: si el grader de un entorno CAD de Glasa Lab aporta senal de entrenamiento mas alla del propio codigo CadQuery presente en los datos. Este adaptador (brazo E, semilla 2) se entreno con 349 respuestas del propio modelo base que ejecutaban pero que el grader rechazo (IoU < 0,95; media 0,536, mediana 0,678), frente al brazo G, entrenado con respuestas aceptadas (IoU >= 0,95). Modelo, tipo de tarea y volumen de datos son identicos entre brazos; solo cambia el veredicto del grader.

El resultado principal es que incluso el brazo de control mejora sobre el modelo base (8,0% -> 13,7% de respuestas aceptadas en 300 tareas nuevas, +5,7 puntos), pero el brazo G supera al E en +8,3 puntos. Es decir, el grader si aporta senal, aunque el mero ajuste con datos sinteticos de la tarea ya produce ganancias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen3.8-27B; capas de atencion completa y atencion lineal |
| Parametros totales | 466.911.232 parametros del adaptador (992 tensores, float32, 1,87 GB); el modelo base no se incluye en el repo |
| Parametros activos | No aplica (no es MoE; el adaptador es denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en float32 y el modelo base se uso en bf16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`) con configuracion PEFT en JSON |
| Modelo base | Qwen/Qwen3.8-27B (Apache-2.0), usado en bf16 |
| Rango / alpha / dropout | 64 / 128 / 0 (sin bias, sin DoRA ni rsLoRA) |
| Modulos objetivo | En el modelo de lenguaje: `q/k/v/o_proj` de las capas de atencion completa; `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj` de las capas de atencion lineal; `gate/up/down_proj` de cada MLP. El codificador de vision no se adapta |
| Modo thinking | Desactivado (entrenado y evaluado con `enable_thinking=False`) |
| Tamano del repositorio | 1,9 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.8-27B, un modelo multimodal que combina capas de atencion completa con capas de atencion lineal, mas un codificador de vision que en este caso queda congelado. El LoRA se inserta en las proyecciones de atencion (completa y lineal) y en todas las proyecciones de los MLP del modelo de lenguaje, con rango 64, alpha 128 y dropout 0. La entrada es una imagen de plano tecnico mas un texto de tarea; la salida es un unico bloque de Python cercado con codigo CadQuery.

Los datos de entrenamiento son completamente sinteticos. Un generador con semilla construye una pieza parametrica aleatoria en CadQuery, un pipeline de delineacion dibuja su plano acotado (A3 raster de 4960 x 3507 px, con vistas, secciones y cajetin con tolerancias generales DIN 7168-m y el propietario ficticio "Example Hydraulics") y la tarea pide la pieza de vuelta como programa CadQuery. Se cubren dos familias (bloques prismaticos y piezas torneadas) y dos niveles de dificultad segun numero de caracteristicas (nivel 1: 3-6; nivel 2: 7-11). No se emplean datos de cliente ni geometria de datasets CAD publicos en los prompts.

Este adaptador concreto (brazo E, semilla 2) se entreno con 349 filas procedentes de 267 tareas distintas, todas ellas respuestas del propio modelo base que ejecutaban correctamente pero que el grader rechazo (IoU < 0,95). El grader construye el solido de cada respuesta y lo compara con la pieza verdadera mediante IoU volumetrico en el sistema de coordenadas de la tarea, sin alineacion. El brazo E esta emparejado con el brazo G (respuestas aceptadas) por familia de pieza y nivel de dificultad, de modo que solo cambia el veredicto del grader. Maximo dos respuestas por tarea en cada brazo. El entrenamiento se realizo los dias 15 y 16 de diciembre de 2026.

## Capacidades

- Lectura de planos tecnicos raster (imagen) y extraccion de geometria acotada: cotas, taladros roscados, puertos, taladros pasantes, avellanados, cavidades, chaflanes, perfiles escalonados, ranuras, ajustes.
- Generacion de codigo Python con CadQuery que reconstruye la pieza en milimetros a partir del plano.
- Razonamiento visual y espacial limitado a la interpretacion de vistas y secciones de dibujo tecnico.
- Salida estructurada: un unico bloque de Python cercado, sin texto adicional.
- No soporta tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue no disponible: solo se declara ingles.
- Modo thinking desactivado en entrenamiento y evaluacion (`enable_thinking=False`).
- Capacidad de vision limitada al codificador del modelo base, que no ha sido adaptado.

## Casos de uso

- Reconstruccion automatica de modelos CAD a partir de planos heredados: el adaptador lee un plano raster en A3 y devuelve un script CadQuery que reproduce la pieza en milimetros, util para digitalizar documentacion tecnica en papel o PDF escaneado sin modelo 3D asociado.
- Generacion de codigo CAD reproducible en pipelines de ingenieria: la salida es un programa CadQuery ejecutable que puede versionarse en Git y regenerar el solido en cada cambio, en lugar de un fichero STEP opaco.
- Prototipado rapido de piezas parametricas: dado un plano de un bloque prismatico o una pieza torneada con cotas, el modelo produce el script con parametros nombrados (L, W, H, diametros, profundidades) que un ingeniero puede ajustar y reejecutar.
- Investigacion sobre senal de recompensa en entornos RL: el adaptador forma parte de un experimento pre-registrado con cuatro variantes y dos semillas que mide si el veredicto de un grader aporta informacion de entrenamiento mas alla de los datos, con intervalos bootstrap pareados publicados en `eval/per_seed.json` y `eval/analysis.json`.
- Evaluacion comparativa de adaptadores LoRA: el repositorio incluye los resultados por semilla y por brazo, lo que permite reproducir comparaciones pareadas frente al modelo base y frente al brazo G en tareas nuevas generadas.
- Analisis de fallos en generacion de codigo CAD: al estar entrenado con respuestas rechazadas por el grader (IoU medio 0,536), el adaptador sirve como referencia de como se comporta un modelo ajustado con ejemplos de baja calidad frente a uno ajustado con ejemplos aceptados.
- Servido en produccion con vLLM: el repositorio incluye `merge_lora.py` para fusionar el adaptador en el modelo base antes de servirlo, lo que permite desplegar la tarea de drawing-to-CAD como endpoint de inferencia multimodal.

## Benchmarks y rendimiento

| Metrica | Modelo base | Este adaptador (E, semilla 2) | Diferencia |
|---|---|---|---|
| Tareas nuevas generadas (300), respuestas aceptadas | 8,0% | 13,7% | +5,7 pts [+2,8, +8,7] |
| Ortho2CAD, IoU medio | 0,448 | 0,461 | +0,013 [-0,035, +0,052] |
| BenchCAD, IoU medio | 0,176 | 0,193 | +0,017 [-0,003, +0,038] |

Comparacion entre brazos (2 semillas cada uno):

| Metrica | Brazo G vs brazo E |
|---|---|
| Tareas nuevas aceptadas | +8,3 pts [+5,7, +10,9] |
| Ortho2CAD, IoU medio | +0,029 [+0,003, +0,056] |
| BenchCAD, IoU medio | +0,014 [+0,002, +0,027] |

Los intervalos son intervalos bootstrap pareados al 95% sobre los items de test. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade 1,87 GB en float32 sobre el modelo base; el peso dominante es Qwen3.8-27B en bf16, que requiere aproximadamente 54 GB de VRAM solo para pesos, mas cache KV y el codificador de vision.
- GPU recomendadas: H100 80 GB o A100 80 GB para servir el modelo base en bf16 con margen; A100 40 GB o RTX 6000 Ada 48 GB solo con cuantizacion del modelo base.
- No cabe en GPU de consumo (RTX 4090 24 GB) en bf16; seria necesario cuantizar el modelo base a 4 bits, con la perdida de precision que ello implica para una tarea de reconstruccion geometrica sensible al IoU.
- Opciones de despliegue: vLLM tras fusionar el adaptador con `merge_lora.py` (incluido en el repositorio); PEFT con transformers para cargar el adaptador sin fusionar; el pipeline declarado es `image-text-to-text`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (E, semilla 2) | 466,9 M de adaptador sobre Qwen3.8-27B | No disponible | 13,7% de respuestas aceptadas en 300 tareas nuevas; Ortho2CAD IoU 0,461 | Apache-2.0 | Hugging Face, PEFT |
| `glasalab/qwen3.8-27b-cad-print-lora-g1` (brazo G, semilla 1) | Mismo adaptador sobre el mismo base | No disponible | Brazo G supera al E en +8,3 pts en tareas nuevas | Apache-2.0 | Hugging Face, PEFT |
| `glasalab/qwen3.8-27b-cad-print-lora-g2` (brazo G, semilla 2) | Mismo adaptador sobre el mismo base | No disponible | Brazo G supera al E en +8,3 pts en tareas nuevas | Apache-2.0 | Hugging Face, PEFT |
| `glasalab/qwen3.8-27b-cad-print-lora-e1-control` (brazo E, semilla 1) | Mismo adaptador sobre el mismo base | No disponible | Control equivalente a este adaptador con otra semilla | Apache-2.0 | Hugging Face, PEFT |
| Modelo base `Qwen/Qwen3.8-27B` | 27 B | No disponible | 8,0% de respuestas aceptadas; Ortho2CAD IoU 0,448 | Apache-2.0 | Hugging Face |

No se dispone de comparativas con otros modelos de drawing-to-CAD en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador de control entrenado deliberadamente con respuestas que el grader rechazo; su rendimiento es inferior al del brazo G en todas las metricas medidas (+8,3 pts de diferencia en tareas nuevas aceptadas).
- El modo thinking esta desactivado en entrenamiento y evaluacion; activarlo en inferencia puede degradar el comportamiento respecto a lo medido.
- El codificador de vision no se ha adaptado: la interpretacion del plano depende por completo del modelo base.
- Solo se declara ingles como idioma; no hay soporte documentado para planos con textos en otros idiomas.
- Los datos de entrenamiento son sinteticos (piezas generadas con semilla, cajetin ficticio "Example Hydraulics", tolerancias DIN 7168-m); el comportamiento sobre planos reales de cliente o de otros estandares no esta medido.
- La evaluacion usa IoU volumetrico sin alineacion en el sistema de coordenadas de la tarea, lo que es estricto y puede penalizar respuestas geometricamente correctas con orientacion distinta.
- Las filas de entrenamiento no se publican (solo una fila de ejemplo en `examples/`), lo que limita la reproducibilidad completa del ajuste.
- Riesgo de alucinacion de cotas y caracteristicas no presentes en el plano: el modelo puede generar codigo CadQuery que ejecuta correctamente pero no corresponde a la pieza, como demuestra el IoU medio de 0,536 en el conjunto de entrenamiento del brazo E.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.8-27B impone sus propios terminos, que deben verificarse antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion independiente por terceros.
- Para produccion es necesario fusionar el adaptador o servirlo con PEFT; el repositorio no incluye los pesos del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-e2-control
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Brazo G, semilla 1: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-g1
- Brazo G, semilla 2: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-g2
- Brazo E, semilla 1 (control): https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-e1-control
- Organizacion: https://huggingface.co/glasalab
- Sitio de Glasa Lab: https://glasalab.com
- Ejemplo de fila de entrenamiento: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-e2-control/tree/main/examples
- Resultados por semilla: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-e2-control/blob/main/eval/per_seed.json
- Analisis por brazo: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-e2-control/blob/main/eval/analysis.json
- Script de fusion LoRA: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-e2-control/blob/main/merge_lora.py
- Referencias arXiv citadas en los tags: arXiv:2607.08891 y arXiv:2605.10865 (sin enlace directo en la informacion disponible)
