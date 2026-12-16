# mobilint/tf_efficientnet_b4_ns_jft_in1k

## Resumen

`tf_efficientnet_b4_ns_jft_in1k` es una conversión y empaquetado del checkpoint de clasificación de imágenes EfficientNet-B4 con normalización de activaciones (`ns`) y preentrenamiento `jft_in1k`, originalmente publicado en la librería `timm` de Hugging Face. Lo publica la empresa Mobilint bajo su librería `mobilint` y el formato propietario MXQv7, orientado a su acelerador Aries-RB. El modelo resuelve la tarea de clasificación de imágenes en ImageNet-1k (1000 clases) y su interés principal no está en la arquitectura en sí, sino en que ofrece un artefacto ya compilado y verificado para despliegue en hardware de Mobilint, con métricas de fidelidad frente al checkpoint original.

Se trata de una red convolucional EfficientNet-B4 con mecanismo de atención squeeze-and-excitation y normalización de activaciones, entrenada sobre ImageNet-1k según la model card. El artefacto ocupa 27.515.532 bytes (aproximadamente 26,2 MiB) y soporta los modos de ejecución `single`, `multi`, `global4` y `global8` del runtime de Mobilint.

La relevancia actual es acotada pero concreta: para equipos que despliegan visión por computador en el acelerador Aries-RB, este paquete evita el paso de exportación y compilación, y viene acompañado de un informe de release check con precisión top-1 medida sobre las 50.000 muestras de validación de ImageNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B4 con normalización de activaciones (variante `ns`), convolucional con squeeze-and-excitation |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato MXQv7 ya compilado |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`), 27.515.532 bytes, SHA-256 `2fd6a70a616733d47d6af66f7432b47a9fe37e02dfecd25a1e1a51a9b38fac82` |

## Arquitectura y entrenamiento

EfficientNet-B4 es una red neuronal convolucional de la familia EfficientNet, que escala de forma compuesta profundidad, anchura y resolución de entrada mediante coeficientes derivados de una búsqueda de arquitectura. La variante `ns` aplica normalización de activaciones en lugar de la normalización por lotes estándar, lo que suele mejorar la transferencia y la estabilidad al reentrenar. El sufijo `jft_in1k` indica el protocolo de preentrenamiento de `timm`: preentrenamiento en el conjunto JFT seguido de ajuste fino en ImageNet-1k.

El entrenamiento declarado en la model card es ImageNet-1k; no se documentan en la información disponible el número de tokens o imágenes vistas, la composición detallada del dataset, ni si hubo etapas de ajuste con refuerzo o preferencias (no aplica en clasificación de imágenes). La innovación destacable de este paquete no es algorítmica sino de despliegue: el checkpoint se compila a MXQv7 para el acelerador Aries-RB con los modos `single`, `multi`, `global4` y `global8`, y se acompaña de un release check (versión 1.5.1, run `20261205T111608Z-262fad4a`, toolchain `2ce0bc8a4676`) que mide la precisión tras la compilación.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k.
- Inferencia optimizada para el acelerador Aries-RB de Mobilint mediante el formato MXQv7.
- Ejecución en cuatro modos de paralelismo/escala: `single`, `multi`, `global4` y `global8`.
- Extracción de características de imagen (representaciones intermedias) si el runtime lo expone, aunque no está documentado en la información disponible.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es un modelo exclusivamente de visión.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificación automática de imágenes en producción sobre hardware Aries-RB: el paquete MXQv7 elimina la necesidad de exportar y compilar el checkpoint, y el release check acredita una precisión top-1 de 0,84888 sobre las 50.000 muestras de validación de ImageNet.
- Triaje visual en pipelines industriales: con 26,2 MiB de artefacto y una red B4 de coste moderado, es adecuado para inspección de defectos o categorización de piezas en línea, siempre que las clases se ajusten mediante fine-tuning a un conjunto propio.
- Moderación y etiquetado de contenido en plataformas: clasificación previa de imágenes antes de pasar a modelos más costosos, usando la salida de 1000 clases como filtro grueso.
- Organización y búsqueda de bibliotecas de imágenes: etiquetado automático de archivos fotográficos para indexación y recuperación por categoría.
- Validación de modelos en borde: referencia de precisión para comparar el rendimiento de otras implementaciones o cuantizaciones del mismo EfficientNet-B4 sobre el mismo conjunto de validación.
- Investigación en visión por computador: punto de partida preentrenado en ImageNet-1k para transfer learning en tareas de clasificación con datasets propios más pequeños, aprovechando la normalización de activaciones de la variante `ns`.
- Monitorización de calidad de modelos desplegados: el informe de release check con `retention_percent` de 99,69 % en top-1 permite detectar degradaciones introducidas por la compilación o por cambios de toolchain.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | top-1 accuracy | 0,84888 | val, 50.000 muestras | Release check 1.5.1, run `20261205T111608Z-262fad4a`, toolchain `2ce0bc8a4676` |
| ImageNet-1k | retention top-1 | 99,69464931648423 % | val, 50.000 muestras | Fidelidad respecto al checkpoint de referencia |

No se han publicado en la información disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparaciones con modelos alternativos.

## Requisitos de hardware

- El artefacto está compilado para el acelerador Aries-RB de Mobilint; no se documenta su ejecución en GPU convencionales.
- VRAM estimada: no disponible. El tamaño del artefacto es de 27.515.532 bytes (aproximadamente 26,2 MiB), lo que da una cota inferior del espacio de pesos, pero no se especifica el consumo de memoria de activaciones ni el formato numérico interno.
- GPU recomendadas: no aplica según la información disponible; el destino declarado es Aries-RB.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; el formato MXQv7 es específico del runtime de Mobilint.
- Opciones de despliegue: runtime de Mobilint con soporte MXQv7 y modos `single`, `multi`, `global4` y `global8`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/tf_efficientnet_b4_ns_jft_in1k` | no disponible | imagen (resolución no especificada) | top-1 0,84888 en ImageNet-1k (release check) | Apache-2.0 | Hugging Face, formato MXQv7 para Aries-RB |
| `timm/tf_efficientnet_b4.ns_jft_in1k` | no disponible | imagen | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face, checkpoint original de timm |
| EfficientNet-B4 estándar (variante sin `ns`) | no disponible | imagen | no disponible en la informacion proporcionada | Apache-2.0 (código timm) | Hugging Face / timm |

