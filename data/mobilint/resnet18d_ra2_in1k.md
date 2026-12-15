# mobilint/resnet18d_ra2_in1k

## Resumen

`mobilint/resnet18d_ra2_in1k` es una conversión y empaquetado del checkpoint `timm/resnet18d.ra2_in1k`, una red neuronal convolucional ResNet-18 con variante "d" (deep stem, mayor profundidad en la etapa inicial) entrenada sobre ImageNet-1k con el esquema de aumento de datos RandAugment2 y el pipeline de entrenamiento de la librería `timm`. El modelo original proviene de `huggingface/pytorch-image-models` y el repositorio lo publica la organización Mobilint como artefacto listo para su toolchain de inferencia, en formato propietario `MXQv7` en lugar de los habituales safetensors o GGUF.

La relevancia de esta ficha es acotada: no es un modelo generativo ni un LLM, sino un clasificador de imágenes pequeño (12,2 MB de pesos) destinado a ejecutarse en el runtime de Mobilint con modos de compilación `single`, `multi`, `global4` y `global8`. Su interés práctico radica en que ofrece una métrica de referencia verificable (top-1 de 0,73576 sobre las 50 000 imágenes de validación de ImageNet) junto con la retención del 99,72 % respecto al modelo original, lo que permite evaluar la fidelidad de la conversión.

