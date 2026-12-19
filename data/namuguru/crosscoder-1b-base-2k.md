# namuguru/crosscoder-1b-base-2k

## Resumen

`namuguru/crosscoder-1b-base-2k` es un crosscoder (variante de sparse autoencoder diseñada para analizar dos modelos o dos checkpoints simultáneamente) publicado por el usuario namuguru en Hugging Face. Los tags del repositorio lo identifican como una herramienta de interpretabilidad y de estudio de dinámicas de entrenamiento, entrenada sobre el dataset `namuguru/canopy-crosscoder`. No es un modelo generativo: no tiene pipeline de inferencia de texto asociado y su propósito es descomponer activaciones internas en características dispersas para comparar representaciones entre modelos.

El repositorio ocupa 2,3 GB y su nombre sugiere una configuración de unos 1000 millones de parámetros ("1b") con una ventana de contexto o de entrenamiento de 2000 tokens ("2k"), aunque la model card no está incluida en la información disponible y estos datos no pueden confirmarse. El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia figura como "other", sin que se detallen sus términos en la información proporcionada.

Su relevancia radica en que los crosscoders permiten estudiar cómo cambian las características aprendidas entre dos redes (por ejemplo, antes y después de un fine-tuning o entre dos variantes de un mismo modelo), algo que un sparse autoencoder estándar no puede hacer directamente. Es, por tanto, una pieza de investigación más que un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Crosscoder (sparse autoencoder sobre activaciones de dos modelos/checkpoints) |
| Parametros totales | No disponible (el nombre sugiere ~1B, sin confirmar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el sufijo "2k" podria referirse a 2000 tokens, sin confirmar) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje generativo) |
| Licencia | other (términos no detallados) |
| Formato de pesos | No disponible (repo de 2,3 GB; probablemente safetensors, sin confirmar) |

## Arquitectura y entrenamiento

La información disponible solo indica que se trata de un crosscoder, es decir, un sparse autoencoder entrenado para reconstruir conjuntamente las activaciones de dos redes o dos checkpoints, de modo que las características latentes compartidas y específicas de cada red quedan separadas en el diccionario aprendido. Los tags confirman el uso de técnicas de sparse autoencoder y el foco en interpretabilidad y dinámicas de entrenamiento.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset `namuguru/canopy-crosscoder`, la función de pérdida exacta, la tasa de dispersión objetivo ni si hubo etapas de ajuste adicionales. Tampoco se especifica sobre qué modelo base se extrajeron las activaciones. Todos estos datos deben considerarse no disponibles.

## Capacidades

- Extracción de características dispersas a partir de activaciones internas de modelos transformer.
- Análisis comparativo de representaciones entre dos modelos o dos checkpoints (características compartidas frente a específicas).
- Estudio de dinámicas de entrenamiento: evolución de características a lo largo de un proceso de fine-tuning o de preentrenamiento.
- Soporte de interpretabilidad mecanicista: identificación de características activas ante entradas concretas.
- No es un modelo generativo: no produce texto, código ni respuestas.
- No dispone de tool calling, modo agente ni capacidades multilingües en el sentido habitual.
- No se ha documentado soporte de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Análisis de deriva tras fine-tuning: entrenar o cargar el crosscoder sobre las activaciones de un modelo base y de su versión ajustada para identificar qué características aparecen, desaparecen o se reutilizan, lo que ayuda a detectar olvido catastrófico o especialización no deseada.
- Auditoría de seguridad de modelos: comparar un checkpoint alineado con su versión previa para localizar características asociadas a comportamientos indeseados y verificar si el ajuste las suprime de forma efectiva.
- Investigación en interpretabilidad mecanicista: usar el diccionario disperso para estudiar circuitos y características en modelos de ~1B de parámetros, un tamaño manejable para experimentos académicos.
- Comparación entre variantes de un mismo modelo (por ejemplo, distintas semillas o recetas de datos): el crosscoder separa características comunes de las específicas, lo que permite cuantificar cuánto comparten dos entrenamientos.
- Detección de características asociadas a dominios concretos: al analizar activaciones sobre corpus específicos (código, matemáticas, multilingüe), se pueden aislar las características que se activan preferentemente en cada dominio.
- Docencia y reproducción de experimentos: como artefacto de referencia para cursos o talleres sobre sparse autoencoders y crosscoders, siempre que se acepten las condiciones de acceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 2,3 GB, por lo que los pesos en precisión original caben holgadamente en GPUs de 8 GB o superiores; el consumo real depende del modelo cuyas activaciones se analicen, no solo del crosscoder.
- GPU recomendadas: cualquier GPU con al menos 8-12 GB de VRAM para cargar el crosscoder; para extraer activaciones de un modelo base de ~1B se recomienda una RTX 3090/4090 (24 GB) o superior (A100, H100) si se procesan lotes grandes.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4070 y superiores, siempre que el modelo analizado también quepa.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al no ser un modelo generativo, su uso habitual sería mediante scripts de PyTorch o librerías de interpretabilidad (por ejemplo, SAELens o nnsight), aunque esto no está confirmado en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| namuguru/crosscoder-1b-base-2k | Crosscoder (SAE comparativo) | No disponible (~1B segun nombre) | No disponible | other | Gated en Hugging Face |
| Sparse autoencoders de Anthropic / Gemma Scope | SAE sobre un solo modelo | Variable (millones a cientos de millones) | No aplica | Segun publicacion | Publicos en Hugging Face |
| Crosscoders de investigacion (p. ej. trabajos de Lindner et al.) | Crosscoder | Variable | No aplica | Segun publicacion | Codigo y pesos parcialmente publicos |

No se dispone de datos suficientes para una comparativa cuantitativa rigurosa; las alternativas citadas son referencias cualitativas del mismo campo y sus cifras exactas no están en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face; no es descargable de forma anónima.
- Licencia "other": los términos no están detallados en la información disponible, por lo que el uso comercial exige revisar el texto completo de la licencia antes de adoptarlo.
- Ausencia de model card: no hay documentación sobre el modelo base analizado, el dataset de entrenamiento ni las métricas de reconstrucción o dispersión, lo que dificulta evaluar su calidad.
- No es un modelo generativo: no debe emplearse para tareas de texto, código o razonamiento; su uso está limitado a interpretabilidad.
- Riesgo de conclusiones erróneas: las características extraídas por un SAE o crosscoder no son necesariamente interpretables ni causalmente relevantes; cualquier hallazgo requiere validación adicional.
- Posible sobreajuste al dataset `canopy-crosscoder`: las características aprendidas pueden reflejar la distribución de ese corpus concreto y no generalizar a otros dominios.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Fecha de creación inusual (2026): conviene verificar la procedencia y el mantenimiento del repositorio antes de integrarlo en flujos de trabajo.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/crosscoder-1b-base-2k
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