La comparación directa más relevante es con el checkpoint original de `timm`, del que este paquete deriva: misma arquitectura y mismos pesos de partida, pero compilado a MXQv7 y con una retención de precisión top-1 del 99,69 % tras la conversión. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está restringido a clasificación de imágenes en las 1000 clases de ImageNet-1k; no generaliza a categorías fuera de ese vocabulario sin fine-tuning.
- Riesgo de sesgo heredado del conjunto de entrenamiento ImageNet-1k y del preentrenamiento JFT: las clases y la distribución de datos pueden infrarrepresentar determinadas categorías y contextos culturales.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza ante imágenes fuera de distribución; se recomienda calibrar umbrales y validar con datos propios.
- El formato MXQv7 y la carpeta `aries-rb/` implican dependencia del runtime y del hardware de Mobilint; la portabilidad a otras plataformas no está documentada.
- La licencia Apache-2.0 del checkpoint y del código de timm se mantiene; la publicación no concede derechos adicionales. No se registró un hallazgo sobre los términos del dataset de entrenamiento en el onboarding, por lo que conviene revisar las condiciones de uso de ImageNet-1k para usos comerciales.
- No se documentan la resolución de entrada esperada, el preprocesado exacto ni el formato numérico interno del artefacto compilado, lo que dificulta reproducir la evaluación fuera del release check.
- El repositorio figura con 0 descargas y 0 likes y con fechas de creación y actualización de diciembre de 2026; se trata de un artefacto recién publicado sin validación independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/tf_efficientnet_b4_ns_jft_in1k
- Checkpoint original en timm: https://huggingface.co/timm/tf_efficientnet_b4.ns_jft_in1k/blob/40be4c2e3f4a91b2d9772137bfc2ea959e6e5260/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/tf_efficientnet_b4_ns_jft_in1k
