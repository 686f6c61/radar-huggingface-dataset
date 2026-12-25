# internlm/Sage-SciPerception

## Resumen

Sage-SciPerception es una familia de proyectores multimodales desarrollada por InternLM (grupo 书生 / Shanghai AI Laboratory) que conecta representaciones cientificas con el espacio de entrada de modelos de lenguaje, permitiendo analisis en lenguaje natural y respuestas cientificas estructuradas sobre datos que no son texto. La version publicada es la v0.4.0, que agrupa 33 modalidades de representacion, 50 benchmarks, 31 checkpoints de proyector y 6 codificadores lectores cientificos empaquetados. No es un modelo de lenguaje en si, sino un conjunto de pesos que se acoplan a un LLM (la model card referencia compatibilidad con glm-5.3-flash, entre otros) para dotarlo de percepcion cientifica.

El problema que resuelve es la brecha entre los formatos nativos de la ciencia (estructuras cristalinas CIF, espectros IR/Raman/UV-Vis, secuencias de proteinas y ARN, senales de sensores, imagenes de microscopia y histopatologia, series temporales, datos de neuroimagen fMRI, espectrometria de masas, etc.) y los LLM, que solo operan sobre tokens de texto. En lugar de entrenar un modelo gigante especifico por dominio, el proyecto entrena proyectores ligeros que traducen cada representacion a tokens comprensibles por el LLM, lo que reduce coste y permite reutilizar el mismo backbone linguistico para decenas de tareas.

Su relevancia actual radica en dos factores: la amplitud de cobertura (33 modalidades en una sola release, frente a modelos especializados que cubren una o dos) y su licencia Apache 2.0 con pesos safetensors publicados, lo que facilita su evaluacion e integracion en pipelines cientificos de investigacion sin restricciones comerciales. El modelo se describe en el informe tecnico Sage S2.1 Flash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyectores multimodales (encoder-readout) acoplados a modelos de lenguaje; la arquitectura exacta de los proyectores no se detalla en la informacion disponible |
| Parametros totales | No disponible (el repo ocupa 1,8 GB y contiene 31 checkpoints; no se especifica el numero de parametros por proyector) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (depende del modelo de lenguaje subyacente compatible) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se describen formatos GGUF/INT8/INT4) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (archivos projector.safetensors + config.json por checkpoint) |

## Arquitectura y entrenamiento

Sage-SciPerception se estructura como un conjunto de proyectores, uno por combinacion deModalidad y tarea, mas un conjunto de codificadores y readouts cientificos. Cada proyector mapea la salida de un codificador de dominio (para estructuras cristalinas, espectros, secuencias, imagenes, senales, etc.) al espacio de embeddings del modelo de lenguaje, de forma que el LLM puede razonar sobre la representacion cientifica como si fueran tokens. El repositorio organiza los checkpoints por ruta `projectors/<modelo-llm>/<modalidad>/<tarea>`, lo que refleja un diseno modular: el mismo codificador cientifico puede reintegrarse con distintos LLM cambiando solo el proyector.

El proyecto cubre 33 modalidades de representacion, incluyendo estructura cristalina (CIF), espectros moleculares (IR, Raman, UV-Vis, NMR), espectrometria de masas, secuencias de proteinas, single-cell, epigenomica, microscopia electronica, histopatologia, video de celulas vivas, imagen medica 3D, fMRI, astronomia, bioacustica, observacion de la Tierra, clima y meteorologia, sensores vestibles, dinamica de fluidos/PDE, quimica de catalisis y moleculas 3D. Cada checkpoint incluye un `config.json` que declara el modelo de lenguaje y la representacion de entrada compatibles.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO, decodificacion especulativa) no estan disponibles en la informacion proporcionada. La model card referencia un dataset de entrenamiento publico (`internlm/Sage-SciPerception-Training`) y un informe tecnico (Sage S2.1 Flash Technical Report) donde presumiblemente se describe el procedimiento, pero no se reproduce aqui.

## Capacidades

