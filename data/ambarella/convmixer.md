# Ambarella/ConvMixer

## Resumen

ConvMixer es una arquitectura de visión por ordenador presentada en el artículo "Patches Are All You Need?" (arXiv:2201.09792) que sustituye la mezcla de tokens de los Vision Transformers por convoluciones profundas de kernel grande. Este repositorio de Ambarella contiene la variante ConvMixer-768/32: 768 canales de características, parches de 32×32, kernel de 7×7 y función de activación ReLU, entrenada sobre ImageNet a resolución 3×224×224.

El interés de esta publicación no es la arquitectura original (de 2022) sino su empaquetado para los aceleradores de visión Cooper de Ambarella (N1-655, X7, CV7, CV72 y CV75), con binarios optimizados y en activaciones fp16 para cada dispositivo. Resulta relevante para quien necesite ejecutar clasificación de imágenes en hardware de borde de bajo consumo con un modelo de pesos abiertos y sin dependencia de GPUs de datacenter.

ConvMixer no es un modelo generativo ni multimodal: es un backbone/clasificador de imágenes puro. Carece de tokenizador, de ventana de contexto textual y de capacidades de tool calling, por lo que las filas correspondientes de la tabla se marcan como no disponibles o no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvMixer (convoluciones depthwise de kernel grande para mezcla espacial y convoluciones 1×1 para mezcla de canales; variante 768/32 con kernel 7×7, parches de 32×32 y ReLU) |
| Parametros totales | No disponible en la informacion proporcionada (la model card no indica cifra; el repo ocupa 0,2 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada de imagen 3×224×224) |
| Tipos de cuantizacion | Dos formatos por dispositivo: "Amba_optimized" (compresion propietaria Ambarella) y "Activation_fp16" |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (.pth.tar de referencia) y binarios propietarios .bin para Cooper SDK/Foundry (N1-655, X7, CV7, CV72, CV75) |

## Arquitectura y entrenamiento

ConvMixer es un transformer-like sin mecanismo de atención: aplica una convolución depthwise de kernel grande (7×7) sobre parches de 32×32 para mezclar información espacial y convoluciones punto a punto (1×1) para mezclar canales, con conexiones residuales y normalización por lotes. El artículo original "Patches Are All You Need?" sostiene que la mezcla de parches, más que el mecanismo de atención, explica buena parte del rendimiento de los Vision Transformers.

La model card indica que los pesos son los de la implementación oficial de locuslab (`convmixer_768_32_ks7_p7_relu`), entrenados sobre ImageNet a resolución 3×224×224. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset más allá de ImageNet, ni el uso de RLHF, DPO o técnicas de alineación (no aplican a un clasificador de imágenes). Tampoco se detalla el proceso de cuantización o compresión empleado para generar los binarios "Amba_optimized".

## Capacidades

- Clasificación de imágenes: el modelo está entrenado para clasificación sobre ImageNet y actúa como clasificador de 224×224 en color RGB.
- Backbone de visión: puede usarse como extractor de características para tareas downstream (detección, segmentación, recuperación), según la model card.
- Ejecución en hardware de borde: dispone de binarios específicos para los aceleradores Cooper de Ambarella.
- No soporta generación de texto, razonamiento, código, matemáticas, visión multimodal, tool calling, agentes, capacidades multilingües ni modo "thinking".

## Casos de uso

- Clasificación de imágenes en cámaras inteligentes: ejecutando el binario para N1-655 o CV72 dentro del SDK Cooper, el modelo clasifica fotogramas a 224×224 en el propio dispositivo, sin salida a la nube.
- Vigilancia y control de accesos: el clasificador puede etiquetar escenas o equipos en dispositivos de borde, filtrando eventos antes de enviar alertas a un servidor.
- Investigación en visión por ordenador: la implementación PyTorch oficial sirve como referencia reproducible para comparar arquitecturas sin atención frente a Vision Transformers con el mismo parches 32×32.
- Prototipado de productos de consumo: la ligereza computacional de ConvMixer-768/32 permite iterar sobre clasificación de objetos o calidad de imagen en prototipos con GPUs de gama media.
- Sistemas de inspección industrial: el clasificador puede identificar defectos o categorías visuales en línea de producción cuando el hardware soporta el formato de binario de Ambarella.
- Recuperación de imágenes y etiquetado automático: las características intermedias del modelo pueden indexar bibliotecas de imágenes o generar etiquetados aproximados para datasets internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de exactitud sobre ImageNet ni comparativas numéricas con otros modelos; tampoco hay datos de latencia o throughput para los dispositivos Cooper.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (0,2 GB) da una cota superior orientativa de los pesos, pero no se desglosa el tamaño de cada variante.
- GPU recomendadas: el modelo está pensado para los aceleradores de borde de Ambarella (N1-655, X7, CV7, CV72, CV75), con binarios propios. Para la implementación PyTorch no se indican GPUs recomendadas.
- Capacidad consumer: es un modelo de visión de tamaño moderado y debería ejecutarse en GPUs de consumo actuales, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: Cooper SDK 3.0.0 y Cooper Foundry 3.0 para los binarios .bin; PyTorch para los pesos de referencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ConvMixer-768/32 (Ambarella) | No disponible | Imagen 3×224×224 | No disponible | Hugging Face, binarios Ambarella | Variante oficial de locuslab empaquetada para hardware Cooper |
| Vision Transformer (ViT-B/16) | No disponible en la informacion | Imagen 224×224 | No disponible | Amplia | Alternativa con atención y parches 16×16; no hay comparativa publicada aqui |
| ResNet-50 | No disponible en la informacion | Imagen 224×224 | No disponible | Amplia | CNN clasica frente a ConvMixer; sin datos comparativos en la informacion disponible |

La model card no ofrece comparativas con otros modelos; los datos de esta tabla no están respaldados por la información proporcionada y se indican como "no disponible" cuando corresponde.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no tiene tokenizador, ventana de contexto ni capacidades de generación de texto, tool calling o agentes.
- Orientado a clasificación: cualquier uso fuera de clasificación o extracción de características requiere entrenamiento adicional.
- Licencia no especificada: la ausencia de licencia impide asumir un uso comercial libre; hay que consultar al autor antes de desplegar en producción.
- Sesgos desconocidos: no hay información sobre composición del dataset, sesgos demográficos ni evaluación de robustez.
- Riesgo de alucinación: aplica a clasificadores de imágenes, pero no hay evaluación publicada de tasas de error ni de comportamiento ante entradas fuera de dominio.
- Dispensión de cuantización propietaria: los binarios "Amba_optimized" no son reproducibles de forma independiente y dependen del SDK Cooper.
- Repositorio con muy pocas descargas y sin likes: no hay evidencia pública de uso extensivo o validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ambarella/ConvMixer
- Artículo original: https://arxiv.org/abs/2201.09792
- Código de referencia de locuslab: https://github.com/locuslab/convmixer
- Pesos originales: https://github.com/locuslab/convmixer/releases/download/v1.0/convmixer_768_32_ks7_p7_relu.pth.tar
- Dataset ImageNet: https://image-net.org
