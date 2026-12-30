# Amr-185/sapiens2-pointmap-5b

## Resumen

Sapiens2-5B-Pointmap es un checkpoint de estimacion de pointmaps por pixel (coordenadas x, y, z en el sistema de referencia de la camara) desarrollado por Meta, obtenido mediante fine-tuning del backbone preentrenado facebook/sapiens2-pretrain-5b. Este repositorio concreto (Amr-185/sapiens2-pointmap-5b) es una redistribucion del checkpoint original, con licencia sapiens2-license y formato safetensors.

El modelo emplea una arquitectura Vision Transformer con 5.071 mil millones de parametros en el backbone, 56 capas, dimension de embedding de 2432 y 32 cabezas de atencion, con un coste computacional de 15.722 TFLOPs por inferencia a resolucion 1024x768. Esta disenado especificamente para imagenes centradas en personas (human-centric vision), lo que lo hace relevante para tareas de reconstruccion 3D, captura de movimiento, avatares digitales y analisis corporal.

El checkpoint pertenece a la familia Sapiens2-Pointmap, que incluye variantes de 0.4B, 0.8B, 1B y 5B parametros, permitiendo elegir el equilibrio entre precision y coste computacional segun el escenario de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (Sapiens2 ViT backbone + cabecera de estimacion de pointmap) |
| Parametros totales | 5.348.345.879 (5.071 B en backbone segun model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; resolucion de inferencia 1024x768, patch size 16) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | sapiens2-license (licencia "other" con terminos propios de Meta) |
| Formato de pesos | safetensors (fichero `sapiens2_5b_pointmap.safetensors`) |

## Arquitectura y entrenamiento

El modelo se basa en un backbone Vision Transformer Sapiens2 con 56 capas, dimension de embedding de 2432, 32 cabezas de atencion y patch size de 16, al que se anade una cabecera especifica de estimacion de pointmap. Cada pixel de la imagen de entrada produce una prediccion tridimensional (x, y, z) en el sistema de coordenadas de la camara. La resolucion de inferencia declarada es de 1024x768 (alto x ancho).

El checkpoint se ha obtenido por fine-tuning supervisado del backbone preentrenado facebook/sapiens2-pretrain-5b sobre la tarea de pointmap estimation. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens, la composicion del dataset de fine-tuning, el uso de tecnicas de alineacion como RLHF o DPO, ni innovaciones destacadas como decodificacion especulativa. Tampoco se especifica si el preentrenamiento incluyo datos sinteticos o renderizados.

## Capacidades

- Estimacion densa de pointmaps: prediccion de coordenadas 3D (x, y, z) por pixel en el sistema de referencia de la camara.
- Vision centrada en humanos: el backbone y el fine-tuning estan orientados a imagenes de personas.
- Reconstruccion 3D monocular a partir de una unica imagen RGB.
- Inferencia a resolucion 1024x768 con patch size 16.
- Familia escalable: misma tarea disponible en variantes de 0.4B, 0.8B, 1B y 5B para ajustar coste/precision.
- No se documentan capacidades de generacion de texto, tool calling, agentes, razonamiento linguistico ni procesamiento multimodal de audio.

## Casos de uso

