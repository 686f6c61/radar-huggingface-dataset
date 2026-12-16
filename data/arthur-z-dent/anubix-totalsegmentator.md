# Arthur-Z-Dent/AnubiX-TotalSegmentator

## Resumen

AnubiX-TotalSegmentator es un repositorio de modelos de segmentación de imágenes médicas (TC) empaquetados en formato Core ML para su uso en AnubiX, un visor DICOM para macOS. No es un modelo de lenguaje: se trata de la conversión a Core ML de los modelos libres de TotalSegmentator (versión 2.18.0) desarrollados por Jakob Wasserthal et al., que implementan arquitecturas nnU-Net entrenadas para segmentar estructuras anatómicas en imágenes de tomografía computarizada.

El repositorio distribuye los modelos como archivos Apple Archive (`.aar`), cada uno conteniendo los modelos Core ML compilados de un dataset nnU-Net identificado por un número (`TS<id>.aar`), en precisión de coma flotante de 16 bits. Los pesos originales de PyTorch se convirtieron sin modificaciones. La inferencia se ejecuta localmente en el Mac, de modo que las imágenes médicas no se suben a ningún servidor externo.

Su relevancia radica en ofrecer una vía de despliegue local y sin dependencias de Python para segmentación anatómica en macOS, reutilizando el trabajo de TotalSegmentator (que cubre 104 estructuras anatómicas en TC). El repositorio ocupa 2,5 GB y se publica bajo licencia Apache 2.0, aunque el propio autor restringe su uso a investigación y lo declara no apto para diagnóstico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | nnU-Net (redes convolucionales de segmentación) convertidas a Core ML |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión/segmentación) |
| Tipos de cuantización | coma flotante de 16 bits (FP16) en los modelos Core ML compilados |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Apple Archive (`.aar`) con modelos Core ML compilados; pesos originales en PyTorch convertidos sin cambios |

## Arquitectura y entrenamiento

Los modelos subyacentes son instancias de nnU-Net, el framework de segmentación médica auto-configurable que adapta automáticamente la arquitectura, el preprocesado y las estrategias de entrenamiento al dataset concreto. Cada archivo `TS<id>.aar` corresponde a un dataset nnU-Net de TotalSegmentator identificado por su número de tarea, y contiene los modelos Core ML compilados en FP16.

Los pesos originales de PyTorch se convirtieron a Core ML sin modificaciones, por lo que el entrenamiento es el de TotalSegmentator versión 2.18.0 (Wasserthal et al., Radiology: Artificial Intelligence 2023). La model card no detalla el número de tokens, la composición del dataset ni si hubo etapas de refinamiento posteriores; esa información debe consultarse en el repositorio original de TotalSegmentator. Las tareas de TotalSegmentator con licencia distinta a Apache 2.0 no están incluidas en este repositorio.

## Capacidades

- Segmentación anatómica en imágenes de tomografía computarizada (TC) mediante modelos nnU-Net.
- Cobertura de las tareas de TotalSegmentator 2.18.0 cuya licencia es Apache 2.0 (las tareas con licencia propia no se incluyen).
- Ejecución local en macOS a través del runtime de Core ML, sin subida de imágenes a servidores externos.
- Integración con el visor DICOM AnubiX, que descarga cada tarea `TS<id>` cuando la necesita.
- Inferencia en FP16 sobre hardware Apple (CPU/GPU/Neural Engine según lo permita Core ML).
- No dispone de generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: es un modelo puramente de visión/segmentación.

## Casos de uso

