# glasalab/qwen3.8-27b-cad-print-lora-e2-control

## Resumen

`glasalab/qwen3.8-27b-cad-print-lora-e2-control` es un adaptador LoRA (PEFT) para el modelo base `Qwen/Qwen3.8-27B`, desarrollado por Eray Baydemir en Glasa Lab. Su tarea es convertir un plano de ingenieria rasterizado (un "print" de una pieza mecanica) en un programa CadQuery que reconstruye la pieza en milimetros. El adaptador no modifica el codificador de vision del modelo base: adapta unicamente las capas del modelo de lenguaje.

El adaptador es un **control experimental** dentro de un test pre-registrado de Glasa Lab sobre si el grader de un entorno CAD aporta senal de entrenamiento mas alla del codigo CadQuery presente en los datos. Este brazo (arm E, semilla 2) se entreno con 349 respuestas del propio modelo base que ejecutaban correctamente pero que el grader rechazo (IoU < 0,95; media 0,536, mediana 0,678). Esta emparejado por familia de pieza y nivel de dificultad con el brazo G (respuestas aceptadas), de modo que solo cambia el veredicto del grader.

Su relevancia es metodologica: sirve como referencia para medir cuanto del rendimiento observado en los adaptadores entrenados con respuestas aceptadas (arm G) proviene realmente de la senal del grader. El repo ocupa 1,9 GB y el adaptador tiene 466.911.232 parametros en float32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.8-27B; el modelo base combina capas de atencion completa y capas de atencion lineal, con codificador de vision no adaptado |
| Parametros totales | 466.911.232 parametros en el adaptador (992 tensores, float32, 1,87 GB); parametros del modelo base no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en float32; el modelo base se uso en bf16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors), configuracion PEFT en adapter_config.json |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64, alpha 128, dropout 0, sin bias, sin DoRA ni rsLoRA. Los modulos objetivo son, en el modelo de lenguaje: `q/k/v/o_proj` de las capas de atencion completa; `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj` de las capas de atencion lineal; y `gate/up/down_proj` de todos los MLP. El codificador de vision no se adapta. La entrada es una imagen de plano de ingenieria mas texto de tarea, y la salida es un unico bloque de Python cercado. El modo de razonamiento esta desactivado: se entreno y evaluo con `enable_thinking=False`.

Los datos de entrenamiento son sinteticos: un generador con semilla construye una pieza parametrica en CadQuery, un pipeline de delineacion dibuja su plano acotado (A3 raster, 4960 x 3507 px, vistas, secciones y cajetin con tolerancias generales DIN 7168-m) y la tarea pide recuperar la pieza como programa CadQuery. Hay dos familias (bloques prismaticos: 168 filas de nivel 1 y 31 de nivel 2; piezas torneadas: 146 filas de nivel 1 y 4 de nivel 2) y dos niveles de dificultad segun el numero de caracteristicas (nivel 1: 3-6; nivel 2: 7-11). Las respuestas son muestras del propio modelo base de rondas anteriores; el grader construia el solido y lo comparaba con la pieza verdadera mediante IoU volumetrico en el sistema de coordenadas de la tarea, sin alineacion. El brazo E (este adaptador) usa las 349 respuestas que ejecutaron pero obtuvieron IoU < 0,95 (267 tareas distintas, 81 compartidas con arm G, maximo 2 respuestas por tarea), muestreadas con semilla fija para igualar los conteos familia x nivel de arm G. El entrenamiento se realizo el 15-16 de diciembre de 2026. No se especifica el numero de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Lectura de planos de ingenieria rasterizados (vistas, secciones, cotas, cajetin con tolerancias DIN 7168-m) y generacion de codigo CadQuery en milimetros.
- Generacion de codigo Python estructurado en un unico bloque cercado a partir de imagen y texto de tarea.
- Razonamiento visual-tecnico limitado al dominio de piezas mecanicas (bloques prismaticos y piezas torneadas).
- Capacidad de ejecucion verificable: las respuestas producen solidos que pueden evaluarse por IoU volumetrico.
- Modo de razonamiento desactivado (`enable_thinking=False`); no se entrena ni evalua con etiquetas think.
- Soporte de tool calling, agentes, multi-turno y otras capacidades del modelo base: no disponible en la informacion proporcionada para este adaptador.
- Capacidades multilingues: solo ingles (`en`).

## Casos de uso

- Reconstruccion de piezas a partir de planos heredados: el adaptador convierte un plano raster de una pieza mecanica en un script CadQuery ejecutable, util para digitalizar documentacion tecnica en papel o PDF sin CAD asociado.
- Generacion de modelos parametricos para fabricacion: el codigo CadQuery resultante es parametrico en milimetros, por lo que puede modificarse y reutilizarse en pipelines de diseno o prototipado.
- Benchmark metodologico de senal de recompensa: al ser un control emparejado con arm G, permite medir cuanto aporta el grader de un entorno CAD frente a la mera presencia de codigo CadQuery en los datos de entrenamiento.
- Validacion de pipelines drawing-to-CAD: sirve como linea base de comparacion en evaluaciones con Ortho2CAD y BenchCAD para cuantificar mejoras de adaptadores entrenados con datos aceptados.
- Automatizacion de comprobaciones de tolerancias: el modelo lee el cajetin y las cotas del plano, lo que permite generar codigo que incorpore dimensiones y tolerancias generales en la definicion de la pieza.
- Investigacion en entornos RL con verificadores: el adaptador documenta un flujo completo (generacion sintetica de tareas, delineacion, grader por IoU, rejection sampling) replicable en otros dominios de ingenieria.

