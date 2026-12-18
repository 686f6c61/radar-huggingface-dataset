# marimap/CoralSCOP

## Resumen

CoralSCOP es un modelo fundacional de segmentación de imágenes diseñado específicamente para arrecifes de coral. Lo desarrolla el equipo de CoralSCOP (HKUST Vision and Graphics Lab) y se distribuye a través de la organización Reef Support en Hugging Face, como parte de su aplicación MariMap para biología marina y conservación. El modelo parte de Segment Anything Model (SAM) y aborda su limitación principal en este dominio: SAM es semánticamente agnóstico y no distingue coral de no-coral ni separa especies o individuos.

La versión publicada en este repositorio emplea un backbone ViT-B y un checkpoint de aproximadamente 0,4 GB (`vit_b_coralscop.pth`). Incorpora una rama semántica paralela, entrenamiento con ejemplos negativos para reducir falsos positivos en imágenes subacuáticas a gran escala, y segmentación guiada por prompts (punto, caja o texto). Está entrenado con datos de CoralNet y se publica bajo licencia Apache 2.0.

Su relevancia radica en que cubre un nicho poco atendido: la segmentación semántica de escenas submarinas complejas, donde los modelos generalistas de segmentación rinden peor por la atenuación del color, la turbidez y la ausencia de texturas nítidas. Al ser un modelo fundacional promptable, puede reutilizarse en múltiples tareas de análisis de arrecifes sin reentrenamiento completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM (Segment Anything Model) con backbone ViT-B y rama semántica paralela |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen); prompts de texto no detallados |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (`.pth`) |

## Arquitectura y entrenamiento

CoralSCOP se construye sobre SAM, un modelo de segmentación promptable con encoder de imagen tipo ViT y decoders de máscara guiados por prompts. La innovación principal es una rama semántica paralela que añade capacidad de discriminación semántica (coral frente a no-coral, límites entre individuos y clases de coral), superando la naturaleza agnóstica de SAM. El entrenamiento incluye ejemplos negativos explícitos para reducir falsos positivos en imágenes subacuáticas de gran escala, un problema habitual cuando el fondo marino y los corales comparten tonos y texturas.

El modelo se entrenó con datos de CoralNet, un repositorio de anotaciones de arrecifes. No se detallan en la información disponible el número de tokens o imágenes de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO (poco habituales en segmentación). La variante publicada usa el backbone ViT-B, el más pequeño de la familia SAM, lo que facilita su despliegue.

## Capacidades

- Segmentación de imágenes de arrecifes de coral con prompts de punto, caja o texto.
- Diferenciación semántica entre coral y no-coral, y separación de límites entre individuos.
- Clasificación de especies de coral mediante la rama semántica (según la model card).
- Segmentación promptable: el usuario puede refinar o especificar la clase objetivo mediante prompts.
- Reducción de falsos positivos gracias al entrenamiento con ejemplos negativos.
- Integración en la aplicación MariMap de Reef Support para análisis de arrecifes.
- No se documentan capacidades de generación de texto, código, matemáticas, audio ni agentes multi-paso.

## Casos de uso

- Monitorización de salud de arrecifes: el modelo segmenta corales en transectos fotográficos submarinos y permite calcular cobertura coralina por área, métrica clave para evaluar degradación o recuperación de arrecifes.
- Cartografía de hábitats marinos: a partir de imágenes de ROV o buceo, se generan mapas de cobertura de coral y sustrato, útiles para planificación de áreas marinas protegidas.
- Seguimiento de especies concretas: usando prompts de texto o punto, un biólogo puede aislar una especie de coral determinada en una imagen y medir su extensión o abundancia relativa.
- Restauración de corales: en proyectos de jardinería de coral, el modelo permite cuantificar la supervivencia y el crecimiento de trasplantes comparando imágenes antes y después.
- Automatización de anotación para CoralNet: el modelo puede presegmentar imágenes para acelerar el etiquetado manual de puntos y reducir el esfuerzo de anotadores expertos.
- Análisis de vídeo submarino: al ser promptable y ligero (ViT-B), puede ejecutarse por fotograma en pipelines de procesamiento de vídeo para detectar cambios en el arrecife a lo largo del tiempo.
- Integración en aplicaciones de ciencia ciudadana: MariMap puede ofrecer segmentación automática a usuarios no expertos que suben fotos de arrecifes, facilitando la recogida de datos a escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint ocupa 0,4 GB, por lo que con el backbone ViT-B es probable que quepa en GPUs de consumo, aunque no se confirma en la documentación.
- GPU recomendadas: no especificadas. Por el tamaño del backbone (ViT-B, el menor de SAM), es razonable esperar ejecución en GPUs consumer como RTX 3060 o superiores, pero es una estimación no confirmada.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del checkpoint, sin datos oficiales.
- Opciones de despliegue: el repositorio distribuye un checkpoint `.pth` de PyTorch; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no aplicables directamente).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoralSCOP (ViT-B) | Segmentación semántica de corales | ViT-B (SAM) | Imagen (resolución no especificada) | Apache 2.0 | Hugging Face, GitHub |
| SAM (Meta) | Segmentación promptable genérica | ViT-B/L/H | Imagen | Apache 2.0 | GitHub, Hugging Face |
| SAM 2 (Meta) | Segmentación promptable en imagen y vídeo | ViT | Imagen/vídeo | Apache 2.0 | GitHub, Hugging Face |
| Modelos de segmentación semántica generalistas (p. ej. SegFormer) | Segmentación semántica | ViT | Imagen | Varía | Hugging Face |

CoralSCOP se diferencia de SAM y SAM 2 en que aporta semántica específica de corales y entrenamiento con negativos para escenas subacuáticas, mientras que SAM es agnóstico y no distingue clases. Frente a segmentadores semánticos generalistas, CoralSCOP está especializado en el dominio marino. No se dispone de comparativas cuantitativas publicadas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con CoralNet, puede heredar sesgos de ese dataset (distribución geográfica de arrecifes, condiciones de iluminación y especies representadas).
- Riesgo de alucinación: en segmentación, el equivalente son falsos positivos o máscaras incorrectas; el entrenamiento con negativos busca mitigarlo, pero no se aportan métricas de error.
- Limitaciones de contexto o idioma: no aplica idioma; la resolución de entrada y el comportamiento con imágenes de baja calidad o turbidez no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets base (CoralNet) y de los modelos preentrenados (SAM) por si imponen requisitos adicionales de atribución.
- Caveats para producción: solo se publica la variante ViT-B; no hay datos de latencia, throughput ni precisión en benchmarks. El modelo se integra en MariMap, pero no se detalla la API de inferencia ni el formato de prompts de texto.

## Enlaces

- Hugging Face: https://huggingface.co/marimap/CoralSCOP
- GitHub: https://github.com/zhengziqiang/CoralSCOP
- Página del proyecto: https://coralscop.hkustvgd.com/
- Paper: https://coralscop.hkustvgd.com/CoralSCOP_files/CoralSCOP__Segment_any_COral_Image_on_this_Planet.pdf
- Aplicación MariMap: https://marimap.reef.support
- SAM (modelo base): https://github.com/facebookresearch/segment-anything
