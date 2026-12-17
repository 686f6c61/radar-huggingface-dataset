# Bluexxx/pi05_robosyn_all10_paper_models

## Resumen

PeaceVLA es un conjunto de checkpoints de política vision-language-action (VLA) basados en el modelo π0.5 de Physical Intelligence, publicados por el autor Bluexxx como material de soporte del informe técnico *Time-Aligned Sim-Real Co-Training and Guarded Execution for Dual-Arm Manipulation* para el RoboSynChallenge de NeurIPS 2026. Cada checkpoint es una política π0.5 adaptada mediante fine-tuning con el código OpenPI (JAX) para resolver las diez tareas de manipulación bimanual del reto, sobre las plataformas CobotMagic simulada y PiPER de doble brazo.

El repositorio no contiene un único modelo, sino una colección de aproximadamente 20 exportaciones de inferencia autocontenidas (unos 5 GB cada una, 105,2 GB en total), que documentan el estudio de ablación del informe: desde el modelo preliminar entrenado solo con datos sintéticos hasta el modelo final obtenido promediando uniformemente cuatro semillas entrenadas durante 95 000 pasos con una mezcla del 50 % de datos reales. Es relevante porque publica de forma abierta (Apache-2.0) tanto los pesos como la receta de co-entrenamiento sim-real y el protocolo de ejecución protegida, algo poco habitual en el ámbito de la robótica VLA.

La arquitectura subyacente es la de π0.5, un modelo VLA de tipo transformer que combina un backbone de visión-lenguaje con un experto de acciones; el autor no detalla en la model card el número de parámetros ni la longitud de contexto, que se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π0.5 (backbone vision-lenguaje + experto de acciones); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos exportados en bfloat16; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (el modelo es de robótica, no de texto general) |
| Licencia | Apache-2.0 |
| Formato de pesos | Parámetros en bfloat16 dentro de `params/` (formato OpenPI/JAX), con `assets/` (estadísticas de normalización), `openpi_cache/` (tokenizador) y manifiesto JSON con SHA-256 |

## Arquitectura y entrenamiento

Los checkpoints derivan del modelo base π0.5 publicado con OpenPI y se han fine-tuneado con el código OpenPI en JAX. El entrenamiento se organiza en tres etapas: una etapa 1 con datos exclusivamente sintéticos (hasta 40 000 pasos), una etapa 2 con un 10 % de muestras reales (hasta 75 000 pasos) y una etapa 3 con proporciones variables de datos reales (50 % o 75 %) y compresión temporal 2, extendida en algunos runs hasta 95 000 pasos. El informe estudia la proporción sim-real, el número de episodios reales (480 frente a 600), el uso de dos rondas de datos sintéticos y el número de semillas.

El modelo final (`pi05_all10_c2L_r50all_v2mix2_95k_soup4_87_95000_bf16`) es el promedio uniforme de cuatro semillas entrenadas 95 000 pasos con un 50 % de datos reales (600 episodios) y la segunda ronda de datos sintéticos. Además, el repositorio incluye tres checkpoints de un estudio de ensamblaje de piezas con demostraciones correctivas: continuación de 3 000 pasos con 640 episodios correctivos de un experto en bucle cerrado y, en una variante, 650 episodios adicionales con toma de control del experto desde estados de la política. No se documentan en la información disponible detalles sobre RLHF, DPO ni innovaciones de decodificación.

## Capacidades

- Control de manipulación bimanual en robótica: genera acciones para dos brazos en las diez tareas del RoboSynChallenge.
- Política vision-language-action: procesa observaciones visuales y consignas de tarea para producir comandos motores.
- Evaluación en simulación (CobotMagic) y transferencia a hardware real (plataforma PiPER de doble brazo).
- Ejecución protegida: pensado para usarse junto con la capa de guarda del paquete de evaluación.
- Aprendizaje de demostraciones correctivas y toma de control experto (checkpoints del estudio de ensamblaje de piezas).
- No se documentan capacidades de generación de texto general, tool calling, agentes, matemáticas ni multilingüismo.

## Casos de uso

