# apartejs/aparte-product-reader

## Resumen

aparte-product-reader es un modelo de question answering extractivo desarrollado por apartejs, diseñado para responder preguntas de compradores directamente sobre la página de producto que están leyendo, sin salida de datos del dispositivo. Se trata de un modelo extremadamente pequeño: 11,7 millones de parámetros con el cuerpo cuantizado en 2 bits y la tabla de vocabulario en 4 bits, lo que da un archivo de 3,87 MB por idioma. Funciona íntegramente en el navegador o en Node mediante WebAssembly, sin llamadas a API.

La propuesta es radicalmente distinta a la de un LLM generativo: el modelo no redacta respuestas, sino que localiza el pasaje de la página que contiene la respuesta y lo cita literalmente, de modo que precios, tallas y números de modelo nunca se reescriben. Además, emite un veredicto de sí/no cuando la confianza supera un umbral de 0,9, y permanece en silencio cuando la página no contiene la respuesta, en lugar de alucinar.

Existe una versión por idioma (inglés y francés), con contexto máximo de 1.024 tokens (unos 3.500 caracteres) y licencia MIT. Su relevancia actual radica en demostrar que es viable ofrecer QA fiable sobre fichas de producto en el cliente, con latencias de 0,3 a 1,2 segundos en un solo núcleo de CPU y sin coste de infraestructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer pequeño con dos cabezas sobre una lectura compartida (pointer para localizar el pasaje y choice para el veredicto sí/no) |
| Parametros totales | 11,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (pregunta incluida; aproximadamente 3.500 caracteres) |
| Tipos de cuantizacion | Cuerpo en 2 bits, tabla de palabras en 4 bits |
| Idiomas soportados | Inglés (en) y francés (fr), un modelo por idioma |
| Licencia | MIT |
| Formato de pesos | Binario propietario `.bin` (modelo, tokenizador y umbral de respuesta en un solo archivo) |

## Arquitectura y entrenamiento

El modelo lee primero la pregunta y después la página, hasta un máximo de 1.024 tokens. Sobre esa única lectura operan dos cabezas: un puntero que marca el pasaje de la página que responde (o "nada") y una cabeza de elección que clasifica el pasaje como sí, no o ninguno. La diferencia de probabilidad entre el pasaje y "nada" actúa como confianza, y el modelo solo responde si supera un umbral almacenado en el propio archivo. El veredicto sí/no se muestra únicamente cuando su probabilidad es al menos 0,9.

La respuesta mostrada es la oración de la página que contiene el pasaje, recortada a la cláusula relevante cuando la oración es larga, con puntos suspensivos donde se corta. No hay generación de texto en ningún punto del pipeline. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste con RLHF o DPO; esos datos figuran como no disponibles.

## Capacidades

- Question answering extractivo sobre fichas de producto: localiza el pasaje que responde y lo cita literalmente.
- Veredicto sí/no con umbral de probabilidad de 0,9; permanece en silencio cuando la página no contiene la respuesta.
- Citación literal que preserva precios, tallas y números de modelo sin reescritura.
- Reconocimiento de preguntas trampa (la página dice algo parecido pero distinto) y de preguntas sobre otro producto.
- Ejecución en dispositivo mediante WebAssembly, tanto en navegador como en Node, sin llamadas a API.
- Multilingüe limitado a inglés y francés, con un modelo independiente por idioma.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio.

## Casos de uso

- Atención al cliente en tienda online: el modelo responde preguntas frecuentes sobre tallas, materiales o cuidados a partir de la ficha de producto, citando la frase exacta de la página y evitando respuestas inventadas cuando el dato no está.
- Asistente de compra en el navegador: integrado como Web Worker, responde en 0,3 a 1,2 segundos en un núcleo de CPU sin enviar el texto de la página a ningún servidor, lo que simplifica el cumplimiento de RGPD.
- Filtrado de preguntas trampa en comparadores de producto: la cabeza de elección detecta cuándo la página dice algo próximo pero no equivalente, y el modelo opta por no responder.
- Extracción verificable de especificaciones: al citar literalmente, los valores de precio, peso o número de modelo pueden auditarse contra la página original, algo crítico en catálogos regulados.
- Soporte offline en aplicaciones de comercio electrónico: el paquete npm incluye el modelo y funciona sin conexión, útil en kioscos, ferias o entornos con conectividad intermitente.
- Moderación de respuestas generadas: como verificador extractivo, permite comprobar si una respuesta de un LLM está respaldada por el texto de la ficha antes de mostrarla al usuario.

## Benchmarks y rendimiento

