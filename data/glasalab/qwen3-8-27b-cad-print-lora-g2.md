# glasalab/qwen3.8-27b-cad-print-lora-g2

## Resumen

`qwen3.8-27b-cad-print-lora-g2` es un adaptador LoRA (PEFT) desarrollado por Glasa Lab sobre el modelo base `Qwen/Qwen3.8-27B` (Apache-2.0). Su tarea es concreta y especializada: leer un plano de ingenieria rasterizado de una pieza mecanica (lo que en la jerga se denomina "print") y generar un programa CadQuery que reconstruya esa pieza en milimetros. El adaptador no modifica el encoder de vision, solo las capas del modelo de lenguaje.

El adaptador se entrena con 349 respuestas generadas por el propio modelo base que fueron aceptadas por el grader de un entorno CAD de Glasa Lab (IoU volumetrico >= 0.95 frente a la pieza real, IoU medio 0.978), cubriendo 224 tareas distintas con un maximo de dos respuestas por tarea. Forma parte de un experimento pre-registrado con cuatro adaptadores (dos semillas en el brazo G con respuestas aceptadas y dos en el brazo E de control con respuestas rechazadas) para comprobar si el grader aporta senal de entrenamiento mas alla del codigo CadQuery presente en los datos.

Es relevante porque documenta una mejora medible sobre el modelo base en generacion de CAD a partir de planos: del 8.0% al 21.5% de respuestas aceptadas en 300 tareas nuevas (intervalo de confianza del 95%: +10.2 a +17.0 puntos), ademas de mejoras en los benchmarks Ortho2CAD y BenchCAD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.8-27B; capas de atencion completa y atencion lineal del LLM, sin adaptar el encoder de vision |
| Parametros totales | 466.911.232 parametros en el adaptador (992 tensores, float32, 1.87 GB); parametros del modelo base: no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en float32; el modelo base se usa en bf16) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`), configuracion PEFT en `adapter_config.json` |

Otros parametros del adaptador: rango 64, alpha 128, dropout 0, sin bias, sin DoRA ni rsLoRA. Modulos objetivo: `q/k/v/o_proj` de las capas de atencion completa, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj` de las capas de atencion lineal, y `gate/up/down_proj` de cada MLP.

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 128 aplicado sobre el modelo de lenguaje de Qwen3.8-27B, que combina capas de atencion completa con capas de atencion lineal. El encoder de vision del modelo base no se adapta: el LoRA solo actua sobre las proyecciones de atencion y los MLP del LLM. La entrada es una imagen de plano de ingenieria mas texto de tarea; la salida es un unico bloque de codigo Python cercado. El modo de razonamiento (thinking) se desactiva tanto en entrenamiento como en evaluacion (`enable_thinking=False`).

Los datos de entrenamiento son integramente sinteticos: un generador con semilla construye una pieza parametrica aleatoria en CadQuery, un pipeline de delineacion dibuja su plano acotado (A3 raster de 4960 x 3507 px, con vistas, secciones y cajetin con tolerancias generales DIN 7168-m y propietario ficticio "Example Hydraulics"), y la tarea pide la pieza de vuelta como programa CadQuery. Se usan dos familias de piezas (bloques prismaticos y piezas torneadas) y dos niveles de dificultad segun el numero de features (nivel 1: unas 3-6; nivel 2: unas 7-11). Las respuestas son muestras del propio modelo base de rondas anteriores, filtradas por el grader del entorno mediante IoU volumetrico en el marco de coordenadas de la tarea y sin alineacion. El brazo G (este adaptador) usa las 349 respuestas con IoU >= 0.95; el brazo E de control usa 349 respuestas que ejecutaron pero puntuaron IoU < 0.95 (IoU medio 0.536, mediana 0.678), emparejadas por familia y nivel. El adaptador se entreno el 15-16 de diciembre de 2026.

## Capacidades

- Generacion de codigo CadQuery a partir de una imagen de plano de ingenieria (drawing-to-CAD), con medidas en milimetros.
- Interpretacion de planos tecnicos rasterizados A3 con vistas, secciones, cotas y cajetin.
- Reconstruccion de geometria mecanica: taladros roscados, puertos, taladros pasantes, avellanados, cajeras, chaflanes, perfiles escalonados, ranuras interiores y exteriores, taladros axiales y radiales, planos y ajustes.
- Salida estructurada: un unico bloque de Python cercado, apto para ejecucion automatica en un entorno CAD.
- Capacidad multimodal imagen-texto heredada del modelo base (pipeline `image-text-to-text`).
- Modo thinking desactivado de forma explicita en entrenamiento y evaluacion.
- No hay informacion disponible sobre tool calling, uso de agentes, razonamiento multi-paso ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Digitalizacion de planos heredados: introducir el escaneo o raster de un plano de una pieza existente y obtener un programa CadQuery ejecutable que reproduzca su geometria, evitando el redibujado manual en el CAD.
- Generacion automatica de modelos 3D en pipelines de fabricacion: el adaptador produce codigo Python que un entorno CAD ejecuta para construir el solido, integrable en un flujo que valide el resultado por IoU antes de enviarlo a mecanizado o impresion.
- Prototipado rapido de piezas de catalogo: a partir de planos acotados de bloques prismaticos o piezas torneadas, generar el modelo parametrico y ajustar dimensiones en el codigo resultante.
- Control de calidad de documentacion tecnica: comparar el solido generado a partir del plano con el modelo CAD de referencia mediante IoU volumetrico para detectar planos incompletos o incoherentes.
- Investigacion en agentes CAD con RL: el adaptador y sus controles (brazos G y E) sirven como linea base reproducible para estudiar si la senal de un grader mejora la generacion de codigo CAD.
- Asistencia al delineante: como primer borrador de codigo CadQuery que el ingeniero revisa y corrige, reduciendo el tiempo de modelado de piezas con features repetitivas (taladros, cajeras, chaflanes).
- Evaluacion comparativa de modelos de drawing-to-CAD: el adaptador y los scripts de evaluacion publicados permiten reproducir las metricas en Ortho2CAD y BenchCAD.

