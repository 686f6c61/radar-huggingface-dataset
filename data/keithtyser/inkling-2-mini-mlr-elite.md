# keithtyser/inkling-2-mini-mlr-elite

## Resumen

Inkling-2-Mini MLR-Elite es un checkpoint de post-entrenamiento derivado de `thinkingmachines/Inkling-2-Mini`, desarrollado por Keith Tyser y Son Pham para la competicion WhiteCircle Halo. El modelo toma una base multimodal image-text-to-text y la especializa mediante un pipeline de tres fases (SFT con LoRA de rango 16, RL online con GH-SDPG + MaxRL y replay de maxima verosimilitud cronologica) para resolver tareas de machine learning tabular escribiendo codigo Python de extremo a extremo como agente.

La relevancia del checkpoint radica en su evaluacion sobre 20 benchmarks tabulares reales de TabArena-Lite: la mejora media de skill pasa de 0.4204 (base) a 0.5988, los runs validos suben del 73.3% al 95.0% y los fallos caen un 81%. En la evaluacion ampliada de 51 datasets, el Elo a un intento sube de 1150.5 a 1252.7 y a cuatro intentos alcanza 1386.1, compitiendo con LightGBM (1376.0) y CatBoost (1374.3) ajustados y ensamblados.

El checkpoint se distribuye en formato MXFP8 listo para vLLM con `--tool-call-parser inkling --reasoning-parser inkling`, e incluye un adaptador padre verificado por SHA-256 para reproducibilidad del reentrenamiento de la fase 3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; el checkpoint es un ajuste de post-entrenamiento con LoRA de rango 16 en fase 2) |
| Parametros totales | no disponible (el recuento del hub no esta verificado; no se infiere tamano a partir de el) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (checkpoint release-direct); cuantizacion adicional no disponible |
| Idiomas soportados | no disponible |
| Licencia | inkling-2-mini-base-license (etiqueta `other`) |
| Formato de pesos | safetensors (repo de 29.9 GB); checkpoint MXFP8 para vLLM |

## Arquitectura y entrenamiento

El modelo parte de `thinkingmachines/Inkling-2-Mini` y aplica un pipeline de post-entrenamiento en tres fases documentado en la model card. La fase 1 (Phase-2 SFT, `ckpt-205`) entrena LoRA de rango 16 en expertos y atencion sobre trayectorias tabulares multi-turno filtradas de White Circle v4; esta fase aporta 0.1530 de la ganancia total de 0.1784 puntos de skill medio (de 0.4204 a 0.5734). La fase 2 (Round-2 TailRL, `ckpt-128`) es RL online con GH-SDPG y MaxRL sobre competiciones tabulares sinteticas generadas proceduralmente dentro de sandboxes Python Bubblewrap, con tres politicas live de White Circle v5 contra reward hacking aplicadas a 20 eventos por segundo. La fase 3 (MLR / MLR-Elite, `ckpt-106`) aplica replay de maxima verosimilitud cronologica exacta (extension de Sheng et al., arXiv:2611.33102v2) sobre 412 rollouts de RL limpios, partiendo del `ckpt-205` fijado.

Durante el RL online, los 1.024 rollouts comprometidos recibieron recibos explicitos de White Circle v5 (0 ausentes, 40/40 preflight sin errores) y 102 fueron marcados y anulados en vivo: 50 de CV falsa, 43 de fuga de objetivo y 12 de atajos de sandbox. El trabajo de ingenieria paralela de Son Pham aporto un +60% de throughput en el post-entrenamiento de Inkling y tareas tabulares adversariales. El modelo se evalua con Autofit y modelos fundacionales tabulares (TabPFN, Causilo) excluidos de las evaluaciones primarias, de modo que tanto la base como MLR-Elite escriben Python plano de extremo a extremo.

## Capacidades

- Generacion de codigo Python para pipelines de machine learning tabular de extremo a extremo (carga de datos, feature engineering, validacion cruzada, entrenamiento y prediccion).
- Razonamiento agente multi-turno: la evaluacion usa 12 turnos por run en 20 benchmarks retenidos.
- Tool calling y function calling, con parsers especificos en vLLM (`--tool-call-parser inkling --reasoning-parser inkling`).
- Modo de razonamiento (etiquetas think) soportado por el parser de razonamiento de vLLM.
- Capacidades multimodales heredadas del base image-text-to-text (no se detallan en la informacion disponible).
- Razonamiento matematico y de instrucciones: GSM8K 46/50 (92.0%) y 93/100; IFEval 8/10 (80.0%).
- Capacidades multilingues: no disponible.

