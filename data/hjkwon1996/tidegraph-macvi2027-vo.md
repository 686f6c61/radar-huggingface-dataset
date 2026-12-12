# hjkwon1996/TideGraph-MaCVi2027-VO

## Resumen

TideGraph-MaCVi2027-VO es un paquete de artefactos de investigacion publicado por el equipo UW-IPL (University of Washington) para la entrada numero 19406 del desafio MaCVi 2027 de odometria visual maritima. No se trata de un modelo generativo de lenguaje, sino de un conjunto de checkpoints y pesos de cuatro modelos de vision por computador (VGGT-Omega 1B, Pi3X, DPVO y un regresor de velocidad propio) mas artefactos derivados que permiten reproducir la estimacion de trayectorias y velocidad de una embarcacion a partir de video.

El sistema combina modelos de estimacion de profundidad y pose (VGGT-Omega, Pi3X), odometria visual densa (DPVO) y un regresor de velocidad basado en HistGradientBoosting entrenado exclusivamente sobre los 68 clips oficiales del split TRAIN. El resultado reportado es un error del 10.83% en la metrica del challenge, y el repositorio incluye evidencia de reproduccion sobre las 20 trayectorias del conjunto TEST.

El repositorio ocupa 10 GB y se distribuye bajo licencias especificas por componente, todas ellas restringidas a uso no comercial de investigacion. Es relevante ahora porque documenta de forma inusualmente transparente el proceso de verificacion (hashes SHA-256, CRC, reproduccion en entorno limpio) de una entrada de competicion, algo poco habitual en artefactos de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multi-modelo: VGGT-Omega 1B (estimacion de pose/profundidad), Pi3X, DPVO (odometria visual densa), regresor HistGradientBoosting (scikit-learn 1.7.2) |
| Parametros totales | VGGT-Omega: 1B; resto de componentes: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa video, no texto) |
| Tipos de cuantizacion | no disponible (pesos publicados sin cuantizar) |
| Idiomas soportados | en (metadatos); la tarea es vision, no lenguaje |
| Licencia | Especifica por componente: VGGT-Omega FAIR Noncommercial Research License; Pi3X CC BY-NC 4.0; DPVO MIT; regresor de velocidad sujeto a terminos del dataset LOOKOUT CC BY-NC 4.0 |
| Formato de pesos | ZIP con checkpoints (VGGT-Omega, Pi3X, DPVO); `flow_speed_v3.pkl` (pickle de scikit-learn) |
| Tamano del repositorio | 10.0 GB |
| Tarea | Odometria visual maritima (estimacion de trayectoria y velocidad) |

## Arquitectura y entrenamiento

El sistema es un pipeline de inferencia compuesto por cuatro modelos acoplados. VGGT-Omega 1B se emplea como estimador de pose y profundidad, ejecutandose a resolucion de entrada 416 (reproduccion) y tambien a 512. Pi3X y DPVO aportan estimaciones complementarias de odometria visual densa. Sobre las senales derivadas, el equipo entrena un regresor de velocidad (`flow_speed_v3`) basado en HistGradientBoosting y ajustado unicamente sobre los 68 clips oficiales del split TRAIN, con registro de entrenamiento TRAIN68.

La innovacion metodologica principal no reside en una arquitectura nueva, sino en el rigor de verificacion: el bundle de checkpoints se reconstruyo con validacion CRC y hashes SHA-256 contra los pesos originales fijados del proyecto, y se documenta una reproduccion completa de las 20 trayectorias del conjunto TEST con cobertura temporal del 100%, sin leer predicciones archivadas ni referencias de navegacion. La deriva de autoconsistencia entre predicciones se situa en 0.005156% de media y 0.081205% de maximo (unidades arbitrarias de trayectoria), y una segunda ejecucion independiente en otro entorno Python arrojo 0.004841% de media y 0.081418% de maximo. Estos valores son comparaciones de reproduccion, no una nueva puntuacion oficial.

## Capacidades

- Estimacion de trayectoria (odometria visual) a partir de video maritimo.
- Estimacion de velocidad mediante regresor sobre senales derivadas del pipeline.
- Estimacion de rotaciones por ventana (Omega-window) y senales de rumbo (heading).
- Procesamiento de video multi-frame con cobertura temporal completa (100% en las 20 trayectorias TEST).
- Reproduccion determinista aproximada: replay de estimaciones archivadas reproduce exactamente el JSON de la entrada; la ejecucion fresca en GPU no es identica byte a byte.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues: es un sistema de vision puro.
- No dispone de modo thinking ni de capacidades de audio.

## Casos de uso

