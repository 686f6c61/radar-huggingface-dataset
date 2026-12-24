# Bluexxx/pi05_robosyn_all10_paper_models

## Resumen

PeaceVLA es una coleccion de checkpoints derivados de π0.5 (OpenPI) que sirven de respaldo a las tablas de resultados y ablaciones del informe tecnico de PeaceVLA para el RoboSynChallenge de NeurIPS 2026, titulado "Time-Aligned Sim-Real Co-Training and Guarded Execution for Dual-Arm Manipulation". Cada checkpoint es una politica de vision-lenguaje-accion (VLA) para las diez tareas de manipulacion con doble brazo del reto, ajustada sobre el checkpoint base de π0.5 con el codigo JAX de OpenPI. Los autores del informe son Wenhao Li, Yurong Liu, Kai Kang, Yilong Yin y Liqiang Nie.

El repositorio agrupa 18 exportaciones de inferencia (unos 5 GB cada una, 105,2 GB en total) que cubren el modelo preliminar entrenado solo con datos sinteticos, un modelo de etapa 2, estudios de proporcion real/sintetico, cuatro semillas extendidas a 95k pasos con promedio uniforme de pesos, y tres checkpoints del estudio de ensamblaje con demostraciones correctivas. El modelo final promedia los cuatro pesos de 95k pasos y obtiene un 68,4 % de exito en simulacion y 54 de 200 ensayos en el robot fisico (27 %).

Su relevancia actual es metodologica: documenta con trazabilidad de SHA-256 como el co-entrenamiento tiempo-alineado de datos simulados y reales mejora el exito en el reto, y subraya la brecha sim-real (68,4 % frente al 27 %) que obliga a emplear una capa de ejecucion protegida ("guard layer") antes de llevar estas politicas al hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica vision-language-action (VLA) π0.5, exportada con el codigo JAX de OpenPI |
| Parametros totales | No disponible (parametros en bfloat16; cerca de 5 GB por checkpoint) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los checkpoints se distribuyen en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Parametros JAX en bfloat16 dentro de `params/`, con `assets/`, `openpi_cache/` y `robosyn_export_manifest.json`; no se incluye estado del optimizador |

## Arquitectura y entrenamiento

El modelo base es π0.5, una politica vision-language-action de OpenPI entrenada para control roboto de doble brazo. Los checkpoints publicados en este repositorio se han ajustado partiendo del modelo base de π0.5 con el codigo JAX de OpenPI, usando los datos de las diez tareas del RoboSynChallenge y datos sinteticos generados por los autores (publicados en `Bluexxx/robosyn_peacevla_sim_demos`). El proceso de entrenamiento se organiza en etapas: etapa 1 de 30k pasos solo con datos sinteticos, una rama adicional de 10k pasos que da el modelo preliminar (`sim_f7_40000`), etapa 2 de 75k pasos con un 10 % de muestras reales y etapa 3 de ajuste posterior con mezclas que llevan la proporcion real al 50 % y al 75 %.

La innovacion tecnica descrita es la alineacion temporal entre simulacion y datos reales ("time-aligned sim-real co-training"), acompanada de una ejecucion protegida mediante una capa de guarda en el paquete de evaluacion. El informe estudia el efecto de la proporcion de datos reales (63,8 % con 50 % y 480 episodios reales frente a 58,6 % con 75 %), el efecto de anadir una segunda ronda de datos sinteticos (media de 65,3 % con tres semillas), la extension del esquema de entrenamiento a 95k pasos (media de 67,2 % en cuatro semillas) y el promedio uniforme de pesos (68,4 % final). Tambien documenta un estudio de ensamblaje con 640 episodios correctivos de un experto en bucle cerrado y 650 episodios adicionales con toma de control del experto desde estados de la politica.

## Capacidades

