# algoprog/hydor-suggest-49m

## Resumen

hydor-suggest-49m (renombrado internamente como grayling-49m desde el 30 de noviembre de 2026) es un modelo de lenguaje de 48,8 millones de parámetros desarrollado por algoprog, diseñado específicamente para predecir la siguiente palabra mientras el usuario escribe. No es un modelo conversacional ni un generador de texto general: su única función es completar palabras en unos 200 idiomas con la latencia suficiente para ejecutarse en cada pulsación de tecla sobre una CPU convencional, sin GPU.

El modelo forma parte del proyecto Grayling, una herramienta de autocompletado multiplataforma (macOS, Windows y Linux) que se integra en cualquier aplicación del sistema. Su relevancia radica en que demuestra que un modelo de menos de 50 millones de parámetros, entrenado con un objetivo acotado y combinado mediante una compuerta aprendida con un modelo mayor (Qwen3.5-0.8B-Base), puede superar a los teclados predictivos comerciales de iPhone y Gboard en ahorro de pulsaciones.

La arquitectura combina convoluciones cortas y atención, emplea el tokenizador de Qwen3.5 para permitir la mezcla con dicho modelo y se distribuye bajo licencia AGPL-3.0. El repositorio ocupa 0,7 GB y acumula 921 descargas en Hugging Face en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de convoluciones cortas y atención (transformer híbrido ligero) |
| Parámetros totales | 48.766.336 (48,8 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el motor propio de Grayling gestiona los pesos; el paquete descarga aproximadamente 0,3 GB) |
| Idiomas soportados | Multilingüe, aproximadamente 200 idiomas |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (librería `grayling`, no compatible con `transformers`) |

## Arquitectura y entrenamiento

El modelo es una red pequeña de convoluciones cortas combinadas con mecanismos de atención, con 48,8 millones de parámetros. Utiliza el tokenizador de Qwen3.5, decisión que permite mezclarlo a nivel de token con Qwen3.5-0.8B-Base mediante una compuerta aprendida que decide, en cada paso, cuánto confiar en cada modelo, junto con un conmutador por idioma que determina cuándo Qwen3.5 funciona en solitario. Esta arquitectura híbrida de dos modelos es la innovación técnica principal del sistema Grayling.

El entrenamiento se realizó en varias fases. Primero, un preentrenamiento sobre texto web público en unos 200 idiomas con 49 mil millones de tokens, dando peso adicional a los idiomas que los modelos grandes manejan peor. Después, un ajuste sobre texto que las personas escriben realmente (chats y correo electrónico) en la versión 2, y un entrenamiento adicional sobre entradas más largas en la versión 3 (3 de diciembre de 2026), que aprovecha mejor el texto previo al cursor y el mensaje anterior de una conversación. Los conjuntos de datos declarados incluyen FineWeb-2, FineWeb-Edu, OASST2, Aya, Wikipedia, MADLAD-400, WildChat-1M, arena-human-preference-140k, HH-RLHF, correos de Enron y un conjunto sintético de correos de sinabis-group. No se especifica en la información disponible si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Predicción de la siguiente palabra durante la escritura, en aproximadamente 200 idiomas, con una ventana de contexto que en la versión 3 incorpora el texto anterior del campo de escritura y el mensaje previo de la conversación.
- Salida con indicador de confianza: cada sugerencia incluye una puntuación (`conf`) y una señal booleana (`show`) que indica si el modelo considera que la predicción es suficientemente fiable para mostrarla.
- Ahorro de pulsaciones medible: la combinación con Qwen3.5-0.8B alcanza un 45 % de ahorro en inglés y un 35 % en otros ocho idiomas en la prueba FLORES-200.
- Aprendizaje personalizado en local: el sistema puede entrenar una copia privada del modelo con el texto del propio usuario sin que este salga del ordenador.
- Mejora del 16,1 % al 21,8 % de pulsaciones ahorradas tras el aprendizaje personal en el caso medido (una persona escribiendo principalmente a agentes de código).
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento; no es un modelo de chat.
- No emplea etiquetas think ni ningún mecanismo de razonamiento explícito.

