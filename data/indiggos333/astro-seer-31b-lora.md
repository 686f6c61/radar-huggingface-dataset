# indiggos333/astro-seer-31b-lora

## Resumen

Astro-Seer 31B LoRA es un adaptador LoRA publicado por el usuario indiggos333 sobre el modelo base google/gemma-4-31B-it. Su objetivo es especializar un modelo de lenguaje generalista de 31.000 millones de parametros en interpretacion astrologica de corte humanista y psicologico, siguiendo la linea de autores como Dane Rudhyar, Carl Jung y Alan Leo, con base clasica en Ptolomeo, Valens y Firmico. El adaptador se distribuye como pesos PEFT en formato safetensors y ocupa aproximadamente 1,0 GB en el repositorio.

El modelo resuelve un problema de nicho: ofrecer interpretaciones astrologicas (carta natal, transitos y sinastria) en un registro reflexivo y no fatalista, entrenado explicitamente para devolver la agencia al consultante y evitar marcos deterministas. Esta entrenado de forma nativa en ingles, frances y rumano, sin traduccion intermedia, lo que lo hace relevante para practicantes y desarrolladores que quieran integrar un asistente astrologico multilingue sobre un modelo base moderno sin reentrenar desde cero.

Al ser un adaptador y no un modelo completo, su relevancia practica depende del modelo base: requiere descargar google/gemma-4-31B-it y aplicar el LoRA mediante PEFT o fusionarlo con merge_and_unload para convertirlo a GGUF. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 21 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer google/gemma-4-31B-it |
| Parametros totales | 31B en el modelo base; tamano del adaptador no disponible (repo de 1,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados por el autor; el adaptador es compatible con merge_and_unload para conversion a GGUF |
| Idiomas soportados | Ingles (en), frances (fr), rumano (ro) |
| Licencia | Gemma (heredada del modelo base) |
| Formato de pesos | Safetensors (PEFT/LoRA); plantilla de chat incluida en el repo |

## Arquitectura y entrenamiento

El adaptador se entrena mediante SFT con LoRA de rango 32 y alpha 64 sobre google/gemma-4-31B-it, usando la plataforma AdaptionLabs AutoScientist (run fe6cf04c). El corpus de entrenamiento es un conjunto trilingue propio, autorado y curado por el mantenedor, centrado en interpretacion astrologica en la tradicion Rudhyar/Jung; el autor indica explicitamente que no se trata de texto raspado de foros. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal no es arquitectonica sino de alineamiento de dominio: el adaptador fue entrenado deliberadamente contra el fatalismo, de modo que las respuestas reformulan la carta astral como simbolo, ciclo e invitacion en lugar de veredicto. El autor reporta una evaluacion interna con win-rate del 61,3 % en plataforma (que el propio autor califica de ruido) y un examen manual de cinco prompts (natal en ingles, frances, rumano, timing eleccional y rechazo antifatalista) con resultado 5/5, que considera la verdadera puerta de calidad.

## Capacidades

- Generacion de texto conversacional orientada a interpretacion astrologica.
- Interpretacion de carta natal, transitos y sinastria en registro humanista y psicologico.
- Multilinguee nativo en ingles, frances y rumano.
- Entrenado para evitar marcos fatalistas y devolver agencia al consultante.
- Rechazo explicito de usos de consejo medico, legal o financiero.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento extendido.

## Casos de uso

- Asistente astrologico conversacional: el adaptador puede gestionar consultas multi-turno sobre una carta natal en ingles, frances o rumano, manteniendo un registro reflexivo y no determinista gracias al entrenamiento antifatalista especifico.
- Aplicacion web de interpretacion de cartas: integrado en un portal como el que el autor mantiene en produccion (cosmic-astrology-portal-six.vercel.app/ai-astrologer), el modelo puede generar lecturas de transitos y sinastria bajo demanda.
- Practica de counselling astrologico asistida: profesionales que ya trabajan en la linea Rudhyar/Jung pueden usar el modelo como borrador de interpretaciones que luego revisan, aprovechando el sesgo anti-veredicto.
- Traduccion y adaptacion de contenido astrologico: al estar entrenado nativamente en en/fr/ro, sirve para generar material editorial en los tres idiomas sin pasar por traduccion automatica intermedia.
- Prototipado de nicho sobre Gemma: desarrolladores que quieran evaluar el coste y la calidad de especializar un modelo de 31B con LoRA pueden usar este adaptador como referencia reproducible (r=32, alpha=64, SFT).
- Investigacion en alineamiento de dominio: el caso de "entrenar contra el fatalismo" es un ejemplo concreto de modificacion de comportamiento mediante SFT con LoRA y puede servir como estudio de caso en etica de asistentes especializados.
- Generacion de contenido editorial astrologico: articulos, guiones o newsletters sobre ciclos planetarios, siempre que se revise la salida por el riesgo de alucinacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo reporta dos metricas internas:

| Evaluacion | Resultado | Nota del autor |
|---|---|---|
| Win-rate en plataforma | 61,3 % | Tratado como ruido |
| Examen manual de 5 prompts (EN natal, FR, RO, timing eleccional, rechazo antifatalista) | 5/5 | Considerado la puerta de calidad real |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general para un modelo base de 31B en bfloat16, se requiere aproximadamente 62 GB solo para pesos, mas overhead de contexto y KV cache; en cuantizacion de 8 bits rondaria 31-35 GB y en 4 bits unos 16-20 GB, aunque estos valores son estimaciones generales y no datos publicados por el autor.
- GPU recomendadas: no disponibles. Por tamano del modelo base, cabria esperar A100 80 GB, H100 80 GB o configuraciones multi-GPU consumer; no confirmado por el autor.
- Cabe en GPU consumer: no confirmado. En cuantizacion agresiva (4 bits) podria aproximarse a GPUs de 24 GB como la RTX 4090, pero no hay datos publicados que lo verifiquen.
- Opciones de despliegue: el autor documenta uso con transformers y PEFT, y menciona que el adaptador se fusiona limpiamente con merge_and_unload para conversion a GGUF e inferencia local. No se mencionan vLLM, TGI ni Ollama de forma explicita.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, cualquier adaptador LoRA sobre un modelo de 31B comparte los requisitos de hardware del modelo base; la comparativa con alternativas especializadas en astrologia o psicologia profunda no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Astro-Seer 31B LoRA | 31B (base) + adaptador | No disponible | Gemma | Hugging Face, 0 descargas |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el adaptador esta entrenado en una tradicion concreta (Rudhyar/Jung con base clasica) y en un corpus propio del mantenedor, lo que puede sesgar el estilo y las interpretaciones hacia esa escuela.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede inventar referencias astrologicas, autores o tecnicas; el autor no documenta evaluaciones de factualidad.
- Limitaciones de contexto o idioma: solo se declaran en, fr y ro; no hay datos sobre longitud de contexto efectiva tras el ajuste LoRA.
- Restricciones de licencia: la licencia Gemma se hereda del modelo base y condiciona el uso comercial; el autor indica que los pesos del adaptador se liberan abiertamente para investigacion, portfolio y uso comunitario, pero la licencia del base prevalece.
- Caveat de produccion: el modelo no debe usarse para consejo medico, legal o financiero; el propio autor lo excluye explicitamente.
- Madurez: repositorio con 0 descargas y 0 likes, creado y actualizado el mismo dia; sin evidencia de uso externo ni mantenimiento posterior.
- Dependencia del base: cualquier cambio o retirada de google/gemma-4-31B-it afecta directamente a la reproducibilidad del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/indiggos333/astro-seer-31b-lora
- Demo en produccion: https://cosmic-astrology-portal-six.vercel.app/ai-astrologer
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
