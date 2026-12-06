# khuhm/DAGG

## Resumen

DAGG (Decouple and Reason: Anatomically Guided Two-Stage Voxel-Level Grounding) es un modelo de investigación para el anclaje (grounding) a nivel de vóxel de hallazgos descritos en texto libre sobre tomografías computarizadas (CT) de tórax en 3D. Lo desarrollan Kwang-Hyun Uhm, Inhwa Son y Sung-Jea Ko, y se publica en MICCAI 2026. El repositorio de Hugging Face, alojado por el usuario khuhm, contiene únicamente los checkpoints de inferencia reentrenados de las dos etapas del baseline, no el pipeline completo ni los pesos del codificador de texto.

El modelo aborda un problema concreto de imagen médica: dada una frase radiológica libre (por ejemplo, la descripción de una lesión pulmonar), localizar la región anatómica correspondiente a nivel de vóxel dentro de un volumen de CT. Para ello desacopla la tarea en dos etapas: una primera de generación de candidatos a lesión y una segunda de emparejamiento entre el hallazgo textual y dichos candidatos. Esta separación permite razonar sobre la anatomía antes de resolver la correspondencia texto-vóxel.

Es relevante porque el anclaje de texto libre a vóxeles en volúmenes 3D es un paso clave para la interpretabilidad y la verificación de informes asistidos por IA. No obstante, se trata de un release de investigación con 0 descargas y 0 likes en el momento de la ficha, sin resultados de benchmarks publicados en la información disponible, y explícitamente no validado como dispositivo médico.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas (Stage 1: generación de candidatos a lesión; Stage 2: anclaje hallazgo-candidato) sobre CT de tórax 3D; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa volúmenes 3D de CT; resolución y parche no especificados) |
| Tipos de cuantizacion | no disponible (checkpoints en PyTorch `.pth`, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (el texto de entrada son hallazgos radiológicos en texto libre; idioma no especificado) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`stage1/model.pth`, `stage2/model.pth`); configuración en JSON (`configs/stage1.json`, `configs/stage2.json`) |

## Arquitectura y entrenamiento

La información disponible describe un esquema de dos etapas. La Stage 1 se encarga de la generación de candidatos a lesión (lesion-candidate generation), es decir, propone regiones del volumen de CT susceptibles de contener patología. La Stage 2 realiza el anclaje del hallazgo textual a los candidatos (finding-to-candidate grounding), resolviendo qué candidato corresponde a la descripción libre. Los detalles de la arquitectura interna (tipo de backbone, mecanismo de atención, diseño del codificador visual) no se detallan en la model card; las configuraciones de arquitectura e inferencia están en los ficheros `configs/stage1.json` y `configs/stage2.json` del repositorio.

El release contiene checkpoints reentrenados de inferencia únicamente. No se incluyen estados de optimizador, scheduler, sampler, RNG, runtime distribuido, historial ni rutas internas. Tampoco se distribuyen los datasets, los datos de pacientes, los pesos del codificador de texto ni pesos de modelos de terceros, que deben obtenerse por separado y quedan sujetos a sus propias licencias. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO (no aplicable en el sentido habitual de LLM, al tratarse de un modelo de imagen médica). El paper asociado es "Decouple and Reason: Anatomically Guided Two-Stage Voxel-Level Grounding of Free-Text Findings in 3D Chest CT" (MICCAI 2026).

## Capacidades

- Generación de candidatos a lesión en volúmenes de CT de tórax 3D (Stage 1).
- Anclaje a nivel de vóxel de hallazgos descritos en texto libre sobre candidatos anatómicos (Stage 2).
- Procesamiento de imagen médica volumétrica 3D (segmentación y localización espacial).
- Razonamiento guiado por anatomía mediante el desacoplamiento en dos etapas.
- Verificación de integridad de los pesos mediante manifiesto SHA-256 (`SHA256SUMS`).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, modo thinking, visión 2D general, audio ni generación de texto libre.

## Casos de uso

- Anclaje de hallazgos en informes radiológicos: dado un informe de CT de tórax con descripciones en texto libre, usar Stage 1 y Stage 2 para localizar a nivel de vóxel la región descrita y facilitar la revisión por parte del radiólogo.
- Investigación en interpretabilidad de modelos médicos: emplear los checkpoints como baseline reproducible para comparar nuevos métodos de grounding texto-vóxel en CT 3D.
- Verificación de coherencia informe-imagen: integrar el modelo en un pipeline que compruebe si el hallazgo descrito se corresponde con una región anatómica plausible del volumen.
- Preetiquetado asistido para anotación: generar candidatos a lesión (Stage 1) que sirvan como propuestas iniciales para anotadores humanos, reduciendo el coste de segmentación manual.
- Docencia y demostraciones de imagen médica: ilustrar el funcionamiento del anclaje texto-vóxel en entornos de formación, siempre con datos no clínicos y bajo la advertencia de que no es un dispositivo médico.
- Reproducción de resultados de investigación: reentrenar o evaluar el baseline DAGG en nuevos conjuntos de CT de tórax para estudios comparativos, partiendo de los checkpoints publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 0,9 GB, correspondiente a los checkpoints de inferencia de ambas etapas; la VRAM de inferencia depende de la resolución del volumen y del tamaño de parche, no especificados.
- No se dispone de estimación de VRAM por cuantización (no hay versiones cuantizadas publicadas).
- GPU recomendadas: no disponible. Por el carácter volumétrico 3D de la tarea, es previsible que requiera GPU con memoria suficiente para volúmenes de CT completos, pero no se confirma en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` sobre los `.pth`) y descarga vía `huggingface_hub.snapshot_download`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (grounding texto-vóxel en CT 3D) ni datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- No es un dispositivo médico y no ha sido validado para la toma de decisiones clínicas; el propio autor lo declara explícitamente.
- Release de investigación con 0 descargas y 0 likes; sin evidencia de uso comunitario ni validación externa en el momento de la ficha.
- No se publican resultados de benchmarks, por lo que no hay métricas de rendimiento verificables en la información disponible.
- No se incluyen los pesos del codificador de texto ni pesos de terceros; su obtención y licencia corren a cargo del usuario.
- No se distribuyen datasets ni datos de pacientes; el reentrenamiento requiere datos propios y cumplimiento normativo (por ejemplo, RGPD y normativa de datos sanitarios).
- Riesgo de sesgo derivado de los datos de entrenamiento no documentados (composición, demografía, equipos de adquisición); no evaluable con la información disponible.
- Riesgo de alucinación o localización incorrecta inherente a los sistemas de grounding: puede proponer regiones plausibles pero erróneas.
- Licencia MIT para los ficheros del proyecto y los pesos, pero el software, modelos y datasets de terceros mantienen sus propios términos.
- Los checkpoints son solo de inferencia; no contienen estado de entrenamiento, lo que limita la reanudación de entrenamientos previos.

## Enlaces

- Hugging Face: https://huggingface.co/khuhm/DAGG
- Paper: Kwang-Hyun Uhm, Inhwa Son, Sung-Jea Ko. "Decouple and Reason: Anatomically Guided Two-Stage Voxel-Level Grounding of Free-Text Findings in 3D Chest CT." MICCAI 2026 (sin URL disponible en la información proporcionada).