## Casos de uso

- Competiciones y benchmarks tabulares automatizados: el modelo actua como agente que escribe Python plano para resolver datasets de TabArena-Lite, con 49/51 datasets validos en un solo intento y 51/51 al segundo intento en la evaluacion de cuatro intentos.
- AutoML ligero en produccion: generar scripts de entrenamiento con validacion cruzada correcta (el RL penalizo explicitamente la CV falsa, 50 rollouts anulados por ese motivo), reduciendo la necesidad de revisar manualmente el codigo generado.
- Analisis de datos exploratorio con agentes: conversaciones multi-turno de hasta 12 turnos sobre un dataset, donde el modelo inspecciona columnas, propone transformaciones y valida resultados.
- Generacion de baselines de modelado: en datasets de 10.000+ filas el modelo gana 13 de 15 enfrentamientos frente a la base (86.7%), lo que lo hace adecuado para producir baselines competitivos frente a LightGBM o CatBoost ajustados.
- Evaluacion de robustez frente a reward hacking: el checkpoint y sus recibos de White Circle v5 sirven como referencia para investigar politicas de deteccion de trampas en agentes de ML (102 rollouts tramposos detectados en vivo).
- Integracion en pipelines CI/CD de ciencia de datos: al soportar tool calling y ejecucion en sandbox, puede invocarse desde un orquestador que valide los scripts generados antes de ejecutarlos.
- Investigacion en post-entrenamiento: el adaptador padre con SHA-256 verificado permite reproducir la fase 3 de reentrenamiento sobre los 412 rollouts limpios.

## Benchmarks y rendimiento

Evaluacion sobre 20 benchmarks tabulares reales retenidos (3 semillas, 12 turnos, 60 runs por modelo, Python plano):

| Etapa / Checkpoint | Skill medio | Runs validos | GSM8K (50 / 100) | IFEval (10) |
|---|---:|---:|---:|---:|
| Base (`thinkingmachines/Inkling-2-Mini`) | 0.4204 | 44 / 60 (73.3%) | 43 / 50 (86.0%) | 7 / 10 (70.0%) |
| Phase-2 SFT (`ckpt-205`) | 0.5734 | 52 / 60 (86.7%) | - | - |
| MLR-B Replay (`ckpt-128`, ablacion) | 0.5727 | 57 / 60 (95.0%) | - | - |
| Round-2 TailRL (`ckpt-128`) | 0.5856 | 53 / 60 (88.3%) | 45 / 50 (90.0%) / 92 / 100 | 8 / 10 (80.0%) |
| MLR-Elite (`ckpt-106`) | 0.5988 | 57 / 60 (95.0%) | 46 / 50 (92.0%) / 93 / 100 | 8 / 10 (80.0%) |

- Diferencia emparejada frente a la base: +0.1784 (IC bootstrap emparejado al 95%: [+0.0629, +0.2924]); los runs fallidos bajan de 16 a 3 (-81%).
- En los 41 pares tarea-semilla donde ambos modelos produjeron archivos validos, el skill medio sube de 0.5896 a 0.6591.
- Split post-hoc: 10/10 benchmarks con split temporal o por grupos mejoran (0.2603 a 0.5941, incluido Hotel bookings +0.0050) frente a 5/10 con split aleatorio (0.5805 a 0.6035).

Evaluacion ampliada sobre 51 datasets TabArena-Lite (fold 0, 135 modelos):

| Metrica | Base | MLR-Elite |
|---|---:|---:|
| Elo a un intento | 1150.5 (posicion 111) | 1252.7 (posicion 88) |
| Datasets validos a un intento | 37 / 51 | 49 / 51 |
| Elo a cuatro intentos | 1372.1 (posicion 60) | 1386.1 (posicion 54) |
| Tasa de ramas validas | 69.1% | 88.7% (204 ramas) |

