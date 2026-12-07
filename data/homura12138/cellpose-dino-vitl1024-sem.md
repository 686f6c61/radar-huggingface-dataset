# homura12138/cellpose-dino-vitl1024-sem

## Resumen

Cellpose-DINO es un modelo de segmentación de instancias especializado en micrografías electrónicas (EM), desarrollado en el ecosistema UniEM de dptech-corp y publicado en Hugging Face por el usuario homura12138. El modelo combina un encoder DINOv3 ViT-L con la arquitectura de predicción de Cellpose-SAM: el encoder extrae representaciones densas de la imagen y el cabezal Cellpose genera máscaras de instancia, asignando una etiqueta distinta a cada estructura segmentada. No es un modelo de lenguaje, sino un modelo de visión puro orientado a segmentación semántica e de instancias en imágenes científicas.

Esta release concreta corresponde al checkpoint de 1024 píxeles de resolución de entrada, con 303.363.264 parámetros en formato safetensors y un repositorio de 1,2 GB. Es relevante para el ámbito de la microscopía electrónica porque reutiliza un backbone ViT-L preentrenado con self-supervisión (DINOv3) en lugar de entrenar un encoder desde cero, lo que reduce la necesidad de datos anotados y mejora la transferencia a dominios de imagen científica.

La información pública disponible es escasa: la model card es breve y remite a la documentación del repositorio UniEM, y no se especifican licencia, idiomas ni pipeline en los metadatos de Hugging Face. La ficha se completa con los datos verificables y se marca explícitamente como no disponible todo lo que no consta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder DINOv3 ViT-L + cabezal de predicción Cellpose-SAM |
| Parámetros totales | 303.363.264 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada 1024 px en este checkpoint) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un diseño de dos etapas: un encoder ViT-L de DINOv3 que procesa la micrografía de entrada y produce un mapa de características, y un cabezal de predicción heredado de Cellpose-SAM que convierte esas características en flujos y máscaras de instancia. El checkpoint de 1024 opera sobre imágenes de 1024 píxeles de lado, lo que condiciona la resolución efectiva de las estructuras pequeñas que puede resolver.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO (no aplicable en segmentación) ni innovaciones adicionales más allá de la combinación DINOv3 + Cellpose-SAM. La model card remite a la guía de componentes del repositorio UniEM para los requisitos del backbone y a la demo de segmentación para el flujo de inferencia.

## Capacidades

- Segmentación de instancias en micrografías electrónicas: asigna una etiqueta distinta a cada objeto segmentado.
- Segmentación semántica de estructuras celulares y subcelulares en imágenes EM.
- Procesamiento de imágenes de 1024 píxeles de entrada (checkpoint específico).
- Extracción de representaciones visuales densas mediante el backbone DINOv3 ViT-L.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades fuera de la imagen EM.

## Casos de uso

- Segmentación automatizada de células en micrografías electrónicas: el modelo recibe una imagen EM de 1024 px y devuelve máscaras de instancia, sustituyendo el etiquetado manual en pipelines de biología celular.
- Análisis morfológico de organelos: al separar instancias individuales, permite medir área, perímetro y forma de estructuras subcelulares de forma reproducible.
- Generación de datasets anotados a gran escala: se puede usar como preetiquetador para acelerar la anotación humana en proyectos de connectómica o citología.
- Control de calidad en microscopía: detectar y contar instancias automáticamente para validar la calidad de preparaciones y adquisiciones.
- Integración en pipelines de análisis de imágenes científicas: al ser un modelo de visión con pesos safetensors, se puede cargar en scripts de Python y encadenar con herramientas de análisis morfológico.
- Reproducibilidad en investigación: el checkpoint de 1024 permite repetir experimentos de segmentación con una configuración fija y pesos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con 303 M parámetros en fp32 el peso ocupa aproximadamente 1,2 GB, por lo que se estima un consumo de VRAM moderado (del orden de 2-4 GB según resolución y batch), aunque no hay medición oficial.
- GPU recomendadas: no disponible. Por tamaño, una GPU consumer con 8 GB o más debería ser suficiente, pero no consta validación.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del checkpoint (1,2 GB), aunque no hay confirmación oficial.
- Opciones de despliegue: no disponible en la información proporcionada; la model card remite a la guía de componentes y a la demo de segmentación del repositorio UniEM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/resolución | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cellpose-DINO (este) | 303 M | 1024 px | Segmentación de instancias en EM | no disponible | Hugging Face |
| Cellpose-SAM | no disponible | no disponible | Segmentación de instancias | no disponible | Repositorio Cellpose |
| DINOv3 ViT-L (backbone) | no disponible | no disponible | Representaciones visuales self-supervised | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de visión especializado: no genera texto ni mantiene conversaciones; no debe evaluarse como un LLM.
- Dominio restringido a micrografías electrónicas; su rendimiento fuera de ese dominio no está documentado.
- Resolución fija de 1024 px en este checkpoint: estructuras menores que unos pocos píxeles pueden no resolverse correctamente.
- Licencia no especificada: no se puede confirmar el uso comercial sin consultar el repositorio UniEM.
- Sin datos de sesgos, alucinación (no aplica en el sentido generativo) ni evaluación cuantitativa publicada.
- Riesgo de falsos positivos/negativos en segmentación no cuantificado en la información disponible.
- La model card es mínima y remite a documentación externa; conviene revisar la guía de componentes antes de desplegar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/homura12138/cellpose-dino-vitl1024-sem
- Repositorio UniEM en GitHub: https://github.com/dptech-corp/UniEM
- Guía de componentes Cellpose-DINO: https://github.com/dptech-corp/UniEM/blob/main/cellpose-dino/README.md
- Demo de segmentación: https://github.com/dptech-corp/UniEM/blob/main/examples/segmentation/README.md
