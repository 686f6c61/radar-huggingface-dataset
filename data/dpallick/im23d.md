# dpallick/Im23D

## Resumen

Im23D es un modelo de reconstruccion 3D de aeronaves a partir de una unica imagen RGB, desarrollado por el usuario dpallick como proyecto academico. El modelo predice un volumen de ocupacion 3D (occupancy grid) de 64x64x64 a partir de una imagen de entrada, utilizando un encoder DINOv2 ViT-S/14 combinado con un decoder de cross-attention. El checkpoint publicado corresponde a la mejor validacion de un entrenamiento de 600 epocas sobre un conjunto curado de 1.405 aeronaves extraidas de Objaverse, con 24 vistas renderizadas en Blender por modelo.

El interes de este modelo reside en su enfoque de reconstruccion 3D monocular mediante prediccion de ocupacion, una alternativa a la prediccion de mallas o nubes de puntos que permite obtener volumenes cerrados y consultables. Con un checkpoint de 93 MB y una arquitectura basada en un ViT pequeno, es ligero y ejecutable en hardware modesto, aunque su alcance es estrictamente de investigacion: no esta evaluado para aplicaciones criticas de seguridad y no declara una licencia general para los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2 ViT-S/14 como encoder, pooling espacial 4x4, decoder con cross-attention y 6 frecuencias de codificacion posicional |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | no disponible (el autor no declara licencia general para el checkpoint; los datos de entrenamiento provienen de Objaverse con licencias CC variadas) |
| Formato de pesos | PyTorch state dictionary (.pt), 93 MB |

## Arquitectura y entrenamiento

El modelo emplea un encoder DINOv2 ViT-S/14 que procesa la imagen RGB de entrada y aplica un pooling espacial 4x4 sobre las caracteristicas extraidas. Estas caracteristicas alimentan un decoder con cross-attention que genera un volumen de ocupacion de 64x64x64, usando seis frecuencias de codificacion posicional. La salida es una rejilla de ocupacion binaria o probabilistica que representa la geometria de la aeronave en el espacio 3D.

El entrenamiento se realizo durante 600 epocas sobre 1.405 aeronaves curadas de Objaverse, cada una representada por 24 vistas renderizadas en Blender y su correspondiente rejilla de ocupacion de 64x64x64. El mejor checkpoint se guardo en la epoca 451 con un IoU de validacion de 0,4024. No se dispone de informacion sobre el numero total de tokens o imagenes procesadas, la composicion detallada del dataset ni el uso de tecnicas como RLHF o DPO, que no aplican a este tipo de modelo de vision.

## Capacidades

- Reconstruccion 3D monocular: predice un volumen de ocupacion 3D de 64x64x64 a partir de una sola imagen RGB de una aeronave.
- Reconstruccion especifica de aeronaves: entrenado exclusivamente sobre aeronaves de Objaverse, por lo que su dominio es acotado a este tipo de objeto.
- Representacion volumetrica: la salida es una rejilla de ocupacion, consultable y convertible posteriormente a malla o nube de puntos.
- No soporta tool calling, function calling ni agentes.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo de razonamiento (thinking mode), vision adicional, audio ni otras modalidades.

## Casos de uso

- Reconstruccion 3D de aeronaves en investigacion academica: el modelo permite obtener un volumen 3D aproximado de una aeronave a partir de una unica fotografia, util como linea base en estudios de reconstruccion monocular y para comparar con metodos basados en mallas o nubes de puntos.
- Generacion de activos 3D para simulacion: a partir de una imagen de referencia de una aeronave, se puede obtener una rejilla de ocupacion que sirva como punto de partida para generar mallas simplificadas en entornos de simulacion o videojuegos, siempre que se acepte la perdida de estructuras finas.
- Prototipado rapido en diseno aeronautico: como herramienta exploratoria para visualizar la volumetria aproximada de un diseno a partir de un render o fotografia, antes de pasar a un modelado CAD detallado.
- Docencia en vision por computador: el modelo y su codigo de inferencia sirven como ejemplo didactico de un pipeline completo de reconstruccion 3D monocular con encoder ViT y decoder de cross-attention.
- Benchmarking de metodos de ocupacion 3D: el checkpoint con IoU de validacion de 0,4024 puede usarse como referencia para comparar nuevas arquitecturas de prediccion de ocupacion sobre el mismo conjunto de datos de aeronaves de Objaverse.
- Generacion de datos sinteticos de ocupacion: las predicciones del modelo pueden emplearse para aumentar conjuntos de datos de entrenamiento en tareas relacionadas con reconstruccion 3D de aeronaves, filtrando previamente las predicciones de baja calidad.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| IoU de validacion (mejor checkpoint, epoca 451) | 0,4024 |

No se han publicado resultados de benchmarks adicionales (como comparativas con otros metodos de reconstruccion 3D) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint ocupa 93 MB y la arquitectura se basa en un ViT-S/14, por lo que la inferencia es viable en GPU consumer con 4-8 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; se espera que funcione en RTX 3060, RTX 4060, RTX 4090, A100 o H100 sin problemas, aunque no hay datos de rendimiento publicados.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: el checkpoint es un state dictionary de PyTorch y se carga con `torch.load(..., map_location="cpu", weights_only=True)`; el codigo de inferencia esta en el repositorio del proyecto Im23D. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Im23D (dpallick) | Reconstruccion 3D monocular por ocupacion | no disponible (checkpoint de 93 MB) | no aplica | IoU de validacion 0,4024 | no disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Dominio muy acotado: entrenado exclusivamente sobre aeronaves de Objaverse, por lo que no se espera un buen rendimiento en otros tipos de objetos.
- Predicciones aproximadas: el autor advierte que las reconstrucciones pueden omitir estructuras finas como alas, superficies de cola y soportes.
- IoU de validacion bajo (0,4024): indica una calidad de reconstruccion limitada, insuficiente para aplicaciones que requieran precision geometrica alta.
- No evaluado para aplicaciones criticas de seguridad.
- Licencia no declarada: el autor no afirma una licencia general para el checkpoint; los datos de entrenamiento provienen de Objaverse con licencias Creative Commons variadas, incluidas algunas con terminos no comerciales y share-alike. Es necesario revisar las licencias de los activos originales antes de redistribuir o usar comercialmente.
- El repositorio solo distribuye pesos, no mallas ni imagenes de entrenamiento.
- Sin soporte de texto, tool calling ni agentes; no es un modelo de lenguaje.
- Sin datos publicados sobre sesgos, alucinacion o comportamiento fuera de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/dpallick/Im23D
- Repositorio del proyecto Im23D: no disponible (el autor indica que se citara cuando su URL publica este disponible)
- Paper de DINOv2: no disponible en la informacion proporcionada
- Dataset Objaverse: no disponible en la informacion proporcionada
