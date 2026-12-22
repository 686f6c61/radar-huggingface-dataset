# internlm/Sage-SciPerception

## Resumen

Sage-SciPerception (书生·元征) es un conjunto de proyectores multimodales desarrollados por InternLM que conectan representaciones cientificas con el espacio de entrada de modelos de lenguaje. No es un modelo de lenguaje en si, sino una coleccion de checkpoints que traducen senales cientificas —estructuras cristalinas en formato CIF, espectros (IR, Raman, UV-Vis), secuencias de proteinas y RNA, y bioseriales como ECG— a tokens que un LLM puede procesar en lenguaje natural.

El repositorio acompana al informe tecnico Sage S2.1 Flash (arXiv:2611.21072) y se publica bajo licencia Apache 2.0 con soporte para ingles y chino. Cada proyector esta indexado por modalidad, tarea y version del modelo de lenguaje compatible (en los ejemplos publicados, glm-5.3-flash), lo que permite acoplar percepcion cientifica a distintos backbones sin reentrenar el LLM.

Su relevancia actual radica en que cubre tareas de percepcion cientifica que los LLM estandar no pueden abordar directamente (prediccion de energia de formacion, identificacion de estructura molecular a partir de espectros, clasificacion de ECG, etiquetado de sitios de interfaz proteina-proteina), con metricas publicadas por checkpoint y un framework de inferencia documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyectores multimodales sobre LLM backbone (no disponible la arquitectura interna del proyector) |
| Parametros totales | No disponible (repo de 1.1 GB en total, repartido entre multiples proyectores) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

Sage-SciPerception se estructura como una familia de proyectores entrenados que mapean representaciones cientificas al espacio de entrada de un modelo de lenguaje. Cada checkpoint incluye un `config.json` que registra el modelo de lenguaje compatible y la representacion de entrada esperada. Los proyectores se organizan por modalidad (CIF, protein-seq, spectra, ECG), tarea (JARVIS-DFT, MPBind, QM9S, SciTS PHU01) y version del LLM backbone (glm-5.3-flash en los ejemplos publicados).

El entrenamiento se apoya en el dataset publicado en `internlm/Sage-SciPerception-Training`. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifica la innovacion tecnica concreta del proyector (tipo de capa, dimension de proyeccion, mecanismo de alineamiento). El proyecto se presenta como un framework en expansion continua de modalidades, tareas y versiones de LLM compatibles.

## Capacidades

- Percepcion de estructuras cristalinas en formato CIF para prediccion de propiedades materiales (energia de formacion).
- Identificacion de estructura molecular a partir de espectros combinados (IR, Raman, UV-Vis).
- Etiquetado de sitios de interfaz proteina-proteina a nivel de residuo.
- Clasificacion de bioseriales tipo ECG.
- Refinamiento iterativo de interfaces de RNA guiado por feedback experimental.
- Analisis en lenguaje natural de entradas cientificas proyectadas al espacio del LLM.
- Generacion de respuestas cientificas estructuradas.
- Soporte multilingue en ingles y chino.
- Integracion con modelos de lenguaje mediante checkpoints versionados por backbone.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito.

## Casos de uso

- Prediccion de energia de formacion de materiales: dado un CIF cristalino, el proyector lo mapea al espacio del LLM y este devuelve una estimacion de energia de formacion (MAD/MAE de 15.03 en JARVIS-DFT), util para cribado temprano de candidatos en discovery de materiales.
- Identificacion de moleculas a partir de espectros: combinando IR, Raman y UV-Vis, el proyector QM9S permite al LLM proponer la estructura molecular (Acc@1 de 49.75%), aplicable en laboratorios de quimica analitica que necesitan interpretar espectros sin un especialista humano.
- Anotacion de sitios de interfaz proteina-proteina: sobre secuencias de proteinas, el proyector MPBind marca residuos de interfaz (F1 por proteina de 61.12%), util en pipelines de biologia estructural para priorizar mutaciones o diseno de anticuerpos.
- Clasificacion de ECG en entornos clinicos o de investigacion: el proyector SciTS PHU01 procesa bioseriales ECG y devuelve clasificacion (Macro-F1 de 71.53%), aprovechable en sistemas de triaje o analisis retrospectivo de cohortes.
- Diseno iterativo de interfaces de RNA: el ejemplo de refinamiento de RNA muestra un bucle donde el LLM propone revisiones de diseno guiadas por feedback experimental, adecuado para laboratorios de biologia sintetica que iteran constructos.
- Asistente cientifico conversacional: integrando varios proyectores en un mismo LLM backbone, un investigador puede subir un CIF, un espectro y una secuencia en la misma conversacion y obtener analisis cruzado en lenguaje natural.
- Documentacion y explicabilidad cientifica: al mapear senales cientificas al espacio del LLM, el modelo puede generar explicaciones textuales de predicciones, util para informes regulatorios o articulos cientificos asistidos.

