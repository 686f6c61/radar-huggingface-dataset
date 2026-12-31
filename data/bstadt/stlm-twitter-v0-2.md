# bstadt/STLM-twitter-v0.2

## Resumen

STLM-twitter-v0.2 es un modelo de lenguaje espaciotemporal (spatiotemporal language model) desarrollado por el usuario bstadt y publicado en Hugging Face con acceso restringido (gated). El modelo esta disenado para generar texto condicionado por autor y por marca temporal, aplicado al dominio de Twitter (X), lo que lo orienta a tareas de modelado y generacion de publicaciones de redes sociales con dependencia de contexto temporal y estilistico de cada usuario.

El modelo cuenta con aproximadamente 1.300 millones de parametros totales, se distribuye en formato PyTorch/safetensors y esta etiquetado para generacion de texto en ingles. Su relevancia radica en la combinacion de condicionamiento por autor y por tiempo, una formulacion poco habitual en modelos de generacion de texto abiertos, acompanada de una referencia a un articulo de arXiv (2505.15511) que documenta el enfoque.

La model card no proporciona detalles de arquitectura, datos de entrenamiento ni resultados de benchmarks en la informacion disponible, por lo que las especificaciones se limitan a los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetado como spatiotemporal-language-model; no se detalla el tipo de transformer ni si es MoE, SSM o hibrido) |
| Parametros totales | 1.300.378.080 (~1,3 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors en PyTorch; no se listan cuantizaciones GGUF u otras) |
| Idiomas soportados | Ingles (en) |
| Licencia | Other (licencia personalizada; acceso gated con aceptacion de condiciones) |
| Formato de pesos | Safetensors / PyTorch (libreria pytorch; tamano del repo 6,9 GB) |

## Arquitectura y entrenamiento

La informacion disponible solo identifica el modelo como un "spatiotemporal-language-model" con condicionamiento por autor y por tiempo (author-conditioned, time-conditioned), orientado a texto en ingles de Twitter. No se especifica si la arquitectura subyacente es un transformer denso, un modelo MoE, una arquitectura hibrida o un SSM, ni se detallan el numero de capas, dimensiones de atencion o mecanismos de atencion concretos.

Tampoco se documentan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de ajuste como RLHF, DPO o SFT. La referencia al articulo arXiv:2505.15511 sugiere que el metodo esta descrito en dicha publicacion, pero su contenido no se ha incluido en los datos disponibles, por lo que no se puede confirmar ningun detalle tecnico adicional.

## Capacidades

- Generacion de texto en ingles con condicionamiento por autor y por marca temporal (segun las etiquetas del modelo).
- Generacion de contenido orientado al dominio de Twitter/X (publicaciones y texto de redes sociales).
- Modelado de dependencia temporal: la etiqueta "time-conditioned" indica que la salida puede variar segun la fecha o el momento especificado.
- Condicionamiento estilistico por autor: la etiqueta "author-conditioned" indica que el modelo puede adaptar el texto a un autor concreto.
- Pipeline de text-generation en Hugging Face.
- Soporte de tool calling, function calling o agentes: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible; el modelo esta etiquetado solo como generacion de texto.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de estilo y autoria en redes sociales: el modelo puede generar texto condicionado por un autor concreto para estudiar como varia el estilo de publicacion entre usuarios, aprovechando la etiqueta author-conditioned.
- Simulacion de dinamica temporal en Twitter: al condicionar por tiempo, el modelo permite generar publicaciones plausibles para una fecha determinada, util en estudios de evolucion de discurso o de temas a lo largo del tiempo.
- Aumento de datos para investigacion en PLN social: generar ejemplos sinteticos etiquetados por autor y fecha para entrenar o evaluar clasificadores de estilo o de deteccion de bots.
- Estudio de deriva de opinion: generar texto de un mismo autor en distintas marcas temporales para analizar cambios de postura o de vocabulario a lo largo del tiempo.
- Prototipado de sistemas de recomendacion de contenido: usar las generaciones condicionadas para simular respuestas de usuarios y evaluar estrategias de recomendacion antes de desplegarlas.
- Investigacion academica sobre modelos espaciotemporales de lenguaje: reproducir o extender los experimentos del articulo asociado (arXiv:2505.15511) sobre condicionamiento por autor y tiempo.
- Generacion de texto de relleno realista para pruebas de carga en aplicaciones de redes sociales: producir publicaciones sinteticas con marcas temporales coherentes para entornos de test.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo denso de ~1,3 mil millones de parametros en FP16 serian necesarios aproximadamente 2,6 GB solo de pesos (mas memoria para el contexto y activaciones); en cuantizacion de 8 bits rondaria 1,3 GB y en 4 bits unos 0,7 GB. Estos calculos son estimaciones genericas y no estan confirmados por la model card.
- GPU recomendadas: no disponible en la informacion proporcionada. Para un modelo de este tamano, una GPU consumer como RTX 3090, RTX 4090 o superiores seria suficiente en FP16, y GPUs de datacenter como A100 o H100 no serian necesarias salvo para entrenamiento o despliegue de alta concurrencia.
- Compatibilidad con GPU consumer: probable por el tamano (~1,3B parametros), pero no confirmada por la documentacion disponible.
- Opciones de despliegue: no se especifican en la informacion proporcionada. Al estar en formato PyTorch/safetensors, seria compatible con frameworks estandar como Transformers, vLLM o TGI, aunque no hay confirmacion oficial.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Condicionamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STLM-twitter-v0.2 | ~1,3B | No disponible | Autor y tiempo | Other (gated) | Hugging Face, acceso restringido |
| Modelos de generacion de texto en ingles ~1B (comparativa generica) | ~1B | Variable | No | Variable | Hugging Face, acceso abierto en su mayoria |

No se dispone de informacion sobre modelos comparables especificos con condicionamiento espaciotemporal en los datos proporcionados, por lo que la comparativa con alternativas equivalentes es no disponible.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, lo que condiciona su uso en produccion y en pipelines automatizados.
- Licencia "other": no es una licencia estandar (no es Apache, MIT ni Llama); es necesario revisar los terminos especificos antes de cualquier uso comercial.
- Modelo entrenado y etiquetado solo para ingles; no se garantiza un rendimiento adecuado en otros idiomas.
- No se documentan sesgos conocidos ni medidas de mitigacion; al entrenarse con datos de Twitter, es probable que herede sesgos presentes en redes sociales, aunque no se confirma en la informacion disponible.
- Riesgo de alucinacion: no evaluado ni documentado en la informacion proporcionada.
- Longitud de contexto no disponible: se desconoce el limite practico de tokens por sesion.
- No se han publicado benchmarks ni evaluaciones de rendimiento, por lo que no es posible validar su calidad frente a alternativas.
- El modelo cuenta con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- No hay informacion sobre datos de entrenamiento, lo que dificulta evaluar riesgos de contaminacion o de uso de datos personales procedentes de Twitter.

## Enlaces

- Hugging Face: https://huggingface.co/bstadt/STLM-twitter-v0.2
- Articulo asociado: https://arxiv.org/abs/2505.15511
