# algoprog/grayling-49m

## Resumen

Grayling-49m es un modelo de lenguaje de 48,8 millones de parámetros desarrollado por algoprog, diseñado específicamente para la predicción de la siguiente palabra (autocompletado) mientras el usuario escribe, en aproximadamente 200 idiomas. No es un modelo conversacional: su única función es continuar el texto que recibe, sugiriendo la palabra siguiente con una estimación de confianza asociada. Se distribuye como el motor del proyecto Grayling, una aplicación de autocompletado para macOS, Windows y Linux, y también mediante bindings de Python, npm y Rust, además de una API HTTP local.

La relevancia del modelo reside en su diseño orientado a latencia y huella de memoria extremadamente bajas: es capaz de ejecutarse en CPU convencional a razón de unos 20 ms por pulsación en 4 núcleos y con menos de 0,5 GB de memoria incluyendo sus ficheros, sin necesidad de GPU. Incorpora un tokenizador compatible con Qwen3.5, lo que permite combinarlo con Qwen3.5-0.8B-Base mediante una compuerta aprendida que decide en cada paso cuánto confiar en cada modelo, con un conmutador por idioma para los casos en que Qwen3.5 funciona mejor en solitario.

El modelo se entrenó en dos fases principales: preentrenamiento sobre texto web público en unos 200 idiomas (49 mil millones de tokens, con peso extra en los idiomas peor cubiertos por modelos grandes) y un ajuste posterior sobre texto realmente tecleado por personas (chats y correo electrónico). La versión 3, publicada el 3 de diciembre de 2026, amplía las entradas a contextos más largos, incluyendo el mensaje previo de una conversación y el texto alrededor del cursor. Hasta el 30 de noviembre de 2026 se distribuía con el nombre `hydor-suggest-49m`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de convoluciones cortas y atención (no transformer estándar) |
| Parametros totales | 48.766.336 (48,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la versión 3 admite entradas más largas: mensaje previo de chat y texto alrededor del cursor) |
| Tipos de cuantizacion | no disponible (el motor propio de Grayling gestiona los pesos; el paquete descarga unos 0,3 GB) |
| Idiomas soportados | Multilingüe, aproximadamente 200 idiomas |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Tokenizador | Compatible con Qwen3.5 |
| Librería | grayling (no es un modelo de `transformers`) |
| Tamaño del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

La arquitectura combina una red pequeña de convoluciones cortas con mecanismos de atención, sumando 48,8 millones de parámetros. Emplea el tokenizador de Qwen3.5, decisión que permite mezclar sus predicciones con las de Qwen3.5-0.8B-Base: una compuerta aprendida estima en cada paso cuánto peso dar a cada modelo, y un conmutador por idioma determina los casos en que conviene usar Qwen3.5 en solitario. Esta mezcla eleva la tasa de acierto del sistema completo por encima de la de cualquiera de los dos modelos por separado.

El entrenamiento se realizó en dos etapas. Primero, un preentrenamiento sobre texto web público en unos 200 idiomas con 49 mil millones de tokens, dando peso adicional a los idiomas que los modelos grandes manejan peor. Después, un ajuste sobre texto que personas han tecleado realmente (conversaciones de chat y correo electrónico, en la versión 2) y, en la versión 3, sobre entradas más largas que incluyen el mensaje anterior de una conversación y el texto que rodea al cursor. Los conjuntos de datos declarados incluyen FineWeb-2, FineWeb-Edu, OASST2, Aya, Wikipedia, MADLAD-400, WildChat-1M, arena-human-preference-140k, HH-RLHF, Enron Emails y Sinabis-100k-synthetic-emails. No se documenta en la información disponible el uso de RLHF o DPO.

## Capacidades

