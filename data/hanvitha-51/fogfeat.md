# Hanvitha-51/fogfeat

## Resumen

FogFeat es un detector y descriptor de puntos clave (keypoints) basado en ALIKED, destilado para mantener su capacidad de deteccion sobre estructura de escena en condiciones de humo y niebla. Lo desarrolla Hanvitha-51 y se publica bajo licencia GPL-3.0 como un `state_dict` de PyTorch. El problema que aborda es concreto: los detectores de features clasicos pierden puntos clave validos cuando la visibilidad se degrada por particulas en suspension, lo que rompe pipelines de SLAM y odometria visual en entornos con humo.

La propuesta tecnica es una destilacion desde un ALIKED preentrenado congelado (profesor) hacia un estudiante inicializado tambien desde ALIKED, usando unicamente fotogramas limpios de siete secuencias de SubT-MRS a los que se anade humo sintetico generado por un modelo volumetrico heterogeneo (VHS). Como los descriptores del estudiante permanecen en el espacio latente de ALIKED, el matcher LightGlue preentrenado para ALIKED se reutiliza sin reentrenar. El resultado reportado es un salto de robustez notable en la secuencia SmokeRoom con humo real.

El modelo no es un LLM ni un modelo generativo: es un componente de vision por computador para localizacion y mapeo visual. Su relevancia esta en entornos de robotica de rescate, inspeccion industrial y navegacion en interiores con incendios o niebla, donde el emparejamiento de features entre frames es el cuello de botella del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector/descriptor de keypoints ALIKED (CNN) destilado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no secuencial) |
| Tipos de cuantizacion | no disponible (solo se publica `state_dict` en FP32) |
| Idiomas soportados | no aplica |
| Licencia | GPL-3.0 |
| Formato de pesos | PyTorch `state_dict` (`last.pt`) |

## Arquitectura y entrenamiento

La arquitectura es la de ALIKED, una red neuronal convolucional para deteccion y descripcion de puntos clave con extraccion de features de bajo nivel y una cabeza de descriptores. FogFeat no modifica la topologia: es un estudiante inicializado desde los pesos preentrenados de ALIKED y entrenado por destilacion contra un ALIKED congelado que actua como profesor sobre el fotograma limpio correspondiente.

El conjunto de entrenamiento son 7.128 fotogramas limpios de siete secuencias de SubT-MRS (Long_Corridor, Multi_Floor, BlockLiDAR, BlockVisual, FlashLight, OutdoorNight, Endofworld), a los que se aplica un modelo volumetrico heterogeneo de humo (VHS) para renderizar humo sintetico. No se usa ningun otro dataset en el entrenamiento. La validacion se hace sobre SubT-MRS SmokeRoom, con humo real y nunca vista en entrenamiento. El objetivo de destilacion mantiene los descriptores dentro del espacio de ALIKED, de modo que LightGlue (ALIKED) funciona sin ajuste fino. Los hiperparametros estan en `args.json` y el log de entrenamiento en `train_log.txt` del repositorio de codigo.

## Capacidades

- Deteccion de puntos clave sobre estructura de escena en imagenes con humo y niebla.
- Descripcion de keypoints en el espacio latente de ALIKED, compatible con LightGlue preentrenado.
- Emparejamiento de features entre frames para odometria visual y SLAM.
- Funcionamiento con el matcher LightGlue (ALIKED) sin reentrenamiento.
- Integracion en el pipeline de `scatterfeat` mediante caches de matches.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- SLAM en entornos de humo: el modelo mantiene puntos clave sobre estructura en interiores con humo real, lo que permite estimar trayectorias donde SuperPoint y ALIKED preentrenados fallan casi por completo.
- Robotica de rescate y busqueda: en escenarios de incendio o subterraneos con particulas, la odometria visual puede seguir operando con el matcher LightGlue sin cambios en el pipeline.
- Inspeccion industrial de espacios confinados: deteccion de features en galerias, tuneles y salas con niebla artificial para reconstruccion 3D y localizacion relativa.
- Navegacion de drones en interiores con baja visibilidad: emparejamiento frame a frame para estimacion de movimiento cuando el GPS no esta disponible.
- Validacion de modelos de humo sintetico: sirve como banco de pruebas para medir si el dominio sintetico (VHS) transfiere a humo real (SmokeRoom).
- Investigacion en destilacion de features: caso de referencia para estudiar si un detector preentrenado puede adaptarse a condiciones adversas preservando su espacio de descriptores y su matcher.
- Post-proceso de datasets de SLAM: generacion de caches de matches verificados para evaluar y depurar secuencias con baja visibilidad.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre SmokeRoom (humo real), comparando el frame k con k+3 y midiendo la proporcion de pares con al menos 30 inliers verificados dentro del humo:

| Detector + LightGlue | s2 | s1 |
|---|---|---|
| SuperPoint (preentrenado) | 0% | 0% |
| ALIKED (preentrenado) | 18% | 21% |
| FogFeat | 77% | 86% |

No se han publicado otros resultados de benchmarks (por ejemplo, en secuencias limpias o en tareas de reconstruccion) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamano del repositorio es de 0,0 GB y no se detalla el numero de parametros. Un detector ALIKED tipico se ejecuta en GPU de gama media, pero no se aporta medicion para este checkpoint.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: previsiblemente si, al ser una CNN de deteccion de keypoints, pero no hay dato confirmado.
- Opciones de despliegue: PyTorch con el repositorio `FOG_GOD_MR` (carpeta `verify_repair/`) y el script `fair_benchmark/tri_matches.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrenamiento | Robustez a humo (SmokeRoom, s2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FogFeat | ALIKED destilado | Limpio + humo sintetico VHS | 77% | GPL-3.0 | Hugging Face (`last.pt`) + codigo en GitHub |
| ALIKED (preentrenado) | Detector/descriptor CNN | Datos genericos | 18% | no disponible en la informacion | Pesos publicos de ALIKED |
| SuperPoint (preentrenado) | Detector/descriptor CNN | Datos genericos | 0% | no disponible en la informacion | Pesos publicos de SuperPoint |

## Limitaciones y advertencias

- Entrenado exclusivamente con humo sintetico sobre siete secuencias de SubT-MRS; la generalizacion a otras camaras, sensores o tipos de particulas (polvo, lluvia, humo denso) no esta documentada.
- Solo se valida en SmokeRoom; no hay resultados en secuencias limpias que confirmen que no degrada el rendimiento fuera de condiciones adversas.
- Depende del matcher LightGlue (ALIKED) y del pipeline `scatterfeat`; no es un modelo autonomo.
- Licencia GPL-3.0: impone obligaciones de copyleft en productos derivados, lo que puede ser incompatible con despliegues comerciales cerrados.
- Riesgo de falsos positivos en texturas repetitivas o superficies sin estructura, comun en detectores de keypoints; no se aportan metricas de precision/recall fuera de los inliers verificados.
- No hay informacion sobre sesgos, alucinacion (no aplica a generacion de texto) ni soporte multilingue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hanvitha-51/fogfeat
- Codigo: https://github.com/ananya12k/FOG_GOD_MR (carpeta `verify_repair/`)
- Script de descarga: `python scripts/download_fogfeat.py` en el repositorio de codigo
- Benchmark de matches: `python fair_benchmark/tri_matches.py --seq <SEQ> --featw=fs_vhs_s0`
