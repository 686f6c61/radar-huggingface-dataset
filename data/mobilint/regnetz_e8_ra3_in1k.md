# mobilint/regnetz_e8_ra3_in1k

## Resumen

`mobilint/regnetz_e8_ra3_in1k` es una conversión y empaquetado del modelo de clasificación de imágenes RegNetZ-E8 con entrenamiento RandAugment 3 e inicialización en ImageNet-1k, originalmente publicado en la biblioteca `timm` de Hugging Face. El modelo lo redistribuye Mobilint dentro de su formato propietario MXQ (MXQv7) para su plataforma de aceleración Aries-RB, orientada a inferencia de bajo consumo en hardware de borde.

Se trata de una red convolucional de la familia RegNet (diseño guiado por búsqueda de arquitectura) especializada en clasificación de imágenes en 1.000 clases de ImageNet. La ficha publicada documenta una precisión top-1 de 0,84656 sobre las 50.000 muestras de validación de ImageNet, con una retención del 99,55 % respecto al modelo de referencia tras la conversión al formato MXQ.

Su relevancia radica en que ofrece un checkpoint ya compilado y verificado para los modos de ejecución `single`, `multi`, `global4` y `global8` del acelerador Aries-RB, lo que simplifica el despliegue en placas de borde sin necesidad de recompilar desde PyTorch. No es un modelo generativo: no dispone de contexto, tokenizador ni capacidades lingüísticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de la familia RegNet (RegNetZ-E8, variante con RandAugment 3) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (formato propietario MXQv7; no se documentan niveles de cuantización) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); checkpoint original en timm en formato PyTorch |
| Tamano del repositorio | 0,5 GB (521.724.839 bytes, SHA-256 `f072537d4e12491546d1a601f4cb3f20b9997b19dd7aa7323a4c482555d9c03c`) |
| Tarea | Clasificación de imágenes (ImageNet-1k, 1.000 clases) |
| Modos de ejecución soportados | `single`, `multi`, `global4`, `global8` |

## Arquitectura y entrenamiento

El modelo pertenece a la familia RegNet, redes convolucionales cuyo diseño de bloques y anchuras se obtiene mediante búsqueda de arquitectura guiada por principios estadísticos. La variante `regnetz_e8` corresponde a un bloque de la serie RegNetZ con aproximadamente 24 millones de parámetros según la nomenclatura estándar de timm, aunque la ficha de Mobilint no publica el recuento exacto. El sufijo `ra3` indica que el entrenamiento empleó RandAugment con magnitud 3, y `in1k` que el conjunto de datos es ImageNet-1k.

El entrenamiento se realizó sobre ImageNet-1k (1,28 millones de imágenes de entrenamiento, 50.000 de validación) siguiendo la receta estándar de timm para modelos de clasificación. No se documentan en la información disponible detalles sobre el número de épocas, la composición exacta del dataset, el uso de técnicas de regularización específicas ni si hubo destilación o ajuste fino posterior. La conversión a MXQv7 se realizó con la herramienta de release check 1.5.1 de Mobilint (run `20261205T111608Z-4cff6bfc`, toolchain `2ce0bc8a4676`), que valida la precisión tras la compilación.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Inferencia optimizada para el acelerador Aries-RB de Mobilint en cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`).
- Ejecución en hardware de borde de bajo consumo, orientada a despliegues con restricciones de potencia y latencia.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No soporta tool calling, function calling ni agentes.
- No tiene capacidades multilingües ni de procesamiento de lenguaje natural.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el modelo se ejecuta sobre el acelerador Aries-RB en modo `single` o `multi`, adecuado para cámaras inteligentes, sensores industriales o dispositivos IoT que necesitan etiquetar imágenes localmente sin conexión a la nube.
- Control de calidad en líneas de producción: clasificación de piezas o productos en tiempo real con latencia baja gracias a la compilación MXQ, que evita la sobrecarga de un runtime de PyTorch completo.
- Filtrado y organización de galerías fotográficas: etiquetado automático de imágenes en aplicaciones de gestión de medios, usando las 1.000 clases de ImageNet como taxonomía base.
- Sistemas de vigilancia con clasificación de escenas: detección de categorías genéricas (vehículos, animales, objetos) en flujos de vídeo en el borde, con el modo `global4` o `global8` para repartir la carga entre varios núcleos del acelerador.
- Prototipado de pipelines de visión en investigación: punto de partida con precisión top-1 de 0,84656 para comparar arquitecturas RegNet frente a otros backbones en entornos con hardware Mobilint.
- Clasificación previa en cadenas de visión más complejas: uso del modelo como extractor de etiquetas gruesas antes de un modelo especializado (detección, segmentación o reconocimiento fino) en una arquitectura en cascada.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,84656 | 50.000 muestras de validación | Release check 1.5.1, run `20261205T111608Z-4cff6bfc` |
| ImageNet-1k | Retención top-1 | 99,553 % | 50.000 muestras | Respecto al checkpoint original tras conversión a MXQv7 |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo está compilado para el acelerador Aries-RB de Mobilint, no para GPU convencional; el tamaño del artefacto MXQ es de 521.724.839 bytes (aproximadamente 0,5 GB).
- GPU recomendadas: no aplica; el formato MXQv7 es específico de la plataforma Aries-RB. No se documenta ejecución en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; no se ha publicado soporte para CUDA ni para llama.cpp/Ollama.
- Opciones de despliegue: runtime de Mobilint para Aries-RB con los modos `single`, `multi`, `global4` y `global8`. No se documentan vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| mobilint/regnetz_e8_ra3_in1k | no disponible (RegNetZ-E8) | no aplica | 0,84656 | Apache-2.0 | MXQv7, específico Aries-RB |
| timm/regnetz_e8.ra3_in1k | no disponible en la ficha | no aplica | no disponible en la ficha | Apache-2.0 | PyTorch, disponible en Hugging Face |
| Otras variantes RegNetZ de timm | no disponible | no aplica | no disponible | Apache-2.0 | PyTorch |

La comparativa se limita al checkpoint original de timm, del que este modelo es una conversión. No se dispone de datos de benchmarks de alternativas en la información proporcionada para establecer una comparación cuantitativa con otros backbones (ResNet, EfficientNet, ConvNeXt).

## Limitaciones y advertencias

- El modelo está restringido a clasificación de imágenes en las 1.000 clases de ImageNet-1k; no generaliza a categorías fuera de ese vocabulario sin reentrenamiento.
- El formato MXQv7 es propietario de Mobilint y solo es ejecutable en la plataforma Aries-RB; no hay portabilidad documentada a GPU estándar ni a runtimes abiertos.
- No se documentan sesgos específicos del modelo, pero hereda los sesgos de ImageNet-1k, con desequilibrios conocidos entre clases y dominios.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en imágenes fuera de distribución o con oclusión.
- La licencia Apache-2.0 permite uso comercial, pero el código de timm y el checkpoint original mantienen sus propios términos; la publicación de Mobilint no concede derechos adicionales.
- No se registraron términos del dataset en el onboarding; el uso de ImageNet-1k puede estar sujeto a condiciones adicionales según el caso de uso.
- La retención del 99,55 % indica una pérdida mínima de precisión tras la conversión, pero no se documenta el impacto en latencia ni en consumo energético.
- No se dispone de información sobre el número exacto de parámetros, lo que dificulta estimar requisitos de memoria con precisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/regnetz_e8_ra3_in1k
- Checkpoint original en timm: https://huggingface.co/timm/regnetz_e8.ra3_in1k/blob/ec42748228dc3cb611f219bcffae48286378e49d/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/regnetz_e8_ra3_in1k
