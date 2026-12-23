# mlboydaisuke/CLIPSeg-rd64-refined-ExecuTorch

## Resumen

CLIPSeg-rd64-refined-ExecuTorch es una exportación a formato ExecuTorch (`.pte`) del modelo CIDAS/clipseg-rd64-refined, un segmentador de imágenes de vocabulario abierto que genera máscaras binarias a partir de una descripción textual. El modelo base fue desarrollado por CIDAS y esta variante la publica el usuario mlboydaisuke, con el objetivo de ejecutarlo en dispositivos (on-device) mediante el runtime de PyTorch ExecuTorch y el backend XNNPACK, además de una variante Core ML para iOS.

La segmentación se divide en dos mitades: una torre de visión CLIP ViT-B/16 que procesa la imagen a 352x352 píxeles y produce tres activaciones intermedias, y una cabeza de segmentación que combina esas activaciones con los tokens del prompt (longitud fija de 77) para devolver logits por píxel. Esta separación permite calcular la parte cara (la visión) una sola vez por imagen y ejecutar la parte barata una vez por cada frase candidata.

Es relevante porque cubre un hueco que otros modelos de vocabulario abierto no cubren: Grounding DINO devuelve cajas y SAM devuelve máscaras a partir de clics, mientras que CLIPSeg devuelve una máscara a partir de una frase. Con 150,7 M de parámetros y licencia Apache 2.0, es una opción ligera para pipelines de segmentación por texto en entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/16 (torre de visión) + cabeza de segmentación con encoder de texto CLIP |
| Parametros totales | 150,7 M (modelo base CIDAS/clipseg-rd64-refined) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 77 tokens de texto (longitud fija de CLIP) |
| Tipos de cuantizacion | fp32, fp16; int8 dinámico evaluado pero no publicado |
| Idiomas soportados | no disponible (el encoder de texto es CLIP, multilingüe no confirmado) |
| Licencia | apache-2.0 |
| Formato de pesos | ExecuTorch `.pte` (XNNPACK y Core ML); pesos del modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de CLIPSeg: una torre de visión CLIP ViT-B/16 que extrae características de la imagen y una torre de texto CLIP que codifica el prompt. La versión exportada divide la inferencia en dos grafos: `clipseg_vision` recibe `pixel_values` de forma (1, 3, 352, 352) en fp32 y devuelve tres activaciones de forma (1, 485, 768) correspondientes a las capas 3, 6 y 9 del ViT; `clipseg_segment` recibe esas tres activaciones junto con `input_ids` de forma (1, 77) en int64 y devuelve logits de forma (1, 352, 352) en fp32.

La imagen se procesa a 352x352 mediante interpolación de los embeddings posicionales de CLIP (entrenado originalmente a 224). El prompt se tokeniza a longitud fija de 77 con padding, lo cual es seguro porque el encoder de texto de CLIP es causal y hace pooling en el token de fin de texto. La separación en dos grafos no altera la aritmética: la diferencia máxima absoluta frente al `forward` de un solo paso del modelo original es 0.000e+00 en todos los prompts probados. No se dispone de información sobre el dataset de entrenamiento ni sobre si hubo RLHF o DPO en el modelo base.

## Capacidades

- Segmentación de imágenes de vocabulario abierto a partir de una frase en texto.
- Clasificación zero-shot por píxel: el umbral `logits > 0` define la máscara y todo lo inferior es fondo.
- Reutilización de la pasada de visión: una pasada de ViT por imagen y una pasada barata por cada frase candidata.
- Ejecución on-device mediante ExecuTorch con backend XNNPACK y, para la mitad de segmentación, Core ML en iOS.
- No dispone de tool calling, modo de razonamiento, soporte de agentes ni capacidades de audio.
- No se documentan capacidades multilingües específicas.

## Casos de uso

- Segmentación interactiva por texto en aplicaciones móviles: en iOS, la mitad de segmentación en Core ML tarda 3,2 ms en Mac arm64, lo que permite probar varias frases sobre la misma imagen con una sola pasada de visión.
- Edición fotográfica selectiva: generar máscaras de "el cielo", "la hierba" o "un árbol" para aplicar ajustes locales de color o exposición sin selección manual.
- Anotación automática de datasets: preetiquetar objetos por clase textual en imágenes de entrenamiento y revisar después las máscaras umbralizadas a 0.
- Moderación o filtrado de contenido visual: generar máscaras de regiones sensibles descritas por texto para aplicar desenfoque selectivo.
- Robótica y visión embebida: segmentar objetos descritos por instrucción en dispositivos con recursos limitados, aprovechando que el modelo pesa 150,7 M de parámetros y existe build fp16 de 173,1 MB para visión y 129,6 MB para segmentación.
- Análisis de imágenes satelitales o aéreas: consultas textuales como "carretera" o "vegetación" para obtener máscaras por píxel en pipelines de teledetección.
- Búsqueda visual por región: combinar la máscara generada con recortes para indexar objetos descritos por texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible. La model card incluye métricas de fidelidad de la exportación frente al modelo eager:

