# mikeShep1993/dos2tres-triposr

## Resumen

`mikeShep1993/dos2tres-triposr` es una conversión del modelo TripoSR (desarrollado por Tripo AI y Stability AI) a formatos CoreML y ONNX para su ejecución en dispositivo (on-device) dentro de la aplicación Dos2Tres. TripoSR es un modelo de reconstrucción 3D a partir de una sola imagen (image-to-3D) que genera un triplano de características y posteriormente consulta densidad y color sobre una cuadrícula de puntos para extraer una malla.

El repositorio no contiene pesos nuevos ni un modelo reentrenado: únicamente cambia el formato (CoreML compilado para iOS, ONNX Runtime para Android) y la precisión de algunos componentes (encoder cuantizado a int8, decoder en fp32). El tamaño total del repositorio es de 0,9 GB.

Es relevante para desarrolladores móviles que necesiten inferencia 3D local sin depender de la nube, ya que permite ejecutar un pipeline image-to-3D completo en iOS y Android con modelos precompilados y de pequeño tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TripoSR (reconstrucción 3D de una imagen; encoder imagen→triplano + decoder triplano→densidad/color) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo imagen-to-3D) |
| Tipos de cuantizacion | int8 (encoder), fp32 (decoder) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | CoreML compilado (`.mlmodelc`) y ONNX (`.onnx`) |

## Arquitectura y entrenamiento

El modelo base es TripoSR, un sistema de reconstrucción 3D a partir de una única imagen. El pipeline se divide en dos etapas: un encoder que transforma una imagen RGB de 1×3×512×512 en un triplano de características de dimensiones 1×3×40×64×64, y un decoder que, dado ese triplano y una consulta de 65 536 puntos, predice densidad y color para extraer la superficie de la malla.

En esta conversión concreta, el encoder se ha cuantizado a int8 tanto para CoreML (iOS) como para ONNX (Android), mientras que el decoder se mantiene en fp32. La model card indica que la conversión se comparó contra TripoSR en PyTorch con la misma imagen, obteniendo "misma malla a ojo y en volumen". No se proporcionan detalles sobre el dataset de entrenamiento original, número de tokens, ni si hubo etapas de RLHF/DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Reconstrucción 3D a partir de una sola imagen (image-to-3D).
- Generación de malla mediante consulta de densidad y color sobre una cuadrícula de 65 536 puntos.
- Ejecución on-device en iOS (CoreML) y Android (ONNX Runtime).
- Entrada estandarizada: objeto centrado ocupando el 85 % de un cuadrado sobre fondo gris 0.5, valores en [0, 1].
- Superficie extraída a densidad 25, con cuadrícula en [-0.87, 0.87]³.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Captura 3D desde el móvil: el usuario fotografía un objeto y la app genera una malla 3D localmente, sin subir la imagen a un servidor, usando el encoder int8 y el decoder fp32 incluidos en el repositorio.
- Prototipado rápido de assets 3D: desarrolladores de juegos o AR pueden generar mallas preliminares a partir de fotos de referencia para iterar antes de modelar en detalle.
- Escaneo de productos para comercio electrónico: generar vistas 3D de un artículo a partir de una foto para mostrarlo en una ficha de producto interactiva.
- Aplicaciones educativas de realidad aumentada: crear modelos 3D de objetos cotidianos en el aula a partir de una imagen, ejecutando todo en el dispositivo.
- Integración en apps de diseño de interiores: el usuario fotografía un mueble y la app reconstruye una malla para colocarla en una escena virtual.
- Flujos offline en campo: técnicos o arqueólogos que necesitan digitalizar objetos sin conectividad, aprovechando que el modelo corre en CoreML/ONNX sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica una comparación cualitativa contra TripoSR en PyTorch ("misma malla a ojo y en volumen") sin métricas numéricas.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita; el repositorio ocupa 0,9 GB y el pipeline se ejecuta en teléfonos, por lo que el consumo es compatible con dispositivos móviles de gama media-alta.
- GPU recomendadas: no aplica GPU de escritorio; el despliegue objetivo es CoreML (Apple Neural Engine/GPU en iOS) y ONNX Runtime (Android, con aceleración por NNAPI/GPU según dispositivo).
- Cabe en consumer GPU: sí, aunque el caso de uso principal es móvil; en escritorio podría ejecutarse con ONNX Runtime en cualquier GPU moderna.
- Opciones de despliegue: CoreML (`.mlmodelc`) en iOS, ONNX Runtime (`.onnx`) en Android; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo image-to-3D).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dos2tres-triposr (esta ficha) | Image-to-3D (CoreML/ONNX) | no disponible | no aplica | MIT | Hugging Face (repo de 0,9 GB) |
| stabilityai/TripoSR | Image-to-3D (PyTorch) | no disponible | no aplica | MIT | Hugging Face |
| Otros modelos image-to-3D (p. ej. Zero-1-to-3, InstantMesh) | Image-to-3D | no disponible | no aplica | no disponible en esta ficha | no disponible |

No se dispone de datos numéricos de benchmarks para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no soporta texto, razonamiento, tool calling ni capacidades multilingües.
- La reconstrucción 3D depende de una entrada muy específica (objeto centrado, 85 % del encuadre, fondo gris 0.5, valores en [0, 1]); entradas fuera de ese formato pueden degradar la calidad de la malla.
- La cuantización int8 del encoder puede introducir pequeñas diferencias respecto al modelo original en PyTorch; la model card solo reporta una comparación cualitativa.
- No se han publicado métricas objetivas de calidad (Chamfer distance, IoU, etc.) en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- Licencia MIT: permite uso comercial, pero se recomienda revisar la licencia y atribución del modelo base `stabilityai/TripoSR`.
- El tamaño del repo (0,9 GB) puede ser elevado para incluirse en un binario móvil; conviene evaluar la carga bajo demanda.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mikeShep1993/dos2tres-triposr
- Modelo base en Hugging Face: https://huggingface.co/stabilityai/TripoSR
- Repositorio original de TripoSR: https://github.com/VAST-AI-Research/TripoSR