## Casos de uso

- Autocompletado de sistema en el escritorio: instalando la aplicación Grayling (macOS, Windows, Linux), el modelo sugiere la siguiente palabra en cualquier campo de texto de cualquier aplicación, con unas 20 ms por pulsación en 4 núcleos y menos de 0,5 GB de memoria, lo que lo hace viable en equipos sin GPU.
- Integración en editores y clientes de correo propios: mediante `pip install grayling`, el motor `Engine.load(download(), threads=4)` expone el método `suggest(text=..., precision=0.3)`, que devuelve la palabra a añadir y la confianza, permitiendo integrar la sugerencia en un editor de texto o en un cliente de correo sin depender de servicios en la nube.
- Escritura multilingüe: con cobertura de unos 200 idiomas y ejemplos funcionales en español, alemán e inglés, resulta adecuado para usuarios que redactan en varios idiomas y necesitan sugerencias coherentes con el idioma activo.
- Privacidad en la escritura: al ejecutarse íntegramente en local y permitir el entrenamiento personalizado sin enviar texto a servidores externos, encaja en entornos con requisitos estrictos de confidencialidad, como despachos legales, sanidad o administración pública.
- Asistencia a la redacción de correo profesional: entrenado también con correos de Enron y un conjunto sintético de correos, el modelo predice fórmulas y palabras habituales en comunicaciones formales, lo que reduce el tiempo de composición de mensajes repetitivos.
- Mejora de teclados y aplicaciones móviles o de escritorio de terceros: los paquetes para npm y Rust, junto con la API HTTP local, permiten incorporar la predicción a aplicaciones web, aplicaciones de escritorio en Rust o servicios locales sin reentrenar el modelo.
- Investigación sobre modelos pequeños y eficiencia: con 48,8 M de parámetros y 49 mil millones de tokens de preentrenamiento, sirve como caso de estudio reproducible para experimentos de destilación, mezcla de modelos y evaluación de autocompletado multilingüe.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente). La métrica es el porcentaje de pulsaciones ahorradas con la primera sugerencia, con las mismas frases escritas tecla a tecla en cada programa, sobre el conjunto FLORES-200 devtest (193 idiomas que usan espacios, 20 frases por idioma).

| Sistema | Inglés | 8 otros idiomas |
|---|---:|---:|
| Grayling (este modelo combinado con Qwen3.5-0.8B) | 45 % | 35 % |
| Este modelo en solitario | 31 % | 20 % |
| Teclado de iPhone | 35 % | 31 % |
| Gboard (Android) | 28 % | 27 % |

Resultados del model-index sobre FLORES-200 devtest (193 idiomas, 20 frases cada uno), métrica `keystrokes_saved`:

| Configuración | Pulsaciones ahorradas al 40 % de acierto |
|---|---:|
| Qwen3.5-0.8B-Base en solitario | 9,0 % |
| Qwen3.5-0.8B-Base mezclado con este modelo | 11,2 % |
| Este modelo en solitario | 7,3 % |

Resultados tras el aprendizaje personalizado (una persona, mensajes a agentes de IA, prueba sobre 500 fragmentos de las dos semanas siguientes):

| Palabras mostradas correctas | Modelo publicado | Tras aprendizaje | Diferencia (IC 95 %) |
|---|---:|---:|---:|
| Al menos el 20 % | 28,2 % | 32,2 % | +3,9 (+3,3 a +4,7) |
| Al menos el 50 % | 21,0 % | 25,0 % | +4,0 (+3,1 a +5,0) |

En solitario, el modelo pasó del 16,1 % al 21,8 % de pulsaciones ahorradas tras el aprendizaje (solo texto escrito, 40 % de acierto; +5,7, intervalo +4,8 a +6,8), medido con la versión 2.

