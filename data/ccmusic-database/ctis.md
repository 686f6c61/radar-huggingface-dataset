# ccmusic-database/CTIS

## Resumen

CTIS (Chinese Traditional Instrument Sound Model) es un modelo de clasificación de audio desarrollado por ccmusic-database, un grupo de investigación centrado en la música china, que identifica y clasifica sonidos de instrumentos musicales tradicionales chinos. Cubre más de 200 tipos de instrumentos, incluyendo instrumentos modificados, de minorías étnicas y algunos poco conocidos entre el público general, lo que lo convierte en una herramienta específica para la recuperación de información musical (MIR) y la preservación del patrimonio musical.

El modelo se apoya en la librería `timm` y en una arquitectura de red neuronal convolucional o híbrida entrenada sobre representaciones espectrales del audio (espectrogramas Mel, CQT y Chroma). La model card reporta una evaluación comparativa de siete backbones distintos, donde la configuración basada en RegNet-Y 32GF con características CQT alcanza el mejor resultado con un F1 de 0,980.

Su relevancia actual radica en que cubre un nicho muy específico y escasamente documentado —instrumentos tradicionales chinos— con datos propios publicados en abierto, y ofrece tanto el modelo como el dataset y el repositorio de evaluación, lo que facilita su reproducción e integración en proyectos de investigación musical.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN/híbrida sobre backbone `timm` (configuración destacada: RegNet-Y 32GF; se evalúan también ViT-L/32, Swin-T, VGG-19 BN, AlexNet, ResNet-101 e Inception-v3) |
| Parametros totales | 145 M (configuración RegNet-Y 32GF); 306,5 M para ViT-L/32; 28,3 M para Swin-T; 143,7 M para VGG-19 BN; 61,1 M para AlexNet; 44,5 M para ResNet-101; 27,2 M para Inception-v3 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificación de audio, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (`zh`) e inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | No disponible explícitamente (librería `timm`, pesos compatibles con PyTorch) |

## Arquitectura y entrenamiento

CTIS es un modelo de clasificación de audio que opera sobre características espectrales extraídas de grabaciones de instrumentos. La model card compara múltiples backbones convolucionales y de visión (`timm`) bajo tres representaciones de entrada: espectrograma Mel, transformada CQT (Constant-Q Transform) y Chroma. No se detalla en la información disponible el número exacto de tokens o clips de entrenamiento, la composición completa del dataset ni si se aplicó RLHF/DPO (no aplicable a un modelo de clasificación).

La configuración de mejor rendimiento utiliza RegNet-Y 32GF con entrada CQT. La innovación principal es el propio conjunto de datos, que abarca más de 200 instrumentos tradicionales chinos, incluidos instrumentos de minorías étnicas y variantes poco comunes, lo que amplía la cobertura frente a clasificadores genéricos de instrumentos occidentales. El entrenamiento se registró mediante curvas de pérdida, precisión de entrenamiento/validación y matriz de confusión publicadas en la model card.

## Capacidades

- Clasificación de audio de instrumentos musicales tradicionales chinos (más de 200 clases).
- Extracción de características mediante Mel, CQT y Chroma como entradas alternativas.
- Identificación de instrumentos modificados y de minorías étnicas.
- Soporte multilingüe limitado a etiquetas en chino e inglés.
- Integración con la librería `timm` de PyTorch.
- No soporta generación de texto, tool calling, agentes, visión ni razonamiento multi-paso (es un modelo de clasificación, no de lenguaje).

## Casos de uso

