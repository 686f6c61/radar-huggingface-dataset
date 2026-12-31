# kjarni-ai/music-small-800k

## Resumen

`kjarni-ai/music-small-800k` es una redistribución del modelo Anticipatory Music Transformer en su variante small, desarrollado originalmente por Stanford CRFM (John Thickstun, David Hall, Chris Donahue y Percy Liang) a partir del trabajo publicado en el paper "Anticipatory Music Transformer" (arXiv:2306.08620). Se trata de un transformer autorregresivo de 128 M de parámetros entrenado durante 800.000 pasos sobre el dataset Lakh MIDI, orientado a la generación de música simbólica en formato MIDI.

El repositorio lo publica `kjarni-ai` para su uso desde la herramienta Kjarni (librería `kjarni`, versión 0.9.8 en adelante), y los pesos son idénticos a los del `pytorch_model.bin` original, convertidos a `safetensors` bajo los nombres de `GPT2LMHeadModel` de transformers, con la capa de salida atada a los embeddings de tokens.

La particularidad del modelo es su formulación "anticipatoria": en lugar de generar una pieza de principio a fin, recibe una canción expresada como notas y completa un tramo concreto, escribiendo notas nuevas alrededor de las notas que ya existen antes, durante y después de ese tramo. Es relevante ahora porque permite tareas de *inpainting* musical simbólico (rellenar compases, continuar una parte, armonizar) que la generación secuencial clásica no cubre bien, y porque su tamaño reducido (128 M de parámetros, repo de 0,5 GB) hace viable la inferencia en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (Anticipatory Music Transformer, implementación GPT2LMHeadModel de transformers) |
| Parametros totales | 128.103.936 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de música simbólica, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), equivalente al `pytorch_model.bin` original |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Anticipatory Music Transformer descrita en arXiv:2306.08620. Es un transformer autorregresivo de 128 M de parámetros (variante "small") entrenado durante 800.000 pasos sobre el dataset Lakh MIDI, un corpus de canciones MIDI. La tokenización de eventos musicales (nota, tiempo de inicio, duración, programa General MIDI, percusión) es la del paper y del código de referencia `jthickstun/anticipation`, que Kjarni reproduce en sus tests comparando tokens, logits y rellenos voraces.

La innovación central es la formulación anticipatoria: el modelo condiciona la generación de un intervalo temporal en las notas ya presentes antes, durante y después de ese intervalo, lo que permite *inpainting* musical simbólico en lugar de generación puramente secuencial. La redistribución de Kjarni no modifica los pesos ni el `config.json` originales; solo cambia el formato a safetensors, atando la capa de salida a los embeddings de tokens para no almacenarla dos veces.

Un detalle técnico importante: el `config.json` original activa `scale_attn_by_inverse_layer_idx`, que la implementación SDPA por defecto de transformers recientes ignora, alterando los logits (el ejemplo citado en la model card es 109,02 frente a 106,80). Para reproducir el comportamiento de referencia hay que cargar el modelo con `attn_implementation="eager"`, como hacía transformers 4.29, la versión fijada por el código original.

## Capacidades

- Generación de música simbólica en MIDI: escribe notas nuevas (inicio, duración, pitch, programa General MIDI, percusión) dentro de un intervalo dado.
- *Inpainting* musical anticipatorio: completa un tramo condicionando en las notas anteriores, simultáneas y posteriores del mismo intervalo.
- Control por instrumento mediante la lista de programas General MIDI solicitados: el modelo respeta esos programas y escribe alrededor de las notas de otros instrumentos presentes.
- Muestreo configurable: temperatura, `top_p`, semilla y número de candidatos (`count`) en la petición JSON.
- No dispone de tool calling, function calling, capacidades de agente ni concatenación multi-paso.
- No dispone de capacidades multimodales (visión, audio crudo) ni multilingües; opera exclusivamente sobre representaciones simbólicas de música.

## Casos de uso