## Benchmarks y rendimiento

| Metrica | Base | Este adaptador (arm E, seed 2) | Diferencia (IC 95%) |
|---|---|---|---|
| Tareas nuevas aceptadas (300 generadas) | 8,0 % | 13,7 % | +5,7 pts [+2,8; +8,7] |
| Ortho2CAD, IoU medio | 0,448 | 0,461 | +0,013 [−0,035; +0,052] |
| BenchCAD, IoU medio | 0,176 | 0,193 | +0,017 [−0,003; +0,038] |

Comparacion entre brazos (2 semillas cada uno):

| Metrica | Arm G vs arm E |
|---|---|
| Tareas nuevas aceptadas | +8,3 pts [+5,7; +10,9] |
| Ortho2CAD, IoU medio | +0,029 [+0,003; +0,056] |
| BenchCAD, IoU medio | +0,014 [+0,002; +0,027] |

Los intervalos son intervalos bootstrap emparejados al 95 % sobre los items de test. En el brazo E, las respuestas de entrenamiento tenian IoU medio 0,536 y mediano 0,678; en el brazo G, IoU medio 0,978.

## Requisitos de hardware

- El adaptador pesa 1,87 GB en float32; debe combinarse con el modelo base `Qwen/Qwen3.8-27B` en bf16 para inferencia, por lo que la VRAM necesaria la determina el modelo base (no disponible en la informacion proporcionada).
- GPU recomendadas: no disponible en la informacion proporcionada para el modelo base.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: el repo incluye `merge_lora.py`, script para fusionar el adaptador en el modelo base y servir con vLLM; tambien es desplegable mediante PEFT directamente sobre el modelo base.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Datos de entrenamiento | Tareas nuevas aceptadas | Ortho2CAD IoU | BenchCAD IoU | Licencia |
|---|---|---|---|---|---|---|
| `qwen3.8-27b-cad-print-lora-e2-control` (este) | LoRA control (arm E, seed 2) | 349 respuestas rechazadas por el grader | 13,7 % | 0,461 | 0,193 | Apache-2.0 |
| `qwen3.8-27b-cad-print-lora-e1-control` | LoRA control (arm E, seed 1) | 349 respuestas rechazadas por el grader | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Apache-2.0 |
| `qwen3.8-27b-cad-print-lora-g1` / `g2` (arm G) | LoRA con respuestas aceptadas | 349 respuestas con IoU >= 0,95 | +8,3 pts sobre arm E (2 semillas) | +0,029 sobre arm E | +0,014 sobre arm E | Apache-2.0 |
| `Qwen/Qwen3.8-27B` (base) | Modelo base multimodal | no disponible | 8,0 % | 0,448 | 0,176 | Apache-2.0 |

## Limitaciones y advertencias

- Es un control experimental: su proposito es servir de referencia negativa en un test de senal del grader, no de modelo de produccion.
- Entrenado con respuestas rechazadas por el grader (IoU < 0,95), por lo que el modelo tiende a reproducir patrones de codigo de baja fidelidad geometrica.
- Los datos de entrenamiento son exclusivamente sinteticos (familias prismaticas y torneadas generadas con semilla); no se usaron datos de cliente ni geometria de datasets CAD publicos, lo que limita la generalizacion a planos reales.
- Solo soporta ingles y el dominio de planos de una sola pieza mecanica.
- El modo de razonamiento esta desactivado en entrenamiento y evaluacion; no se ha validado con etiquetas think activas.
- El codificador de vision no se adapta; la calidad de lectura del plano depende del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.8-27B debe cumplir su propia licencia Apache-2.0.
- Riesgo de alucinacion en cotas y caracteristicas del plano no presentes en la imagen; el IoU medio en BenchCAD (0,193) indica reconstrucciones geometricamente pobres en tareas fuera de distribucion.
- Las filas de entrenamiento no se publican (solo un ejemplo en `examples/`), lo que limita la reproducibilidad completa del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-e2-control
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de codigo, resultados por item y script de intervalos: https://github.com/erikcik/cad-print-lora
- Adaptador arm G, seed 1: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-g1
- Adaptador arm G, seed 2: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-g2
- Adaptador arm E, seed 1: https://huggingface.co/glasalab/qwen3.8-27b-cad-print-lora-e1-control
- Organizacion Glasa Lab: https://huggingface.co/glasalab
- Web de Glasa Lab: https://glasalab.com
- Articulos referenciados en los tags: arxiv:2607.08891, arxiv:2605.10865
