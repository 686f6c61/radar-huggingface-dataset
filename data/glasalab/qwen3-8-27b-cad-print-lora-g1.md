# glasalab/qwen3.8-27b-cad-print-lora-g1

## Resumen

`glasalab/qwen3.8-27b-cad-print-lora-g1` es un adaptador LoRA (PEFT) sobre el modelo multimodal `Qwen/Qwen3.8-27B` que convierte dibujos técnicos rasterizados de una pieza mecánica en un programa CadQuery en milímetros. Lo desarrolla Glasa Lab y se publica como parte de un experimento pre-registrado sobre si la señal del grader de un entorno CAD aporta información de entrenamiento más allá del propio CadQuery presente en los datos.

El adaptador se entrenó con 349 respuestas generadas por el propio modelo base que el grader del entorno aceptó (IoU volumétrico ≥ 0,95 frente a la pieza real; IoU medio 0,978; 224 tareas distintas, como máximo dos respuestas por tarea). Es uno de cuatro adaptadores: dos semillas de la rama G (respuestas aceptadas) y dos de la rama E (respuestas rechazadas, control). En 300 tareas nuevas generadas, la tasa de respuestas aceptadas pasa del 8,0 % del modelo base al 21,8 % con este adaptador (+13,8 puntos; IC 95 % [+10,5, +17,3]).