## Requisitos de hardware

- Inferencia en CPU: aproximadamente 20 ms por pulsación en 4 núcleos y menos de 0,5 GB de memoria incluyendo sus ficheros, según el autor.
- No requiere GPU; está pensado para ejecutarse en procesadores convencionales de portátiles y equipos de escritorio.
- El paquete descarga alrededor de 0,3 GB de pesos; el repositorio completo ocupa 0,7 GB.
- Despliegue mediante el motor propio de Grayling: paquete de Python (`pip install grayling`), paquetes para npm y Rust, y una API HTTP local.
- No es compatible con `transformers`, por lo que no se despliega con vLLM, TGI, llama.cpp ni Ollama en la información disponible.
- No se han publicado datos de throughput agregado ni de latencia en GPU en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hydor-suggest-49m (este modelo) | 48,8 M | No disponible | Predicción de siguiente palabra multilingüe | AGPL-3.0 | Hugging Face, paquetes Python/npm/Rust |
| Qwen3.5-0.8B-Base | 0,8 B | No disponible | Modelo base de propósito general | No disponible en la información | Hugging Face |
| Teclado de iPhone | No disponible | No disponible | Predicción integrada en el sistema | Propietaria | Solo en iOS |
| Gboard (Android) | No disponible | No disponible | Predicción integrada en el sistema | Propietaria | Solo en Android |

La comparación relevante es frente a los teclados predictivos comerciales, donde el sistema Grayling supera a ambos en ahorro de pulsaciones (45 % frente a 35 % y 28 % en inglés). Frente a Qwen3.5-0.8B-Base, la mezcla de ambos modelos mejora el ahorro de pulsaciones del 9,0 % al 11,2 % en la métrica del model-index, lo que justifica el uso conjunto.

## Limitaciones y advertencias

- El modelo solo continúa texto: no mantiene conversaciones, no responde preguntas y no debe emplearse como modelo de chat o de instrucciones.
- No dispone de soporte de tool calling, agentes, visión ni audio.
- La longitud de contexto no está documentada, lo que dificulta planificar integraciones con entradas largas más allá de lo descrito en la versión 3 (texto previo del campo y mensaje anterior).
- Los benchmarks son declarados por el autor y no están verificados de forma independiente; las métricas de aprendizaje personalizado provienen de una única persona, por lo que su generalización es limitada.
- El rendimiento en idiomas distintos del inglés y de los ocho evaluados (español, alemán, francés, portugués, italiano, griego, polaco y turco) no está cuantificado en la información disponible.
- La licencia AGPL-3.0 impone obligaciones copyleft fuertes: el uso en servicios en red puede exigir la publicación del código fuente modificado, lo que condiciona su adopción en productos comerciales cerrados.
- Riesgo de sugerencias incorrectas o inapropiadas en contextos sensibles; el indicador `show` mitiga parcialmente este riesgo, pero no lo elimina.
- El modelo depende del motor propietario de Grayling y no es portable a los runners estándar de `transformers`, lo que limita su integración en infraestructuras de inferencia convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/algoprog/hydor-suggest-49m
- Repositorio Grayling: https://github.com/algoprog/grayling
- Instalación de Grayling: https://github.com/algoprog/grayling#get-it
- Documentación del modelo y datos de entrenamiento: https://github.com/algoprog/grayling/blob/main/docs/model.md
- Resultados completos con intervalos: https://github.com/algoprog/grayling/blob/main/docs/results.md
- README del paquete de Python: https://github.com/algoprog/grayling/blob/main/bindings/python/README.md
- README del paquete de npm: https://github.com/algoprog/grayling/blob/main/packages/grayling/README.md
- README del paquete de Rust: https://github.com/algoprog/grayling/blob/main/crates/grayling/README.md
- API HTTP local: https://github.com/algoprog/grayling/blob/main/docs/http-api.md
- Qwen3.5-0.8B-Base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
