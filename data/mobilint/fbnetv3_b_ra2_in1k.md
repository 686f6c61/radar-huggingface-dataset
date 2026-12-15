# mobilint/fbnetv3_b_ra2_in1k

## Resumen

`mobilint/fbnetv3_b_ra2_in1k` es una compilación del clasificador de imágenes FBNetV3-B (variante `ra2_in1k` de la librería timm) publicada por Mobilint para su runtime de inferencia en NPU. El modelo original procede del repositorio `huggingface/pytorch-image-models` (timm) y fue entrenado sobre ImageNet-1k; Mobilint lo distribuye en su formato propietario MXQv7 dentro del directorio `aries-rb/`, empaquetado para su despliegue en el hardware Aries-RB.

Se trata de una red convolucional de búsqueda neuronal (NAS) de la familia FBNetV3, orientada a clasificación de imágenes de 1000 clases con un coste computacional bajo, lo que la hace adecuada para inferencia en el borde. El artefacto publicado ocupa 11.241.609 bytes (aproximadamente 10,7 MiB) y reporta una precisión top-1 de 0,78412 sobre las 50.000 imágenes de validación de ImageNet, con una retención del 99,06 % respecto al modelo de referencia.

La relevancia de esta ficha es acotada: no es un modelo generativo ni multimodal, sino un checkpoint compilado para un runtime concreto. Resulta útil para quienes despliegan clasificación de imágenes en aceleradores Mobilint o necesitan una referencia de precisión top-1 verificada con un protocolo reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FBNetV3-B (red convolucional obtenida por Neural Architecture Search, familia FBNetV3 de timm) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imagen única) |
| Tipos de cuantizacion | no disponible (artefacto compilado en formato MXQv7; modos soportados: `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (etiquetas de clase de ImageNet-1k en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | MXQv7 (directorio `aries-rb/`); etiqueta `onnx` en los tags del repositorio |

## Arquitectura y entrenamiento

FBNetV3-B es una red neuronal convolucional descubierta mediante búsqueda de arquitectura (NAS) y publicada en la familia FBNetV3 de timm. El sufijo `ra2_in1k` indica que el checkpoint se entrenó con el esquema de aumento de datos RandAugment (configuración `ra2`) sobre ImageNet-1k, el conjunto estándar de 1.000 clases y aproximadamente 1,28 millones de imágenes de entrenamiento. No se dispone en la información proporcionada de detalles sobre el número exacto de tokens/imágenes vistas, la composición del dataset más allá de ImageNet-1k, ni si se aplicaron etapas de ajuste fino adicionales.

La innovación relevante de esta publicación no está en la arquitectura, sino en el proceso de compilación: Mobilint empaqueta el checkpoint en MXQv7 mediante su toolchain (hash `2ce0bc8a4676`, release 1.5.1, ejecución `20261205T111608Z-1b772ea7`) con el esquema de inferencia `all` y cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`). El resultado se valida con una comprobación de release que mide la precisión top-1 sobre ImageNet y calcula la retención frente al modelo de referencia (99,06 %). El SHA-256 del artefacto es `85297dd9e0a5af71855d349fcf5d2f35a0ecb5dd064cee47a7be09335ef4610b`.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k (top-1 reportado de 0,78412).
- Inferencia optimizada para el runtime de Mobilint en hardware Aries-RB, con selección de modo de ejecución (`single`, `multi`, `global4`, `global8`).
- No soporta generación de texto, razonamiento, código ni matemáticas: es un modelo exclusivamente discriminativo de visión.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- No dispone de capacidades multilingües más allá de las etiquetas de clase de ImageNet.
- No dispone de modo de pensamiento, visión generativa, audio ni otras modalidades.

## Casos de uso