| Build | Peor IoU de máscara vs eager |
|---|---|
| fp32 | 1.0000 |
| fp16 | 0.9974 |
| Core ML segment | 0.9994 |
| int8 (no publicado) | 0.9429 |

Tiempos de referencia en Mac arm64 (mediana de 10 ejecuciones):

| Mitad | Build | Tamano (MB) | Tiempo (ms) |
|---|---|---|---|
| vision | fp32 XNNPACK | 286,7 | 194,8 |
| vision | fp16 XNNPACK | 173,1 | 252,4 |
| segment | fp32 XNNPACK | 260,8 | 24,7 |
| segment | fp16 XNNPACK | 129,6 | 41,8 |
| segment | Core ML fp16 (iOS) | 132,2 | 3,2 |

Como referencia, Torch eager fp32 en la misma máquina tarda 53 ms en la mitad de visión y 19 ms en la de segmentación. La mitad de visión es 3,7 veces más lenta en XNNPACK que en eager, y la causa no está medida.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo base tiene 150,7 M de parámetros, por lo que en fp32 ocupa aproximadamente 600 MB y en fp16 unos 300 MB, más las activaciones intermedias (4,5 MB en total).
- GPU recomendadas: no disponible; el formato ExecuTorch está orientado a ejecución en CPU y dispositivos móviles (XNNPACK y Core ML), no a GPU de servidor.
- Cabe en GPU de consumo: sí, por tamaño, aunque el formato `.pte` de ExecuTorch no está pensado para CUDA.
- Opciones de despliegue: runtime de ExecuTorch con backend XNNPACK; Core ML para la mitad de segmentación en iOS; el modelo base CIDAS/clipseg-rd64-refined puede desplegarse con PyTorch, Transformers y, potencialmente, ONNX.
- Latencia y throughput: en Mac arm64, 194,8 ms (visión fp32) y 24,7 ms (segmentación fp32) por imagen y por frase; 3,2 ms para segmentación Core ML fp16 en iOS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Salida | Licencia |
|---|---|---|---|---|
| CLIPSeg-rd64-refined (este) | 150,7 M | 77 tokens + imagen 352x352 | Máscara por frase | Apache 2.0 |
| Grounding DINO | no disponible | texto + imagen | Cajas delimitadoras | no disponible |
| SAM (Segment Anything) | no disponible | clic o caja + imagen | Máscara | no disponible |
| EdgeTAM | no disponible | clic + imagen | Máscara | no disponible |

La diferencia clave es el tipo de salida: CLIPSeg devuelve máscaras a partir de frases, mientras que Grounding DINO devuelve cajas y SAM o EdgeTAM devuelven máscaras a partir de clics. No se dispone de datos comparativos de rendimiento entre ellos en la información proporcionada.

## Limitaciones y advertencias

- La mitad de visión es más lenta en XNNPACK que en eager (3,7 veces), y la causa no está medida; no conviene planificar el despliegue asumiendo aceleración en esa mitad.
- No existe build Core ML para la mitad de visión: Core ML rechaza grafos con nodos `_clone_dim_order` no contiguos, y el ViT los genera en la convolución de parches y en `interpolate_pos_encoding`.
- El build int8 no se publica: el peor IoU de máscara es 0,9429 frente a un umbral de 0,95, y el peor caso es la máscara más pequeña ("grass", 5% de la imagen). Además, la mitad de segmentación en int8 (141,6 MB) es mayor que en fp16 (129,6 MB) por la tabla de embeddings de texto de CLIP (49.408 x 512, 101 MB).
- La entrada debe preprocesarse a 352x352 con `CLIPSegProcessor`; alimentar 224 no da error pero produce una máscara a escala incorrecta.
- El prompt debe tokenizarse a longitud fija de 77; el padding posterior al token de fin de texto no afecta al resultado (diferencia medida de 6,676e-06).
- Riesgo de alucinación de máscaras: el modelo puede ignorar prompts que no reconoce (por ejemplo, "a road" devuelve 0% de píxeles en la imagen de prueba), lo que puede interpretarse erróneamente como ausencia del objeto.
- El umbral de decisión es `logits > 0`; no se documentan calibraciones alternativas.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base CIDAS/clipseg-rd64-refined.
- No se documentan sesgos conocidos ni cobertura lingüística del encoder de texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/CLIPSeg-rd64-refined-ExecuTorch
- Modelo base: https://huggingface.co/CIDAS/clipseg-rd64-refined
- Repositorio ExecuTorch: https://github.com/pytorch/executorch (referencia general del runtime)
- No se proporcionan papers, blogs, demos ni repositorios adicionales en la información disponible.
