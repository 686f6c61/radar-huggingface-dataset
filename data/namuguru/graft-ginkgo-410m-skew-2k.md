# namuguru/graft-ginkgo-410m-skew-2k

## Resumen

`namuguru/graft-ginkgo-410m-skew-2k` es un artefacto de interpretabilidad publicado en Hugging Face por el usuario namuguru, no un modelo de lenguaje generativo. Sus etiquetas lo identifican como un crosscoder y un sparse autoencoder (SAE) entrenado sobre el dataset `namuguru/canopy-crosscoder`, lo que lo sitúa en la familia de herramientas para descomponer activaciones internas de redes neuronales en características interpretables. El sufijo "410m" sugiere que se extrajo de las activaciones de un modelo de aproximadamente 410 millones de parametros, y "skew-2k" apunta a una configuracion de 2.000 caracteristicas con algun tipo de sesgo (skew) en el entrenamiento.

El interes de este tipo de artefactos es metodologico: permite a investigadores analizar la dinamica de entrenamiento y la estructura de representaciones internas de un modelo base, identificando caracteristicas monosenmanticas y su evolucion. El repositorio ocupa 0,6 GB, coherente con un SAE de 2.000 features sobre un modelo de 410M, y su acceso esta restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de descargarlo.

No se dispone de informacion sobre la arquitectura exacta del modelo base, el dataset de entrenamiento del crosscoder mas alla de su nombre, ni resultados de evaluacion. La licencia figura como "other", sin que se detallen sus terminos en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | crosscoder / sparse autoencoder (SAE) |
| Parametros totales | no disponible (2.000 caracteristicas segun el nombre del repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (terminos no detallados) |
| Formato de pesos | no disponible (repo de 0,6 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del crosscoder. Por las etiquetas (`crosscoder`, `sparse-autoencoder`, `interpretability`, `training-dynamics`) se trata de un SAE entrenado para descomponer activaciones de un modelo base en una base dispersa de caracteristicas, con un enfoque orientado al estudio de la dinamica de entrenamiento. El nombre "graft-ginkgo-410m-skew-2k" indica que el crosscoder se entreno sobre un modelo de ~410M de parametros, con 2.000 caracteristicas y alguna variante de sesgo (skew) en la formulacion de la perdida o del muestreo.

El dataset asociado es `namuguru/canopy-crosscoder`, del que no se dispone de detalles sobre numero de tokens, composicion ni procedimiento de recoleccion de activaciones. Tampoco se documenta si hubo etapas de RLHF, DPO o ajuste fino, algo por otra parte ajeno a un SAE. No se han publicado innovaciones tecnicas adicionales en la informacion proporcionada.

## Capacidades

- Extraccion de caracteristicas interpretables a partir de activaciones internas de un modelo de ~410M de parametros.
- Analisis de dinamica de entrenamiento: el nombre del repo sugiere que el crosscoder esta disenado para estudiar como evolucionan las caracteristicas a lo largo del entrenamiento del modelo base.
- Descomposicion dispersa de representaciones (sparse autoencoding) con 2.000 caracteristicas.
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo).
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Analisis de interpretabilidad mecanicista: cargar el crosscoder y proyectar activaciones del modelo base de 410M para identificar caracteristicas monosenmanticas y su frecuencia de activacion.
- Estudio de dinamica de entrenamiento: comparar las caracteristicas aprendidas en distintos checkpoints del modelo base para trazar cuando emerge cada concepto.
- Auditoria de sesgos y comportamientos: inspeccionar que caracteristicas se activan ante entradas sensibles y correlacionarlas con sesgos observados en la salida del modelo base.
- Investigacion de seguridad de IA: localizar direcciones de activacion asociadas a comportamientos no deseados y evaluar tecnicas de steering o ablacion.
- Docencia y divulgacion: usar un SAE de 2.000 features sobre un modelo pequeno como ejemplo practico en cursos de interpretabilidad, dado su tamano manejable (0,6 GB).
- Reproducibilidad metodologica: servir de referencia para comparar variantes de entrenamiento de crosscoders (por ejemplo, con y sin sesgo) sobre el mismo modelo base.
- Desarrollo de pipelines de analisis: integrar el crosscoder en herramientas de visualizacion de caracteristicas (dashboards tipo Neuronpedia) para exploracion interactiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; un SAE de 2.000 features sobre un modelo de 410M suele requerir menos de 2 GB en FP16, pero es una estimacion, no un dato publicado.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) deberia bastar para cargar el crosscoder; para ejecutar el modelo base de 410M en paralelo se recomienda al menos 8 GB de VRAM.
- Cabe en GPU consumer: si, previsiblemente en GPUs con 6-8 GB o mas, aunque el dato no esta confirmado.
- Opciones de despliegue: no disponible; al ser un artefacto de interpretabilidad, el despliegue tipico seria via PyTorch y librerias de SAE (por ejemplo, SAELens o TransformerLens), no via vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / features | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| namuguru/graft-ginkgo-410m-skew-2k | Crosscoder / SAE | 2.000 features (segun nombre) | no disponible | other | Gated en HF |
| SAEs publicos de GPT-2 small (p. ej. OpenAI / Joseph Bloom) | SAE | 24k-32k features | no aplica | MIT / Apache-2.0 | Publicos en HF |
| Crosscoders de Llama-3-8B (comunidad) | Crosscoder | variable | no aplica | variable | Publicos en HF |

La comparacion es orientativa: no se dispone de datos de rendimiento del artefacto de namuguru, y las alternativas citadas corresponden a trabajos de interpretabilidad ampliamente conocidos, no a modelos generativos comparables en capacidades.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el repositorio.
- Licencia "other": los terminos no estan detallados en la informacion disponible, por lo que el uso comercial requiere verificacion previa con el autor.
- No es un modelo generativo: no produce texto, codigo ni respuestas; su uso esta limitado al analisis de activaciones.
- Sesgos conocidos: no disponible; al derivarse de un modelo base de 410M, el crosscoder puede heredar y reflejar los sesgos de dicho modelo.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero las caracteristicas extraidas pueden no ser monosenmanticas y llevar a interpretaciones erroneas si no se validan.
- Limitaciones de contexto o idioma: no disponible; depende del modelo base sobre el que se entreno.
- Caveat para produccion: al ser un artefacto de investigacion con 0 descargas y 0 likes, no hay evidencia de validacion por la comunidad; conviene tratarlo como material experimental.
- El nombre del repo sugiere configuracion "skew-2k", pero no se documenta en que consiste ese sesgo ni su impacto en la calidad de las caracteristicas.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/graft-ginkgo-410m-skew-2k
- Dataset asociado: https://huggingface.co/datasets/namuguru/canopy-crosscoder
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
