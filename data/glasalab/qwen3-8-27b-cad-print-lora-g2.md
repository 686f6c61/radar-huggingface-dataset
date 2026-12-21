# glasalab/qwen3.8-27b-cad-print-lora-g2

## Resumen

`glasalab/qwen3.8-27b-cad-print-lora-g2` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3.8-27B` por Eray Baydemir en Glasa Lab. Su tarea es convertir una imagen de plano tecnico de una pieza mecanica (un "print" rasterizado) en un programa CadQuery que reconstruye la pieza en milimetros. El adaptador no modifica el codificador de vision: solo se adaptan las capas del modelo de lenguaje.

Forma parte de un experimento pre-registrado con cuatro adaptadores (dos semillas en el brazo G, entrenado con respuestas aceptadas por el evaluador del entorno; dos semillas en el brazo E, control con respuestas rechazadas). La pregunta experimental es si la senal del evaluador aporta algo mas alla del propio codigo CadQuery de los datos. El adaptador G2 se entreno con 349 respuestas del modelo base con IoU volumetrico >= 0,95 (IoU medio 0,978) sobre 224 tareas sinteticas distintas.

Es relevante porque documenta una mejora medible y con intervalos de confianza publicados en una tarea de vision-lenguaje a codigo CAD: el porcentaje de respuestas aceptadas pasa del 8,0% al 21,5% en 300 tareas nuevas generadas, y el IoU medio sube en Ortho2CAD (0,448 -> 0,491) y BenchCAD (0,176 -> 0,215). El adaptador ocupa 1,87 GB en float32 y se distribuye con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer con atencion completa y capas de atencion lineal (base Qwen3.8-27B); pipeline image-text-to-text |
| Parametros totales | 466.911.232 parametros en el adaptador (992 tensores, float32); parametros del modelo base: no disponible |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se publica en float32; el base se uso en bf16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA: `adapter_model.safetensors` + `adapter_config.json`) |

Detalles del adaptador: LoRA con rango 64, alpha 128, dropout 0, sin bias, sin DoRA ni rsLoRA. Modulos objetivo en el modelo de lenguaje: `q/k/v/o_proj` de las capas de atencion completa; `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj` de las capas de atencion lineal; y `gate/up/down_proj` de todas las MLP. El codificador de vision no se adapta. Tamano del repositorio: 1,9 GB.

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.8-27B` en bf16. La entrada es una imagen de plano tecnico mas texto de tarea; la salida es un unico bloque de codigo Python cercado con CadQuery. El modo de razonamiento (etiquetas think) esta desactivado: el entrenamiento y la evaluacion se hicieron con `enable_thinking=False`.

Los datos de entrenamiento son completamente sinteticos. Un generador con semilla construye una pieza parametrica aleatoria en CadQuery y un pipeline de delineacion dibuja su plano acotado (A3 raster, 4960 x 3507 px, con vistas, secciones y cajetin con tolerancias generales DIN 7168-m y propietario ficticio "Example Hydraulics"). No se usan datos de clientes ni geometria de datasets CAD publicos. Hay dos familias de pieza y dos niveles de dificultad segun numero de caracteristicas (nivel 1: unas 3-6; nivel 2: unas 7-11): bloques prismaticos (168 filas en nivel 1, 31 en nivel 2) y piezas torneadas (146 filas en nivel 1, 4 en nivel 2).

Las respuestas de entrenamiento son muestras del propio modelo base de rondas anteriores. El evaluador del entorno construye el solido de cada respuesta y lo compara con la pieza verdadera mediante IoU volumetrico en el marco de coordenadas de la tarea, sin alineacion. El brazo G (este adaptador) selecciona respuestas con IoU >= 0,95: 349 filas de 224 tareas, IoU medio 0,978, con un maximo de 2 respuestas por tarea. El brazo E (control) selecciona respuestas que ejecutan pero con IoU < 0,95: 349 filas de 267 tareas, IoU medio 0,536 y mediana 0,678, emparejadas por familia y nivel. El entrenamiento se realizo los dias 15 y 16 de diciembre de 2026. Las filas de entrenamiento no se publican; hay una de ejemplo en `examples/`.