- Segmentación de estructuras anatómicas en TC dentro de un visor DICOM de escritorio: AnubiX descarga el archivo `TS<id>.aar` correspondiente a la tarea y ejecuta la inferencia en el Mac, permitiendo visualizar máscaras anatómicas sin enviar datos clínicos a la nube.
- Flujos de investigación en imagen médica en macOS: investigadores que necesitan segmentar volúmenes de TC en un entorno Apple pueden usar los modelos Core ML sin montar un stack de Python/PyTorch.
- Prototipado de pipelines de análisis radiológico local: al ejecutarse sobre Core ML, los modelos se integran en aplicaciones nativas Swift/Objective-C para procesar estudios DICOM de forma offline.
- Anonimización y selección de regiones de interés: la segmentación de órganos permite recortar o enmascarar volúmenes antes de compartirlos en estudios multicéntricos.
- Evaluación comparativa de segmentadores: al ser una conversión fiel de los pesos de TotalSegmentator, sirve para verificar que la versión Core ML reproduce los resultados del modelo PyTorch original en un conjunto de prueba.
- Docencia y demostraciones: permite mostrar segmentación anatómica automática en un portátil Mac durante sesiones formativas, sin infraestructura de servidor.
- Planificación preoperatoria exploratoria (solo investigación): la segmentación de órganos y estructuras óseas puede alimentar visualizaciones 3D en herramientas de investigación, nunca como base de decisión clínica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la publicación original de TotalSegmentator (Wasserthal et al., 2023) para las métricas de segmentación, pero no incluye cifras propias de la conversión a Core ML.

## Requisitos de hardware

- El repositorio completo ocupa 2,5 GB; cada tarea individual (`TS<id>.aar`) se descarga bajo demanda, por lo que el espacio en disco necesario depende de las tareas usadas.
- Inferencia en FP16 sobre hardware Apple mediante Core ML; no se especifican requisitos mínimos de memoria unificada en la información disponible.
- Al ejecutarse en macOS a través de Core ML, el modelo está pensado para equipos Apple (Mac con chip Apple Silicon o Intel con soporte Core ML); no se indica compatibilidad con GPU NVIDIA ni CUDA.
- Opciones de despliegue: runtime de Core ML en macOS, integrado en el visor AnubiX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Cobertura | Formato / despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AnubiX-TotalSegmentator | nnU-Net convertido a Core ML | Tareas Apache 2.0 de TotalSegmentator 2.18.0 | Core ML (`.aar`), macOS | Apache 2.0 | Hugging Face (0 descargas, 0 likes en la información disponible) |
| TotalSegmentator (original) | nnU-Net en PyTorch | 104 estructuras anatómicas en TC (versión citada en la model card) | PyTorch, multiplataforma | Apache 2.0 (algunas tareas con licencia propia) | GitHub y PyPI |
| Otros segmentadores médicos (p. ej. MONAI bundles) | Redes diversas (nnU-Net, SwinUNETR, etc.) | Variable según bundle | PyTorch / ONNX | Variable | MONAI Model Zoo |

La diferencia principal frente al TotalSegmentator original es el formato de despliegue: este repositorio prioriza la ejecución nativa en macOS vía Core ML y la integración con AnubiX, a costa de excluir las tareas con licencia distinta de Apache 2.0.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: la model card indica explícitamente "For research use only, not for diagnosis". No debe emplearse como base de decisiones clínicas ni de diagnóstico.
- Solo cubre las tareas de TotalSegmentator 2.18.0 con licencia Apache 2.0; las tareas con licencia propia quedan fuera.
- Dependencia de macOS y Core ML: no es portable a Linux/Windows ni a GPU NVIDIA sin reconversión.
- La conversión a FP16 puede introducir diferencias numéricas frente a los pesos originales en PyTorch; no se documenta una validación cuantitativa de esa equivalencia.
- No se especifican sesgos, dominios de datos de entrenamiento ni limitaciones por tipo de TC (contraste, grosor de corte, artefactos) en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia pública de uso ni de mantenimiento continuado.
- La licencia Apache 2.0 permite uso comercial del código y pesos, pero la restricción de "solo investigación" de la model card debe respetarse como advertencia del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Arthur-Z-Dent/AnubiX-TotalSegmentator
- TotalSegmentator (GitHub): https://github.com/wasserth/TotalSegmentator
- Publicación: Wasserthal J. et al. TotalSegmentator: Robust Segmentation of 104 Anatomic Structures in CT Images. Radiology: Artificial Intelligence 2023. doi:10.1148/ryai.230024