El modelo no publica idiomas soportados ni datos de arquitectura detallados más allá de la categoría `resnet` declarada en el manifiesto, y su licencia Apache-2.0 se hereda del código de `timm` y de la model card del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 variante "d" (CNN con deep stem), categoría `resnet` según el manifiesto |
| Parametros totales | no disponible (el tamaño del artefacto es de 12 210 090 bytes, 12,2 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imágenes) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato `MXQv7` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (código de `timm`; la model card del checkpoint declara `apache-2.0`) |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`), SHA-256 `d19de3ac8f33e870dccbb79fb7a0056a88233fa32e970c9c7fda9471ac1eedf4` |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-18 en su variante "d", una modificación introducida en `timm` que incrementa la profundidad del stem inicial (tres convoluciones en lugar de una) para mejorar la representación de características de bajo nivel sin aumentar significativamente el coste computacional. El modelo se entrenó sobre ImageNet-1k con el recetario de `timm` que combina RandAugment2 (`ra2`) y resolución de entrada de 1k, de ahí el sufijo `ra2_in1k` del nombre.

No se dispone de información sobre el número exacto de tokens o épocas, la composición detallada del dataset más allá de la referencia a ImageNet-1k, ni sobre si se aplicaron técnicas de ajuste fino posteriores. El artefacto publicado es una conversión: el manifiesto declara `inference_scheme: all` y los modos soportados `single`, `multi`, `global4` y `global8`, que corresponden a esquemas de compilación del toolchain de Mobilint (release 1.5.1, toolchain `2ce0bc8a4676`). La conversión preserva el 99,72 % de la precisión top-1 del checkpoint original.

## Capacidades

- Clasificación de imágenes en 1 000 clases de ImageNet-1k (top-1 de 0,73576 sobre el conjunto de validación completo de 50 000 muestras).
- Extracción de características visuales mediante las representaciones internas de la CNN, aprovechables para tareas de transferencia.
- Inferencia en los cuatro modos de compilación declarados (`single`, `multi`, `global4`, `global8`), orientados a distintos esquemas de ejecución en el runtime de Mobilint.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües ni modos de pensamiento: es exclusivamente un clasificador de imágenes.
- No se declaran capacidades de visión más allá de la clasificación (sin detección, segmentación ni descripción de imágenes).

## Casos de uso

- Clasificación de imágenes en producción con el runtime de Mobilint: el modelo se carga en formato MXQv7 y se ejecuta en los modos `single`/`multi`/`global4`/`global8` según el hardware objetivo, con un top-1 de referencia de 0,73576 para validar la corrección de la integración.
- Filtrado y moderación de contenido visual: al ser un clasificador de 1 000 clases con 12,2 MB de pesos, puede emplearse como primera etapa de cribado en pipelines de moderación donde se requiera baja latencia y huella de memoria reducida.
- Clasificación en dispositivos con recursos limitados: el tamaño del artefacto (12,2 MB) permite desplegarlo en entornos embebidos o de borde siempre que el runtime de Mobilint esté disponible.
- Etiquetado automático de conjuntos de imágenes: uso como preetiquetador para acelerar la anotación de datasets internos antes de una revisión humana.
- Línea base de referencia en experimentos de conversión y cuantización: el campo `retention_percent` (99,72 %) y el SHA-256 permiten comparar la fidelidad de distintas conversiones del mismo checkpoint.
- Extracción de características para búsqueda visual: las activaciones de la CNN pueden alimentar índices vectoriales para recuperación de imágenes por similitud.
- Validación de toolchains de compilación: el modelo sirve como caso de prueba reproducible (run `20261205T111608Z-5b40cc9c`, toolchain `2ce0bc8a4676`) para verificar el correcto funcionamiento de nuevas versiones del compilador de Mobilint.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,73576 | 50 000 muestras (val completo) | Release check 1.5.1, run `20261205T111608Z-5b40cc9c` |
| ImageNet-1k | Retención top-1 | 99,72 % | — | Respecto al checkpoint original |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 12,2 MB de pesos en formato MXQv7, la huella de memoria es muy reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican modelos concretos; el artefacto está orientado al runtime de Mobilint y a sus modos de compilación (`single`, `multi`, `global4`, `global8`), por lo que la compatibilidad depende del soporte del toolchain en el hardware objetivo.
- Cabe en GPU consumer: sí, por tamaño de pesos (12,2 MB), siempre que el runtime de Mobilint soporte la GPU en cuestión.
- Opciones de despliegue: runtime de Mobilint con formato MXQv7; no se declaran exportaciones a vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador CNN).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/resnet18d_ra2_in1k | no disponible (12,2 MB en MXQv7) | no aplica | Top-1 0,73576 en ImageNet-1k | Apache-2.0 | Hugging Face, formato MXQv7 |
| timm/resnet18d.ra2_in1k | no disponible | no aplica | Checkpoint original del que deriva | Apache-2.0 | Hugging Face, formato timm/safetensors |
| Otras variantes ResNet-18 de timm | no disponible | no aplica | no disponible en la información proporcionada | Apache-2.0 | Hugging Face |

La comparativa se limita al checkpoint upstream y a variantes de la misma familia; no se dispone de datos de rendimiento de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes en 1 000 clases de ImageNet-1k; no genera texto ni responde a instrucciones.
- No se declaran idiomas soportados ni términos de uso del dataset de entrenamiento (la model card indica "No dataset terms finding was recorded at onboarding"), lo que introduce incertidumbre sobre restricciones derivadas de ImageNet-1k.
- La licencia Apache-2.0 se hereda del código de `timm` y de la model card del checkpoint; la publicación no otorga derechos adicionales.
- El formato de pesos es propietario (`MXQv7`) y requiere el runtime de Mobilint; no es directamente cargable en PyTorch, ONNX Runtime estándar ni llama.cpp.
- Riesgo de sesgo y alucinación: como clasificador, los sesgos relevantes son los del dataset ImageNet-1k (desequilibrio de clases, sesgos demográficos y culturales en las anotaciones); no se han publicado análisis de sesgo en la información disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- Las métricas publicadas corresponden a un único run de release check; no se documentan intervalos de confianza ni variabilidad entre ejecuciones.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/resnet18d_ra2_in1k
- Checkpoint upstream: https://huggingface.co/timm/resnet18d.ra2_in1k/blob/ad962375b19d6416bf7e99bfcad25c9510a3d96c/README.md
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/resnet18d_ra2_in1k