## Capacidades

- Lectura de planos tecnicos rasterizados de alta resolucion (4960 x 3507 px) con vistas, secciones, cotas y cajetin.
- Generacion de codigo CadQuery que reconstruye la pieza en milimetros a partir de la imagen y el texto de tarea.
- Manejo de dos familias de geometria: bloques prismaticos (agujeros roscados, puertos, agujeros pasantes, avellanados, cajeras, chaflanes) y piezas torneadas (perfiles escalonados, ranuras internas y externas, agujeros axiales y radiales, agujeros de pasador, planos, chaflanes, ajustes).
- Salida estructurada: un unico bloque Python cercado, apto para ejecucion automatica y evaluacion por IoU volumetrico.
- Capacidad multimodal imagen-texto heredada del modelo base (pipeline `image-text-to-text`).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Razonamiento (etiquetas think) desactivado tanto en entrenamiento como en evaluacion.
- Idiomas: solo ingles.

## Casos de uso

- Digitalizacion de planos heredados: dado un plano escaneado de una pieza existente, el adaptador produce un script CadQuery que recrea el solido en milimetros, lo que permite pasar de documentacion en papel a modelos 3D editables sin redibujar manualmente.
- Generacion automatica de catalogos CAD: en un flujo por lotes, procesar cientos de planos sinteticos o internos y obtener scripts reproducibles para poblar una biblioteca de componentes paramétricos.
- Verificacion de planos en control de calidad: generar el modelo a partir del plano y comparar volumen, cotas y caracteristicas contra el diseno nominal para detectar discrepancias antes de fabricar.
- Prototipado rapido de utillaje: a partir del plano de un bloque con agujeros y cajeras, obtener el codigo CadQuery que alimenta una impresora 3D o una fresadora CNC para fabricar el utillaje en horas.
- Investigacion en vision-lenguaje aplicada a CAD: el adaptador y su protocolo (brazo G frente a brazo E, con intervalos bootstrap emparejados) sirven como referencia reproducible para estudiar si la senal de un evaluador mejora el aprendizaje en tareas de codigo geometrico.
- Formacion y evaluacion de modelos: usar el par base/adaptador para medir la ganancia de un LoRA especializado en un dominio tecnico concreto (de 8,0% a 21,5% de respuestas aceptadas en tareas nuevas).
- Automatizacion de la documentacion de ingenieria: generar el script CadQuery de una pieza a partir de su plano para derivar vistas, secciones o planos de fabricacion adicionales de forma programatica.

## Benchmarks y rendimiento

| Comparacion | Base | Adaptador G2 | Diferencia (IC 95%) |
|---|---|---|---|
| Respuestas aceptadas, 300 tareas nuevas generadas | 8,0% | 21,5% | +13,5 pts [+10,2, +17,0] |
| Ortho2CAD, IoU medio | 0,448 | 0,491 | +0,043 [+0,013, +0,074] |
| BenchCAD, IoU medio | 0,176 | 0,215 | +0,039 [+0,021, +0,058] |

| Comparacion entre brazos (2 semillas cada uno) | Diferencia (IC 95%) |
|---|---|
| Brazo G frente a brazo E, respuestas aceptadas en tareas nuevas | +8,3 pts [+5,7, +10,9] |
| Brazo G frente a brazo E, Ortho2CAD IoU medio | +0,029 [+0,003, +0,056] |
| Brazo G frente a brazo E, BenchCAD IoU medio | +0,014 [+0,002, +0,027] |