- Captura de movimiento sin marcadores: el modelo predice un pointmap denso de la persona, del que se puede derivar la geometria corporal para animacion de avatares y seguimiento de poses.
- Generacion de avatares digitales y clones 3D: a partir de una sola imagen se obtiene una nube de puntos de la persona que sirve como entrada a pipelines de reconstruccion de malla y texturizado.
- Analisis antropometrico y ajuste de tallas: la reconstruccion 3D de la persona permite medir proporciones corporales en aplicaciones de e-commerce, sastreria virtual o salud.
- Realidad aumentada y efectos: el pointmap por pixel en coordenadas de camara se puede usar para insertar objetos virtuales coherentes con la profundidad de la persona en aplicaciones moviles.
- Vision por computador para investigacion: benchmark y estudio de metodos de reconstruccion monocular human-centric, con la ventaja de disponer de variantes de distinto tamano para comparativa controlada.
- Control de calidad en produccion audiovisual: deteccion de errores de segmentacion o geometria en tomas de personas mediante la coherencia del pointmap estimado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 21.4 GB solo para pesos (tamano del repo), lo que exige al menos 24 GB de VRAM y margen adicional para activaciones a resolucion 1024x768; como referencia, una RTX 4090 (24 GB) puede quedar muy justa o no caber para la carga completa en precision de 16 bits.
- GPU recomendadas: A100 40/80 GB, H100, o configuraciones multi-GPU para el checkpoint de 5B.
- Consumer GPU: previsiblemente no cabe en tarjetas de 8-16 GB sin cuantizacion, aunque la cuantizacion no esta documentada en la informacion disponible; las variantes 0.4B y 0.8B de la familia Sapiens2 son mas adecuadas para GPUs de consumo.
- Opciones de despliegue: el repositorio oficial de Sapiens2 (github.com/facebookresearch/sapiens2) proporciona scripts de demo en `sapiens/dense/scripts/demo/pointmap.sh`. No se documenta soporte para vLLM, Ollama, TGI ni llama.cpp (son frameworks de texto y este es un modelo de vision).
- Latencia y throughput: no disponibles en la informacion proporcionada. El coste computacional declarado es de 15.722 TFLOPs por inferencia a 1024x768.

## Comparativa con modelos similares

| Modelo | Parametros | FLOPs | Embed dim | Capas | Heads | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Sapiens2-0.4B Pointmap | 0.398 B | 1.260 T | 1024 | 24 | 16 | sapiens2-license | Hugging Face (facebook) |
| Sapiens2-0.8B Pointmap | 0.818 B | 2.592 T | 1280 | 32 | 16 | sapiens2-license | Hugging Face (facebook) |
| Sapiens2-1B Pointmap | 1.462 B | 4.715 T | 1536 | 40 | 24 | sapiens2-license | Hugging Face (facebook) |
| **Sapiens2-5B Pointmap** | **5.071 B** | **15.722 T** | **2432** | **56** | **32** | sapiens2-license | Hugging Face (Amr-185 y facebook) |

No se dispone de datos de benchmarks ni de modelos externos comparables de estimacion de pointmaps human-centric en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al estar entrenado sobre imagenes centradas en personas, el rendimiento fuera de ese dominio (escenas, objetos) no esta garantizado.
- Riesgo de alucinacion geometrica: al predecir coordenadas 3D por pixel sin datos de profundidad explicitos, puede generar geometrias plausibles pero incorrectas en oclusiones, ropa holgada o poses extremas.
- Contexto y dominio: es un modelo de vision pura; no procesa texto ni mantiene contexto conversacional.
- Restricciones de licencia: la licencia sapiens2-license ("other") debe revisarse antes de uso comercial; no es una licencia permisiva estandar tipo Apache 2.0 o MIT.
- Repositorio de terceros: este checkpoint esta redistribuido por Amr-185 (0 descargas, 0 likes en el momento del registro); el modelo original y con mayor trazabilidad es el publicado por facebook/sapiens2-pointmap-5b.
- Despliegue: el checkpoint requiere el repositorio de codigo oficial de Sapiens2 y no se documenta soporte de frameworks de inferencia de texto.
- Coste computacional: 15.722 TFLOPs por inferencia a 1024x768 lo hace poco adecuado para despliegue en tiempo real en hardware de consumo.

## Enlaces

- Repositorio Hugging Face (esta ficha): https://huggingface.co/Amr-185/sapiens2-pointmap-5b
- Modelo original de Meta: https://huggingface.co/facebook/sapiens2-pointmap-5b
- Backbone preentrenado base: https://huggingface.co/facebook/sapiens2-pretrain-5b
- Paper: https://arxiv.org/pdf/2604.21681
- Pagina del proyecto: https://rawalkhirodkar.github.io/sapiens2
- Codigo: https://github.com/facebookresearch/sapiens2
- Licencia: https://github.com/facebookresearch/sapiens2/blob/main/LICENSE.md
- Guia de estimacion de pointmap: https://github.com/facebookresearch/sapiens2/blob/main/docs/POINTMAP.md
- Coleccion Sapiens2: https://huggingface.co/collections/facebook/sapiens2
