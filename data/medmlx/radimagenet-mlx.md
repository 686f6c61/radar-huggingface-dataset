# MedMLX/radimagenet-mlx

## Resumen

MedMLX/radimagenet-mlx es un repositorio de pesos convertidos a formato MLX nativo (safetensors) para Apple Silicon de cuatro encoders de imagen preentrenados con RadImageNet: ResNet50, DenseNet121, InceptionV3 e InceptionResNetV2. RadImageNet es un dataset y metodo de preentrenamiento en radiologia desarrollado por Xueyan Mei y colaboradores en el BioMedical Engineering and Imaging Institute del Icahn School of Medicine at Mount Sinai, publicado en Radiology: Artificial Intelligence en 2022. Este repositorio no entrena modelos nuevos: repaqueta los pesos originales de Keras/HDF5 a MLX para su ejecucion en chips de Apple.

El proposito del modelo es la extraccion de caracteristicas (feature extraction) de imagenes medicas, no la clasificacion directa: los ficheros omiten las cabezas de clasificacion y proporcionan caracteristicas espaciales y pooled. Se distribuye bajo licencia MIT, con un tamano de repositorio de 0,4 GB y 92 descargas registradas. Es relevante para investigadores que necesiten ejecutar encoders radiologicos preentrenados en local sobre hardware Apple Silicon sin depender de CUDA ni de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (ResNet50, DenseNet121, InceptionV3, InceptionResNetV2) |
| Parametros totales | no disponible (cuatro backbones distintos; pesos en float32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | no aplica (entrada de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX nativo) |

## Arquitectura y entrenamiento

El repositorio contiene cuatro arquitecturas convolucionales clasicas preentrenadas sobre RadImageNet: ResNet50, DenseNet121, InceptionV3 e InceptionResNetV2. Cada fichero safetensors incluye los pesos en float32 y una configuracion declarativa del grafo, sin cabezas de clasificacion, exponiendo caracteristicas espaciales y pooled. El preentrenamiento original se realizo sobre el dataset RadImageNet, un conjunto abierto de imagenes radiologicas (CT, MRI y ecografia) descrito en el paper de Mei et al. (2022). No se dispone de datos sobre numero de tokens, composicion exacta del dataset ni si hubo tecnicas de ajuste adicional en la informacion proporcionada.

La innovacion principal de este repositorio es la conversion a MLX para ejecucion en Apple Silicon, con verificacion numerica frente a los modelos Keras originales sobre entradas sinteticas de 224 x 224. Segun la model card, las salidas espaciales y pooled pasaron las tolerancias numericas registradas y coincidieron con las salidas MLX cargadas desde HDF5. Estas comprobaciones no establecen precision clinica ni idoneidad para uso clinico.

## Capacidades

- Extraccion de caracteristicas de imagenes medicas (radiologia: CT, MRI, ecografia) mediante cuatro backbones CNN.
- Salida de caracteristicas espaciales (mapas de activacion) y caracteristicas pooled (vector global).
- Ejecucion nativa en Apple Silicon via MLX, sin CUDA.
- Integracion con la CLI de MedMLX y su servidor MCP.
- Uso como backbone congelado para transfer learning en tareas radiologicas.
- No incluye cabezas de clasificacion; no realiza predicciones de clase por si mismo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Transfer learning en radiologia: usar las caracteristicas pooled como entrada a un clasificador ligero entrenado con datos propios (por ejemplo, deteccion de hallazgos en CT), aprovechando el preentrenamiento especifico de dominio de RadImageNet.
- Recuperacion de imagenes medicas por similitud: extraer vectores pooled de un archivo de estudios y construir un indice vectorial para buscar casos similares.
- Analisis exploratorio en investigacion: generar mapas de caracteristicas espaciales para visualizar regiones de activacion en cortes axiales.
- Preprocesado para pipelines de IA medica en local: ejecutar extraccion de caracteristicas en un Mac con Apple Silicon sin enviar datos de pacientes a la nube.
- Prototipado rapido con la CLI de MedMLX: lanzar `medmlx run radimagenet-resnet50 image_path=... output_dir=...` para obtener caracteristicas en un solo comando.
- Integracion en flujos MCP: exponer la extraccion de caracteristicas como herramienta en un servidor MCP para agentes que procesen imagenes medicas.
- Benchmarking de backbones: comparar ResNet50, DenseNet121, InceptionV3 e InceptionResNetV2 sobre el mismo conjunto de imagenes para elegir el mejor compromiso precision/coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta validacion numerica frente a los modelos Keras originales sobre entradas sinteticas de 224 x 224, sin metricas de precision clinica ni de tareas downstream.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible de forma explicita; el repositorio completo ocupa 0,4 GB y los pesos estan en float32, por lo que cada backbone individual es ligero (del orden de decenas de MB a ~100 MB, estimacion no confirmada en la informacion).
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con soporte MLX; no requiere GPU NVIDIA.
- Cabe en equipos consumer: si, en cualquier Mac con Apple Silicon; no esta pensado para CUDA.
- Opciones de despliegue: paquete `radimagenet-mlx` (Python >= 0.5.0), CLI de MedMLX (`medmlx[vision,mcp]`), servidor MCP de MedMLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMLX/radimagenet-mlx | no disponible (4 CNN) | no aplica | validacion numerica vs Keras; sin benchmarks publicados | MIT | Hugging Face, MLX |
| RadImageNet original (BMEII-AI) | no disponible | no aplica | paper Radiology: AI 2022 | MIT | GitHub + archivo de pesos |
| Encoders ImageNet (ResNet50, etc.) | ~25M (ResNet50) | no aplica | benchmarks publicados en ImageNet | variable | amplia |

La comparativa con alternativas de la misma categoria (encoders radiologicos preentrenados) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No apto para uso clinico: la propia model card indica que las comprobaciones no establecen precision clinica ni idoneidad para uso clinico; destinado a investigacion y educacion.
- Sin cabezas de clasificacion: requiere entrenar o anadir un clasificador downstream.
- Solo Apple Silicon: depende de MLX; no es portable a CUDA sin conversion adicional.
- Pesos en float32: mayor huella de memoria que versiones cuantizadas; no se ofrecen cuantizaciones.
- Sesgos: no disponibles en la informacion proporcionada; los sesgos del dataset RadImageNet original no se detallan.
- Riesgo de alucinacion: no aplica directamente (modelo de vision), pero las caracteristicas extraidas pueden reflejar artefactos del dataset de entrenamiento.
- Restricciones de licencia: MIT permite uso comercial, pero deben retenerse el aviso de copyright de BMEII-AI y la licencia en redistribuciones (ver SOURCE_LICENSE).
- Validacion limitada: solo se verifico la equivalencia numerica frente a Keras sobre entradas sinteticas, no sobre datos reales de pacientes.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/radimagenet-mlx
- Pagina del modelo MedMLX: https://medmlx.org/models/radimagenet-mlx/
- GitHub MedMLX: https://github.com/MedMLX/radimagenet-mlx
- GitHub MedMLX CLI: https://github.com/MedMLX/medmlx
- Repositorio original RadImageNet: https://github.com/BMEII-AI/RadImageNet
- Archivo de pesos original: https://drive.google.com/file/d/1UgYviv2K6QPM1SCexqqab5-yTgwoAFEc/view
- Paper RadImageNet (Radiology: AI, 2022): https://doi.org/10.1148/ryai.210315
- Paper MedMLX (medRxiv, 2026): https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