- Prediccion de propiedades de materiales: energia de formacion a partir de estructuras cristalinas CIF (benchmark JARVIS-DFT).
- Identificacion de sitios de interfaz proteina-proteina a nivel de residuo (benchmark MPBind, F1 de 61,12 %).
- Identificacion de estructura molecular a partir de espectros combinados IR, Raman y UV-Vis.
- Analisis de secuencias de proteinas y ARN, incluyendo refinamiento iterativo de interfaces guiado por feedback experimental.
- Clasificacion de senales de sensores vestibles, series temporales, bioacustica y astrosenales.
- Analisis de imagenescientificas: microscopia electronica, histopatologia, imagen medica 3D, fMRI de neuroimagen y video de celulas vivas.
- Analisis de datos de spectroscopia: NMR, espectrometria de masas, catalisis.
- Modelado de PDE y dinamica de fluidos, clima y meteorologia, observacion de la Tierra.
- Salida en lenguaje natural y en forma de respuestas cientificas estructuradas.
- Soporte multilingue limitado a ingles y chino.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Prediccion de propiedades de materiales en descubrimiento de catalizadores: alimentar estructuras CIF de candidatos a un LLM acoplado con el proyector de JARVIS-DFT para estimar energia de formacion y filtrar librerias antes de sintesis via DFT.
- Analisis automatico de espectros de laboratorio: introducir espectros IR, Raman y UV-Vis de una muestra desconocida y obtener una hipotesis de estructura molecular y un informe razonado para el quimico.
- Anotacion de sitios de interfaz en estudios de interacciones proteina-proteina: dada una secuencia, predecir posiciones de contacto con F1 de 61,12 % para priorizar mutaciones en estudios de union.
- Revision asistida de histopatologia y microscopia electronica: el proyector de imagen permite al LLM resumir hallazgos morfologicos y estructurar informes preliminares para patologos.
- Analisis de senales de sensores vestibles y bioacustica: clasificar series temporales de wearables o grabaciones de fauna en campanas de monitorizacion con salida textual estructurada y trazabilidad.
- Modelado climatico y observacion de la Tierra: integrar campos de fluidos/PDE, datos meteorologicos y de teledeteccion para generar descripciones cuantitativas y resumenes de anomalias.
- Analisis de neuroimagen fMRI y video de celulas vivas: generar descripciones textuales de patrones de activacion o de dinamica celular para apoyar la anotacion en estudios longitudinales.
- Investigacion en astronomia y astrociencias: procesar senales y datos astronomicos para clasificacion y analisis exploratorio en pipelines de investigacion.
- Soporte a la educacion cientifica y prototipado rapido: conectar un LLM a traves de los proyectores permite construir demos interactivas sobre datos cientificos reales sin entrenar modelos por dominio.

## Benchmarks y rendimiento

Resultados publicados en la model card para los proyectores con metrica reportada (modelo de lenguaje asociado: glm-5.3-flash):

| Benchmark / tarea | Metrica | Resultado |
|---|---|---|
| JARVIS-DFT (energia de formacion, estructura CIF) | MAD/MAE | 15,03 |
| MPBind (sitios de interfaz PPI, secuencia de proteina) | F1 por proteina (%) | 61,12 |
| QM9S (identificacion de estructura molecular a partir de espectros) | No disponible en el extracto | No disponible |

El resto de los 50 benchmarks del proyecto no aparecen con resultados en la informacion proporcionada. No se han publicado en el material disponible tablas comparativas con otros modelos.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma directa. El repositorio completo ocupa 1,8 GB e incluye 31 checkpoints de proyector; cada proyector individual es ligero, pero la VRAM total depende del LLM subyacente (glm-5.3-flash u otros compatibles) y del codificador cientifico cargado.
- GPU recomendadas: no se especifican. Como orientacion general, los proyectores y codificadores caben en GPUs de consumo (por ejemplo, RTX 4090 o superiores) para evaluaciones individuales; el LLM acoplado determina la VRAM principal.
- Caben en GPU de consumo: si, para los componentes del repositorio (1,8 GB en total); la inferencia completa depende del LLM servido.
- Opciones de despliegue: la model card apunta a una guia de inferencia y CLI en la documentacion y a un framework en GitHub (`github.com/InternLM/Sage-SciPerception`), pero no se enumeran servidores concretos (vLLM, TGI, llama.cpp, Ollama) en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sage-SciPerception v0.4.0 | Proyectores cientificos multimodales | No disponible (31 checkpoints, 1,8 GB) | Depende del LLM | Apache 2.0 | Hugging Face + GitHub + docs |
| Sage S2.1 Flash | LLM base (referencia) | No disponible | No disponible | No disponible | Pagina del proyecto y paper |
| Modelos especializados (una modalidad) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de modelos comparables concretos en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura linguistica limitada a ingles y chino; no se declara soporte para castellano u otros idiomas.
- Cada proyector esta atado a un modelo de lenguaje compatible concreto (por ejemplo, glm-5.3-flash); usar un LLM distinto requiere reentrenamiento o verificar compatibilidad en `config.json`.
- Riesgo de alucinacion inherente al LLM acoplado: las salidas textuales pueden no reflejar fielmente la senal cientifica subyacente; se recomienda validar numericamente.
- Los resultados publicados son escasos (dos benchmarks con metrica en el extracto disponible) y no permiten evaluar robustez fuera de las tareas reportadas.
- Ausencia de documentacion en el material disponible sobre cuantizacion, contexto maximo y soporte de tool calling; conviene revisar la documentacion oficial antes de llevar a produccion.
- Licencia Apache 2.0 permite uso comercial, pero los modelos y datasets de terceros que se enchufen al framework pueden tener sus propias restricciones.
- El proyecto se declara en expansion continua (v0.4.0, 33 modalidades, 31 proyectores); cambios de version pueden alterar rutas y compatibilidades.

## Enlaces

- Hugging Face (repositorio de pesos): https://huggingface.co/internlm/Sage-SciPerception
- Datos de entrenamiento: https://huggingface.co/datasets/internlm/Sage-SciPerception-Training
- GitHub: https://github.com/InternLM/Sage-SciPerception
- Release v0.4.0: https://github.com/InternLM/Sage-SciPerception/releases/tag/v0.4.0
- Documentacion: https://internlm.github.io/Sage-SciPerception/
- Pagina del proyecto Sage-S2.1-Flash: https://internlm.github.io/Sage-S2.1-Flash/
- Paper (arXiv 2611.21072): https://huggingface.co/papers/2611.21072
