# fastforks/cellpose-sam

## Resumen

Cellpose-SAM es un modelo de segmentación de instancias de células y núcleos en imágenes de microscopía 2D, desarrollado originalmente por Pachitariu, Rariden y Stringer (MouseLand / HHMI Janelia) en 2025. Resuelve el problema de la segmentación celular generalista: un único modelo que funciona sobre fluorescencia, campo claro, contraste de fases, tejidos y bacterias sin necesidad de ajustar canales ni diámetros, a diferencia de las versiones clásicas de Cellpose.

Arquitectónicamente emplea un codificador SAM ViT-L con parche de tamaño 8 que predice flujos por píxel hacia el centro de cada célula y una probabilidad de célula sobre teselas de 256 x 256; el agrupamiento de píxeles siguiendo esos flujos produce las instancias. La variante aquí descrita, publicada por el usuario fastforks, no aloja pesos propios: es una model card que referencia los pesos originales de `mouseland/cellpose-sam` y los valida mediante SHA-256, además de ofrecer implementaciones alternativas (`portable` y `kernels`) con paridad numérica frente al código original.

Su relevancia actual radica en que elimina la parametrización manual (canal, diámetro) que tradicionalmente requería Cellpose, y en que la implementación de fastforks demuestra que el modelo puede ejecutarse en una GPU de consumo (RTX 5060 Ti de 16 GB) con imágenes de hasta 3000x4000 píxeles, manteniendo precisión equivalente al código de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM ViT-L (encoder) con cabecera de flujos por píxel y probabilidad de célula; parche 8; teselas de 256x256 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada de cualquier H x W >= 32, con padding a múltiplo de 32 |
| Tipos de cuantizacion | fp32 y fp16 (soportados en las variantes portable y kernels); no se documentan cuantizaciones int8/int4 |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | BSD-3-Clause (código y pesos); el conjunto de entrenamiento incluye datos no comerciales |
| Formato de pesos | pesos originales del autor (`cpsam`, formato nativo de Cellpose); el repositorio no aloja pesos |

## Arquitectura y entrenamiento

El modelo sigue un esquema de segmentación por flujos: un encoder SAM ViT-L inicializado desde SAM (SA-1B) procesa teselas de 256x256 con parche 8 y produce, por un lado, un campo de flujos que apunta al centro de cada célula y, por otro, una probabilidad de célula por píxel. El agrupamiento de píxeles siguiendo los flujos genera las instancias finales, devolviendo por cada célula su máscara al tamaño de entrada, su caja delimitadora y la probabilidad media como puntuación.

El entrenamiento emplea un conjunto agregado de aproximadamente 22.000 imágenes procedente de Cellpose (cyto2, nuclei), TissueNet, LIVECell, Omnipose, DeepBacs, YeaZ y el reto de segmentación celular de NeurIPS 2022. La innovación principal es la eliminación de los ajustes de canal y diámetro: un único modelo generalista sustituye a los modelos especializados por modalidad. La variante de fastforks añade implementaciones `portable` y `kernels` verificadas contra las salidas de referencia del código original (diferencia máxima <= 0,002 en CPU float32).

## Capacidades