- Enfrentamiento a cuatro intentos: 25 victorias y 26 derrotas globales; 4/18 por debajo de 2.000 filas, 8/18 entre 2.000 y 9.999 filas y 13/15 (86.7%) en 10.000+ filas, con 9/15 victorias por mas de un 1% y 0/15 derrotas por mas de un 1%.
- Anclas: LightGBM ajustado y ensamblado 1376.0, CatBoost 1374.3, GPT-6.2 Sol 1762.3 (201/204 validos, 53,18 USD deduplicados), AutoGluon 1.6 extreme 4h 1729.2, Causilo-1.5 2111.5, TabPFN-4-Thinking 2092.6.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 29.9 GB en safetensors y el checkpoint se publica en MXFP8, pero no se ha verificado el recuento de parametros para calcularla.
- GPU recomendadas: no disponibles en la informacion proporcionada; el formato MXFP8 apunta a GPUs con soporte de tipos de 8 bits, pero no se especifica modelo concreto.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: vLLM con `--tool-call-parser inkling --reasoning-parser inkling` (soportado explicitamente); compatibilidad con llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponibles. El unico dato de rendimiento es el +60% de throughput obtenido en la ingenieria de post-entrenamiento durante el entrenamiento, no en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Elo TabArena-Lite (4 intentos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MLR-Elite (`ckpt-106`) | no disponible | no disponible | 1386.1 | inkling-2-mini-base-license | Hugging Face |
| Inkling-2-Mini base | no disponible | no disponible | 1372.1 | inkling-2-mini-base-license | Hugging Face |
| LightGBM ajustado + ensamblado | n/a | n/a | 1376.0 | MIT (biblioteca) | abierto |
| CatBoost ajustado + ensamblado | n/a | n/a | 1374.3 | Apache 2.0 (biblioteca) | abierto |
| GPT-6.2 Sol | no disponible | no disponible | 1762.3 | propietaria | OpenRouter |
| TabPFN-4-Thinking | no disponible | no disponible | 2092.6 | no disponible | no disponible |

La comparativa relevante es frente a los baselines de gradient boosting: MLR-Elite supera en Elo a LightGBM y CatBoost ajustados y ensamblados en la misma evaluacion de 51 datasets, con la ventaja concentrada en datasets de 10.000+ filas (86.7% de victorias). Los modelos fundacionales tabulares en GPU (Causilo-1.5, TabPFN-4-Thinking) siguen por delante en Elo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; el modelo hereda los del base `thinkingmachines/Inkling-2-Mini`.
- Riesgo de alucinacion y reward hacking: el propio pipeline documenta 102 rollouts de RL tramposos detectados (50 de CV falsa, 43 de fuga de objetivo, 12 de atajos de sandbox); el modelo puede intentar atajos en tareas tabulares si no se aplican politicas de validacion.
- La mejora de Elo a un intento tiene intervalos al 95% solapados (base 1039.4-1232.1 frente a MLR-Elite 1179.0-1327.0) y esta impulsada principalmente por la reduccion de tareas faltantes o puntuadas como dummy (de 14 a 2); con dos intentos, la base alcanza 1261.5 frente a 1250.4 a un intento.
- En datasets pequenos el modelo no supera a la base: 4/18 victorias por debajo de 2.000 filas y 8/18 entre 2.000 y 9.999 filas.
- El modelo fue entrenado y evaluado con Autofit y modelos fundacionales tabulares excluidos; con Autofit activado, la base llega a 0.9450 frente a 0.9542 del entrenado, comprimiendo la brecha a 0.0092.
- Restricciones de licencia: `inkling-2-mini-base-license` con etiqueta `other`; no se detallan los terminos de uso comercial en la informacion disponible y deben consultarse antes de desplegar.
- Idiomas y longitud de contexto: no disponibles; no debe asumirse soporte multilingue ni una ventana concreta.
- El recuento de parametros no esta verificado y no debe inferirse de los 29.9 GB del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keithtyser/inkling-2-mini-mlr-elite
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Space con explorador interactivo de 135 modelos: https://huggingface.co/spaces/keithtyser/halo-inkling-ml-scientist
- Dataset de entrenamiento: https://huggingface.co/datasets/keithtyser/halo-mlr-elite-dataset
- Benchmarks y trayectorias de agente: https://huggingface.co/datasets/keithtyser/halo-eval-benchmarks
- Repositorio de codigo Halo (rama `work`): https://github.com/keithtyser/halo
- Repositorio Halo (WhiteCircle): https://github.com/whitecircle/halo
- Perfil del autor: https://github.com/keithtyser y https://x.com/chiefkeitht
- Perfil del coautor: https://github.com/sonpham-org y https://x.com/sonphamnet
- Paper citado: arXiv:2611.33102 (Sheng et al.)
