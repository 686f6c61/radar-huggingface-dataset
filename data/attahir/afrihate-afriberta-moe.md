# Attahir/AfriHate-Afriberta-MOE

## Resumen

AfriHate-Random-MoE es un modelo de clasificación de texto desarrollado por el autor Attahir para la detección de discurso de odio y lenguaje abusivo en 15 lenguas africanas. Se construye sobre el encoder multilingüe AfriBERTa-large (castorini/afriberta_large) y añade una arquitectura de mezcla de expertos (MoE) con agrupación aleatoria de lenguas: cada lengua se asigna a un único experto mediante una partición aleatoria fija durante entrenamiento y evaluación, sin atender a familias lingüísticas ni sistemas de escritura.

El modelo resuelve una tarea de clasificación en tres clases (Normal, Abuse, Hate) sobre el conjunto de datos AfriHate, que contiene 90.449 instancias en 15 lenguas. Su relevancia radica en que sirve como control no lingüístico para investigar si la especialización por expertos aporta mejoras sin depender de metadatos lingüísticos: según la model card, Random-MoE alcanza un Macro-F1 medio del 72,3 %, superando la afinación multilingüe convencional (70,8 %) y las variantes con enrutamiento lingüísticamente informado.

Con 125.630.976 parámetros totales y un tamaño de repositorio de 0,5 GB, es un modelo compacto orientado a investigación y experimentación, no a generación de texto. La longitud máxima de secuencia en el entrenamiento fue de 256 tokens y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (AfriBERTa-large) con Mixture-of-Experts de enrutamiento aleatorio fijo y cabezas de clasificación independientes por experto |
| Parametros totales | 125.630.976 |
| Parametros activos | no disponible (el enrutamiento asigna cada lengua a un único experto; no se detalla el reparto de parámetros entre encoder y expertos) |
| Longitud de contexto | 256 tokens (longitud máxima de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 15 lenguas africanas: amh (amárico), arq (árabe argelino), ary (árabe marroquí), hau (hausa), ibo (igbo), kin (kinyarwanda), orm (oromo), pcm (pidgin nigeriano), som (somalí), swa (suajili), tir (tigriña), twi, xho (xhosa), yor (yoruba), zul (zulú) |
| Licencia | MIT |
| Formato de pesos | safetensors (encoder compartido) y PyTorch (.pt para las cabezas de expertos) |

## Arquitectura y entrenamiento

El modelo parte de AfriBERTa-large como encoder multilingüe compartido que extrae representaciones contextuales del texto africano. Sobre esa representación compartida se sitúa un esquema de mezcla de expertos con tres componentes diferenciados: una partición aleatoria de las 15 lenguas en grupos de expertos, un enrutador fijo que asigna cada lengua a exactamente un experto (mapeo inmutable durante entrenamiento y evaluación) y cabezas de clasificación con parámetros independientes por experto. La predicción final es una clasificación de tres clases (Normal, Abuse, Hate) generada por el experto correspondiente a la lengua de entrada.

El entrenamiento se realizó en PyTorch con la librería Hugging Face Transformers, optimizador AdamW, tasa de aprendizaje 1e-5, 5 épocas, tamaño de lote de entrenamiento 16 y de evaluación 32, semilla aleatoria 84 y partición de datos 90 % entrenamiento / 10 % prueba. La métrica principal es Macro-F1. La innovación destacable es metodológica: Random-MoE actúa como control no lingüístico frente a variantes como Language-Wise MoE, Language-Script MoE, Language-Family MoE y Family-Script MoE, lo que permite aislar el efecto de la especialización por expertos de cualquier sesgo introducido por el conocimiento lingüístico previo. No se documentan datos sobre volumen de tokens de preentrenamiento ni sobre uso de RLHF o DPO, ya que la tarea es de clasificación y no de generación.

## Capacidades

- Clasificación de texto multilingüe en tres categorías: Normal (contenido no odioso o neutro), Abuse (lenguaje abusivo u ofensivo) y Hate (discurso de odio dirigido a individuos o grupos).
- Detección de discurso de odio y lenguaje abusivo en 15 lenguas africanas, incluidas variedades de árabe dialectal (argelino y marroquí) y lenguas de distintas familias y sistemas de escritura.
- Extracción de características (feature-extraction) mediante el encoder AfriBERTa-large subyacente.
- Enrutamiento determinista por lengua: dado un identificador de lengua, el modelo selecciona el experto correspondiente mediante un mapeo fijo.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades de agente; es un modelo discriminativo de clasificación.
- No dispone de modo de razonamiento (thinking), visión ni audio.
- Capacidad multilingüe limitada a las 15 lenguas del conjunto AfriHate; no se documenta transferencia a otras lenguas.

## Casos de uso

- Moderación de contenido en plataformas digitales dirigidas a audiencias africanas: el modelo clasifica comentarios y publicaciones en 15 lenguas para separar contenido neutro, abusivo y de odio, lo que permite priorizar la revisión humana en los casos marcados como Hate.
- Investigación sobre enrutamiento de expertos en NLP multilingüe: sirve como línea base controlada (Random-MoE) para comparar con variantes lingüísticamente informadas y evaluar si la especialización por expertos aporta mejoras reales.
- Monitorización de comunidades en redes sociales: integrado en pipelines de análisis, permite agregar métricas de toxicidad por lengua y por región para informes de seguridad de contenido.
- Filtrado previo en foros y secciones de comentarios: con 125,6 M de parámetros y contexto de 256 tokens, se puede desplegar en infraestructura modesta para prefiltrar mensajes antes de modelos más costosos.
- Estudios sociolingüísticos y de odio en línea: la disponibilidad de métricas por lengua (per_language_f1.csv, language_class_f1.csv) facilita analizar disparidades de rendimiento entre lenguas y guiar la recogida de datos adicionales.
- Evaluación comparativa de encoders africanos: al estar construido sobre AfriBERTa-large, permite aislar el efecto de la cabeza MoE frente a la afinación multilingüe estándar en tareas de clasificación tóxica.
- Docencia y reproducción experimental: la configuración documentada (semilla 84, AdamW, 1e-5, 5 épocas) y los artefactos del repositorio permiten reproducir el experimento en entornos académicos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre AfriHate con encoder AfriBERTa-large (Macro-F1 medio, %):

| Configuracion | Macro-F1 medio (%) |
|---|---|
| Multilingual Fine-Tuning (MFT) | 70,8 |
| Language-Wise MoE (LW-MoE) | 72,1 |
| Language-Script MoE (LS-MoE) | 71,1 |
| Language-Family MoE (LF-MoE) | 71,0 |
| Family-Script MoE (FS-MoE) | 71,3 |
| Random-MoE (este modelo) | 72,3 |

Random-MoE supera la afinación multilingüe convencional en 1,5 puntos porcentuales y a todas las variantes con enrutamiento lingüísticamente informado evaluadas. No se han publicado en la información disponible resultados desglosados por lengua ni comparaciones con modelos externos al estudio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (125,6 M de parámetros en fp32 ≈ 0,5 GB de pesos) y en torno a 0,25 GB en fp16; el repositorio completo ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 4090, RTX 3090 o incluso una GTX 1660 permiten inferencia con lotes grandes. Para entrenamiento o evaluación a gran escala se recomiendan A100 o H100, aunque no son necesarias.
- Cabe holgadamente en GPU consumer (8 GB o menos) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: Hugging Face Transformers (librería nativa), Text Embeddings Inference (el modelo declara compatibilidad con endpoints), y servidores de inferencia estándar de PyTorch. No se documenta soporte de llama.cpp, Ollama o vLLM, orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo y la longitud máxima de 256 tokens, se espera un throughput alto en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 (AfriHate) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AfriHate-Random-MoE (este) | 125,6 M | 256 tokens | 72,3 % | MIT | Hugging Face |
| AfriHate LW-MoE | no disponible | 256 tokens | 72,1 % | no disponible | no disponible |
| AfriHate FS-MoE | no disponible | 256 tokens | 71,3 % | no disponible | no disponible |
| AfriHate MFT (AfriBERTa-large afinado) | ~125 M (estimado, no confirmado) | 256 tokens | 70,8 % | no disponible | no disponible |

Las variantes comparadas forman parte del mismo estudio experimental y comparten encoder AfriBERTa-large; no se dispone de datos de parámetros ni licencia para ellas en la información proporcionada. No se conocen otros modelos públicos comparables específicos para detección de odio en estas 15 lenguas africanas en la información disponible.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente con el conjunto AfriHate y las 15 lenguas incluidas; no se garantiza su comportamiento en otras lenguas ni en variedades dialectales no representadas.
- La partición aleatoria de lenguas a expertos es fija: si se añade una lengua nueva no cubierta por el mapeo, no existe un experto asignado y el modelo no puede clasificarla correctamente sin reentrenamiento.
- La ventana de contexto está limitada a 256 tokens; textos más largos requieren truncamiento, lo que puede perder señal relevante en publicaciones extensas.
- Riesgo de sesgo y falsos positivos/negativos: la detección de discurso de odio es sensible al contexto cultural y lingüístico; no se documentan análisis de sesgo por subgrupo, género o dialecto.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificaciones erróneas con alta confianza; se recomienda umbral de revisión humana en producción.
- El rendimiento es modesto en términos absolutos (72,3 % de Macro-F1 medio), lo que sugiere margen de error considerable en un despliegue automático sin supervisión.
- Licencia MIT: permite uso comercial y modificación, pero no se documentan garantías ni cláusulas de responsabilidad sobre el uso en moderación de contenido.
- No se proporcionan datos de robustez frente a adversarial examples, sarcasmo, ironía o code-switching, frecuentes en redes sociales africanas.
- El repositorio tiene pocas descargas (40) y ningún like en el momento de la consulta, lo que indica escasa validación externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Attahir/AfriHate-Afriberta-MOE
- Modelo base: https://huggingface.co/castorini/afriberta_large
- Dataset AfriHate: https://huggingface.co/datasets/afrihate/afrihate
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