## Benchmarks y rendimiento

| Benchmark / tarea | Metrica | Resultado | Proyector |
|---|---|---:|---|
| JARVIS-DFT (energia de formacion) | MAD/MAE | 15.03 | glm-5.3-flash / cif / jarvis |
| MPBind (sitios de interfaz PPI) | F1 por proteina (%) | 61.12 | glm-5.3-flash / protein-seq / mpbind |
| QM9S (identificacion de estructura molecular) | Acc@1 (%) | 49.75 | glm-5.3-flash / spectra / qm9s |
| SciTS PHU01 (clasificacion ECG) | Macro-F1 (%) | 71.53 | glm-5.3-flash / ecg / phu01 |

No se han publicado en la informacion disponible resultados comparativos frente a modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo completo ocupa 1.1 GB, por lo que cada proyector individual deberia ser ligero, pero la VRAM total dependera del LLM backbone al que se acople (glm-5.3-flash u otros).
- GPU recomendadas: no disponible; dependera del backbone LLM seleccionado. Para el proyector en si, cualquier GPU consumer moderna deberia ser suficiente.
- Cabe en GPU consumer: previsiblemente si para el proyector aislado; el backbone LLM determinara el requisito real.
- Opciones de despliegue: el proyecto publica guia de inferencia y CLI en su documentacion; no se especifican integraciones concretas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sage-SciPerception | Proyectores cientificos multimodales | No disponible | No disponible | Apache 2.0 | Hugging Face (internlm) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de modelos directamente comparables en la misma categoria (proyectores cientificos multimodales para LLM).

## Limitaciones y advertencias

- No es un modelo autonomo: requiere un LLM backbone compatible (los checkpoints publicados apuntan a glm-5.3-flash) y el `config.json` de cada proyector debe respetarse.
- Las metricas publicadas son por tarea y por proyector; no hay evaluacion agregada ni comparativa frente a baselines externos en la informacion disponible.
- Acc@1 de 49.75% en QM9S indica que la identificacion de estructura molecular a partir de espectros aun tiene margen de mejora y no es fiable como sustituto de analisis humano en contextos criticos.
- Macro-F1 de 71.53% en clasificacion ECG: no apta para uso clinico sin validacion adicional y supervision profesional.
- Solo se declaran idiomas ingles y chino; el comportamiento en castellano no esta documentado.
- No se detallan sesgos conocidos ni tasas de alucinacion del LLM backbone asociado.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del LLM backbone al que se acople el proyector pueden imponer restricciones adicionales.
- El proyecto se describe como en expansion continua; la API, los checkpoints y las versiones de LLM compatibles pueden cambiar.
- No se documenta soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/internlm/Sage-SciPerception
- Dataset de entrenamiento: https://huggingface.co/datasets/internlm/Sage-SciPerception-Training
- Documentacion: https://internlm.github.io/Sage-SciPerception/
- Pagina del proyecto Sage S2.1 Flash: https://internlm.github.io/Sage-S2.1-Flash/
- GitHub: https://github.com/InternLM/Sage-SciPerception
- Paper (arXiv): https://huggingface.co/papers/2611.21072
- README en chino: https://huggingface.co/internlm/Sage-SciPerception/blob/main/README_zh.md
