# katsukiono/PARC2026-OpenVLA-OFT-LoRA

## Resumen

PARC2026-OpenVLA-OFT-LoRA es un conjunto de adaptadores LoRA y cabezas de accion para OpenVLA-OFT 7B, un modelo de vision-lenguaje-accion (VLA) orientado a robotica manipulativa. Lo publica el autor individual katsukiono como parte de su participacion en la Physical AI Robot Challenge 2026 (PARC2026), iniciativa de AIRoA y el laboratorio Matsuo-Iwasawa de la Universidad de Tokio en el marco de un proyecto NEDO. El modelo resuelve tareas de manipulacion en simulacion sobre los benchmarks LIBERO y LIBERO-plus.

El repositorio contiene dos carpetas con adaptadores LoRA de rango 32 y alpha 16 aplicados a las capas lineales del codificador visual y del LLM, junto con una cabeza de accion y un proyector de propriocepcion entrenados de forma conjunta. El modelo base es Sylvest/openvla-7b-oft-finetuned-libero-plus-mixdata, que a su vez parte de OpenVLA-OFT con un backbone Llama 2 7B. Es relevante porque documenta recetas concretas de ajuste fino eficiente en parametros para VLA en robotica y publica resultados de evaluacion detallados en las rondas del certamen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en transformer (OpenVLA-OFT, backbone Llama 2 7B con codificador visual) |
| Parametros totales | No disponible de forma explicita; el modelo base es de 7B y los adaptadores LoRA anaden ~706 MB en safetensors por carpeta |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robotica, no orientado a lenguaje natural) |
| Licencia | other (llama2-and-gemma-terms): Llama 2 Community License y Gemma Terms of Use |
| Formato de pesos | safetensors (adaptador LoRA) y .pt (cabeza de accion y proyector de propriocepcion) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura OpenVLA-OFT: un VLA que combina un codificador visual con un LLM Llama 2 7B y una cabeza de accion que produce comandos motores de forma paralela (OFT, Optimized Fine-Tuning). Sobre esta base se aplican adaptadores LoRA de rango 32 y alpha 16 en todas las capas lineales del codificador visual y del LLM. Cada carpeta incluye ademas una cabeza de accion (`action_head--150000_checkpoint.pt`) y un proyector de propriocepcion (`proprio_projector--150000_checkpoint.pt`) actualizados en el mismo entrenamiento.

El entrenamiento se realizo con AdamW, tasa de aprendizaje constante (1e-4 en la ronda 1 y 5e-5 en la ronda 2), micro-batch 4 con acumulacion de gradiente 16, semilla 0 y sin aumento de datos. La carpeta `r1_t1t2_f5rep_27000` se entreno durante 27.000 pasos sobre 2.646 tareas y 7.046 rollouts exitosos generados con pi_0.5. La carpeta `r2_t2_r2t1sel_18000` se entreno 18.000 pasos sobre 1.343 demostraciones del profesor, de las cuales el 96 % corresponden a variantes del estado inicial del robot, partiendo de los pesos ya fusionados de la ronda 1.

## Capacidades

- Manipulacion robotica en simulacion sobre tareas de LIBERO y LIBERO-plus.
- Generacion de acciones motoras a partir de observaciones visuales y estado de propriocepcion.
- Control de politicas de imitacion entrenadas con rollouts y demostraciones.
- Ajuste fino eficiente en parametros mediante LoRA (rango 32, alpha 16).
- No dispone de capacidades de generacion de texto libre, codigo, matematicas, tool calling ni agentes multi-paso.
- No dispone de modo de razonamiento explicito ni de soporte multimodal de audio.

## Casos de uso

- Evaluacion de politicas VLA en LIBERO-plus: el adaptador permite reproducir los resultados publicados en tareas de manipulacion estandarizadas y comparar variantes de ajuste fino en el mismo entorno simulado.
- Investigacion en ajuste fino con LoRA para robotica: sirve como referencia reproducible de hiperparametros (r 32, alpha 16, AdamW, lr 1e-4 y 5e-5) para adaptar OpenVLA-OFT a nuevos conjuntos de tareas.
- Punto de partida para transferencia a nuevas tareas de manipulacion: la receta de fusion en dos etapas (ronda 1 y ronda 2) muestra como encadenar adaptadores sobre un mismo modelo base.
- Benchmarking interno de infraestructura de simulacion: los resultados publicados (0,557 y 0,471 en ronda 1; 0,604 y 0,475 en ronda 2) permiten validar pipelines de evaluacion y detectar diferencias entre maquinas.
- Estudio de postprocesado de acciones: el autor documenta tecnicas de suavizado tipo GROOVE (mu 0,03, epsilon 0,5) y fijacion de punto final a 8 pasos que mejoran la tasa de exito, utiles como referencia para otros pipelines.
- Reproduccion de experimentos academicos: el repositorio incluye hashes sha256 de todos los ficheros y scripts de fusion, lo que facilita la verificacion de integridad en estudios comparativos.

