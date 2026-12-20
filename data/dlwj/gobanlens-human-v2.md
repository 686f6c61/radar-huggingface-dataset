# dlwj/gobanlens-human-v2

## Resumen

GobanLens v5 Human-Rank v2 (`b12c192`) es un modelo de red neuronal destilada para el juego del Go (weiqi), desarrollado por el usuario `dlwj`. Su funcion principal es predecir la politica de movimiento (policy) correspondiente a rangos humanos entre 20 kyu y 9 dan, ademas de estimar la tasa de victoria practica y la "agudeza" (sharpness) de las posiciones. No es un modelo de lenguaje, sino un modelo especifico de dominio exportado a ONNX para su uso en el navegador mediante `onnxruntime-web`, asociado al proyecto GobanLens.

El modelo se destila a partir de KataGo HumanSL (`b18c384nbt-humanv0.bin.gz`) y de rollouts de conversion multi-rango sobre tableros de 9x9, 13x13 y 19x19, con aproximadamente 160 000 posiciones unicas. La arquitectura interna no se detalla en la informacion disponible, aunque el sufijo `b12c192` sugiere un backbone de tipo red residual con 12 bloques y 192 canales, coherente con el formato de KataGo.

Su relevancia radica en el despliegue ligero: los artefactos pesan 13,915 MB en FP16 y 7,121 MB en INT8, lo que permite ejecutar analisis de estilo humano en el cliente sin GPU dedicada, algo poco comun en el ecosistema de motores de Go.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (sufijo `b12c192` sugiere backbone residual de 12 bloques y 192 canales, no confirmado) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de tablero de Go, no de texto) |
| Tipos de cuantizacion | FP16 (por defecto) e INT8 (compacto) |
| Idiomas soportados | No disponible (modelo de dominio, no linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX (`human_rank_v2_b12c192_fp16.onnx`, `human_rank_v2_b12c192_int8.onnx`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna mas alla del identificador `b12c192` y del origen en KataGo HumanSL. El modelo se obtiene por destilacion del checkpoint oficial `b18c384nbt-humanv0.bin.gz` de KataGo, combinada con rollouts de conversion multi-rango HumanSL sobre tableros de 9x9, 13x13 y 19x19, cubriendo aproximadamente 160 000 posiciones unicas.

El objetivo de entrenamiento combina la prediccion de politica por rango (de 20 kyu a 9 dan) con cabeceras auxiliares de tasa de victoria practica y riesgo de error (mistake risk). Los artefactos se exportan a ONNX con verificacion de consistencia frente a la referencia: coseno ORT de 1,0 para FP16 y 0,999821 para INT8, lo que indica una degradacion minima por cuantizacion.

## Capacidades

- Prediccion de politica de movimiento (policy) condicionada por rango humano, de 20 kyu a 9 dan.
- Estimacion de tasa de victoria practica (practical winrate) por posicion.
- Estimacion de riesgo de error (mistake risk) y de "agudeza" (sharpness) de la posicion.
- Deteccion de "trampas de kyu" (kyu-trap recall) en posiciones de nivel 12 kyu.
- Evaluacion en tableros de 9x9, 13x13 y 19x19.
- Ejecucion en navegador mediante `onnxruntime-web` (formato ONNX).
- No dispone de generacion de texto, tool calling, agentes, vision ni capacidades multilingues.

## Casos de uso

- Analisis de partidas en el navegador: el modelo ONNX de 7-14 MB puede cargarse en una aplicacion web con `onnxruntime-web` para evaluar posiciones y sugerir movimientos ajustados al rango del jugador, sin backend ni GPU.
- Entrenamiento y estudio para jugadores amateur: al predecir politica por rango (20k-9d), permite mostrar al jugador que movimiento seria razonable para su nivel en lugar del movimiento optimo de un motor fuerte.
- Revision de errores por nivel: la cabecera de mistake risk y la metrica de kyu-trap recall (95,1 % en 263 trampas) sirven para senalar jugadas tipicamente erroneas en rangos bajos.
- Herramientas de coaching automatizado: combinando la tasa de victoria practica (MAE 0,1157) con la politica por rango se pueden generar informes de partida orientados a la mejora del jugador.
- Integracion en clientes de Go ligeros: al pesar menos de 14 MB en FP16, es viable empaquetarlo en aplicaciones de escritorio o moviles para analisis offline.
- Evaluacion comparativa de estilos: la divergencia L1 entre rangos (18k frente a 5d = 0,8840) permite medir cuanto se aleja el estilo de un jugador del esperado para su nivel.
- Filtrado de posiciones en pipelines de datos: el modelo puede etiquetar posiciones por rango plausible y riesgo de error para curar datasets de entrenamiento o estudio.

## Benchmarks y rendimiento

Metricas publicadas en la model card frente a la referencia `b18c384nbt-humanv0` en conjuntos held-out multi-tablero:

| Metrica | Valor |
|---|---|
| Top-1 global | 78,84 % |
| Top-1 en 1d | 77,92 % |
| Top-1 en 5d | 72,08 % |
| Top-3 global | 96,68 % |
| KL | 0,1385 |
| Coseno | 0,9419 |
| Divergencia L1 de rango 18k vs 5d | 0,8840 |
| Recall de kyu-trap en 12k | 95,1 % (263 trampas) |
| MAE de tasa de victoria practica | 0,1157 (r = 0,8591) |
| MAE de mistake risk | 0,2133 (media 18k = 0,1454 vs 5d = 0,1086) |
| Coseno ORT FP16 | 1,0 |
| Coseno ORT INT8 | 0,999821 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, Elo de juego) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en inferencia; los pesos ocupan 13,915 MB (FP16) y 7,121 MB (INT8), por lo que el consumo dominante es el de activaciones y el runtime.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. En GPU, cualquier tarjeta consumer moderna (RTX 3060 o superior) es mas que suficiente.
- Cabe en cualquier GPU consumer e incluso en dispositivos moviles y navegadores.
- Opciones de despliegue: `onnxruntime-web` (objetivo declarado), ONNX Runtime en CPU/GPU, y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GobanLens v5 Human-Rank v2 (`b12c192`) | No disponible (13,9 MB FP16 / 7,1 MB INT8) | No aplica | Top-1 78,84 %, Top-3 96,68 % frente a HumanSL | MIT | Hugging Face, ONNX |
| KataGo HumanSL (`b18c384nbt-humanv0`) | No disponible (checkpoint de referencia, mucho mayor) | No aplica | Referencia de destilacion | No disponible en la informacion | Checkpoint oficial de KataGo |
| KataGo estandar | No disponible | No aplica | No disponible | No disponible en la informacion | Repositorio de KataGo |

La comparativa se limita a la referencia de destilacion, ya que no se han proporcionado datos de otros modelos de politica de Go en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo de dominio especifico para Go; no sirve para tareas de lenguaje, vision ni generacion de texto.
- La arquitectura y el numero de parametros no se detallan, lo que dificulta reproducir el entrenamiento o auditar el modelo.
- El rendimiento se reporta frente a KataGo HumanSL en conjuntos held-out; no hay metricas de fuerza de juego (Elo) ni evaluacion en partidas completas.
- El Top-1 en rangos altos (5d = 72,08 %) es inferior al global (78,84 %), por lo que la precision decae en niveles fuertes.
- La cuantizacion INT8 introduce una degradacion minima (coseno 0,999821), pero conviene validarla en el caso de uso concreto.
- La licencia MIT permite uso comercial, pero el modelo deriva de KataGo HumanSL; conviene revisar las condiciones del checkpoint original de KataGo antes de redistribuir derivados.
- No se especifican sesgos ni limitaciones por idioma porque el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/dlwj/gobanlens-human-v2
- KataGo (proyecto de referencia para HumanSL): no disponible en la informacion proporcionada
- Repositorio de GobanLens: no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
