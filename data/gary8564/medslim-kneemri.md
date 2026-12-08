# gary8564/MedSliM-kneeMRI

## Resumen

MedSliM (Medical Slice-level Representation Learning with Mamba) es un modelo de extraccion de caracteristicas para imagenes medicas volumetricas desarrollado por Chia-Hao Chang, Patrick Wienholt, Daniel Truhn y Dennis Eschweiler. Este repositorio concreto contiene el codificador de momento (momentum encoder) de la variante entrenada para resonancia magnetica de rodilla. El modelo no procesa imagenes directamente, sino secuencias ordenadas de embeddings de cortes (slices) ya extraidos por modelos fundacionales 2D congelados.

La propuesta tecnica consiste en aprender una representacion a nivel de volumen combinando las caracteristicas de varios modelos fundacionales de imagen medica (RAD-DINO, MedSigLIP, BiomedCLIP, Ark, MRI-CORE, MedImageInsight, Curia) mediante un enrutador suave (soft router) y un codificador de secuencia Mamba-2 de dos capas. El preentrenamiento usa MoCo-v3 en espacio de caracteristicas, donde las dos vistas de una serie comparten los mismos cortes pero difieren en el subconjunto de modelos fundacionales empleados.

Es relevante porque evita reentrenar modelos de imagen 2D desde cero: reutiliza representaciones ya existentes y aprende a agregarlas a nivel volumetrico con un coste computacional bajo. El checkpoint pesa aproximadamente 0,6 GB y se distribuye bajo licencia Apache 2.0, aunque su uso esta declarado para investigacion en RM de rodilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba-2 (codificador de secuencia de dos capas) + atencion multi-cabeza con pooling enmascarado y enrutador suave sobre modelos fundacionales 2D congelados |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 32 cortes por serie (muestreo de la porcion central de series largas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen medica) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pth.tar`) con `config.yaml` asociado; cache de caracteristicas en `.safetensors` |

## Arquitectura y entrenamiento

MedSliM parte de embeddings de cortes producidos por modelos fundacionales 2D congelados, cada uno con su propia dimension de caracteristica (RAD-DINO 768, MedSigLIP 1152, BiomedCLIP 512, Ark 1376, MRI-CORE 768, MedImageInsight 1024, Curia 768). Cada modelo fundacional dispone de un adaptador de proyeccion. Un enrutador suave combina los modelos de un subconjunto, un codificador Mamba-2 de dos capas modela la secuencia de cortes y un pooling con atencion multi-cabeza enmascarada agrega la secuencia en un unico embedding volumetrico.

El preentrenamiento usa MoCo-v3 en espacio de caracteristicas: cada par contrastivo contiene los mismos cortes y difiere en los subconjuntos de modelos fundacionales utilizados. Los datos de preentrenamiento provienen de MRNet, fastMRI, KMAR-50K, OAI y RSNA-Knee, con muestreo de hasta 32 cortes de la porcion central de cada serie. El checkpoint liberado corresponde a la epoca 2000 y la evaluacion downstream debe usar el codificador de momento almacenado en el fichero. Los pesos de atencion aprendidos permiten agregar caracteristicas de un unico modelo fundacional, de varios o de una combinacion hibrida con un modelo externo configurado.

## Capacidades

- Extraccion de caracteristicas a nivel de volumen para RM de rodilla a partir de secuencias de embeddings de cortes.
- Agregacion de caracteristicas de multiples modelos fundacionales 2D mediante pesos de atencion por corte.
- Inferencia con un solo modelo fundacional, con varios o con una combinacion hibrida (incluido un modelo externo configurado).
- Calculo de pesos de atencion por corte que pueden aplicarse a las caracteristicas de cualquiera de los modelos fundacionales soportados.
- Generacion de embeddings volumetricos reutilizables para tareas downstream (clasificacion, recuperacion, etc.).
- No incluye generacion de texto, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No incorpora modo de razonamiento explicito ni procesamiento de audio.

## Casos de uso

- Investigacion en clasificacion de patologias de rodilla: el modelo produce un embedding por volumen que puede alimentar un clasificador lineal o una cabeza ligera para tareas como deteccion de desgarros de menisco o ligamentos, reutilizando caracteristicas de modelos fundacionales ya validados.
- Recuperacion de estudios similares (retrieval): los embeddings volumetricos permiten buscar series de RM de rodilla parecidas en una base de datos, util para construir cohortes o para apoyo diagnostico por similitud.
- Aprendizaje autosupervisado sobre cohortes multicentricas: al combinar varios modelos fundacionales con un enrutador suave, el modelo tolera diferencias de protocolo y adquisicion entre centros, lo que facilita el preentrenamiento sobre datos heterogeneos.
- Preentrenamiento de modelos 3D con coste reducido: en lugar de entrenar un transformer 3D desde cero, se congelan los codificadores 2D y se entrena solo el agregador Mamba-2, lo que reduce el coste de computo y de memoria.
- Evaluacion comparativa de modelos fundacionales: los pesos de atencion por corte permiten analizar que modelo fundacional aporta mas informacion en cada region anatomica, como herramienta de analisis metodologico.
- Integracion en pipelines de investigacion clinica: el checkpoint se carga con PyTorch y se evalua con los comandos del repositorio, usando una cache de caracteristicas en `.safetensors` con forma `[num_slices, feature_dim]`.
- Estudios de ablacion sobre agregacion de cortes: la ventana de 32 cortes y el pooling con atencion permiten analizar el efecto de la cobertura anatomica sobre el rendimiento downstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint ocupa aproximadamente 0,6 GB, pero el consumo real depende de los modelos fundacionales 2D utilizados para generar la cache de caracteristicas y de la longitud de la secuencia (hasta 32 cortes).
- GPU recomendadas: no disponibles en la informacion proporcionada. La instalacion requiere CUDA y `mamba-ssm`, lo que implica GPU NVIDIA compatible.
- Compatibilidad con GPU de consumo: no confirmada; depende de los modelos fundacionales 2D cargados y del backend de Mamba-2.
- Opciones de despliegue: PyTorch con el repositorio oficial (https://github.com/gary8564/MedSliM), entorno `uv` con Python 3.12 y `mamba-ssm`. No se documentan opciones como vLLM, llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de representacion volumetrica medica ni resultados de benchmarks que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Uso declarado exclusivamente para investigacion en RM de rodilla; no esta validado para uso clinico ni diagnostico.
- El comportamiento depende de la cohorte, la adquisicion y el codificador de cortes congelado empleado para construir la cache; cambios en el preprocesamiento pueden degradar los resultados.
- Requiere generar previamente una cache de caracteristicas con los modelos fundacionales; cuando se usan varios modelos, sus embeddings deben describir los mismos cortes en el mismo orden anatomico.
- Los terminos de uso de los datasets y de cada modelo fundacional (RAD-DINO, MedSigLIP, BiomedCLIP, Ark, MRI-CORE, MedImageInsight, Curia) siguen siendo aplicables y pueden imponer restricciones adicionales.
- La ventana de 32 cortes puede no cubrir series completas de gran longitud; el muestreo se limita a la porcion central.
- No se han publicado datos de sesgo, alucinacion (no aplica a generacion de texto) ni evaluacion de robustez fuera de la cohorte de preentrenamiento.
- La licencia Apache 2.0 del checkpoint no exime del cumplimiento de las licencias de los modelos fundacionales y datasets subyacentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gary8564/MedSliM-kneeMRI
- Repositorio de codigo: https://github.com/gary8564/MedSliM
- Cita del preprint: Chang, Chia-Hao; Wienholt, Patrick; Truhn, Daniel; Eschweiler, Dennis. "MedSliM: Adaptive Routing of Heterogeneous 2D Foundation Model Features for Volumetric Representation Learning in Medicine", 2026 (preprint).
- Documentacion de modelos fundacionales y preprocesamiento: `docs/models.md` en el repositorio de codigo.
- Documentacion de datos: `docs/data.md` en el repositorio de codigo.