- Segmentación de instancias de células y núcleos en imágenes de microscopía 2D.
- Funciona sobre fluorescencia, campo claro, contraste de fases, tejidos y bacterias sin configuración de canal ni diámetro.
- Devuelve por cada célula: máscara a tamaño de entrada, caja delimitadora, etiqueta de clase (`cell`) y puntuación (probabilidad media de célula).
- Entrada de cualquier resolución H x W >= 32, con padding automático a múltiplo de 32.
- Ejecución en fp32 y fp16, con backend `portable` y backend `kernels` (este último con kernels publicados en `fastforks/kernels`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.

## Casos de uso

- Análisis de imágenes de microscopía en laboratorio: conteo y segmentación automática de células en placas de fluorescencia, sustituyendo el ajuste manual de diámetro y canal por un modelo generalista.
- Citometría de imagen de alto rendimiento: procesamiento por lotes de miles de imágenes de campo claro o contraste de fases en pipelines de investigación, con salida estructurada (cajas, máscaras, puntuaciones).
- Segmentación de núcleos en datasets públicos (por ejemplo, Data Science Bowl 2018): el modelo alcanza AP@0.5 de 85,8 % en la variante portable, adecuado para tareas de benchmarking reproducibles.
- Análisis de tejidos en patología computacional: segmentación de células en imágenes de tejido teñido, donde la ausencia de configuración de canal simplifica el despliegue sobre modalidades heterogéneas.
- Microbiología y detección de bacterias: segmentación sobre imágenes de DeepBacs y datasets similares, útil en estudios de crecimiento y morfología bacteriana.
- Despliegue en estaciones de trabajo con GPU de consumo: con una RTX 5060 Ti de 16 GB se procesan imágenes de hasta 3000x4000 píxeles (4,1 GiB de pico asignado), lo que permite análisis local sin infraestructura de datacenter.
- Integración en pipelines de investigación reproducibles: la verificación SHA-256 de pesos y la paridad numérica frente al código original facilitan la validación en entornos de producción científica.

## Benchmarks y rendimiento

Precisión en el dataset público 2018 Data Science Bowl (núcleos, 134 imágenes de stage1_train), COCOeval con las 100 mejores detecciones por imagen; AP en IoU 0.5 / 0.75 / 0.9 / media 0.5-0.95 (%):

| Variante | original fp32 | original fp16 | portable | portable fp32 |
|---|---|---|---|---|
| cellpose-sam | 85,0 / 66,8 / 29,0 / 60,9 | 85,0 / 66,8 / 29,2 / 60,9 | 85,8 / 66,8 / 29,4 / 61,3 | 85,8 / 66,8 / 29,4 / 61,2 |

Rendimiento y memoria (RTX 5060 Ti 16 GB, sm_120):

| Modelo | Entrada | Tiempo original fp32 | Tiempo original | Tiempo portable | Tiempo kernels | Memoria pico portable (MiB) | Memoria pico kernels (MiB) |
|---|---|---|---|---|---|---|---|
| cellpose-sam | 2048x2048 (test Cellpose) | 9313 ms | 5948 ms | 3534 ms | no disponible | 6922 / 8428 | no disponible |
| cellpose-sam | 2048x2048 (sintética) | no disponible | no disponible | no disponible | 2127 ms | no disponible | 1425 / 1558 |

Arranque y primera llamada: carga de 2,13 s (original), 0,29 s (portable), 1,32 s (kernels); primera llamada de 1,08 s (original), 0,43 s (portable), 0,35 s (kernels). Con `torch.compile` sobre 383x512: 144 ms frente a 186 ms en portable; TensorRT falla por un tensor de forma dependiente de datos en `torch.export`.

## Requisitos de hardware

- VRAM estimada: 4,1 GiB de pico asignado para una imagen de 3000x4000 en fp16 (5,4 GiB reservados); 1,4-1,6 GiB para 2048x2048 en el backend `kernels`; 6,9-8,4 GiB reservados en portable para 2048x2048.
- GPU recomendadas: RTX 5060 Ti 16 GB (hardware de referencia de los benchmarks); cualquier GPU con al menos 8 GB de VRAM para imágenes medianas; A100/H100 no documentadas pero sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, con al menos 8-16 GB de VRAM según resolución de entrada.
- Opciones de despliegue: backend `portable` (PyTorch), backend `kernels`, `torch.compile`; TensorRT no soportado actualmente por el fallo de `torch.export`.
- Latencia y throughput: 3,5 s para 2048x2048 en portable, 2,1 s en kernels (sintética); 0,144 s con `torch.compile` sobre 383x512.

## Comparativa con modelos similares

| Modelo | Tipo | Configuración de canal/diámetro | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cellpose-SAM (este) | SAM ViT-L generalista | No requiere | BSD-3-Clause (datos de entrenamiento parcialmente no comerciales) | Pesos en `mouseland/cellpose-sam` |
| Cellpose clásico (cyto2, nuclei) | U-Net especializado | Requiere canal y diámetro | BSD-3-Clause | Repositorio MouseLand/cellpose |
| Omnipose | Modelo especializado | Requiere ajuste | no disponible en la información | Incluido como fuente de datos de entrenamiento |
| Segment Anything (SAM) | SAM ViT-L genérico | No específico para células | no disponible en la información | Pesos públicos de Meta |

La ventaja diferencial de Cellpose-SAM frente a Cellpose clásico y Omnipose es la ausencia de parametrización manual; frente a SAM genérico, su especialización en morfología celular y su salida directa de instancias con flujos.

## Limitaciones y advertencias

- El repositorio `fastforks/cellpose-sam` no contiene pesos: solo la model card y la lógica de descarga y verificación; requiere acceso a los pesos originales de `mouseland/cellpose-sam`.
- El conjunto de entrenamiento incluye datos no comerciales (LIVECell CC-BY-NC-4.0, TissueNet, dataset de Cellpose); aunque código y pesos son BSD-3-Clause, conviene revisar la implicación legal para uso comercial.
- Modelo de visión sin capacidades de lenguaje, tool calling ni razonamiento multi-paso.
- Sin datos publicados de sesgos, alucinación o rendimiento fuera de microscopía celular; no debe extrapolarse a otros dominios de imagen.
- TensorRT no soportado por el momento (fallo en `torch.export` con tensores de forma dependiente de datos).
- La información sobre idiomas y parámetros totales no está disponible en la documentación proporcionada.
- Nivel de madurez declarado como "experimental" por el autor de la variante.

## Enlaces

- Hugging Face (variante fastforks): https://huggingface.co/fastforks/cellpose-sam
- Pesos originales: https://huggingface.co/mouseland/cellpose-sam
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original de Cellpose: https://github.com/MouseLand/cellpose (commit a54cb48849b7)
- Benchmarks de fastforks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Model card original: https://huggingface.co/mouseland/cellpose-sam/blob/7c61431b5fbb078f3296754bd15d9f51b320f837/README.md
- Licencia del código original: https://github.com/MouseLand/cellpose/blob/a54cb48849b7e225a81e8e43dcb042d42427f543/LICENSE