- Investigación en co-entrenamiento sim-real: los checkpoints permiten reproducir las tablas de ablación del informe (proporción de datos reales, número de episodios, rondas de datos sintéticos) y comparar configuraciones con el mismo protocolo de semillas.
- Manipulación bimanual en simulación: ejecutar las diez tareas del RoboSynChallenge sobre CobotMagic con los 100 seeds fijos de los organizadores para obtener métricas comparables (el modelo final alcanza un 68,4 % de éxito en simulación).
- Transferencia a robot físico con supervisión: desplegar el modelo final en la plataforma PiPER bajo la capa de guarda del paquete de evaluación; en el robot real el éxito fue del 27 % (54 de 200 ensayos), por lo que requiere supervisión.
- Estudio de ensamblaje de piezas: usar los checkpoints con demostraciones correctivas para analizar cómo la toma de control experto mejora la recuperación de errores en tareas de ensamblaje.
- Generación de datos sintéticos: combinar los checkpoints con el dataset `Bluexxx/robosyn_peacevla_sim_demos` para estudiar la ampliación de datos sintéticos en bucle.
- Reproducibilidad de resultados: el manifiesto SHA-256 por carpeta y la exportación autocontenida permiten verificar y cargar cualquier checkpoint con `snapshot_download` y el paquete de evaluación.

## Benchmarks y rendimiento

Resultados de éxito en simulación publicados por el autor (protocolo preliminar, diez tareas, 100 seeds fijos por tarea, RTX 5090):

| Checkpoint | Configuración | Éxito en simulación |
|---|---|---|
| `pi05_all10_sim_f7_40000_bf16` | 40k pasos, solo sintético | 56,3 % oficial (48,8 de puntuación); 66,4 % en evaluación propia |
| `pi05_all10_c2L_r50_85000_bf16` | etapa 3, 50 % real, 480 episodios | 63,8 % |
| `pi05_all10_c2L_r75_85000_bf16` | etapa 3, 75 % real, 480 episodios | 58,6 % |
| `..._r50all_...` (3 semillas) | 50 % real, 600 episodios | 60,2 % de media |
| `..._r50all_v2mix2_...` (3 semillas) | + segunda ronda sintética | 65,3 % de media |
| `..._r50all_v2mix2_95k_...` (4 semillas) | hasta 95k pasos | 67,2 % de media |
| `..._95k_soup4_...` (modelo final) | promedio de 4 semillas | 68,4 % en simulación; 54 de 200 ensayos en robot (27 %) |

## Requisitos de hardware

- Cada exportación ocupa unos 5 GB en bfloat16; el repositorio completo suma 105,2 GB.
- El autor realizó las evaluaciones en una RTX 5090, lo que indica que la inferencia cabe en una GPU de consumo de gama alta (VRAM exacta no disponible).
- No se especifican requisitos para GPUs de datacenter (A100, H100) ni latencias o throughput.
- Despliegue: paquete de evaluación de OpenPI (JAX) sobre las carpetas exportadas; no se documentan opciones como vLLM, llama.cpp u Ollama para este modelo.
- Para entrenamiento o fine-tuning se requiere infraestructura adicional no detallada en la información disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PeaceVLA (π0.5 fine-tuned) | VLA robótica | no disponible | no disponible | Apache-2.0 | Hugging Face (Bluexxx/pi05_robosyn_all10_paper_models) |
| π0.5 base (OpenPI) | VLA robótica | no disponible | no disponible | según OpenPI (no disponible en la información) | GitHub Physical-Intelligence/openpi |
| Otros VLA de manipulación bimanual | VLA robótica | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks de modelos comparables para una comparación cuantitativa.

## Limitaciones y advertencias

- Los resultados de simulación se seleccionaron sobre los mismos seeds que se reportan, por lo que pueden estar sesgados al alza.
- En el robot físico el modelo final solo logró un 27 % de éxito (54 de 200 ensayos); no debe ejecutarse en hardware sin la capa de guarda del paquete de evaluación y sin supervisión.
- Los checkpoints están restringidos a las diez tareas del RoboSynChallenge sobre CobotMagic simulado y la plataforma PiPER; no se documenta generalización a otras tareas o robots.
- Los términos de los organizadores del RoboSynChallenge siguen aplicándose a los datos de entrenamiento, además de la licencia Apache-2.0.
- No se incluye estado del optimizador, solo parámetros de inferencia en bfloat16.
- No se documentan sesgos, riesgo de alucinación ni cobertura idiomática (no aplica a un modelo de robótica, pero no hay datos).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/Bluexxx/pi05_robosyn_all10_paper_models
- Modelo final: https://huggingface.co/Bluexxx/pi05_robosyn_all10 (revisión `4a3d4288be3c81dfbc42369a574789509d5762d6`)
- Dataset de demostraciones sintéticas: https://huggingface.co/datasets/Bluexxx/robosyn_peacevla_sim_demos
- Código, receta de entrenamiento y paquete de evaluación: https://github.com/peacelwh/robosyn_team_submission
- OpenPI (modelo base π0.5): https://github.com/Physical-Intelligence/openpi