## Benchmarks y rendimiento

| Metrica | Modelo base | Adaptador g2 | Diferencia (IC 95%) |
|---|---|---|---|
| Respuestas aceptadas, 300 tareas nuevas | 8.0% | 21.5% | +13.5 pts [+10.2, +17.0] |
| Ortho2CAD, IoU medio | 0.448 | 0.491 | +0.043 [+0.013, +0.074] |
| BenchCAD, IoU medio | 0.176 | 0.215 | +0.039 [+0.021, +0.058] |

Comparacion entre brazos (dos semillas cada uno):

| Metrica | Brazo G vs brazo E | Diferencia (IC 95%) |
|---|---|---|
| Respuestas aceptadas en tareas nuevas | - | +8.3 pts [+5.7, +10.9] |
| Ortho2CAD, IoU medio | - | +0.029 [+0.003, +0.056] |
| BenchCAD, IoU medio | - | +0.014 [+0.002, +0.027] |

Los intervalos del 95% son intervalos bootstrap emparejados sobre los elementos de test. El IoU de aceptacion del grader es >= 0.95 frente a la pieza real.

## Requisitos de hardware

- El adaptador pesa 1.87 GB en float32 y se aplica sobre `Qwen/Qwen3.8-27B`, por lo que el requisito real de VRAM lo marca el modelo base, no el LoRA.
- VRAM estimada para el modelo base en bf16: no disponible en la informacion proporcionada (depende del despliegue y de la cuantizacion; un modelo de 27B en bf16 requiere del orden de 54 GB de pesos, cifra no confirmada por la model card).
- GPU recomendadas: no disponible. El repositorio incluye `merge_lora.py`, el script usado para fusionar el adaptador en el modelo base para servir con vLLM.
- Opciones de despliegue: PEFT con el modelo base en bf16, o fusionar el adaptador con `merge_lora.py` y servir con vLLM. No hay informacion sobre llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento drawing-to-CAD | Licencia |
|---|---|---|---|---|---|
| qwen3.8-27b-cad-print-lora-g2 | LoRA sobre Qwen3.8-27B | 466.911.232 (adaptador) | no disponible | 21.5% aceptadas; Ortho2CAD 0.491; BenchCAD 0.215 | Apache-2.0 |
| qwen3.8-27b-cad-print-lora-g1 | LoRA sobre Qwen3.8-27B, semilla 1 | no disponible | no disponible | resultados por semilla en `eval/per_seed.json` | Apache-2.0 |
| qwen3.8-27b-cad-print-lora-e1-control / e2-control | LoRA de control (respuestas rechazadas) | no disponible | no disponible | brazo E: +8.3 pts menos que G en aceptadas | Apache-2.0 |
| Qwen/Qwen3.8-27B (base) | Modelo multimodal | no disponible | no disponible | 8.0% aceptadas; Ortho2CAD 0.448; BenchCAD 0.176 | Apache-2.0 |

No se dispone de datos de otros modelos comparables de drawing-to-CAD en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo piezas mecanicas de dos familias (bloques prismaticos y piezas torneadas) generadas de forma sintetica; no hay datos de clientes ni geometria de datasets CAD publicos.
- Los planos de entrenamiento son sinteticos (A3 raster de 4960 x 3507 px, DIN 7168-m), por lo que el rendimiento en planos reales de otras normas, resoluciones o estilos de delineacion no esta validado.
- Idioma: solo ingles.
- Modo thinking desactivado en entrenamiento y evaluacion; el comportamiento con thinking activado no esta documentado.
- El encoder de vision no se adapta, lo que limita la mejora en la interpretacion de la imagen.
- Riesgo de alucinacion en cotas y features no presentes en el plano; el grader acepta solo el 21.5% de las respuestas en tareas nuevas, por lo que en produccion es necesario validar el solido generado (por ejemplo, con IoU frente a una referencia).
- Las filas de entrenamiento no se publican (solo una en `examples/`), lo que dificulta la reproduccion exacta del entrenamiento.
- Licencia Apache-2.0, compatible con uso comercial, pero sujeta a los terminos del modelo base Qwen3.8-27B.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-g2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador g1: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-g1
- Adaptador e1-control: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-e1-control
- Adaptador e2-control: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-e2-control
- Web de Glasa Lab: https://glasalab.com
- Ejemplo de fila de entrenamiento: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-g2/resolve/main/examples/drawing-preview.jpg
- Tarea de ejemplo: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-g2/blob/main/examples/task.md
- Resultados por semilla: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-g2/blob/main/eval/per_seed.json
- Analisis por brazo: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-g2/blob/main/eval/analysis.json
- Script de fusion: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-g2/blob/main/merge_lora.py
- Articulos referenciados en los tags: arXiv:2607.08891 y arXiv:2605.10865