- Relleno de compases (*inpainting*): dada una pieza MIDI con un hueco entre dos tiempos, el modelo escribe las notas que faltan condicionado en las notas anteriores y posteriores; es exactamente la tarea para la que se diseñó la arquitectura anticipatoria.
- Continuación de una parte instrumental: con unos compases de la parte de un instrumento como contexto, generar la continuación de ese programa (p. ej. bajo con programa 33) dentro de un intervalo posterior.
- Armonización y acompañamiento: fijar la melodía de un programa y pedir al modelo que rellene el tramo con una lista de programas de acompañamiento, escribiendo alrededor de las notas ya presentes.
- Generación de variantes de un fragmento: usar los parámetros `temperature`, `top_p`, `seed` y `count` para obtener varias propuestas de relleno del mismo hueco y elegir la mejor, aprovechando que el muestreo es reproducible con semilla.
- Prototipado musical offline: la librería Kjarni se describe como offline, de modo que `kjarni music request.json --gpu` permite generar ideas sin conexión a servicios en la nube, en entornos sin red o con restricciones de privacidad.
- Herramientas promotoras para producción musical: integrar el modelo en un pipeline que lea un MIDI, extraiga las notas en JSON, pida un relleno y las reinyecte en la sesión de DAW, gracias a que la interfaz de entrada y salida es JSON plano.
- Generación de conjuntos de datos sintéticos MIDI: producir rellenos masivos sobre canciones existentes con semillas fijas para entrenar o evaluar otros modelos musicales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas objetivas (por ejemplo comparaciones de log-verosimilitud o evaluaciones humanas); solo menciona que los tests de Kjarni comparan tokens, logits y rellenos voraces con el código de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia indirecta, 128.103.936 parámetros en fp32 ocupan aproximadamente 0,5 GB de pesos, y el repo completo ocupa 0,5 GB, por lo que la huella de inferencia es del orden de 0,5-1 GB en fp32.
- GPU recomendadas: no disponibles en la model card. La cli `kjarni music request.json --gpu` permite ejecutar en GPU; por el tamaño no se requiere una GPU de centro de datos.
- GPU de consumo: por el tamaño de pesos (del orden de 0,5 GB en fp32) es previsible que quepa en cualquier GPU de consumo actual, aunque el autor no documenta una lista concreta.
- Opciones de despliegue: librería `kjarni` (versión 0.9.8 o superior) mediante la cli `kjarni music request.json --gpu`; también es cargable con `transformers` (`GPT2LMHeadModel`, usando `attn_implementation="eager"` para reproducir los logits de referencia). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/music-small-800k | 128.103.936 | no disponible | no disponible | Apache 2.0 | Hugging Face, librería kjarni |
| stanford-crfm/music-small-800k | 128.103.936 | no disponible | no disponible | Apache 2.0 | Hugging Face, PyTorch (`pytorch_model.bin`) |
| Modelos más grandes de la familia Anticipatory Music Transformer | no disponible | no disponible | no disponible | no disponible | no disponible |

El único modelo comparable con datos en la información proporcionada es el original `stanford-crfm/music-small-800k`, del que este repo es una conversión de formato (safetensors frente a binario) sin cambios de pesos ni de configuración. No hay métricas para comparar ambos.

## Limitaciones y advertencias

- El propio autor advierte de que, si no se aportan unos compases de la parte a continuar, el modelo a menudo no escribe nada: el contexto instrumental previo es importante para obtener salidas útiles.
- Al pedir programas concretos, el modelo escribe alrededor de las notas de otros instrumentos; el control es por lista de programas General MIDI, no por instrucciones en lenguaje natural.
- Riesgo de alucinación: no documentado como tal, pero la model card solo verifica consistencia de tokens y logits frente al código original, no calidad musical.
- Sesgos conocidos: no disponibles en la información proporcionada; el entrenamiento sobre Lakh MIDI implica los sesgos del corpus de origen, que no se describen.
- Restricción de contexto o idioma: no disponible el tamaño de ventana; al ser un modelo de música simbólica no aplica el concepto de idioma.
- Licencia Apache 2.0, la misma del modelo original, sin restricciones adicionales documentadas para uso comercial.
- Caveat técnico para producción: con transformers recientes hay que cargar con `attn_implementation="eager"`, porque SDPA por defecto ignora `scale_attn_by_inverse_layer_idx` y altera los logits.
- El modelo tiene cero descargas y cero likes en el Hub; la `pipeline` no está definida y la librería (`kjarni`) no es estándar de transformers, por lo que la integración fuera de Kjarni requiere adaptarse a los nombres de `GPT2LMHeadModel`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/music-small-800k
- Modelo original: https://huggingface.co/stanford-crfm/music-small-800k
- Paper "Anticipatory Music Transformer": https://arxiv.org/abs/2306.08620
- Código de referencia: https://github.com/jthickstun/anticipation
- Sitio del proveedor: https://kjarni.ai
