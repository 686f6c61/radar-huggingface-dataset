# ccmusic-database/GZ_IsoTech

## Resumen

GZ_IsoTech es un modelo de clasificacion de audio entrenado para reconocer ocho tecnicas de interpretacion de guzheng (citar chino): vibrato (chanyin), slide-up (shanghuayin), slide-down (xiahuayin), return slide (huihuayin), glissando (guazou, huazhi, etc.), thumb plucking (yaozhi), armonicos (fanyin) y tecnicas de pulsacion (gou, da, mo, tuo, etc.). Lo desarrolla el proyecto ccmusic-database, una base de datos abierta dedicada a la investigacion de recuperacion de informacion musical (MIR) de musica china.

El modelo se ha finetuneado sobre el dataset GZ_IsoTech, compuesto por 2.824 clips de audio (2.328 procedentes de una libreria de sonido virtual y 496 interpretados por un interprete profesional), clasificados en las ocho tecnicas citadas. La tarea es de clasificacion multiclase a nivel de clip, con extractores de caracteristicas espectrales (Mel, CQT y Chroma) y backbones de la libreria timm (ViT-L/16, MaxViT-T, ResNeXt101, ResNet101, RegNet-Y, ShuffleNet y MobileNetV3).

Su relevancia radica en que, pese a no ser un modelo de lenguaje, cubre una tarea especializada con pocos recursos: el reconocimiento automatico y el analisis digital de tecnicas de guzheng, orientado a investigacion musicologica, preservacion del arte del instrumento y aplicaciones educativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer / CNN (familia timm) sobre espectrogramas Mel, CQT o Chroma |
| Parametros totales | Varios backbones: ViT-L/16 (304,3 M), MaxViT-T (30,9 M), ResNeXt101-64x4d (83,5 M), ResNet101 (44,5 M), RegNet-Y-8GF (39,4 M), ShuffleNetV2-x2.0 (7,4 M), MobileNetV3-Large (5,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio de ventana fija sobre clips) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | zh, en (etiquetas de idioma del repo; el modelo procesa audio, no texto) |
| Licencia | MIT |
| Formato de pesos | No disponible (repo Hugging Face compatible con timm; 5,9 GB) |

## Arquitectura y entrenamiento

El modelo se apoya en backbones de la libreria `timm`, utilizados como extractores de caracteristicas visuales sobre representaciones espectrales del audio (espectrogramas Mel, CQT y Chroma). Sobre cada backbone se aplica una cabeza de clasificacion para distinguir las ocho tecnicas de guzheng. La model card reporta una tabla comparativa de siete backbones evaluados frente a las tres representaciones espectrales, con ViT-L/16 y entrada Mel como mejor configuracion global.

El entrenamiento y la evaluacion se han realizado sobre el dataset GZ_IsoTech: 2.824 clips etiquetados en ocho tecnicas, con 2.328 clips sinteticos de libreria virtual y 496 clips de interprete profesional. No hay informacion disponible sobre numero de tokens equivalentes, composicion detallada, tecnicas de aumento de datos, uso de RLHF o tecnicas avanzadas como decodificacion especulativa. La metrica optimizada en el autor es 1 (F1).

## Capacidades

- Clasificacion de audio mono-clip en ocho tecnicas de guzheng (vibrato, slide-up, slide-down, return slide, glissando, thumb plucking, armonicos y pulsaciones).
- Extraccion de caracteristicas en multiples representaciones espectrales: Mel, CQT y Chroma, con comportamiento distinto en cada backbone.
- Reconocimiento de patrones en tiempo y frecuencia sobre audio musical, util para analisis comparativo entre interpretaciones.
- Soporte multilingue de etiquetas (zh, en), aunque el procesamiento es audio-especifico.
- No implementa tool calling, funcion calling, agentes, razonamiento multi-paso ni modo thinking; no es un LLM.
- No incluye capacidades de vision, generacion de texto ni audio generativo.

## Casos de uso

- Analisis musicologico automatizado de grabaciones de guzheng: clasificar cada clip en el corpus para estudiar la frecuencia y distribucion de tecnicas a lo largo de una obra o de un interprete.
- Aplicacion educativa de guzheng: dar retroalimentacion al alumnado comparando sus tecnicas grabadas con las etiquetas del modelo, sirviendo como apoyo en clases practicas.
- Archivado y catalogacion de bibliotecas de audio: etiquetar automaticamente grandes colecciones de guzheng con tecnicas concretas para indexarlas en sistemas MIR.
- Preservacion digital del patrimonio: documentar y clasificar interpretaciones historicas de guzheng para estudios de evolucion estilistica.
- Investigacion comparativa de interpetas: analizar la diferencia de uso de tecnicas entre el dataset sintetico (libreria virtual) y las grabaciones del interprete profesional.
- Integracion en pipelines de recuperacion de informacion musical: como etapa de feature extraction para busqueda por tecnica o por similitud entre interpretaciones.
- Evaluacion automatica de sistemas de transcripcion o sintesis de guzheng: comparar las etiquetas del modelo con las de otro sistema para detectar discrepancias.