- Navegacion maritima autonoma: estimar la trayectoria de una embarcacion a partir de video de camara, usando DPVO y VGGT-Omega para odometria visual en entornos sin GPS.
- Investigacion en odometria visual: servir como linea base reproducible para el challenge MaCVi 2027, con evidencia de verificacion y pesos fijados.
- Auditoria de entradas de competicion: el repositorio documenta hashes, CRC y reproduccion limpia, utilizable como plantilla para verificar resultados de otros equipos.
- Estimacion de velocidad en video maritimo: el regresor `flow_speed_v3` permite inferir velocidad a partir de senales de flujo optico sin sensores adicionales.
- Reconstruccion de trayectorias en grabaciones existentes: aplicar el pipeline a video archivado para recuperar movimiento de embarcacion cuando no hay telemetria.
- Desarrollo de sistemas de percepcion para vehiculos de superficie no tripulados (USV): integracion de los checkpoints en pipelines propios mediante `scripts/setup_raw_assets.py` y `--checkpoint-zip`.
- Evaluacion comparativa de modelos de odometria: usar los cuatro componentes como referencia frente a alternativas en tareas de VO maritima.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Error en el challenge MaCVi 2027 (entrada 19406) | 10.83% |
| Cobertura temporal en TEST (20 trayectorias) | 100% |
| Deriva de autoconsistencia (ejecucion 1) | 0.005156% media / 0.081205% maximo |
| Deriva de autoconsistencia (ejecucion 2, entorno independiente) | 0.004841% media / 0.081418% maximo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que el sistema no es un modelo de lenguaje. Las cifras anteriores son las unicas reportadas y corresponden a la metrica del challenge y a comparaciones de reproduccion, no a puntuaciones oficiales nuevas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el componente mayor es VGGT-Omega 1B, que requiere GPU con memoria suficiente para inferencia a resolucion 416/512 (se recomienda al menos 16-24 GB).
- GPU recomendadas: no especificadas por el autor; por el tamano del modelo principal, se sugiere A100, H100 o RTX 4090.
- Cabe en GPU de consumo: probablemente en RTX 4090 y modelos con 24 GB o mas, aunque no confirmado por el autor.
- Opciones de despliegue: ejecucion via el repositorio de codigo (`RAW_REPRODUCTION.md`, `raw_run.py`, `scripts/setup_raw_assets.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles. Se documenta que el pipeline completo recorre 180 etapas sobre 20 clips en una ejecucion, sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TideGraph-MaCVi2027-VO | Pipeline VO maritima (VGGT-Omega + Pi3X + DPVO + regresor) | VGGT-Omega 1B; resto no disponible | no aplica | Por componente, solo investigacion no comercial | Hugging Face + GitHub |
| DPVO (Princeton) | Odometria visual densa | no disponible | no aplica | MIT | GitHub |
| VGGT-Omega (FAIR) | Estimacion de pose/profundidad | 1B | no aplica | FAIR Noncommercial Research License | Hugging Face (gated) |
| Pi3X | Estimacion de geometria | no disponible | no aplica | CC BY-NC 4.0 (pesos) / BSD (codigo) | Hugging Face |

La comparativa directa con otros sistemas de odometria visual maritima no esta disponible en la informacion proporcionada. Los tres componentes listados son, de hecho, partes integrantes de este pipeline.

## Limitaciones y advertencias

- Licencia restrictiva: uso exclusivamente de investigacion no comercial. No existe licencia MIT/Apache global; cada componente tiene sus propios terminos (VGGT-Omega FAIR Noncommercial, Pi3X CC BY-NC 4.0, DPVO MIT).
- El bundle publicado cubre solo cuatro pesos; el pipeline completo requiere descargar adicionalmente R3, DA3 metric, VGGT-1B, AnyCalib, CoTracker3 y Mask2Former mediante `scripts/setup_raw_assets.py`.
- La reproduccion en GPU no es byte-identica: existe deriva de prediccion a prediccion (hasta 0.081% maximo), por lo que los resultados pueden variar entre ejecuciones.
- El valor de 10.83% corresponde a la entrada oficial reportada; las cifras de reproduccion no constituyen una nueva puntuacion del hidden TEST.
- El ZIP companion original no pudo abrirse; el bundle publicado es una reconstruccion validada por el autor, no el artefacto original.
- No incluye videos originales, trayectorias de referencia, tokens de acceso ni credenciales.
- Los metadatos del dataset y artefactos derivados conservan los terminos LOOKOUT CC BY-NC 4.0.
- El sistema esta disenado para video maritimo; su comportamiento fuera de ese dominio no esta documentado.
- Riesgo de sobreajuste al split TRAIN en el regresor de velocidad (68 clips), no cuantificado por el autor.
- No es un modelo de lenguaje: no debe evaluarse con metricas tipo MMLU ni usarse para tareas de texto.

## Enlaces

- Hugging Face: https://huggingface.co/hjkwon1996/TideGraph-MaCVi2027-VO
- Repositorio de codigo: https://github.com/heejaeee/TideGraph-MaCVi2027-VO
- Metodo: https://github.com/heejaeee/TideGraph-MaCVi2027-VO/blob/main/METHOD.md
- Reproduccion raw: https://github.com/heejaeee/TideGraph-MaCVi2027-VO/blob/main/RAW_REPRODUCTION.md
- Evidencia raw (20 trayectorias): https://github.com/heejaeee/TideGraph-MaCVi2027-VO/blob/main/evidence/raw_video_all20.json
- Evidencia raw independiente: https://github.com/heejaeee/TideGraph-MaCVi2027-VO/blob/main/evidence/independent_raw_all20.json
- Terminos de licencia del bundle: https://huggingface.co/hjkwon1996/TideGraph-MaCVi2027-VO/blob/main/checkpoints/README.txt
- VGGT-Omega: https://huggingface.co/facebook/VGGT-Omega
- Pi3X: https://huggingface.co/yyfz233/Pi3X
- DPVO: https://github.com/princeton-vl/DPVO