Los intervalos son intervalos bootstrap emparejados sobre los elementos de test. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 1,87 GB en float32 y se aplica sobre `Qwen/Qwen3.8-27B` en bf16; la VRAM necesaria la determina el modelo base, no el adaptador. No se proporciona una cifra de VRAM en la informacion disponible.
- No se indican GPU recomendadas en la informacion disponible.
- El repositorio incluye `merge_lora.py`, el script usado para fusionar el adaptador en el modelo base para servir con vLLM; el despliegue previsto es, por tanto, vLLM tras la fusion. No se documentan otras opciones (llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles.
- Las imagenes de entrada son grandes (A3 raster, 4960 x 3507 px), lo que anade coste de preprocesado y de tokens de vision; no se cuantifica en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `glasalab/qwen3.8-27b-cad-print-lora-g2` (este) | 466,9 M en adaptador LoRA sobre Qwen3.8-27B | no disponible | 21,5% aceptadas; Ortho2CAD 0,491; BenchCAD 0,215 | Apache-2.0 | Hugging Face, 34 descargas |
| `glasalab/qwen3.8-27b-cad-print-lora-g1` | Adaptador LoRA equivalente, semilla 1 | no disponible | Resultados por semilla en `eval/per_seed.json`; no disponibles en la informacion proporcionada | Apache-2.0 | Hugging Face |
| `glasalab/qwen3.8-27b-cad-print-lora-e1-control` | Adaptador LoRA equivalente, brazo E (control), semilla 1 | no disponible | Brazo E: 8,3 pts por debajo del brazo G en respuestas aceptadas | Apache-2.0 | Hugging Face |
| `glasalab/qwen3.8-27b-cad-print-lora-e2-control` | Adaptador LoRA equivalente, brazo E (control), semilla 2 | no disponible | Brazo E: 8,3 pts por debajo del brazo G en respuestas aceptadas | Apache-2.0 | Hugging Face |
| `Qwen/Qwen3.8-27B` (base) | No disponible | No disponible | 8,0% aceptadas; Ortho2CAD 0,448; BenchCAD 0,176 | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos de dibujo-a-CAD comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos: planos generados por un pipeline propio con tolerancias DIN 7168-m y un propietario ficticio. El rendimiento en planos reales de cliente, con convenciones de delineacion, simbolos o calidades de escaneo distintas, no esta medido.
- Cobertura de dominio estrecha: dos familias de pieza (bloques prismaticos y piezas torneadas) y dos niveles de dificultad. El nivel 2 de piezas torneadas tiene solo 4 filas de entrenamiento, por lo que esa combinacion es la menos representada.
- El IoU medio en BenchCAD es bajo (0,215 tras el adaptador): la reconstruccion geometrica dista de ser exacta en el conjunto de evaluacion mas dificil.
- Riesgo de alucinacion geometrica: el modelo puede generar codigo CadQuery que ejecuta sin error pero construye una pieza distinta a la del plano; el propio protocolo de evaluacion (IoU volumetrico) existe porque ejecutar no garantiza correccion.
- Solo ingles: el texto de tarea y las instrucciones deben redactarse en ingles.
- El razonamiento (etiquetas think) esta desactivado en entrenamiento y evaluacion; activarlo en produccion puede degradar el comportamiento respecto al medido.
- El codificador de vision no se adapta, por lo que la lectura de planos depende por completo de la capacidad del modelo base.
- Licencia Apache-2.0, permisiva para uso comercial, pero sujeta a las condiciones del modelo base `Qwen/Qwen3.8-27B`, tambien Apache-2.0.
- Las filas de entrenamiento no se publican (solo un ejemplo), lo que limita la reproducibilidad completa del entrenamiento; si se publican codigo, resultados por elemento y script de intervalos.
- El adaptador requiere fusionarse o cargarse junto al modelo base; no es un modelo autonomo.
- Advertencia operativa: el codigo generado se ejecuta para construir solidos; conviene aislarlo en un entorno controlado antes de ejecutarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-g2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador G, semilla 1: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-g1
- Adaptador E, control, semilla 1: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-e1-control
- Adaptador E, control, semilla 2: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-e2-control
- Codigo, resultados por elemento y script de reproduccion: https://github.com/erikcik/cad-print-lora
- Glasa Lab: https://glasalab.com
- Ejemplo de fila de entrenamiento (imagen): https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-g2/resolve/main/examples/drawing-preview.jpg
- Referencias arXiv citadas en los tags: arxiv:2607.08891, arxiv:2605.10865 (no se dispone de titulo ni enlace directo en la informacion proporcionada)
