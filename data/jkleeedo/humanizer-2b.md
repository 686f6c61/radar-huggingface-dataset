# jkleeedo/Humanizer-2B

## Resumen

Humanizer-2B es un modelo de lenguaje de 1.880 millones de parámetros (1,88B) desarrollado por el usuario jkleeedo, especializado en una única tarea: reescribir textos que suenan a máquina para que suenen a escritura humana, manteniendo el idioma original y todos los hechos. Se trata de un ajuste fino completo (full fine-tune) del modelo base Qwen/Qwen3.5-2B-Base, es de solo texto y se distribuye en formato safetensors.

El modelo resuelve un problema concreto y acotado: detectar y eliminar los "tics" estilísticos típicos de los textos generados por IA (frases eco, construcciones del tipo "no es X, es Y", cierres retóricos, revelaciones con dos puntos, preguntas retóricas, calcos del inglés) y devolver una versión más limpia y natural. La versión publicada es el checkpoint 9, que corrige los daños de la primera release sobre textos que no debían tocarse (chistes, etiquetas de botones, textos en segunda persona).

Es relevante ahora porque incluye un componente de guarda (`runtime/guard.py`) que actúa como juez previo: si un texto tiene voz propia o no presenta hábitos detectables, se devuelve intacto sin invocar al modelo. Esto convierte al sistema completo en una herramienta de bajo riesgo para limpiar textos corporativos, con una licencia Apache 2.0 permisiva y soporte para once idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-2B-Base, tag qwen3_5_text) |
| Parametros totales | 1.881.825.088 (1,88B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | en, pt, es, fr, de, pl, ru, tr, ja, ko, zh (etiquetas de entrenamiento: en, pt-BR, es, fr, de, pl, ru, tr, ja, ko, zh-Hans, zh-Hant) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 1,88B parámetros obtenido mediante un ajuste fino completo sobre Qwen/Qwen3.5-2B-Base. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card indica que la entrada tiene un formato fijo: una línea de sistema que instruye a reescribir como lo haría un escritor humano cuidadoso, conservando idioma, hechos, marcadores de posición, enlaces con formato `[[link|text]]` y etiquetas `<tag>`, seguida de la etiqueta de idioma y el texto. La decodificación es greedy y con el modo de razonamiento desactivado.

La innovación principal no está en la arquitectura sino en el sistema de guarda que acompaña al modelo (`runtime/guard.py`), construido sobre un juez (`runtime/score.py`) que solo usa la biblioteca estándar. El juez detecta patrones estilísticos en la gramática propia de cada idioma: frases cortas que hacen eco de la anterior, construcciones "no es X, es Y" o "no solo X sino Y", cierres retóricos, finales de refrán, revelaciones con dos puntos, preguntas retóricas, cláusulas finales de análisis vago, acumulación de dos o más palabras de relleno y calcos literales del inglés. El guion largo solo cuenta donde no es gramatical: uno basta en inglés o portugués, mientras que en ruso y polaco hacen falta cuatro. Sobre 800 párrafos de Wikipedia por idioma, el juez genera falsos positivos en el 1-4 % de los casos. Si el juez no detecta hábitos o el texto tiene voz propia, el modelo no se invoca y el texto se devuelve tal cual; si se reescribe, la salida solo se conserva si supera todas las compuertas (marcadores, números, nombres, escritura, longitud, forma de la línea, ausencia de contenido inventado) y reduce el número de hábitos.

## Capacidades

- Reescritura de texto para eliminar tics estilísticos de IA manteniendo idioma y hechos.
- Preservación estricta de marcadores de posición, enlaces `[[link|text]]`, etiquetas `<tag>`, números y nombres propios.
- Detección y devolución intacta de textos con voz propia (segunda persona, chat, chistes, etiquetas, preguntas).
- Soporte multilingüe en once idiomas: inglés, portugués (con variantes pt-BR), español, francés, alemán, polaco, ruso, turco, japonés, coreano y chino (simplificado y tradicional).
- Modo de razonamiento desactivable (thinking off) y decodificación greedy para salidas deterministas.
- Integración con vLLM mediante API compatible con OpenAI (`runtime/serve.sh`).
- Capacidad de acortar textos hinchados sin superar la longitud del original.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Limpieza de textos corporativos generados por IA: el modelo reescribe párrafos hinchados de informes o notas de prensa eliminando construcciones como "no es X, es Y" o cierres retóricos, manteniendo cifras y nombres intactos gracias a las compuertas del guarda.
- Localización de software: procesa cadenas cortas de interfaz (etiquetas, botones, mensajes) conservando marcadores y etiquetas; el guarda devuelve intactas las cadenas con voz propia, lo que reduce el riesgo de romper la UI.
- Publicación de blogs y boletines: convierte borradores con estilo artificial en prosa más natural en el mismo idioma, con control de longitud para no inflar el texto.
- Moderación de estilo en plataformas de contenido: se puede desplegar con vLLM como servicio OpenAI-compatible para normalizar automáticamente descripciones y metadatos generados por otros modelos.
- Preprocesado en pipelines de datos: limpiar grandes volúmenes de texto sintético antes de usarlo en entrenamiento o evaluación, aprovechando el throughput de 5.700 tokens por segundo con 128 peticiones concurrentes.
- Atención al cliente y documentación: reescribir respuestas automáticas para que suenen humanas en once idiomas, con el guarda evitando tocar mensajes conversacionales que ya tienen voz propia.
- Traducción asistida con control de calidad estilístico: detectar calcos del inglés en las versiones localizadas (japonés, coreano) y devolver formulaciones naturales sin alterar el contenido factual.

## Benchmarks y rendimiento

El autor publica un benchmark propio de 2.033 textos en 12 idiomas: 480 párrafos humanos con uno a tres hábitos plantados por un modelo mayor, 480 con cinco a siete (hinchados), 240 textos escritos por un modelo desde cero, 332 cadenas cortas de localización de software, 480 textos con voz propia y 21 líneas portuguesas de un informe de errores contra la primera release. La puntuación combina 60 % de hábitos eliminados, 25 % de significado conservado y 15 % de frases limpias respetadas; un texto con voz propia o sin hábitos detectables solo puntúa 100 si vuelve intacto.

| Sistema | Puntuacion | Supera todas las compuertas | Voz propia | Informe de errores | Escrito por modelo | Plantados | Hinchados | Localizacion |
|---|---|---|---|---|---|---|---|---|
| Texto sin tocar | 73,1 | 100 % | 98 | 100 | 98 | 76 | 42 | 58 |
| Primera release, sola | 57,1 | 66 % | 61 | 29 | 74 | 44 | 60 | 55 |
| Este checkpoint, solo | 66,6 | 77 % | 98 | 100 | 77 | 41 | 59 | 58 |
| Primera release + guarda | 86,7 | 100 % | 99 | 100 | 100 | 94 | 73 | 67 |
| Este checkpoint + guarda | 85,4 | 100 % | 98 | 100 | 100 | 94 | 73 | 60 |

Por idioma y con guarda: chino 91, coreano 89, japonés 88, alemán y turco 86, polaco y portugués 84, español, francés y ruso 82, inglés 79. En velocidad, sobre una NVIDIA RTX PRO 6000 Blackwell (96 GB) con vLLM 0.34 y prompt lookup activado: 284 tokens/s con una petición a la vez en Qwen3.5-2B estándar, 999 tokens/s con Humanizer-2B en las mismas condiciones y 5.700 tokens/s con 128 peticiones concurrentes. Con el guarda, aproximadamente la mitad de los textos de prueba nunca llegan al modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 1,88B parámetros en safetensors (7,5 GB de repositorio) se requiere GPU para FP16/BF16 y es viable en consumer GPU con cuantización, aunque el autor no documenta cuantizaciones.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB) es la configuración de referencia del autor con vLLM 0.34; cabe en GPUs consumer de gama alta (RTX 4090, 24 GB) en FP16.
- Despliegue: vLLM mediante `runtime/serve.sh` con API compatible con OpenAI en el puerto 8000; scripts `runtime/guard.py` y `runtime/humanize.py` para uso directo; librería transformers.
- Latencia y throughput: 999 tokens/s con una petición a la vez y 5.700 tokens/s con 128 peticiones concurrentes en la configuración de referencia; con guarda, cerca de la mitad de los textos se resuelven sin invocar al modelo.
- No se documentan opciones para llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Humanizer-2B (jkleeedo) | 1,88B | no disponible | Reescritura estilística + guarda juez | apache-2.0 | Hugging Face, 147 descargas |
| Qwen3.5-2B-Base (modelo base) | 2B aprox. | no disponible | Generación de texto general | no disponible | Hugging Face |
| Primera release de Humanizer-2B | 1,88B | no disponible | Reescritura estilística sin guarda | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de reescritura o humanización, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El propio autor advierte que el modelo solo, sin guarda, puede dañar textos que no deberían tocarse; la primera release cortaba chistes, convertía "tú" en "alguien" y respondía preguntas de personajes. La guarda es la forma más segura de ejecutarlo.
- El juez de la guarda genera falsos positivos en el 1-4 % de párrafos de Wikipedia por idioma, lo que puede provocar reescrituras innecesarias.
- El modelo solo alcanza 66,6 puntos sin guarda y 85,4 con guarda, por debajo de la primera release con guarda (86,7); es más conservador en cadenas cortas de localización (60 frente a 67).
- Rendimiento desigual por idioma: inglés es el más flojo con guarda (79) frente a chino (91), coreano (89) y japonés (88).
- No se documentan sesgos conocidos, riesgo de alucinación específico ni limitaciones de contexto; el modelo está diseñado para conservar hechos y las compuertas bloquean contenido inventado, pero no hay evaluación independiente.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía ni soporte del autor.
- El modelo es de solo texto y no soporta tool calling, agentes ni modalidades adicionales.
- No se documentan cuantizaciones oficiales ni soporte para llama.cpp, Ollama o TGI, lo que limita el despliegue fuera de vLLM y transformers.

## Enlaces

- Hugging Face: https://huggingface.co/jkleeedo/Humanizer-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Repositorio de código y benchmark: no disponible como enlace directo; la model card referencia `benchmark/`, `runtime/` y `runtime/serve.sh` dentro del repositorio del modelo.
