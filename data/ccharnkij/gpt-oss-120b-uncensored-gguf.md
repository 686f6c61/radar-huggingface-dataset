# ccharnkij/gpt-oss-120b-Uncensored-GGUF

## Resumen

gpt-oss-120b-Uncensored-GGUF es una distribucion en formato GGUF del modelo gpt-oss-120b-Uncensored, un ajuste fino del gpt-oss-120b de OpenAI. El autor del ajuste y de esta cuantizacion es ccharnkij, un desarrollador independiente que publica versiones con las capas de rechazo atenuadas (uncensored). El modelo base es un transformer denso de aproximadamente 116.800 millones de parametros, disenado originalmente por OpenAI para razonamiento, generacion de texto y uso conversacional con soporte de tool calling.

La relevancia de esta ficha radica en que combina el rendimiento del gpt-oss-120b original con una reduccion de los filtros de seguridad, algo que interesa a investigadores que estudian alineamiento, robustez y comportamiento de modelos ante prompts adversarios. Al estar en GGUF, permite ejecutar un modelo de ~117B de parametros en hardware de consumo mediante cuantizacion agresiva, aunque con requisitos de memoria considerables.

El repositorio ocupa 321,6 GB e incluye multiples niveles de cuantizacion. La licencia declarada es Apache 2.0, heredada del modelo base, y el unico idioma declarado es el ingles. No se han publicado resultados de benchmarks especificos para esta variante en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de openai/gpt-oss-120b) |
| Parametros totales | 116.829.156.672 (~117B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Multiples niveles GGUF (el repo ocupa 321,6 GB; niveles concretos no disponibles) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (existe version safetensors en el repo del modelo no cuantizado) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del gpt-oss-120b de OpenAI, un transformer denso de ~117B de parametros. La model card de esta variante no detalla la composicion del dataset de ajuste fino, el numero de tokens utilizados ni si se emplearon tecnicas de RLHF o DPO. El unico dato explicito es que se trata de una version "uncensored", es decir, entrenada para reducir las respuestas de rechazo del modelo base.

Esta distribucion GGUF es una cuantizacion post-entrenamiento del ajuste fino en safetensors (ccharnkij/gpt-oss-120b-Uncensored). No se especifica en la informacion disponible la herramienta de cuantizacion empleada ni los metodos de calibracion. El modelo base de OpenAI incorpora capacidades de razonamiento y tool calling, que se conservan en el ajuste fino segun los tags del repositorio (reasoning, conversational, endpoints_compatible).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento explicito (tag reasoning en el repositorio; la model card no detalla el uso de etiquetas think).
- Tool calling / function calling, heredado del modelo base (tag endpoints_compatible).
- Capacidades de agente y razonamiento multi-paso, segun las capacidades del gpt-oss-120b original.
- Respuestas sin las capas de rechazo habituales del modelo alineado (comportamiento "uncensored").
- Soporte multilingue limitado: solo se declara ingles.
- No se declaran capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: permite estudiar como cambia el comportamiento de un modelo al eliminar los filtros de rechazo, comparando respuestas con el gpt-oss-120b original en conjuntos de prompts adversarios.
- Evaluacion de robustez de salvaguardas: util para red teams que necesitan un modelo menos restrictivo como referencia para medir la eficacia de clasificadores de contenido.
- Generacion de texto creativo sin restricciones editoriales: escritura de ficcion con tematicas sensibles donde el modelo base rechazaria peticiones.
- Despliegue local con llama.cpp u Ollama: al estar en GGUF, puede ejecutarse en estaciones de trabajo con suficiente RAM o VRAM sin depender de APIs externas.
- Experimentos de cuantizacion: el repositorio con multiples niveles GGUF sirve para medir la degradacion de calidad de un modelo de ~117B al reducir precision.
- Pipelines de generacion de texto autoalojados: integracion via endpoints compatibles con OpenAI para tareas conversacionales en ingles donde no se requiera moderacion automatica.
- Analisis de sesgos y contenido danino: estudio academico de las respuestas de un modelo sin alineamiento de seguridad en dominios controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: un modelo de ~117B en GGUF requiere al menos ~60-70 GB en cuantizacion de 4 bits y ~35-40 GB en 2-3 bits, aunque la calidad se degrada notablemente en los niveles mas bajos. El repo completo ocupa 321,6 GB, lo que sugiere la presencia de niveles altos (Q8, F16) que superan los 120 GB.
- GPU recomendadas: para cuantizaciones de 4 bits, una o varias A100 80GB, H100 80GB o RTX 6000 Ada. Para niveles de 8 bits o superiores, se necesitan multiples GPU o configuraciones multi-nodo.
- GPU de consumo: posible en RTX 4090 (24 GB) solo con cuantizaciones muy agresivas y descarga parcial a RAM del sistema, con latencia alta; en la practica se recomienda un equipo con 64-128 GB de RAM y offloading a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones; para produccion con GPU se usaria la version safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada. En configuraciones con offloading a CPU se espera un throughput bajo (unos pocos tokens por segundo), muy dependiente del ancho de banda de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ccharnkij/gpt-oss-120b-Uncensored-GGUF | ~117B | No disponible | Apache 2.0 | GGUF | Variante sin filtros de rechazo |
| openai/gpt-oss-120b | ~117B | No disponible | Apache 2.0 | safetensors | Modelo base alineado de OpenAI |
| ccharnkij/gpt-oss-120b-Uncensored | ~117B | No disponible | Apache 2.0 | safetensors | Version de precision completa del ajuste fino |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": la reduccion de filtros de rechazo implica mayor probabilidad de generar contenido danino, ofensivo o ilegal. El autor lo restringe a fines de investigacion y educativos.
- Riesgo elevado de alucinacion, especialmente en cuantizaciones agresivas, donde la perdida de precision puede degradar la coherencia y el razonamiento.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado ni documentado.
- No se especifica la longitud de contexto soportada; conviene verificar en el modelo base antes de usarlo en tareas de contexto largo.
- La licencia Apache 2.0 permite uso comercial segun los terminos de la licencia, pero el caracter "uncensored" puede incumplir politicas de plataformas, terminos de servicio de proveedores cloud y normativa sobre contenido en determinadas jurisdicciones. La responsabilidad recae en el desplegador.
- El ajuste fino lo realiza un autor independiente sin documentacion sobre el dataset ni el proceso; no hay garantias de calidad ni de ausencia de sesgos introducidos.
- El repositorio tiene 0 likes y ~2000 descargas, lo que sugiere poca validacion por parte de la comunidad.
- Para produccion se recomienda usar la version safetensors con vLLM o TGI, no los GGUF, por rendimiento y estabilidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ccharnkij/gpt-oss-120b-Uncensored-GGUF
- Version safetensors del ajuste fino: https://huggingface.co/ccharnkij/gpt-oss-120b-Uncensored
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Apoyo al autor: https://buymeacoffee.com/ccharnkij
