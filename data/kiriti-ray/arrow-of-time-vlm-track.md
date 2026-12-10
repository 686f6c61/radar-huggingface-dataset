# Kiriti-Ray/arrow-of-time-vlm-track

## Resumen

Arrow of Time VLM — Track-Conditioned Adapter & Motion Head es un adaptador PEFT de rango 8 acompanado de una cabeza de regresion de trayectoria de 9 parametros, disenado para dotar a Qwen2.5-VL-3B-Instruct de capacidad de razonamiento temporal sobre video. Lo desarrolla Kiriti-Ray y se publica como un complemento ligero sobre el modelo base de Qwen, no como un modelo independiente: los pesos del adaptador se aplican sobre las proyecciones de atencion del decodificador de lenguaje, mientras que el codificador visual, los embeddings y la cabeza de salida permanecen en BF16.

El problema que aborda es concreto: determinar la direccion del movimiento de un objeto (izquierda/derecha, arriba/abajo, horario/antihorario) en clips de video, una tarea de razonamiento temporal que los VLM genericos resuelven mal. La innovacion consiste en condicionar el adaptador con coordenadas del centroide del objeto en movimiento (prompts de trayectoria) y anadir una cabeza residual que aprende a corregir la prediccion a partir de la geometria de la trayectoria estimada.

Es relevante para investigadores que trabajen en razonamiento temporal y evaluacion de VLM sobre video, ya que demuestra que un adaptador de muy pocos parametros puede llevar la precision en una tarea sintetica controlada del 2,3% al 100%, aunque con transferencia limitada a benchmarks naturales. El repositorio es de 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal Qwen2.5-VL-3B-Instruct, mas cabeza de regresion de trayectoria de 9 parametros |
| Parametros totales | No disponible (el adaptador es de rango 8; el modelo base tiene 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-VL-3B-Instruct) |
| Tipos de cuantizacion | NF4 para el decodificador; almacenamiento empaquetado de 4,5 bits con `--packed`; vision encoder, embeddings y cabeza de salida en BF16 |
| Idiomas soportados | No disponible |
| Licencia | qwen-research (license: other) |
| Formato de pesos | safetensors (adapter_model.safetensors) y JSON (motion_head.json) |

## Arquitectura y entrenamiento

El adaptador LoRA tiene rango 8 y alpha 16, y se aplica unicamente sobre `q_proj` y `v_proj` de las seis ultimas capas del decodificador de lenguaje del modelo base. Se entreno sobre 128 fuentes sinteticas (IDs 1024–1151), con clips en sentido directo e invertido, 2 epocas, semilla 17 y 512 actualizaciones de AdamW con tasa de aprendizaje 0,0002. Los prompts utilizan coordenadas del centroide de primer plano calculadas con mediana temporal (flag `--track`), y la funcion de perdida combina entropia cruzada con separacion de margen por pares (`--objective label-pair`).

La cabeza de trayectoria (`motion_head.json`) contiene 9 parametros (matriz 3x3) ajustados con perdida logistica regularizada L2 (0,0001 * ||W||^2) sobre los margenes congelados del adaptador, usando `[dx, dy, signed_area]` del centroide estimado para los pares ("left", "right"), ("up", "down") y ("counterclockwise", "clockwise"). La propiedad clave es la antisimetria: invertir los fotogramas o intercambiar las opciones niega el residual, y los pares de opciones no soportados reciben residual cero. El decodificador se reconstruye en NF4, lo que reduce el almacenamiento lineal de 5292,2 MiB a 1488,6 MiB con `--packed` y una diferencia maxima de logits de 0,000e+00 frente a la referencia NF4.

## Capacidades

- Razonamiento temporal sobre video: determina la direccion de movimiento de un objeto en clips cortos (izquierda/derecha, arriba/abajo, horario/antihorario).
- Clasificacion de eleccion binaria forzada entre pares de direcciones opuestas.
- Estimacion de trayectoria del centroide de primer plano mediante mediana temporal.
- Correccion geometrica de la prediccion mediante cabeza residual de 9 parametros.
- Inferencia con cuantizacion NF4 y almacenamiento empaquetado de 4,5 bits en el decodificador.
- Capacidades heredadas del modelo base Qwen2.5-VL-3B-Instruct (vision general, texto, codigo): no documentadas especificamente para este adaptador.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion en razonamiento temporal de video: el adaptador sirve como banco de pruebas controlado para medir si un VLM puede inferir direccion de movimiento, con un benchmark sintetico reproducible de 128 pares.
- Analisis de videos de vigilancia: determinar si un objeto se desplaza hacia la izquierda o la derecha en un plano estable, usando la cabeza residual para corregir predicciones ambiguas.
- Control de calidad en videos industriales: verificar el sentido de giro de una pieza o mecanismo (horario/antihorario) en grabaciones con fondo estable.
- Evaluacion comparativa de VLM: el adaptador y su cabeza permiten aislar la contribucion del condicionamiento por trayectoria frente al modelo base en tareas de orden temporal.
- Prototipado de sistemas de descripcion de movimiento: integrar el adaptador en un pipeline que genere respuestas de direccion a partir de clips cortos con una sola eleccion binaria.
- Docencia y divulgacion: demostrar de forma empirica como un adaptador de rango 8 y una cabeza de 9 parametros pueden transformar el comportamiento de un VLM en una tarea acotada.
- Investigacion sobre cuantizacion: el modo `--packed` permite estudiar el impacto de la cuantizacion NF4 en latencia y precision sin degradacion de logits en el decodificador.

