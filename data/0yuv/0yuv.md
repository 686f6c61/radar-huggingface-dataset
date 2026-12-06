# 0yuv/0yuv

## Resumen

El identificador `0yuv/0yuv` corresponde a un repositorio de Hugging Face sin contenido de modelo publicado: no incluye pesos, configuración de arquitectura, tokenizador ni model card técnica. Lo que el autor ha subido bajo este identificador es, en la práctica, una página de perfil que describe su trabajo en otros repositorios (modelos de ECG, solubilidad molecular y EEG) y enlaza a su GitHub y a su sitio personal. No existe evidencia de que este repositorio contenga un modelo de lenguaje o de otro tipo listo para usar.

El contenido disponible se limita a metadatos de la plataforma: fecha de creación (2026-12-04), fecha de actualización (2026-12-06), cero descargas y cero likes en el momento de la consulta, y ausencia de pipeline declarado. La licencia, los idiomas y cualquier especificación técnica figuran como no disponibles. El tag presente es únicamente `region:us`, que es un metadato de la plataforma y no aporta información sobre el modelo.

Por tanto, esta ficha no puede caracterizar un modelo real: se limita a documentar la ausencia de información técnica verificable y a señalar los modelos que el autor referencia externamente, que son sistemas biomédicos de pequeño tamaño y propósito específico (clasificación de latidos ECG, predicción de solubilidad acuosa, decodificación de imaginación motora EEG), no modelos generativos de propósito general. Cualquier evaluación de capacidades, benchmarks o requisitos de hardware es imposible con los datos disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (no se listan archivos de pesos) |

## Arquitectura y entrenamiento

No disponible. El repositorio no incluye configuración de arquitectura, código de entrenamiento, dataset asociado ni descripción de un proceso de preentrenamiento, ajuste fino o alineación (RLHF/DPO). La model card del autor menciona, como trabajo externo, modelos de tipo ECGNet/EEGNet y una red de grafos (GIN) para solubilidad, pero no describe la arquitectura del repositorio `0yuv/0yuv` ni afirma que contenga un modelo entrenado.

Tampoco se documenta el número de tokens de entrenamiento, la composición del corpus, ni innovaciones técnicas como decodificación especulativa o atención lineal. Cualquier afirmación al respecto sería especulativa y no se incluye.

## Capacidades

- No se documenta ninguna capacidad de generación de texto, razonamiento, código, matemáticas o visión para este repositorio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües.
- No se documentan capacidades especiales (modo de razonamiento, audio, visión u otras).
- El autor referencia externamente capacidades de sus otros modelos: clasificación de latidos ECG en cinco clases AAMI, predicción de solubilidad acuosa con GIN y clasificación de imaginación motora EEG de cuatro clases. Estas capacidades pertenecen a esos repositorios, no a `0yuv/0yuv`.

## Casos de uso

No es posible proponer casos de uso concretos para este repositorio, ya que no contiene un modelo utilizable. A modo de contexto, los sistemas que el autor sí publica en otros repositorios se orientan a:

- Clasificación de latidos ECG en dispositivos con recursos limitados: el modelo `ecg-tinyml-int8` está cuantizado a int8 y verificado contra una implementación en C, lo que encaja en monitorización cardíaca embebida.
- Predicción de solubilidad acuosa en descubrimiento de fármacos: `gin-esol` emplea una red de grafos con un RMSE de 0,909 frente a 1,603 de una línea base de fingerprints, útil en filtrado temprano de candidatos.
- Decodificación de imaginación motora en interfaces cerebro-computador: `eegnet-bci4-2a` reporta un 46,6 % en validación leave-one-subject-out frente al 39,1 % de CSP+LDA.
- Evaluación de presión arterial sin manguito: el dataset `windkessel-waveforms` aporta 2.000 formas de onda sintéticas con parámetros generadores exactos como ground truth.
- Reproducibilidad de resultados con particiones públicas: el dataset `esol-scaffold-split` fija la partición 902/113/113 por scaffolds de Murcko.
- Demostraciones interactivas en navegador: los Spaces `windkessel-card`, `ecg-silicon` y `bp-calibration` permiten inspeccionar los modelos y su paridad con kernels en C.

Estos casos corresponden a los proyectos enlazados, no a un modelo contenido en `0yuv/0yuv`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para este repositorio.

Como referencia de los modelos externos citados por el autor (no verificables desde esta ficha):

| Modelo referenciado | Métrica reportada | Línea base |
|---|---|---|
| ecg-tinyml-int8 | precisión AAMI de cinco clases (pérdida de 0,30 puntos por cuantización int8, 3,8x más pequeño) | modelo sin cuantizar |
| gin-esol | RMSE 0,909 | 1,603 (fingerprint baseline) |
| eegnet-bci4-2a | 46,6 % leave-one-subject-out | 39,1 % (CSP+LDA) |

Estos datos provienen de la model card del autor y no han sido contrastados de forma independiente en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput estimados: no disponible.

Los modelos externos del autor, orientados a edge computing (ECG int8, EEGNet), están diseñados para ejecutarse en microcontroladores y hardware embebido, pero esa información no aplica al repositorio `0yuv/0yuv`.

## Comparativa con modelos similares

No disponible. Al no existir un modelo identificable en este repositorio, no procede compararlo con alternativas de la misma categoría. Los modelos externos del autor (ECG int8, GIN para solubilidad, EEGNet) podrían compararse con otras redes biomédicas ligeras, pero esa comparación queda fuera del alcance de esta ficha.

## Limitaciones y advertencias

- El repositorio no contiene pesos, configuración ni tokenizador; no es un modelo ejecutable.
- No hay licencia declarada, lo que impide determinar si el uso comercial está permitido. Ante la ausencia de licencia, debe asumirse reserva de derechos por defecto.
- Cero descargas y cero likes indican ausencia de validación por parte de la comunidad.
- No hay pipeline declarado ni idiomas especificados.
- La model card es un perfil de autor con enlaces a otros repositorios, no una descripción técnica del repositorio actual.
- Los resultados reportados para los modelos externos no han sido verificados de forma independiente en esta ficha y deben tratarse como afirmaciones del autor.
- No debe utilizarse este identificador como referencia de un modelo de lenguaje ni integrarse en pipelines de producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/0yuv/0yuv
- GitHub del autor: https://github.com/0yuv
- Sitio personal: https://0yuv.com
- Modelo ecg-tinyml-int8: https://huggingface.co/0yuv/ecg-tinyml-int8
- Modelo gin-esol: https://huggingface.co/0yuv/gin-esol
- Modelo eegnet-bci4-2a: https://huggingface.co/0yuv/eegnet-bci4-2a
- Dataset windkessel-waveforms: https://huggingface.co/datasets/0yuv/windkessel-waveforms
- Dataset esol-scaffold-split: https://huggingface.co/datasets/0yuv/esol-scaffold-split
- Space windkessel-card: https://huggingface.co/spaces/0yuv/windkessel-card
- Space ecg-silicon: https://huggingface.co/spaces/0yuv/ecg-silicon
- Space bp-calibration: https://huggingface.co/spaces/0yuv/bp-calibration
