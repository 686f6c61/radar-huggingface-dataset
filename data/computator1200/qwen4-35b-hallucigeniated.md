# computator1200/qwen4-35b-hallucigeniated

## Resumen

`qwen4-35b-hallucigeniated` es un adaptador de memoria externa (denominado "symbiont") desarrollado por el usuario computator1200 para el modelo base Qwen/Qwen4-35B-A3B. No modifica ni redistribuye los pesos del modelo base: el repositorio contiene únicamente el symbiont (113 MB, en un repo de 0,2 GB), tres tarjetas de ejemplo (ficheros `.ymir` de unos 3 KB con 48 x 32 números por memoria) y el código auxiliar. Los pesos de Qwen4 se descargan en tiempo de ejecución desde el repositorio oficial de Qwen.

El sistema implementa una forma de recuperación de memoria dentro del modelo en lugar de una búsqueda textual separada: un componente "body" codifica cada frase (hasta 48 tokens) en una matriz de números; el modelo base hace un "glance" sobre la tarjeta para seleccionar las memorias más relevantes; y las ocho más fuertes se "reviven" pasando por las diez capas de atención del modelo, cuyas claves y valores se inyectan en esas mismas capas durante la conversación. Las memorias pueden intercambiarse a mitad de chat.

El proyecto es un trabajo en curso (WIP) en su primera versión. Su propio autor señala que la aproximación actual equivale a un almacén con búsqueda y que la versión objetivo —un segundo modelo más pequeño que confiera estado propio al modelo congelado— aún no tiene resultados. La licencia no está decidida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador de memoria (symbiont) sobre el modelo base Qwen/Qwen4-35B-A3B; el symbiont incluye un "body" y una red de limpieza de 40 MB |
| Parámetros totales | No disponible para el symbiont; el modelo base es Qwen4-35B-A3B (35B totales) |
| Parámetros activos | No disponible (aunque la denominación A3B del base sugiere ~3B activos, no se explicita en la información) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (se distribuye en safetensors) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `other` / `not-decided-yet` (sin decidir; el autor pide contactar antes de reutilizar) |
| Formato de pesos | safetensors (`body.safetensors`, `paths.safetensors`); tarjetas en `.ymir` |

## Arquitectura y entrenamiento

El sistema se apoya en un modelo base congelado (Qwen4-35B-A3B) al que se acopla un "symbiont". El funcionamiento en tres pasos de esta primera versión es el siguiente: (1) *Escritura*: el "body" escucha las 17 capas inferiores de un modelo congelado (la model card menciona Qwen3-4B) y convierte cada frase en una fila de 48 x 32 números, con corrección inmediata para que cada palabra quede bien codificada; (2) *Glance*: Qwen4 lee el mensaje con toda la tarjeta accesible, treinta memorias a la vez, y su propia atención indica a qué memorias ha recurrido, tras pasar por una red entrenada de 40 MB que las ordena; (3) *Revivir*: las ocho memorias más fuertes se reconstruyen como texto y se leen en una pasada silenciosa, y lo que observan las diez capas de atención de Qwen4 se ofrece a esas mismas capas durante el chat como claves y valores.

No se reentrena el modelo base ni se aprende en sus pesos: se trata de un mecanismo de recuperación de memoria interno. Las tarjetas `.ymir` contienen una codificación de frases recuperable palabra por palabra, de modo que el texto existe momentáneamente en el paso 3 pero no permanece en el prompt. El dataset citado en los metadatos es `agentlans/high-quality-english-sentences`. No se detalla en la información disponible el proceso de entrenamiento del symbiont (numero de tokens, datos, uso de RLHF/DPO). En la versión objetivo (WIP) se pretende un segundo modelo más pequeño acoplado al modelo congelado que le confiera un estado propio, sin listas de hechos ni búsqueda, y sin tarjetas; esa versión no tiene resultados todavía.

## Capacidades

