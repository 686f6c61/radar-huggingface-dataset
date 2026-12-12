# homura12138/cellpose-dino-vitl1024-sem

## Resumen

Cellpose-DINO es un modelo de segmentación de instancias para imágenes de microscopía electrónica (EM). Lo desarrolla el equipo de UniEM (dptech-corp), con Yiming Li como primer autor, y se publica como parte del framework UniEM, un conjunto de herramientas para análisis cuantitativo a escala de imágenes de microscopía electrónica. El modelo recibe una micrografía electrónica como entrada y asigna una etiqueta distinta a cada instancia segmentada, resolviendo el problema clásico de separar objetos contiguos y de morfología variable en imágenes de alta resolución y bajo contraste.

Técnicamente combina un codificador DINOv3 ViT-L con la arquitectura de predicción de Cellpose-SAM. Esta release corresponde al checkpoint de 1024 píxeles y contiene pesos y configuración, con 303.363.264 parámetros en formato safetensors y un repositorio de 1,2 GB. Es relevante para el ámbito de la imagen científica porque traslada los codificadores auto-supervisados tipo DINO, habituales en visión general, a la segmentación de instancias en EM, un dominio donde los datasets anotados son escasos y las herramientas clásicas exigen ajuste fino por tipo de muestra.

La ficha se basa únicamente en la información disponible en Hugging Face y en la model card; no se han publicado en esa información resultados de benchmarks ni detalles completos de entrenamiento, por lo que varios apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador DINOv3 ViT-L con cabecera de predicción Cellpose-SAM |
| Parametros totales | 303.363.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada de imagen de 1024 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica, modelo de visión) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer de visión (ViT) de tipo DINOv3 en configuración Large, utilizado como codificador, acoplado a la arquitectura de predicción de Cellpose-SAM para producir máscaras de instancia. La entrada del checkpoint es una micrografía de 1024 píxeles, de ahí el sufijo del nombre. La combinación aprovecha las representaciones densas y auto-supervisadas de DINOv3 y el flujo de predicción de Cellpose, orientado a la segmentación de instancias celulares y estructuras similares.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones de decodificación. La model card remite al paper de UniEM (arXiv:2612.12645) para los detalles metodológicos, pero esos detalles no están incluidos en el material disponible.

## Capacidades

- Segmentación de instancias en micrografías electrónicas: asigna una etiqueta distinta a cada objeto segmentado.
- Procesamiento de imágenes de alta resolución (checkpoint de 1024 píxeles).
- Aprovechamiento de representaciones auto-supervisadas DINOv3 para generalizar a morfologías y contrastes propios de EM.
- Integración en el framework UniEM para análisis cuantitativo a escala.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, texto, audio ni modo thinking.
- Capacidades multilingües: no aplica, es un modelo de visión.

## Casos de uso

- Segmentación de células y orgánulos en micrografías de EM: el modelo recibe la imagen y devuelve máscaras de instancia, adecuado para conteo y morfometría automatizada en estudios de biología celular.
- Análisis cuantitativo a escala en el pipeline UniEM: al integrarse en el framework, permite procesar lotes de micrografías y extraer métricas por instancia de forma reproducible.
- Conectómica y neuroanatomía: separación de estructuras contiguas en secciones de tejido nervioso, donde la distinción de instancias es crítica.
- Control de calidad en adquisición de imagen: detección y segmentación de partículas o defectos en muestras de materiales mediante EM.
- Docencia y validación de anotaciones: generación de máscaras de referencia para comparar con anotaciones manuales y estimar acuerdo entre observadores.
- Preprocesado para modelos aguas abajo: las máscaras de instancia sirven como entrada para clasificación o medición morfológica posterior.
- Reproducibilidad de experimentos: al publicarse pesos y configuración del checkpoint 1024, se puede replicar la demo de segmentación incluida en el repositorio de UniEM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 303 millones de parámetros en safetensors y un repositorio de 1,2 GB, la inferencia en precisión nativa requiere del orden de varios GB de VRAM, pero no se confirma en la información.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible; el tamaño de pesos (1,2 GB) sugiere que podría caber en GPUs de consumo con VRAM suficiente, pero no se documenta.
- Opciones de despliegue: el modelo se distribuye con pesos safetensors y configuración; el despliegue previsto es a través del código de UniEM (repositorio en GitHub). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cellpose-DINO (este) | 303.363.264 | imagen 1024 px | Segmentación de instancias en EM | no disponible | Hugging Face, safetensors |
| Cellpose-SAM | no disponible | no disponible | Segmentación de instancias | no disponible | no disponible en la información |
| DINOv3 ViT-L | no disponible | no disponible | Codificador visual auto-supervisado | no disponible | no disponible en la información |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparativa se limita a la relación arquitectónica (Cellpose-DINO usa DINOv3 ViT-L como codificador y Cellpose-SAM como cabecera).

## Limitaciones y advertencias

- Es un modelo especializado en microscopía electrónica; no es un modelo de lenguaje ni un modelo multimodal general.
- No se documentan sesgos conocidos ni evaluación de robustez frente a distintos tipos de muestra o condiciones de adquisición.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de segmentaciones erróneas (falsos positivos o instancias fusionadas) en imágenes de bajo contraste.
- Limitaciones de contexto o idioma: no aplica idioma; la resolución de entrada está fijada por el checkpoint (1024 px).
- Restricciones de licencia para uso comercial: la licencia no está disponible en la información, por lo que debe consultarse antes de cualquier uso en producción.
- El repositorio tiene muy pocas descargas (16) y ningún like, lo que indica adopción todavía limitada; conviene validar el modelo en el dominio concreto antes de integrarlo.
- Los detalles de entrenamiento y evaluación no están en la información disponible; deben consultarse en el paper de UniEM.

## Enlaces

- Hugging Face: https://huggingface.co/homura12138/cellpose-dino-vitl1024-sem
- Paper (arXiv): https://arxiv.org/abs/2612.12645
- DOI: https://doi.org/10.48550/arXiv.2612.12645
- UniEM en GitHub: https://github.com/dptech-corp/UniEM
- Guía del componente: https://github.com/dptech-corp/UniEM/blob/main/cellpose-dino/README.md
- Demo de segmentación: https://github.com/dptech-corp/UniEM/blob/main/examples/segmentation/README.md