- Recuperación de información musical (MIR): etiquetado automático de grabaciones de archivos etnográficos para construir bases de datos consultables por instrumento.
- Preservación del patrimonio musical: catalogación de grabaciones históricas de instrumentos raros o de minorías étnicas que no aparecen en clasificadores comerciales.
- Sistemas de recomendación musical: filtrado por instrumento en plataformas dedicadas a música tradicional china, usando la salida de clasificación como característica.
- Educación musical: herramientas de autoaprendizaje que identifican el instrumento que suena en un fragmento para estudiantes.
- Investigación musicológica: cuantificación de la presencia de instrumentos concretos en corpus audiovisuales para estudios de evolución de la música china.
- Producción de archivos sonoros: automatización de metadatos en bibliotecas y fonotecas mediante el pipeline `audio-classification` de Hugging Face.
- Aplicaciones de accesibilidad: descripción automática de contenido musical para personas con discapacidad auditiva o para subtitulado de espectáculos.

## Benchmarks y rendimiento

Resultados de la model card (métrica F1 reportada) por backbone y representación de entrada:

| Backbone | Tamaño (M) | Mel | CQT | Chroma |
|---|---:|---:|---:|---:|
| vit_l_32 | 306,5 | 0,936 | 0,921 | 0,845 |
| swin_t | 28,3 | 0,956 | 0,940 | 0,759 |
| regnet_y_32gf | 145 | 0,973 | 0,980 (mejor) | 0,848 |
| vgg19_bn | 143,7 | 0,966 | 0,965 | 0,852 |
| alexnet | 61,1 | 0,936 | 0,921 | 0,661 |
| resnet101 | 44,5 | 0,953 | 0,949 | 0,782 |
| inception_v3 | 27,2 | 0,860 | 0,855 | 0,664 |

La mejor configuración (RegNet-Y 32GF con CQT) alcanza un F1 de 0,980. No se proporcionan comparaciones con modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; para el backbone RegNet-Y 32GF (145 M de parámetros) se puede inferir en GPU consumer, aunque el número exacto depende del tamaño del lote y de la resolución de los espectrogramas.
- GPU recomendadas: no se especifican; por tamaño, el backbone RegNet-Y 32GF (145 M) cabe en GPUs consumer como RTX 4090 o RTX 3080, y las variantes Swin-T (28,3 M) o Inception-v3 (27,2 M) pueden ejecutarse incluso en GPU de gama media.
- Despliegue: únicamente se documenta la descarga mediante `huggingface_hub` (`snapshot_download`) y el uso con `timm`; no se indican opciones de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de clasificación de audio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la información proporcionada. La model card únicamente compara configuraciones internas (distintos backbones y representaciones espectrales) sobre el mismo dataset CTIS.

## Limitaciones y advertencias

- Sesgos: el modelo está entrenado específicamente con instrumentos tradicionales chinos; su rendimiento fuera de ese dominio (instrumentos occidentales, sintetizadores, música popular) no está documentado y probablemente sea inferior.
- Riesgo de alucinación: como clasificador, puede asignar una etiqueta incorrecta en grabaciones con solapamiento de instrumentos, ruido o baja calidad; la matriz de confusión publicada muestra el comportamiento en las clases evaluadas.
- Limitaciones de idioma: las etiquetas solo están disponibles en chino e inglés.
- Restricciones de licencia: licencia MIT, permite uso comercial y modificación siempre que se conserve el aviso de copyright y la licencia.
- Caveats de producción: el repositorio ocupa 5,3 GB, lo que puede dificultar el despliegue en entornos con restricciones de tamaño; no se documentan tiempos de inferencia, requisitos exactos de VRAM ni versión de `timm` compatible, por lo que conviene fijar la versión de la librería.
- La información sobre cuantización y formatos de pesos es limitada, lo que puede complicar la integración en pipelines de despliegue optimizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ccmusic-database/CTIS
- Demo (Space): https://huggingface.co/spaces/ccmusic-database/CTIS
- Dataset: https://huggingface.co/datasets/ccmusic-database/CTIS
- Mirror en ModelScope: https://www.modelscope.cn/models/ccmusic-database/CTIS
- Repositorio de evaluación: https://github.com/monetjoe/ccmusic_eval
- Artículo (CCMusic, TISMIR 2025): https://doi.org/10.5334/tismir.194