- Clasificación de imágenes en el borde con aceleradores Mobilint: el checkpoint está compilado en MXQv7 para Aries-RB, por lo que se carga directamente en el runtime sin conversión adicional y se ejecuta en uno de los cuatro modos soportados según el presupuesto de latencia.
- Etiquetado automático de grandes volúmenes de imágenes: con una top-1 de 0,78412 sobre ImageNet, el modelo sirve para preetiquetar conjuntos de datos y reducir el trabajo manual de anotación, dejando la revisión humana para los casos de baja confianza.
- Filtrado y moderación de contenido visual en pipelines de ingesta: clasificar imágenes entrantes en las 1.000 categorías de ImageNet permite descartar o enrutar contenido antes de etapas más costosas.
- Clasificación en dispositivos con recursos limitados: al ser una red FBNetV3-B de coste computacional bajo, es adecuada para cámaras inteligentes, sistemas de control de calidad en línea de producción o dispositivos IoT con NPU.
- Verificación de precisión en integración continua: el protocolo de evaluación reproducible (ImageNet val, 50.000 muestras, SHA-256 de anotaciones y lista de muestras) permite usar el modelo como referencia para detectar regresiones del toolchain de compilación.
- Búsqueda visual y organización de bibliotecas de imágenes: generar etiquetas top-k por imagen para indexar y recuperar contenido por categoría en sistemas de gestión documental o archivos fotográficos.
- Prototipado de clasificadores específicos: usar el checkpoint como base congelada para extraer características y entrenar cabezas lineales en dominios concretos, siempre que la licencia Apache-2.0 y las condiciones del dataset de origen lo permitan.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,78412 | val, 50.000 muestras | Release check 1.5.1, run `20261205T111608Z-1b772ea7`, toolchain `2ce0bc8a4676` |
| ImageNet-1k | Retención top-1 | 99,06 % | val | Respecto al modelo de referencia |

No se han publicado en la información disponible resultados adicionales (top-5, throughput, latencia) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto pesa 11.241.609 bytes (aproximadamente 10,7 MiB), por lo que el peso en memoria es reducido, pero no se especifica el consumo de memoria de activaciones ni el formato interno de MXQv7.
- GPU recomendadas: no disponible. El modelo está compilado para el acelerador Aries-RB de Mobilint, no para GPU de propósito general.
- Compatibilidad con GPU de consumo: no disponible; el formato MXQv7 requiere el runtime de Mobilint y no se distribuye en GGUF, safetensors ni ONNX estándar en este repositorio.
- Opciones de despliegue: runtime de Mobilint con soporte de MXQv7 y modos `single`, `multi`, `global4` y `global8`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/fbnetv3_b_ra2_in1k | no disponible | no aplica | Top-1 0,78412 en ImageNet-1k | apache-2.0 | Hugging Face (formato MXQv7) |
| timm/fbnetv3_b.ra2_in1k | no disponible | no aplica | no disponible en la información proporcionada | apache-2.0 | Hugging Face (checkpoint original de timm) |
| Otras variantes FBNetV3 de timm | no disponible | no aplica | no disponible | apache-2.0 | Hugging Face |

La única comparación directa documentada es con el checkpoint original de timm del que deriva; la información proporcionada no incluye métricas de ese checkpoint ni de alternativas de la misma categoría (por ejemplo, otras redes de clasificación de imagen de coste similar).

## Limitaciones y advertencias

- El modelo está compilado en formato MXQv7 y depende del runtime de Mobilint; no es portable a otros frameworks sin reconversión.
- Solo clasifica en las 1.000 clases de ImageNet-1k; no generaliza a categorías fuera de ese vocabulario sin ajuste fino.
- Riesgo de alucinación en el sentido de falsos positivos de clase: una top-1 de 0,78412 implica que aproximadamente una de cada cinco imágenes se clasifica incorrectamente, por lo que no debe usarse como única fuente de decisión en aplicaciones críticas.
- Sesgos conocidos: no se documentan en la información proporcionada, pero hereda los sesgos de ImageNet-1k en cuanto a distribución de clases y representación demográfica.
- Restricciones de licencia: el código de timm y la model card declaran Apache-2.0; el dataset de entrenamiento es ImageNet-1k y no se registró un análisis de términos del dataset en el onboarding, por lo que conviene revisar las condiciones de uso de ImageNet-1k antes de un despliegue comercial.
- La publicación no otorga derechos adicionales sobre la licencia upstream de timm.
- No se dispone de información sobre cuantización, latencia ni consumo energético, datos relevantes para planificar producción.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/fbnetv3_b_ra2_in1k
- Checkpoint original de timm: https://huggingface.co/timm/fbnetv3_b.ra2_in1k/blob/41fc9b427ca1b8a2293e1e79b54ccd30b22bc536/README.md
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Directorio del modelo en el archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/fbnetv3_b_ra2_in1k