- Predicción de la siguiente palabra en tiempo real mientras se escribe, con salida de la palabra sugerida y una puntuación de confianza (`conf`) que indica si mostrarla o no (`show`).
- Autocompletado multilingüe en aproximadamente 200 idiomas, con soporte específico para inglés, español, alemán, francés, portugués, italiano, griego, polaco y turco en las evaluaciones publicadas.
- Funcionamiento en CPU sin GPU, con latencia de unos 20 ms por pulsación en 4 núcleos.
- Mezcla con Qwen3.5-0.8B-Base mediante compuerta aprendida y conmutador por idioma, para mejorar las sugerencias en los casos en que el modelo pequeño no basta.
- Aprendizaje personalizado en local: el modelo puede ajustarse a partir del texto tecleado por el usuario sin que sus datos salgan del ordenador.
- Integración mediante bindings de Python, npm y Rust, además de una API HTTP local.
- No soporta tool calling, function calling, razonamiento multi-paso ni modo de pensamiento; no es un modelo conversacional.

## Casos de uso

- Autocompletado de escritorio en cualquier aplicación: el modelo se integra en el sistema operativo (macOS, Windows, Linux) mediante la aplicación Grayling y sugiere la siguiente palabra en campos de texto de correo, chats, editores o navegadores, con latencia de 20 ms por pulsación en CPU.
- Asistentes de redacción en correo electrónico: la versión 3 aprovecha el mensaje previo de la conversación y el texto alrededor del cursor para sugerir continuaciones coherentes en hilos de correo, útil para respuestas rápidas en entornos corporativos.
- Aplicaciones de mensajería con requisitos de privacidad: al ejecutarse en local y poder entrenarse sobre el texto del usuario sin enviarlo a la nube, encaja en herramientas donde el contenido no puede salir del dispositivo.
- Soporte multilingüe en teclados y editores: con cobertura de unos 200 idiomas, permite ofrecer autocompletado en aplicaciones internacionales sin depender de servicios externos.
- Integración en pipelines de agentes de código con Qwen3.5: la mezcla con Qwen3.5-0.8B-Base permite usar el modelo pequeño como capa de sugerencia rápida y delegar en el modelo mayor cuando la confianza es baja, reduciendo el coste de inferencia.
- Prototipado de interfaces de escritura asistida: los bindings de Python y la API HTTP local permiten incorporar el modelo en prototipos de investigación sobre predicción de texto, medición de pulsaciones ahorradas o estudios de aceptación de sugerencias.
- Ajuste personalizado para usuarios concretos: el entrenamiento local sobre el historial de escritura de una persona mejora la tasa de acierto de las sugerencias (de 28,2 % a 32,2 % en el umbral del 20 % de confianza, según los datos del autor).

## Benchmarks y rendimiento

Resultados declarados por el autor sobre FLORES-200 devtest (193 idiomas que usan espacios, 20 frases por idioma), midiendo el porcentaje de pulsaciones ahorradas con la primera sugerencia:

| Metrica | Valor |
|---|---|
| Pulsaciones ahorradas al 40 % de acierto, Qwen3.5-0.8B-Base en solitario | 9,0 % |
| Pulsaciones ahorradas al 40 % de acierto, este modelo mezclado con Qwen3.5-0.8B-Base | 11,2 % |
| Pulsaciones ahorradas al 40 % de acierto, este modelo en solitario | 7,3 % |

Datos adicionales de la model card (porcentaje de teclas ahorradas con la primera sugerencia, frases de FLORES-200 tecleadas tecla a tecla):

| Sistema | Ingles | 8 otros idiomas |
|---|---:|---:|
| Grayling (este modelo con Qwen3.5-0.8B) | 45 % | 35 % |
| Este modelo en solitario | 31 % | 20 % |
| Teclado de iPhone | 35 % | 31 % |
| Gboard (Android) | 28 % | 27 % |

Tras aprendizaje personalizado sobre los mensajes de una persona a agentes de IA (evaluado sobre 500 piezas de las dos semanas siguientes):

| Palabras mostradas correctas | Modelo publicado | Tras aprendizaje | Diferencia (intervalo 95 %) |
|---|---:|---:|---:|
| Al menos 20 % | 28,2 % | 32,2 % | +3,9 (+3,3 a +4,7) |
| Al menos 50 % | 21,0 % | 25,0 % | +4,0 (+3,1 a +5,0) |