## Benchmarks y rendimiento

Los resultados publicados en la model card se expresan como puntuacion 1 (F1) por backbone y representacion espectral:

| Backbone | Tamano (M) | Mel | CQT | Chroma |
|---|---:|---:|---:|---:|
| vit_l_16 | 304,3 | 0,855 (mejor global) | 0,824 | 0,770 |
| maxvit_t | 30,9 | 0,763 | 0,776 | 0,642 |
| resnext101_64x4d | 83,5 | 0,713 | 0,765 | 0,639 |
| resnet101 | 44,5 | 0,731 | 0,798 | 0,719 (mejor Chroma) |
| regnet_y_8gf | 39,4 | 0,804 | 0,807 (mejor CQT) | 0,716 |
| shufflenet_v2_x2_0 | 7,4 | 0,702 | 0,799 | 0,665 |
| mobilenet_v3_large | 5,5 | 0,806 (mejor Mel ligero) | 0,798 | 0,657 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de LLM; la unica metrica es 1 (F1) sobre la tarea especifica.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del backbone seleccionado. El ViT-L/16 (304,3 M de parametros) requiere mas memoria que los backbones pequenos; no se han publicado cifras exactas de VRAM ni cuantizacion.
- GPU recomendadas: no se especifican en la documentacion. Por tamano del backbone, ViT-L/16 se beneficia de GPU de 16 GB o superiores, mientras que backbones ligeros como ShuffleNetV2-x2.0 (7,4 M) o MobileNetV3-Large (5,5 M) caben en GPU consumer y en CPU.
- Capacidad en GPU consumer: probablemente si para todos los backbones, ya que el mayor (304,3 M) es un modelo visual de tamano moderado; sin datos de VRAM confirmados.
- Opciones de despliegue: al cargarse con la libreria `timm`, puede usarse via PyTorch; la model card incluye un script de descarga con `huggingface_hub.snapshot_download` y una demo en Hugging Face Spaces.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay comparativas con modelos de la misma categoria documentadas en la informacion disponible; los propios backbones del modelo (ViT-L/16, MaxViT-T, ResNeXt101, ResNet101, RegNet-Y, ShuffleNet, MobileNetV3) sirven como linea base interna.

| Modelo | Parametros | Contexto | Rendimiento (1/F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ViT-L/16 (GZ_IsoTech) | 304,3 M | No disponible | 0,855 (Mel) | MIT | HF, ModelScope |
| MaxViT-T (GZ_IsoTech) | 30,9 M | No disponible | 0,776 (CQT) | MIT | HF, ModelScope |
| RegNet-Y-8GF (GZ_IsoTech) | 39,4 M | No disponible | 0,807 (CQT) | MIT | HF, ModelScope |
| ResNet101 (GZ_IsoTech) | 44,5 M | No disponible | 0,798 (CQT) | MIT | HF, ModelScope |

No se han identificado modelos publicos comparables de clasificacion de tecnicas de guzheng en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el dataset es pequeno (2.824 clips) y mayoritariamente sintetico (2.328 de libreria virtual), por lo que puede no generalizar bien a grabaciones reales de otros interpretes.
- Riesgo de error de clasificacion en tecnicas acusticamente solapadas (p. ej. glissando frente a slide-up/down, o variantes de pulsacion); la confusion no se ha cuantificado en la ficha.
- Rendimiento irregular por representacion espectral: la mejor configuracion (ViT-L/16 + Mel) obtiene 0,855, mientras que configuraciones mas grandes como ResNeXt101 caen a 0,713 en Mel.
- Dependencia de la ventana y del formato del clip: no se documentan limites de duracion ni preprocesado requerido.
- Uso comercial: la licencia MIT permite uso comercial sin restricciones documentadas, pero la model card no aclara si el dataset de origen tiene restricciones adicionales.
- No es un LLM ni un modelo generativo: no dispone de capacidades conversacionales, tool calling ni razonamiento multi-paso; su uso en pipelines debe limitarse a clasificacion de audio.
- Idiomas: aunque el repo declara zh y en, el modelo opera sobre audio, no sobre texto; la utilidad multilingue es limitada al etiquetado.
- No hay informacion sobre cuantizacion ni despliegue optimizado, lo que dificulta la planificacion de inferencia en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ccmusic-database/GZ_IsoTech
- Dataset: https://huggingface.co/datasets/ccmusic-database/GZ_IsoTech
- Demo (Hugging Face Spaces): https://huggingface.co/spaces/ccmusic-database/GZ_IsoTech
- Mirror en ModelScope: https://www.modelscope.cn/models/ccmusic-database/GZ_IsoTech
- Repositorio de evaluacion: https://github.com/monetjoe/ccmusic_eval
- Articulo de cita (CCMusic): https://doi.org/10.5334/tismir.194