Su relevancia es doble: por un lado, es una herramienta concreta de drawing-to-CAD sobre un modelo de 27B con licencia Apache-2.0; por otro, documenta de forma inusualmente rigurosa el efecto de un reward basado en verificación geométrica (rejection sampling) frente a un control negativo, con intervalos bootstrap pareados por ítem.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal `Qwen/Qwen3.8-27B` (capas de atención completa y de atención lineal en el LM; encoder de visión congelado) |
| Parametros totales | 466.911.232 parámetros del adaptador (992 tensores, float32, 1,87 GB); el modelo base no se incluye en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos del adaptador se publican en float32; el base se usó en bf16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`, PEFT) |
| Rank / alpha / dropout | 64 / 128 / 0 (sin bias, sin DoRA ni rsLoRA) |
| Modulos objetivo | LM: `q/k/v/o_proj` (atención completa), `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj` (atención lineal) y `gate/up/down_proj` de cada MLP; encoder de visión sin adaptar |
| Entrada / salida | Imagen de dibujo técnico + texto de tarea → un bloque Python cercado con código CadQuery |
| Modo de razonamiento | desactivado (`enable_thinking=False` en entrenamiento y evaluación) |
| Tamaño del repo | 1,9 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 128 aplicado únicamente al modelo de lenguaje del base multimodal, incluyendo tanto las capas de atención completa como las de atención lineal (parámetros `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`), además de los MLP de cada bloque. El encoder de visión queda congelado, de modo que la lectura del plano se apoya por completo en la capacidad visual del modelo base.

Los datos son íntegramente sintéticos: un generador con semilla construye una pieza paramétrica en CadQuery, un pipeline de delineación dibuja su plano acotado (A3 raster, 4960 × 3507 px, con vistas, secciones y cajetín con tolerancias generales DIN 7168-m y la razón social ficticia «Example Hydraulics»), y la tarea pide devolver la pieza como programa CadQuery. Hay dos familias (bloques prismáticos y piezas torneadas) y dos niveles de dificultad según el número de rasgos (nivel 1: 3-6; nivel 2: 7-11). El reparto de filas en la rama G es: prismáticos 168 (nivel 1) y 31 (nivel 2); torneados 146 (nivel 1) y 4 (nivel 2). Las respuestas de entrenamiento son muestras del propio modelo base de rondas anteriores, con el razonamiento desactivado; el grader del entorno construye el sólido y lo compara con la pieza real mediante IoU volumétrico en el marco de coordenadas de la tarea, sin alineación.

La innovación metodológica es el diseño experimental: la rama G usa respuestas con IoU ≥ 0,95 (349 filas de 224 tareas, IoU medio 0,978) y la rama E usa respuestas que ejecutaron pero con IoU < 0,95 (349 filas de 267 tareas, IoU medio 0,536, mediana 0,678), emparejadas por familia × nivel con semilla fija. Ambas ramas se entrenan con dos semillas cada una, lo que permite separar el efecto de la señal del grader del simple efecto de ajustar sobre código CadQuery. No se liberan las filas de entrenamiento; solo se publica una fila de ejemplo en `examples/`.

## Capacidades

- Lectura de planos técnicos rasterizados de alta resolución (A3, 4960 × 3507 px) con vistas, secciones y cotas.
- Generación de código CadQuery ejecutable en milímetros a partir de la imagen y el texto de tarea.
- Salida estructurada: un único bloque Python cercado, lo que facilita el parseo automático.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el adaptador se entrenó y evaluó con el modo de razonamiento desactivado.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidad visual: heredada del encoder del modelo base, sin adaptar durante el entrenamiento del LoRA.
- Reconstrucción de geometría paramétrica: agujeros roscados, puertos, agujeros pasantes, avellanados, bolsillos, chaflanes, perfiles escalonados, ranuras internas y externas, agujeros axiales y radiales, planos y ajustes.

## Casos de uso

- Digitalización de planos heredados: introducir un plano escaneado de una pieza mecánica y obtener un script CadQuery reproducible que reconstruye la geometría en milímetros, evitando el redibujado manual en el CAD.
- Generación de modelos 3D para fabricación aditiva o mecanizado: el programa CadQuery generado se ejecuta en un pipeline para exportar STL/STEP y alimentar una impresora 3D o una fresadora.
- Automatización de catálogos de repuestos: procesar lotes de planos de piezas de una familia (bloques prismáticos o torneados) y poblar una biblioteca CAD con scripts versionados en lugar de binarios opacos.
- Verificación de viabilidad de fabricación: ejecutar el código generado y comprobar cotas críticas (diámetros, profundidades, tolerancias DIN 7168-m) antes de enviar el diseño a producción.
- Integración en pipelines de CI/CD de ingeniería: el bloque Python de salida es directamente parseable, de modo que se puede validar sintaxis, ejecutar el script en un contenedor con CadQuery y comparar el sólido resultante contra una referencia mediante IoU.
- Investigación en entornos con recompensa verificable: el adaptador y sus controles sirven como caso de estudio reproducible para medir cuánto aporta un grader geométrico frente a un simple ajuste supervisado sobre código.
- Asistencia a delineantes: dado un plano de cliente, obtener un borrador de script CadQuery que el ingeniero revisa y ajusta, reduciendo el tiempo de modelado inicial.
- Benchmarking de drawing-to-CAD: usar el adaptador como línea base en conjuntos como Ortho2CAD o BenchCAD para comparar enfoques de conversión de plano a CAD.

## Benchmarks y rendimiento

| Comparación | Base | Adaptador G1 | Diferencia (IC 95 %) |
|---|---|---|---|
| Tareas nuevas generadas (300), % de respuestas aceptadas | 8,0 % | 21,8 % | +13,8 pts [+10,5, +17,3] |
| Ortho2CAD, IoU medio | 0,448 | 0,473 | +0,025 [−0,024, +0,065] |
| BenchCAD, IoU medio | 0,176 | 0,196 | +0,020 [+0,001, +0,039] |

| Comparación entre ramas (2 semillas cada una) | Diferencia G − E (IC 95 %) |
|---|---|
| Tareas nuevas, % de respuestas aceptadas | +8,3 pts [+5,7, +10,9] |
| Ortho2CAD, IoU medio | +0,029 [+0,003, +0,056] |
| BenchCAD, IoU medio | +0,014 [+0,002, +0,027] |

Los intervalos son bootstrap pareados sobre los ítems de test al 95 %. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM para el adaptador: 1,87 GB en float32; al fusionarse con el base en bf16 el coste adicional es despreciable frente a los pesos del modelo de 27B.
- VRAM para el modelo base en bf16: no disponible en la información proporcionada; como referencia de orden de magnitud, un modelo denso de 27B en bf16 ronda los 54 GB de pesos, por lo que requiere GPU de 80 GB o cuantización.
- GPU recomendadas: A100 80 GB o H100 para servir el base en bf16; en consumer GPU solo cabe con cuantización del modelo base, dato no publicado por el autor.
- Opciones de despliegue: el repo incluye `merge_lora.py`, el script usado para fusionar el adaptador en el modelo base para servir con vLLM. PEFT permite también cargar el adaptador sin fusionar. No se documentan recetas para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de compatibilidad: el adaptador se entrenó y evaluó con el modo de razonamiento desactivado; servirlo con el razonamiento activado puede degradar el formato de salida esperado.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento drawing-to-CAD | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `glasalab/qwen3.8-27b-cad-print-lora-g1` | LoRA sobre Qwen3.8-27B | 466,9 M en adaptador (base 27B) | no disponible | 21,8 % aceptadas en tareas nuevas; Ortho2CAD 0,473; BenchCAD 0,196 | Apache-2.0 | Hugging Face, PEFT |
| `glasalab/qwen3.8-27b-cad-print-lora-g2` | LoRA, misma rama G, semilla 2 | 466,9 M en adaptador | no disponible | Resultados por semilla en `eval/per_seed.json` | Apache-2.0 | Hugging Face, PEFT |
| `glasalab/qwen3.8-27b-cad-print-lora-e1-control` / `e2-control` | LoRA, rama E (control) | 466,9 M en adaptador | no disponible | Inferior a la rama G en +8,3 pts de aceptación | Apache-2.0 | Hugging Face, PEFT |
| `Qwen/Qwen3.8-27B` (base) | Modelo multimodal denso | 27B (según nombre) | no disponible | 8,0 % aceptadas; Ortho2CAD 0,448; BenchCAD 0,176 | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos de drawing-to-CAD comparables en la información proporcionada.

## Limitaciones y advertencias

- El adaptador se entrenó exclusivamente con datos sintéticos de dos familias (bloques prismáticos y piezas torneadas) y dos niveles de dificultad; el desbalance es notable (solo 4 filas de torneados de nivel 2), por lo que la generalización a planos reales de cliente no está validada.
- El idioma de la tarea es únicamente inglés; no se ha evaluado el comportamiento con instrucciones en castellano.
- La mejora en Ortho2CAD (+0,025) tiene un intervalo de confianza que cruza el cero ([−0,024, +0,065]), de modo que la mejora en ese conjunto no es estadísticamente concluyente.
- La ganancia en BenchCAD es pequeña (+0,020) y el IoU absoluto sigue siendo bajo (0,196), lejos de una reconstrucción fiable.
- Riesgo de alucinación geométrica: el modelo puede emitir código CadQuery que ejecuta sin error pero no reproduce la pieza; el propio experimento lo cuantifica (78,2 % de respuestas no aceptadas en tareas nuevas).
- El modo de razonamiento debe permanecer desactivado; activarlo se sale de la distribución de entrenamiento.
- El encoder de visión no se adaptó, por lo que la precisión de lectura de cotas depende enteramente del modelo base.
- El adaptador no se ha probado en cuantizaciones del modelo base; el autor solo documenta el servicio en bf16 con vLLM tras fusionar.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.8-27B tiene su propia licencia (Apache-2.0 según la model card) que debe respetarse por separado.
- El repo no libera las filas de entrenamiento; solo una fila de ejemplo, lo que limita la reproducibilidad completa del experimento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-g1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador rama G, semilla 2: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-g2
- Adaptador rama E, semilla 1 (control): https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-e1-control
- Adaptador rama E, semilla 2 (control): https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-e2-control
- Organización Glasa Lab en Hugging Face: https://huggingface.co/glasalab
- Sitio web de Glasa Lab: https://glasalab.com
- Artículo de ejemplo del repositorio: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-g1/resolve/main/examples/drawing-preview.jpg
- Tarea de ejemplo: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-g1/blob/main/examples/task.md
- Resultados por semilla: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-g1/blob/main/eval/per_seed.json
- Análisis por rama: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-g1/blob/main/eval/analysis.json
- Script de fusión: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-g1/blob/main/merge_lora.py
- Referencias arXiv citadas en los tags: arxiv:2607.08891 y arxiv:2605.10865 (URLs no proporcionadas en la información disponible)