## Benchmarks y rendimiento

| Presentacion | Pesos | Postprocesado | Evaluacion final |
|---|---|---|---|
| R1 Track 1 | `r1_t1t2_f5rep_27000` | Ninguno | 0,557 |
| R1 Track 2 | `r1_t1t2_f5rep_27000` | Ninguno | 0,471 |
| R2 Track 1 | `r1_t1t2_f5rep_27000` | Suavizado tipo GROOVE (mu 0,03, epsilon 0,5) | 0,604 |
| R2 Track 2 | `r2_t2_r2t1sel_18000` | GROOVE + fijacion de punto final a 8 pasos | 0,475 |

Evaluaciones locales del autor (misma maquina, comparaciones emparejadas):

- `r1_t1t2_f5rep_27000`: 322 sobre 360 episodios (90 tareas x 4 estados iniciales) frente a 268 del modelo base publico. Los checkpoints de 9k, 18k y 36k pasos obtuvieron 301, 304 y 307 respectivamente.
- `r2_t2_r2t1sel_18000`: 218 frente a 194 en 280 episodios de tareas dificiles (27 ganados, 3 perdidos) y 110 frente a 112 en 160 episodios de Track 2.

El autor advierte que, con los mismos pesos, la medicion de 360 episodios oscilo entre 288 y 322 segun la maquina, por lo que las comparaciones solo son validas dentro de la misma maquina.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo base de 7B con adaptadores LoRA, se espera un consumo en el rango de 14-16 GB en precision fp16, aunque el autor no publica cifras.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: el autor proporciona scripts de fusion (`oft/merge_oft.py`) y un servidor de politica (`finals_gvss/policy_server.py`, `finals_gvp1/policy_server.py`). Requiere un fork de transformers con atencion bidireccional (`moojink/transformers-openvla-oft`); la version de PyPI reduce el rendimiento (28 % frente a 71 % en 6 tareas). La implementacion de atencion debe permanecer en SDPA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PARC2026-OpenVLA-OFT-LoRA (este) | Base 7B + LoRA r32 | No disponible | 0,557 / 0,471 / 0,604 / 0,475 en LIBERO-plus | Llama 2 + Gemma Terms | Hugging Face, 0 descargas |
| Sylvest/openvla-7b-oft-finetuned-libero-plus-mixdata | 7B | No disponible | 268/360 en evaluacion local del autor | MIT (segun NOTICE) | Hugging Face |
| Yubisashi-0.8B (mismo autor, Track 3) | 0,8B | No disponible | No disponible | No disponible | Hugging Face |
| pi_0.5 (lerobot/pi05_libero_finetuned_v044) | No disponible | No disponible | Usado como generador de rollouts de entrenamiento | Gemma Terms | Hugging Face |

## Limitaciones y advertencias

- Uso restringido a simulacion LIBERO y LIBERO-plus; no se ha validado en robot real ni en otros simuladores.
- No es utilizable en Track 3 (tareas inversas no entrenadas): ambas rondas obtuvieron 0,000.
- La licencia combina Llama 2 Community License y Gemma Terms of Use, con restricciones de uso comercial y politica de usos prohibidos de Gemma; es necesario revisar ambos textos antes de cualquier despliegue.
- La fusion de adaptadores no es reproducible bit a bit, por lo que las trayectorias de accion pueden diferir de las presentadas.
- El rendimiento depende criticamente del fork de transformers con atencion bidireccional; usar la version de PyPI degrada la tasa de exito de forma severa.
- Los resultados varian entre maquinas (rango 288-322 sobre 360 episodios), lo que limita la comparabilidad de cifras absolutas.
- Riesgo de alucinacion y sesgos: no aplica en el sentido habitual de modelos de lenguaje, pero el modelo puede fallar en tareas fuera de la distribucion de entrenamiento.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que reduce la evidencia externa de validacion.

## Enlaces

- Hugging Face: https://huggingface.co/katsukiono/PARC2026-OpenVLA-OFT-LoRA
- Articulo del autor en Qiita: https://qiita.com/katsuki_ono/items/067641e761c11da76909
- Codigo (entrenamiento, fusion, servidor y postprocesado): https://github.com/Ono-Katsuki/parc2026-finals
- Modelo de Track 3 del mismo autor: https://huggingface.co/katsukiono/Yubisashi-0.8B
- Dataset utilizado: https://huggingface.co/datasets/katsukiono/parc2026-libero-data
- Modelo base: https://huggingface.co/Sylvest/openvla-7b-oft-finetuned-libero-plus-mixdata