Conjunto de prueba: páginas de producto reales de distintas tiendas, con preguntas de cinco tipos (directas, sí/no, reformuladas, trampas y sobre otro producto). 1.777 preguntas en inglés (1.105 respondidas por la página) y el mismo conjunto traducido al francés por un LLM (1.702; 1.033 respondidas por la página). Cada respuesta mostrada se juzga con un LLM (Gemma) contra la respuesta esperada. Umbral: el modelo responde como máximo al 5 % de las preguntas que la página no responde.

| Idioma | Correctas (de las que la página responde) | Silencio incorrecto | Inventadas (de las demás) |
|---|---|---|---|
| Inglés | 78,7 % | 15,8 % | 4,9 % |
| Francés | 71,8 % | 23,0 % | 4,9 % |

Rendimiento por longitud del texto:

| Caracteres | Inglés correctas | Inglés inventadas | Francés correctas | Francés inventadas |
|---|---|---|---|---|
| < 1.000 | 79,1 % (388) | 3,9 % (232) | 77,1 % (297) | 5,5 % (183) |
| 1.000-2.000 | 79,8 % (381) | 4,7 % (232) | 74,9 % (354) | 3,5 % (228) |
| 2.000-3.700 | 77,1 % (336) | 6,2 % (208) | 66,5 % (319) | 5,1 % (215) |
| 4.500-6.000 | 51,2 % (301) | 7,1 % (183) | 42,5 % (285) | 8,2 % (183) |
| 6.000-8.000 | 35,5 % (406) | 5,0 % (242) | 31,1 % (392) | 6,8 % (251) |
| 8.000-10.000 | 32,8 % (393) | 6,1 % (244) | 29,2 % (356) | 7,2 % (235) |

Las filas por encima de 3.700 caracteres corresponden a los mismos bloques de producto alargados artificialmente. Relajando el umbral a un 8 % de respuestas inventadas, la precisión sube al 84,0 % en inglés y al 78,7 % en francés.

## Requisitos de hardware

- VRAM: no aplica; el modelo ocupa 3,87 MB en disco y se ejecuta en CPU.
- GPU: no requiere GPU. Funciona en cualquier CPU con soporte de WebAssembly.
- Cabe en cualquier dispositivo, incluidos móviles y navegadores de gama baja.
- Despliegue: paquetes npm `@aparte/product-reader-en`, `@aparte/product-reader-fr` (modelo incluido) o `@aparte/product-reader` (runtime que descarga el modelo desde Hugging Face), ejecutados con WebAssembly en navegador o Node.
- Latencia: aproximadamente 0,3 s para una página corta (250 tokens) y 1,2 s para una página leída completa (930 tokens) en un solo núcleo de CPU. En navegador se recomienda ejecutar `ask` en un Web Worker.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Ejecucion |
|---|---|---|---|---|---|
| aparte-product-reader | 11,7 M | 1.024 tokens | QA extractivo con citación literal | MIT | Navegador/Node vía WebAssembly |
| LLM generativo pequeño (p. ej. de 1-3 B) | 1.000-3.000 M | 4.000-32.000 tokens | Generación libre | Variable | Requiere GPU o CPU potente |
| Modelos extractivos tipo BERT-base fine-tuned | ~110 M | 512 tokens | QA extractivo | Variable | CPU, pero con más peso y sin veredicto sí/no |

No se dispone de datos de benchmarks comparativos directos con estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Los veredictos "no" son menos fiables que los "sí", por lo que se aplica la regla de probabilidad mínima de 0,9.
- El modelo francés permanece en silencio más a menudo que el inglés (23,0 % frente a 15,8 % de silencio incorrecto).
- Con textos de más de 3.700 caracteres la precisión cae bruscamente (51,2 % en inglés y 42,5 % en francés entre 4.500 y 6.000 caracteres); el final de textos largos no se lee.
- La cifra del 5 % de respuestas inventadas se apoya en pocas preguntas: la cifra francesa varía aproximadamente ±3,7 puntos entre muestras (bootstrap).
- Solo soporta inglés y francés; no hay versión para otros idiomas.
- No genera texto: no puede reformular, resumir ni responder con palabras propias.
- El conjunto de prueba usa páginas reales no publicadas y preguntas francesas traducidas por un LLM, lo que puede introducir sesgo en la evaluación francesa.
- Licencia MIT: permite uso comercial sin restricciones, pero conviene verificar el cumplimiento en el producto final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/apartejs/aparte-product-reader
- Paquete npm inglés: https://www.npmjs.com/package/@aparte/product-reader-en
- Paquete npm francés: https://www.npmjs.com/package/@aparte/product-reader-fr
- Paquete npm runtime: https://www.npmjs.com/package/@aparte/product-reader