## Benchmarks y rendimiento

| Benchmark | v1 Adapter | v2 Track LoRA | v2 Fused (LoRA + Head) | Track Geometry |
|---|---:|---:|---:|---:|
| Synthetic fresh (128 pares, 30000–30127) | 3/128 (2,3%) | 40/128 (31,2%) | 128/128 (100,0%) | 128/128 (100,0%) |
| Static first-frame control (128 pares) | — | 2/128 (1,6%) | 2/128 (1,6%) | — |
| Multi-seed synthetic mean ± SD (17, 23, 31) | — | 31,0% ± 5,9% | 100,0% ± 0,0% | 100,0% ± 0,0% |
| DAVIS-14 displacement (14 pares) | 0/14 | 0/14 | 2/14 (multi-seed 33,3%) | 9/14 |
| VLM4D + TempCompass diagnostic (314 pares) | 20/314 (6,4%) | 31/314 (9,9%) | 56/314 (17,8%) | 81/314 (25,8%) |
| RTime-QA external transfer (390 pares) | 18/390 (4,6%) | 16/390 (4,1%) | — | — |

En Apple MPS (PyTorch 2.13.0, 8 fotogramas, bs=1), la carga con `--packed` reduce el almacenamiento total del modelo de 7162,5 MiB a 3358,9 MiB, con latencia de forward sincronizada de 394,3 ms frente a 102,4 ms de la referencia NF4.

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen2.5-VL-3B en BF16 requiere aproximadamente 6–7 GB; con decodificador NF4 y `--packed` el almacenamiento total baja a unos 3,3 GB en MPS.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16; A100 o H100 para lotes mayores y mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas (RTX 3060/4060 en adelante) con cuantizacion NF4; en BF16 conviene 12 GB o mas.
- Opciones de despliegue: el autor proporciona `predict.py` con soporte `--packed`; compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta documentada para este adaptador.
- Latencia y throughput: 394,3 ms de forward sincronizado con `--packed` frente a 102,4 ms con NF4 de referencia en Apple MPS (8 fotogramas, bs=1); no hay datos para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arrow of Time VLM (este) | Adaptador rango 8 + cabeza 9 parametros sobre 3B | No disponible | Razonamiento temporal de direccion con condicionamiento por trayectoria | qwen-research | Hugging Face, 0 descargas |
| Qwen2.5-VL-3B-Instruct (base) | 3B | No disponible | VLM generalista | qwen-research | Ampliamente disponible |
| Adaptadores LoRA genericos sobre Qwen2.5-VL | Variable | Heredado | Ajuste fino de tareas diversas | Segun autor | Variable |

No se dispone de datos de benchmarks comparativos con otros adaptadores de razonamiento temporal en la informacion proporcionada.

## Limitaciones y advertencias

- El estimador de primer plano asume un unico objeto dominante en movimiento sobre un fondo relativamente estable; el paneo de camara, el ego-movimiento y el desorden multiobjeto pueden invertir el desplazamiento aparente del fondo (45 aciertos frente a 51 invertidos en DAVIS; 13 frente a 13 en Ego4D para el tracker deterministico).
- El ajuste condicionado por coordenadas sobre trayectorias sinteticas no transfiere a leyendas cronologicas en lenguaje natural libre (RTime-QA: 4,1% en NF4 y 7,4% en BF16).
- El rendimiento en benchmarks naturales es bajo: 17,8% en VLM4D + TempCompass con el modelo fusionado, frente al 100% en el conjunto sintetico.
- La licencia qwen-research impone restricciones de uso comercial; es necesario revisar el archivo LICENSE y el Notice del modelo base.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de validacion por parte de la comunidad.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma especificas del adaptador.
- El adaptador solo modifica las seis ultimas capas del decodificador; su efecto esta acotado a la tarea de direccion y no se debe esperar una mejora general del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kiriti-Ray/arrow-of-time-vlm-track
- Repositorio GitHub (codigo, scripts de evaluacion y analisis): https://github.com/Kiriti96-Ray/arrow-of-time-vlm
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