En solitario, el modelo pasó de 16,1 % a 21,8 % de teclas ahorradas tras el aprendizaje (solo texto tecleado, 40 % de acierto; +5,7, intervalo +4,8 a +6,8). Estas cifras corresponden a la versión 2; la versión 3 mantiene el rendimiento tras el aprendizaje (−0,01, intervalo −0,59 a +0,50). Los resultados no están verificados de forma independiente (`verified: false`).

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo se ejecuta en CPU. El paquete descarga aproximadamente 0,3 GB de pesos y el conjunto con sus ficheros ocupa menos de 0,5 GB de memoria.
- GPU recomendadas: no aplica; el diseño está pensado para CPU convencional.
- Cabe en cualquier equipo de consumo: funciona en procesadores de escritorio y portátiles sin tarjeta gráfica.
- Despliegue: motor propio de Grayling (no es un modelo de `transformers`), con bindings de Python (`pip install grayling`), paquetes de npm y Rust, y una API HTTP local. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 20 ms por pulsación en 4 núcleos de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Grayling-49m | 48,8 M | no disponible | Autocompletado de siguiente palabra en ~200 idiomas, CPU | AGPL-3.0 | Hugging Face, paquetes Python/npm/Rust |
| Qwen3.5-0.8B-Base | 0,8 B | no disponible | Modelo base de propósito general, mezclable con Grayling | no disponible en la información | Hugging Face |
| Teclados comerciales (iPhone, Gboard) | no disponible | no disponible | Autocompletado integrado en teclado móvil | propietaria | Solo en sus plataformas |

La comparación directa con Qwen3.5-0.8B-Base es la más relevante porque el autor mide ambos sistemas sobre el mismo conjunto de evaluación y documenta la mezcla de los dos. Frente a los teclados comerciales, los datos del autor sitúan a Grayling por delante en pulsaciones ahorradas tanto en inglés como en el resto de idiomas evaluados.

## Limitaciones y advertencias

- No es un modelo conversacional ni de instrucciones: solo continúa el texto recibido y no admite tool calling, razonamiento multi-paso ni modo de pensamiento.
- Riesgo de sugerencias incorrectas: la confianza (`conf`) es una estimación del propio modelo y puede no reflejar la adecuación al contexto; el umbral `show` debe calibrarse por aplicación.
- Cobertura desigual entre idiomas: aunque declara unos 200 idiomas, las evaluaciones publicadas se limitan a nueve; el rendimiento en el resto no está documentado.
- Resultados no verificados de forma independiente: las métricas de la model card están marcadas como `verified: false` y proceden del propio autor.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el código que lo integra y su distribución en red, lo que puede condicionar su uso en productos comerciales cerrados; conviene revisar la compatibilidad antes de desplegarlo.
- Dependencia de un motor propio: al no ser un modelo de `transformers`, no se puede cargar con las herramientas habituales del ecosistema (vLLM, llama.cpp, Ollama), lo que limita las opciones de despliegue.
- El aprendizaje personalizado se ejecuta en local y los datos no salen del dispositivo, pero el proceso de ajuste y su calidad dependen del volumen y la naturaleza del texto del usuario.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/algoprog/grayling-49m
- Repositorio del proyecto Grayling: https://github.com/algoprog/grayling
- Instrucciones de instalación: https://github.com/algoprog/grayling#get-it
- README de Python: https://github.com/algoprog/grayling/blob/main/bindings/python/README.md
- README de npm: https://github.com/algoprog/grayling/blob/main/packages/grayling/README.md
- README de Rust: https://github.com/algoprog/grayling/blob/main/crates/grayling/README.md
- API HTTP local: https://github.com/algoprog/grayling/blob/main/docs/http-api.md
- Resultados detallados: https://github.com/algoprog/grayling/blob/main/docs/results.md
- Documentación del modelo y datos de entrenamiento: https://github.com/algoprog/grayling/blob/main/docs/model.md
- Sección sobre personalización: https://github.com/algoprog/grayling/blob/main/docs/model.md#what-personalising-adds
- Modelo base para la mezcla: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