- Generación de texto en inglés con el modelo base Qwen4-35B-A3B.
- Memoria externa persistente mediante tarjetas `.ymir` intercambiables en mitad de una conversación.
- Memorización automática: tras cada respuesta, el modelo congelado revisa el intercambio y decide qué conservar en la tarjeta; no hace falta indicar "recuérdalo".
- Recuperación de memoria dentro del modelo (sin búsqueda textual separada), con visualización de qué filas de la tarjeta se activan.
- Búsqueda web opcional cuando está activada, incorporando los hechos principales de la respuesta a la tarjeta con fecha.
- Compatibilidad con otros "hosts": las mismas tarjetas funcionan en Granite 4.1 3B y Ministral 3 3B sin entrenamiento adicional para los modelos pequeños (`hallucigenia/anyhost.py`).
- Interfaz web servida localmente (`serve.py`) con visualización 3D de las memorias activadas.

## Casos de uso

- Asistente personal con memoria a largo plazo: el modelo recordaría automáticamente hechos relevantes de conversaciones previas gracias a las tarjetas intercambiables y la memorización posterior a cada respuesta, sin llenar el prompt con historial extenso.
- Atención al cliente con contexto del cliente: se podría cargar una tarjeta por cliente con su historial y preferencias, y realizar cambios entre conversaciones sin reentrenar ni reiniciar el modelo.
- Agentes con memoria de trabajo entre tareas: integrar el symbiont en un agente que conserve decisiones y resultados de pasos anteriores en tarjeta y los recupere al retomar el trabajo.
- Documentación y bases de conocimiento personales: codificar frases de un corpus propio en tarjetas para consulta interna del modelo, con búsqueda semántica mediante atención en lugar de búsqueda textual.
- Experimentación en investigación sobre memoria y estado en LLM: el sistema expone claramente las etapas de escritura, glance y revivir, con reproducibilidad en tres modelos host (Qwen4-35B-A3B, Granite 4.1 3B, Ministral 3 3B), útil para pruebas de memoria en modelos congelados.
- Entornos con privacidad estricta: las memorias quedan en ficheros locales de 3 KB por tarjeta, sin enviar el historial al prompt ni a un servicio externo de búsqueda, lo que facilita el control de datos sensibles.
- Aplicación con búsqueda web asistida: activando "Web search", el modelo incorpora hechos actuales a la tarjeta con fecha, útil para asistentes que deben mantener información reciente.

## Benchmarks y rendimiento

La model card reporta una prueba sellada puntuada una única vez: 600 memorias inventadas en tarjeta y relatos escritos por otro modelo de IA, evaluados por dos lectores de IA (uno de ellos implicado en el desarrollo) sin saber qué sistema generó cada respuesta. La tabla muestra la nota más baja:

| Respuestas correctas | Tarjeta | Mismo texto (8) | Búsqueda textual (16) | Todo como texto (600) |
|---|---|---|---|---|
| Una memoria necesaria (80 respuestas) | 92,5 % | 93,8 % | 91,2 % | 92,5 % |
| Dos o tres necesarias (40) | 50 % | 40 % | 45 % | 40 % |
| Responde "nunca me lo dijiste" cuando es cierto (40) | 100 % | 100 % | 100 % | 100 % |

El propio autor indica que las diferencias son demasiado pequeñas para que signifiquen nada: la tarjeta rinde de forma similar al texto en el prompt. Tras la prueba, el glance lee grupos de tarjeta en paralelo: ~0,7 s frente a 7 s para 500 memorias; en una comprobación de seis mensajes, la memoria más fuerte fue siempre la misma y al menos 7 de las 8. No se repitió la prueba sellada.

Otra prueba con otros hosts (24 preguntas fáciles propias sobre detalles exactos de tres tarjetas de ejemplo de 60 memorias y 6 sobre cosas no indicadas):

