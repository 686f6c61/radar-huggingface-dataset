# miguelag99/BEVPredFormer-Backbone-scale05-short

## Resumen

BEVPredFormer-Backbone-scale05-short es el checkpoint de la etapa 1 (stage-1) del modelo BEVPredFormer, una arquitectura de prediccion de instancias en espacio BEV (Bird's Eye View) para conduccion autonoma desarrollada por Miguel Antunes-Garcia y colaboradores (Universidad de Alcala, segun la afiliacion del paper). El modelo resuelve el problema de segmentar vehiculos en BEV y predecir sus instancias y flujo futuros a partir unicamente de imagenes de camara, sin usar LiDAR.

El checkpoint contiene 31,8 millones de parametros y actua como backbone de segmentacion BEV del fotograma presente. Su proposito es inicializar (y opcionalmente congelar) el encoder de imagen, la transformacion de vista y el encoder BEV del modelo de prediccion completo (BEVPredFormer-scale05-short, etapa 2). La arquitectura combina un encoder de imagen EfficientViT, una proyeccion 3D basada en atencion al estilo BEVFormer, un encoder BEV UNet disperso, un transformer espacio-temporal guiado por diferencias y cabezas de prediccion multi-escala.

Es relevante porque representa un componente reutilizable de un pipeline de conduccion autonoma camera-only entrenado sobre nuScenes, con licencia MIT y pesos en safetensors, lo que facilita su integracion en investigacion y prototipado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de imagen EfficientViT + proyeccion 3D basada en atencion (BEVFormer) + encoder BEV UNet disperso |
| Parametros totales | 31.847.109 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint corresponde a la etapa 1 de BEVPredFormer, un backbone de segmentacion BEV del fotograma presente. La red procesa un barrido multi-camara de nuScenes (6 camaras, imagenes redimensionadas a 448x800 en H x W) y produce una representacion BEV sobre una rejilla de 30 m x 30 m con resolucion de 0,15 m/celda (200 x 200 celdas). La arquitectura integra un encoder de imagen EfficientViT, una transformacion de vista 3D basada en atencion inspirada en BEVFormer, un encoder BEV UNet disperso (sparse), un transformer espacio-temporal guiado por diferencias y cabezas de prediccion multi-escala.

En este checkpoint no se entrenan las cabezas `net.heads.map_out.flow` ni el modulo `net.temporal`, que quedan con inicializacion aleatoria tras `from_pretrained`. El modelo completo de prediccion (etapa 2) toma 3 fotogramas pasados de 6 camaras y predice instancias y flujo para 6 fotogramas futuros. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset (mas alla de nuScenes) ni si se empleo RLHF/DPO, ya que no aplica a un modelo de vision. La inferencia requiere operadores CUDA personalizados (MultiScaleDeformableAttention y spconv).

## Capacidades

- Segmentacion de vehiculos en espacio BEV a partir de imagenes multi-camara.
- Proyeccion 3D de caracteristicas de imagen a una rejilla BEV de 30 m x 30 m a 0,15 m/celda.
- Inicializacion del backbone de segmentacion para el modelo de prediccion de instancias y flujo (etapa 2).
- Procesamiento de 6 camaras simultaneas con imagenes de 448x800.
- No soporta generacion de texto, razonamiento linguistico, codigo, matematicas ni tool calling.
- No dispone de modo thinking, vision generativa, audio ni capacidades multilingues.
- No es un modelo de agentes ni de razonamiento multi-paso.

## Casos de uso

- Inicializacion de entrenamiento de prediccion de instancias: cargar este checkpoint con `from_pretrained` y congelar `net.backbone`, `net.neck`, `net.view_transform`, `net.decoder`, `net.coord_selector` y `net.query_gen` para acelerar y estabilizar el entrenamiento de la etapa 2 en nuScenes.
- Segmentacion BEV de vehiculos en investigacion: usar el modelo para obtener mapas de ocupacion de vehiculos en BEV a partir de imagenes de camara, como baseline camera-only frente a enfoques LiDAR.
- Prototipado de percepcion en conduccion autonoma: integrar el backbone en un pipeline de percepcion para validar la proyeccion 3D basada en atencion sobre datos nuScenes antes de entrenar cabezas de prediccion.
- Estudio de representaciones BEV: extraer las caracteristicas del encoder BEV para analizar la calidad de la proyeccion vista-BEV en diferentes condiciones de iluminacion y distancia.
- Reproduccion de resultados del paper: ejecutar el flujo de entrenamiento del repositorio oficial con la configuracion `experiment=short_range` para reproducir los experimentos de segmentacion de la etapa 1.
- Evaluacion comparativa de backbones: servir como punto de partida para comparar EfficientViT frente a otros encoders de imagen en tareas de segmentacion BEV con el mismo protocolo de nuScenes.
- Desarrollo de sistemas de alerta de colision a corto alcance: aprovechar la rejilla BEV de 30 m x 30 m para detectar vehiculos cercanos en un radio reducido, adecuado para maniobras urbanas de baja velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los pesos de la etapa 1 no se han evaluado para prediccion de instancias y remite al paper para los resultados de los modelos de prediccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 31,8 millones de parametros en FP32 los pesos ocupan aproximadamente 127 MB, mas el coste de activaciones de 6 imagenes de 448x800 y la rejilla BEV de 200 x 200.
- GPU recomendadas: no disponible; el modelo requiere operadores CUDA personalizados (MultiScaleDeformableAttention y spconv), por lo que necesita GPU NVIDIA compatible con CUDA.
- Cabe en GPU consumer: previsiblemente si, dado el tamano reducido de parametros, aunque no se especifican modelos concretos.
- Opciones de despliegue: entorno oficial BEVPredFormer (Docker + uv) con el repositorio clonado; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BEVPredFormer-Backbone-scale05-short | 31,8 M | 6 camaras 448x800, BEV 30 m x 30 m | Segmentacion BEV (etapa 1) | MIT | Hugging Face |
| BEVPredFormer-scale05-short (etapa 2) | no disponible | 3 fotogramas pasados, 6 camaras | Prediccion de instancias y flujo | MIT (segun repo) | Repositorio oficial |
| BEVFormer | no disponible en la informacion | Multi-camara | Percepcion BEV | no disponible | no disponible |
| EfficientViT (encoder base) | no disponible | Imagenes | Clasificacion / backbone | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Este checkpoint es solo la etapa 1 (segmentacion BEV del fotograma presente); no realiza prediccion de instancias ni de flujo por si mismo.
- Las cabezas `net.heads.map_out.flow` y el modulo `net.temporal` no estan entrenados en este checkpoint (inicializacion aleatoria tras `from_pretrained`).
- No se han publicado metricas de evaluacion para este checkpoint concreto.
- Requiere operadores CUDA personalizados (MultiScaleDeformableAttention y spconv) y el entorno Docker + uv del repositorio oficial; no funciona en entornos estandar de PyTorch sin esas dependencias.
- Entrenado exclusivamente sobre nuScenes; el rendimiento fuera de esa distribucion (otras ciudades, sensores o condiciones) no esta documentado.
- Modelo de vision sin capacidades linguisticas; no aplica a tareas de texto, codigo o razonamiento.
- La licencia MIT permite uso comercial, pero debe verificarse el cumplimiento de las condiciones de uso de nuScenes para los datos de entrenamiento.
- Riesgo de sesgo derivado de la distribucion del dataset nuScenes (condiciones climaticas, geograficas y de trafico especificas).
- Riesgo de alucinacion en el sentido de falsos positivos o negativos en la segmentacion BEV, no evaluado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/miguelag99/BEVPredFormer-Backbone-scale05-short
- Paper (arXiv): https://arxiv.org/abs/2604.02930
- Paper (Sensors): https://www.mdpi.com/1424-8220/26/22/7206
- Repositorio de codigo: https://github.com/miguelag99/BEVPredFormer
- DOI: https://doi.org/10.3390/s26227206
