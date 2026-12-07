# metindeder/EGWT-Final-Models

## Resumen

EGWT Final Models es un repositorio de checkpoints de PyTorch que agrupa tres modelos entrenados para tareas de vision por computador aplicadas a la agricultura: un clasificador de enfermedades de plantas basado en EfficientNet-B2, y dos modelos de segmentacion de lesiones basados en U-Net y U-Net++ con encoder ResNet34. Lo publica el usuario metindeder en Hugging Face y esta pensado como entrega final de un proyecto (EGWT) mas que como un modelo de proposito general.

La relevancia es acotada: no se trata de un modelo de lenguaje ni de un modelo fundacional, sino de pesos especificos para un pipeline de diagnostico fitopatologico. El clasificador cubre 92 clases de planta y enfermedad sobre imagenes RGB de 288 x 288, mientras que los segmentadores producen mascaras binarias de lesiones sobre entradas de 512 x 512. El repositorio incluye los ficheros JSON de normalizacion y configuracion, el mapeo de clases y un manifiesto con checksums SHA256.

No se ha publicado informacion sobre licencia, idiomas, composicion del dataset de entrenamiento ni resultados de benchmarks. El tamano del repositorio es de 0,2 GB y los checkpoints son formatos nativos de PyTorch, no repositorios de Transformers AutoModel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B2 (clasificacion); U-Net con encoder ResNet34 y U-Net++ con encoder ResNet34 (segmentacion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en precision original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch (.pth / .pt), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El repositorio contiene tres redes convolucionales independientes. El clasificador es una EfficientNet-B2 "integrated" que resuelve una tarea de 92 clases de planta y enfermedad sobre imagenes RGB de 288 x 288. Los dos segmentadores son arquitecturas encoder-decoder con backbone ResNet34: una U-Net clasica y una U-Net++, ambas con entrada RGB de 512 x 512 y salida binaria de lesion. La prediccion combinada de segmentacion usa un ensemble ponderado 0,7 U-Net + 0,3 U-Net++ con umbral 0,40; el JSON de optimizacion registra ademas un umbral standalone de 0,35 para la U-Net, aunque el JSON del ensemble es la referencia autoritativa.

No se documenta en la model card el numero de tokens ni el volumen del dataset de entrenamiento, la composicion de las imagenes, ni si hubo aumento de datos mas alla del TTA en inferencia (original, flip horizontal, flip vertical y ambos flips). El autor indica explicitamente que el script de subida no realiza reentrenamiento ni conversion de checkpoints, y que no se suben datasets, credenciales ni puntuaciones de benchmark. Tampoco se incluyen los checkpoints del clasificador hibrido EGWT de 87 clases ni el B2 clasico, que quedan fuera de este repositorio.

## Capacidades

- Clasificacion de imagenes de plantas en 92 clases que combinan especie y enfermedad.
- Segmentacion binaria de lesiones foliares con dos arquitecturas complementarias (U-Net y U-Net++).
- Ensemble de segmentacion con pesos fijos (0,7 / 0,3) y umbral calibrado (0,40).
- Test-time augmentation con cuatro vistas (original, flip H, flip V, doble flip) para el clasificador.
- Configuracion de normalizacion y ajustes de modelo expuestos en ficheros JSON por modelo.
- Mapeo de clases reproducible mediante `class_mapping.csv`.
- Verificacion de integridad de pesos mediante SHA256 en `upload_manifest.json`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual.

## Casos de uso

- Diagnostico asistido en campo: el clasificador EfficientNet-B2 puede integrarse en una aplicacion movil o web que reciba una foto de hoja a 288 x 288 y devuelva la clase de planta y enfermedad entre las 92 disponibles, sirviendo de triaje para tecnicos agricolas.
- Segmentacion de lesions para cuantificacion de severidad: los modelos U-Net y U-Net++ permiten aislar la zona afectada de la hoja a 512 x 512 y calcular el porcentaje de area foliar enferma, util para estudios epidemiologicos o para decidir tratamiento.
- Pipeline de dos etapas en produccion agricola: primero clasificacion para identificar la enfermedad y despues segmentacion para medir su extension, combinando ambos checkpoints en un unico servicio de inferencia.
- Investigacion en fitopatologia: los checkpoints y el mapeo de clases permiten reproducir experimentos de clasificacion y segmentacion y comparar con nuevas arquitecturas sobre el mismo esquema de etiquetas.
- Control de calidad en invernadero: integracion en sistemas de vision con camara fija para monitorizar lotes de plantas y detectar aparicion de lesiones de forma temprana.
- Docencia y prototipado: al ser checkpoints PyTorch ligeros (repositorio de 0,2 GB) y con configuracion JSON incluida, sirven como base para practicas de vision por computador aplicada.
- Auditoria de integridad de modelos: el manifiesto SHA256 facilita verificar que los pesos desplegados coinciden con los publicados en entornos regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se suben puntuaciones de benchmark al repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano del repositorio (0,2 GB para tres checkpoints) y las arquitecturas (EfficientNet-B2 y dos U-Net con ResNet34), la inferencia cabe holgadamente en GPUs de consumo, estimacion orientativa de menos de 2 GB en FP32 por modelo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente en la practica; A100 o H100 no aportan ventaja significativa para este tipo de redes.
- Cabe en GPU de consumo: si, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: al ser checkpoints PyTorch nativos, el despliegue requiere cargar los pesos con `torch.load` en un script propio; no son compatibles directamente con vLLM, TGI, llama.cpp ni Ollama, que estan orientados a modelos de lenguaje. Se puede servir con TorchServe, FastAPI + PyTorch, ONNX Runtime tras conversion manual o Triton Inference Server.
- Latencia y throughput estimados: no disponibles; dependeran del hardware y del tamano de lote, aunque para EfficientNet-B2 a 288 x 288 y U-Net a 512 x 512 se esperan latencias de decenas de milisegundos por imagen en GPU moderna.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni resultados que permitan establecer una comparacion cuantitativa con alternativas de clasificacion o segmentacion de enfermedades de plantas.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica si el uso comercial esta permitido; es imprescindible contactar con el autor antes de cualquier despliegue en produccion.
- Ausencia de benchmarks: no hay metricas publicadas de precision, recall, IoU ni mAP, por lo que el rendimiento real es desconocido.
- Dataset no documentado: se desconoce la composicion, el origen y el balance de clases del entrenamiento, lo que impide evaluar sesgos por especie, iluminacion, fondo o camara.
- Riesgo de sobreajuste al dominio: al no documentarse el dataset, el modelo puede degradarse en condiciones de campo distintas a las de entrenamiento (iluminacion, oclusiones, variedades no vistas).
- Cobertura limitada a 92 clases: cualquier planta o enfermedad fuera de ese conjunto se clasificara erroneamente sin aviso de confianza calibrada.
- Checkpoints personalizados: no son repositorios de Transformers AutoModel, por lo que no se cargan con `from_pretrained` de forma estandar y requieren codigo especifico.
- Umbrales de segmentacion fijados empiricamente (0,40 en ensemble, 0,35 en U-Net standalone): pueden no transferirse a otros dominios sin recalibracion.
- Modelos ausentes: el hibrido EGWT de 87 clases y el B2 clasico no estan incluidos, lo que limita la reproducibilidad completa del proyecto original.
- Sin soporte de lenguaje: no apto para tareas de texto, dialogo ni agentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/metindeder/EGWT-Final-Models
- No se han encontrado en la busqueda web papers, blogs, repositorios de codigo ni demos adicionales asociados al modelo.