| Host | Tarjeta | Mismo texto (8) | "No me lo has dicho" cuando es cierto |
|---|---|---|---|
| Qwen4-35B-A3B | 24/24 | no ejecutado | 6/6 |
| Granite 4.1 3B | 24/24 | 23/24 | 6/6 |
| Ministral 3 3B | 24/24 | 24/24 | 6/6 |

## Requisitos de hardware

- VRAM estimada: ~70 GB con una GPU de 80 GB (el procedimiento descrito exige una GPU con 80 GB).
- GPU recomendadas: A100 80 GB, H100 80 GB; no se mencionan alternativas.
- Consumer GPU: no cabe en GPUs de consumo según el requisito de 80 GB declarado para el modelo base Qwen4-35B-A3B; los modelos host pequeños (Granite 4.1 3B, Ministral 3 3B) se usan en las pruebas de compatibilidad, pero no se detalla su huella.
- Despliegue: servidor propio `serve.py` (interfaz web en http://127.0.0.1:8003), Python con `pip install -r requirements.txt`, Linux. No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: glance de tarjeta de 500 memorias en ~0,7 s (frente a 7 s antes de la optimización en paralelo); la interfaz web "va más despacio que el modelo real". No hay más datos de latencia.

## Comparativa con modelos similares

No disponible: el proyecto es un adaptador experimental de 113 MB sobre un modelo concreto, sin equivalentes publicados claros en la información proporcionada. Como referencia, los otros dos hosts compatibles citados en la model card son Granite 4.1 3B y Ministral 3 3B, ambos modelos de ~3B que ejecutan las mismas tarjetas sin entrenamiento adicional.

| Modelo | Parámetros | Contexto | Rendimiento en tarjetas (24 preguntas) | Licencia |
|---|---|---|---|---|
| qwen4-35b-hallucigeniated (sobre Qwen4-35B-A3B) | 35B base + symbiont 113 MB | No disponible | 24/24; 6/6 en no informado | not-decided-yet |
| Granite 4.1 3B (host) | ~3B | No disponible | 24/24; 6/6 | No disponible en la ficha |
| Ministral 3 3B (host) | ~3B | No disponible | 24/24; 6/6 | No disponible en la ficha |

## Limitaciones y advertencias

- Licencia sin decidir (`not-decided-yet`): el autor pide contactarle antes de reutilizar el symbiont o las tarjetas; no se garantiza uso comercial.
- Trabajo en curso: la versión descargable es la primera; los ficheros serán reemplazados cuando funcione la versión objetivo. El autor la describe como un almacén con búsqueda, no como estado real del modelo.
- Solo inglés: los metadatos indican `en`; no se describe soporte multilingüe.
- Las tarjetas `.ymir` codifican frases recuperables palabra por palabra; el texto existe transitoriamente en la fase de "revivir". No son un mecanismo de privacidad criptográfica.
- No es aprendizaje en los pesos: la memoria no modifica el modelo base y se pierde si se retira la tarjeta.
- La prueba sellada indica que los resultados son equivalentes al texto en el prompt, sin mejora demostrada; los propios resultados tienen tamaño muestral pequeño y sesgo de evaluadores de IA (uno implicado en el desarrollo).
- Riesgo de alucinación del modelo base Qwen4-35B-A3B: la ficha del adapter no aporta datos propios sobre esto.
- Dependencias pesadas: requiere GPU de 80 GB, Linux y dependencias Python; esta ficha no detalla compatibilidad con otros sistemas.
- Etiquetas think: la model card no menciona etiquetas think u otras de razonamiento; no hay información sobre modo de pensamiento.
- La comparativa con otros modelos y los datos de cuantización no están disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/computator1200/qwen4-35b-hallucigeniated
- Repositorio del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset citado: https://huggingface.co/datasets/agentlans/high-quality-english-sentences (referencia de los metadatos; no se ha verificado la URL exacta del repositorio)
- No se han encontrado en la información proporcionada papers, blogs, repositorios de código externos ni demos enlazados.
