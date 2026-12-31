# chleba/Breadory2.0-4B

## Resumen

Breadory2.0-4B (v2.1) es un modelo de generacion de texto de 4.116.202.816 parametros (~4,12B) denso basado en el modelo NVIDIA Nemotron-Labs Dory2.0-4B-BF16, publicado por el usuario chleba en Hugging Face. Se trata de un ajuste fino con estrategia de post-entrenamiento 100% on-policy sobre los pesos base sin modificar, orientado a razonamiento en dominios frontera, abstencion y generacion creativa de codigo web y 3D.

La arquitectura es un transformer con bucles (looped transformer): 14 capas de entrada, 24 capas recurrentes que se aplican k veces (k = 1, 2 o 4) y 14 capas de salida, lo que da entre 52 y 124 capas virtuales segun la profundidad de bucle. El autor lo etiqueta con las tecnologias MoJEPA v5, Step-PRM y DPO contrastivo, ademas de un motor de inferencia propio, BreadGin, escrito en Rust con CUDA.

Es relevante por su enfoque de escalado por profundidad en tiempo de inferencia: el mismo modelo puede ejecutarse a distinta profundidad de bucle (k) segun el presupuesto de latencia. La licencia es OpenMDW 1.1, un marco permisivo de modelos abiertos, y el modelo esta declarado unicamente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer): 14 capas de entrada + 24 recurrentes x k (k = 1..4) + 14 de salida (52-124 capas virtuales) |
| Parametros totales | 4.116.202.816 (~4,12B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor menciona soporte GGUF v3 en BreadGin, sin detallar variantes) |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW 1.1 (other); enlace: https://openmdw.ai/license/1-1/ |
| Formato de pesos | safetensors BF16 en 2 shards (7,7 GiB), mas adaptador PEFT rsLoRA de 76,0 MB |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16` como base sin tocar y reutiliza sus 24 capas recurrentes aplicandolas k veces. El repositorio principal contiene pesos BF16 fusionados de 2 shards (70/70 objetivos `attn_mlp` fusionados de forma exacta bit a bit) que funcionan directamente con `transformers` sin plugins de runtime personalizados. Existe ademas un adaptador rsLoRA companion (`chleba/Breadory2.0-4B-lora`) de 76,0 MB.

El post-entrenamiento combina MoJEPA v5 (8 Focus Masters) del autor, un Step-PRM B1, DPO contrastivo de tipo winner-vs-spiral y RFT sobre bucles de profundidad mixta (k ∈ {1, 2, 4}). Para evitar inestabilidad en profundidades altas se aplico un amortiguamiento de la tasa de aprendizaje en capas recurrentes (L14..L37) de 0,5x. Segun el autor, el entrenamiento fue 100% on-policy, sin destilacion de maestros externos, y se declara KL k4/k2 = 0,964x con Step-0 KL = 0,000000 en todos los valores de k. La model card menciona etiquetas think y un modo de razonamiento con etiquetas think, aunque no detalla el presupuesto de tokens de razonamiento ni la longitud de contexto.

## Capacidades

- Generacion de texto y razonamiento de dominio amplio (la model card cita 13 dominios en un canario de razonamiento y 7 dominios en evaluacion generalista).
- Razonamiento con etiquetas think y comportamiento de abstencion reforzado (91,7% en el dominio `of_abstention` del OpenFrontier Mini-Eval, frente a 75,0% de la base).
- Generacion de codigo y scripts de CLI y SWE (dominio `of_swe_cli` con 20,8% frente a 16,7%).
- Generacion creativa de codigo web y escenas 3D en un unico fichero (HTML, SVG, Three.js): 4/6 en `web_creative_html` frente a 0/6 de la base.
- Escalado por profundidad de bucle: el usuario elige k = 1, 2 o 4 en tiempo de inferencia segun latencia frente a calidad.
- Idiomas: solo ingles declarado.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes: no disponible en la informacion (solo se citan tareas de SWE/CLI evaluadas de forma programatica).
- Vision y audio: no disponibles.

## Casos de uso

- Razonamiento en el borde con presupuesto variable de latencia: desplegar el modelo con k=1 (52 capas virtuales, 551,8 tok/s con 4xDP1) para consultas rapidas y subir a k=4 (124 capas, 253,8 tok/s) en peticiones que exijan mayor profundidad, sin cambiar de modelo ni de servidor.
- Atencion al cliente en ingles con control de abstencion: la mejora verificada en `of_low_refusal` (100,0% frente a 91,7%) y `of_abstention` (91,7% frente a 75,0%) hace al modelo adecuado para flujos donde responder "no lo se" es preferible a inventar.
- Generacion de prototipos de interfaz y escenas 3D: el modelo genera HTML/SVG/Three.js autocontenidos en 6144 tokens (4.537 caracteres de codigo de media frente a 0 en la base), util para prototipado interno de dashboards y visualizaciones.
- Asistencia en scripts de linea de comandos y mantenimiento de repositorios: el dominio `of_swe_cli` mejora de 16,7% a 20,8% reduciendo de 3.563 a 2.975 los tokens medios por tarea, lo que abarata el coste por peticion en pipelines de CI.
- Exploracion de arquitecturas de bucle en investigacion: al ser pesos BF16 estandar que cargan en `transformers`, sirve como base reproducible para estudiar el efecto de k en calidad y latencia sin infraestructura propietaria.
- Evaluacion comparativa de tecnicas de post-entrenamiento sin profesor: al ser 100% on-policy sobre una base publica congelada, es un caso de referencia para replicar pipelines DPO/PRM en modelos de 4B.
- Despliegue en servidores con una sola GPU de 16-24 GB: el checkpoint BF16 de 7,7 GiB cabe en memoria de GPU de consumo alta y se puede servir con el motor BreadGin con grafos CUDA y S==1.

## Benchmarks y rendimiento

Datos publicados por el autor, todos sobre pesos BF16 fusionados y evaluadores programaticos deterministas sin juez LLM:

| Benchmark | Base Dory2.0-4B-BF16 | Breadory2.0-4B | Diferencia |
|---|---|---|---|
| Frontier Reasoning Canary (n=100, 13 dominios, k=2) | 25,0% (67% espirales) | 35,0% (38% espirales) | +10,0% (+40% relativo) |
| Held-Out OpenFrontier Mini-Eval (n=120, 7 dominios no vistos, k=2) | 21,67% | 25,00% | +3,33% (6W/2L/112T) |
| Creative 3D & Interactive Web (Three Nicefy, n=14, k=2) | 0,0% | 28,6% | +28,6% |
| Matilda-24 Stratified Check (n=72, 24 benchmarks, k=2) | 58,33% (12,3 min) | 58,33% (9,4 min) | +0,00% (24% mas rapido) |
| Dry Test L-2, k=1 (52 capas) | 20,0% | 36,7% | +16,7% |
| Dry Test L-2, k=2 (76 capas) | 26,7% | 33,3% | +6,7% |
| Dry Test L-2, k=4 (124 capas) | 36,7% | 40,0% | +3,3% |

Desglose por dominio del OpenFrontier Mini-Eval (n=120): `of_abstention` 91,7% (base 75,0%), `of_low_refusal` 100,0% (base 91,7%), `of_swe_cli` 20,8% (base 16,7%), y los cuatro dominios `of_cyber`, `of_kernel`, `of_math` y `of_science` agregados en 2,8% tanto en base como en el ajustado. Tokens medios por tarea: 3.407 en base frente a 3.044 en el modelo ajustado (-11%). No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Los pesos BF16 ocupan 7,7 GiB en 2 shards; con overhead de activaciones y KV cache se necesita previsiblemente una GPU de 16 GB o superior, dato no confirmado por el autor.
- GPU recomendadas: no disponible. El motor BreadGin declara compilacion CUDA `sm_80` (compatible con A100 y GPUs Ampere en adelante).
- Cabe en GPU de consumo: no disponible de forma explicita; el checkpoint BF16 de 7,7 GiB es compatible con GPUs de consumo con 16 GB o mas, aunque no se han publicado pruebas.
- Opciones de despliegue: motor nativo BreadGin (Rust + CUDA, soporte de safetensors de Dory 2.0 y GGUF v3, `num_loops` dinamico por peticion, dashboard y atlas 3D), y carga estandar con `transformers`; no se menciona soporte de vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: con BreadGin sobre SM80, S==1 y grafos CUDA, 140,5 tok/s (1 GPU) y 551,8 tok/s (4xDP1) en k=1; 101,1 y 398,7 tok/s en k=2; 64,1 y 253,8 tok/s en k=4. En la Matilda-24 el modelo ajustado completo la evaluacion en 9,4 min frente a 12,3 min de la base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|
| Breadory2.0-4B | 4,12B densos | No disponible | OpenMDW 1.1 | Frontier Canary 35,0%; OpenFrontier 25,00%; Three Nicefy 28,6% | Hugging Face (checkpoint BF16 + adaptador rsLoRA) |
| NVIDIA Nemotron-Labs Dory2.0-4B-BF16 | 4,12B densos (misma base) | No disponible | No disponible en la informacion | Frontier Canary 25,0%; OpenFrontier 21,67%; Three Nicefy 0,0% | Hugging Face (base usada) |

No se dispone de datos de otros modelos comparables de 4B en la informacion proporcionada; la unica comparacion con numeros verificables es con la base Nemotron-Labs Dory2.0-4B.

## Limitaciones y advertencias

- El modelo solo declara ingles; no hay datos sobre otros idiomas ni sobre su calidad fuera del ingles.
- Las mejoras en los dominios tecnicos de ciber, kernel, matematicas y ciencia son nulas (2,8% en ambos modelos en el conjunto agregado de 72 tareas): el ajuste no aporta capacidades nuevas en estos ambitos.
- Los resultados de benchmark provienen del propio autor, con evaluadores programaticos propios y sin juez LLM; conviene replicarlos de forma independiente antes de tomar decisiones de produccion.
- El numero de descargas registrado es 0 y el de likes 1 en el momento de la consulta, lo que implica una validacion comunitaria practicamente inexistente.
- La etiqueta `license: other` combinada con `license_name: openmdw-1.1` exige revisar los terminos de OpenMDW 1.1 antes de uso comercial; la model card no aclara obligaciones de atribucion ni restricciones de redistribucion.
- La longitud de contexto no esta publicada, por lo que no se debe asumir ventanas largas en integraciones productivas.
- El modo de razonamiento con etiquetas think puede consumir el presupuesto de generacion: en la evaluacion creativa, la base truncaba 14/14 respuestas dentro de esas etiquetas con 6144 tokens, y el riesgo persiste si se reduce `max_tokens`.
- El motor recomendado, BreadGin, es un proyecto del propio autor con compilacion CUDA `sm_80`; el soporte para otras arquitecturas de GPU o para servidores estandar (vLLM, TGI) no esta documentado.
- Riesgo de alucinacion: no se han publicado mediciones especificas, pero el modelo es de 4B y esta orientado a razonamiento multi-pasos, donde el riesgo de cadenas plausibles pero incorrectas es relevante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chleba/Breadory2.0-4B
- Adaptador rsLoRA: https://huggingface.co/chleba/Breadory2.0-4B-lora
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Motor de inferencia BreadGin: https://github.com/Chleba/breadgin
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Badge del autor en la model card: ./breadory_banner.png (ruta relativa del repositorio)