- Control roboto de vision-lenguaje-accion para manipulacion con doble brazo en las diez tareas del RoboSynChallenge.
- Generacion de acciones a partir de observaciones visuales y de la tarea en la plataforma CobotMagic simulada y en la plataforma PiPER de doble brazo de la ronda final.
- Co-entrenamiento con datos simulados y reales: los checkpoints cubren mezclas desde 0 % hasta 75 % de muestras reales.
- Parametrizacion alternativa de control mediante compresion temporal 2 (`c2L`).
- Estudios de robustez con multiples semillas (tres o cuatro por configuracion) y fusion de pesos por promedio uniforme (`soup2`, `soup4`).
- Soporte de evaluacion reproducible: manifiesto con SHA-256 por fichero, estadisticas de normalizacion y tokenizador en caché.
- Integracion con el ecosistema openpi y con el paquete de evaluacion propio del proyecto.
- No hay informacion disponible sobre capacidades de generacion de texto libre, tool calling, razonamiento multi-paso en lenguaje, multimodalidad de audio o soporte multilingue.

## Casos de uso

- Reproduccion del informe tecnico: cargar `pi05_all10_c2L_r50all_v2mix2_95k_soup4_87_95000_bf16` con el paquete de evaluacion y ejecutar las diez tareas con las 100 semillas fijas de los organizadores para replicar el 68,4 % de exito en simulacion.
- Ablacion de datos reales frente a sinteticos: comparar `r50_85000`, `r75_85000` y `r50all` con la misma configuracion de entorno para aislar el efecto de la proporcion real, valido porque todos parten del modelo de etapa 2 `mix_c2L_75000`.
- Estudio de incertidumbre por semilla: entrenar o evaluar con las cuatro semillas de 95k y usar `soup4` como referencia para medir varianza de la politica en un conjunto de tareas y semillas.
- Ensamblaje de piezas con aprendizaje por demostracion correctiva: usar `sim_c1corr_42999` y `sim_c2corrdag_42999` con `tools/corrective_demos` para evaluar el impacto de 640 episodios correctivos y de 650 episodios de toma de control del experto.
- Validacion de la capa de guarda antes de hardware: desplegar el modelo en la plataforma PiPER de doble brazo con la capa de ejecucion protegida del paquete de evaluacion y comprobar la tasa de exito del 27 % con supervision.
- Pipeline de extraccion selectiva en entornos con poco ancho de banda: descargar un unico export de 5 GB con `snapshot_download` y `allow_patterns`, y verificar su integridad contra el manifiesto SHA-256 antes de lanzar la evaluacion.
- Benchmark de referencia para nuevos metodos VLA de doble brazo: usar los diez checkpoints de la resistencia como linea base reproducible frente a nuevas arquitecturas o esquemas de co-entrenamiento.

## Benchmarks y rendimiento

Resultados de exito en simulacion reportados por los autores (diez tareas, 100 semillas fijas por tarea, ejecutados en una RTX 5090; los pasos se cuentan desde el inicio de la etapa 1):

| Checkpoint o configuracion | Entrenamiento | Exito en simulacion |
|---|---|---|
| `pi05_all10_sim_f7_40000_bf16` | Solo sintetico, 40k pasos | 56,3 % oficial (puntuacion 48,8); 66,4 % en evaluacion propia |
| `pi05_all10_c2L_r50_85000_bf16` | Etapa 3, 50 % real, 480 episodios | 63,8 % |
| `pi05_all10_c2L_r75_85000_bf16` | Etapa 3, 75 % real, 480 episodios | 58,6 % |
| `pi05_all10_c2L_r50all_*` (tres semillas) | 50 % real, 600 episodios, sintetico ronda 1 | 60,2 % de media |
| `pi05_all10_c2L_r50all_v2mix2_*` (tres semillas) | Como arriba, sintetico ronda 2 | 65,3 % de media |
| `pi05_all10_c2L_r50all_v2mix2_95k_*` (cuatro semillas) | Esquema extendido a 95k pasos | 67,2 % de media |
| `pi05_all10_c2L_r50all_v2mix2_95k_soup4_87_95000_bf16` | Promedio uniforme de las cuatro semillas de 95k | 68,4 % en simulacion; 54 de 200 ensayos en robot (27 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: cada export ocupa unos 5 GB en disco con parametros en bfloat16; la carga completa en memoria requiere al menos esa cantidad mas el margen para activaciones y procesamiento de imagenes (valor exacto no disponible).
- GPU de evaluacion reportada: una RTX 5090 para las evaluaciones de simulacion de los autores.
- Compatibilidad con GPU de consumo: el tamano de cada checkpoint (cerca de 5 GB en bfloat16) es compatible con GPU de consumo de 16 GB o superiores; no se documentan ejecuciones en hardware inferior.
- Opciones de despliegue: no se menciona vLLM, llama.cpp, Ollama ni TGI. La via oficial es el stack JAX de OpenPI con el paquete de evaluacion del proyecto y la descarga mediante `huggingface_hub.snapshot_download`.
- Latencia y throughput: no disponibles. Las evaluaciones se realizan en bucle cerrado con 100 semillas fijas por tarea y 200 ensayos en robot, sin cifras de tiempo por accion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PeaceVLA (`pi05_robosyn_all10_paper_models`) | No disponible (export de unos 5 GB en bf16) | No disponible | 68,4 % en simulacion y 27 % en robot (54/200 ensayos) | Apache-2.0 | Hugging Face, repo de 105,2 GB |
| `Bluexxx/pi05_robosyn_all10` (envio final, revision `4a3d428`) | No disponible | No disponible | Identico a `soup4_87_95000` | Apache-2.0 | Hugging Face |
| π0.5 base (OpenPI) | No disponible | No disponible | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | GitHub de Physical Intelligence y OpenPI |

No se dispone de datos de parametros, contexto ni benchmarks de otros modelos VLA de doble brazo en la informacion proporcionada, por lo que la comparativa se limita a las variantes del propio proyecto.

## Limitaciones y advertencias

- Brecha sim-real marcada: el modelo final logra el 68,4 % en simulacion pero solo el 27 % de exito en el robot fisico (54 de 200 ensayos). No debe ejecutarse en hardware sin la capa de guarda del paquete de evaluacion y sin supervision.
- Seleccion de semillas: los resultados de simulacion se seleccionaron sobre las mismas semillas que se reportan, lo que introduce sesgo de seleccion en las cifras publicadas.
- Alcance restringido: los checkpoints solo estan pensados para las diez tareas del RoboSynChallenge en CobotMagic simulado y en la plataforma PiPER de doble brazo de la ronda final; no hay evidencia de generalizacion fuera de ese dominio.
- Licencia y terminos de datos: los pesos son Apache-2.0, pero derivan del modelo base π0.5 de OpenPI y se entrenaron con datos de los organizadores del reto, cuyos terminos siguen aplicando.
- Sin estado del optimizador: los exports no incluyen estado del optimizador, por lo que no permiten reanudar el entrenamiento tal cual.
- Idiomas, sesgos y riesgo de alucinacion: no disponibles en la informacion proporcionada.
- Incompatibilidad con runtimes de inferencia genericos: el formato de parametros JAX de OpenPI no es directamente consumible por vLLM, llama.cpp o TGI.
- Volumen del repositorio: 105,2 GB; conviene descargar exports individuales por patron de fichero en lugar del repositorio completo.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/Bluexxx/pi05_robosyn_all10_paper_models
- Modelo final del envio: https://huggingface.co/Bluexxx/pi05_robosyn_all10 (revision `4a3d4288be3c81dfbc42369a574789509d5762d6`)
- Demostraciones sinteticas: https://huggingface.co/datasets/Bluexxx/robosyn_peacevla_sim_demos
- Codigo, receta de entrenamiento y paquete de evaluacion: https://github.com/peacelwh/robosyn_team_submission
- OpenPI: https://github.com/Physical-Intelligence/openpi
