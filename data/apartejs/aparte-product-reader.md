# apartejs/aparte-product-reader

## Resumen

aparte-product-reader es un modelo de question answering extractivo disenado especificamente para responder preguntas de compradores a partir del texto de fichas de producto de comercio electronico, ejecutandose integramente en el dispositivo del usuario. Lo desarrolla apartejs y se distribuye bajo licencia MIT. Su propuesta central es la extraccion literal: el modelo localiza la frase de la pagina que responde y la cita palabra por palabra, sin generar texto nuevo, de modo que precios, tallas y numeros de modelo nunca se reescriben ni se inventan.

Tecnicamente es un modelo diminuto: 11,7 millones de parametros, cuerpo cuantizado a 2 bits y tabla de palabras a 4 bits, con un peso de 3,87 MB por idioma. Se ofrece una version por idioma (ingles y frances) empaquetada en un unico fichero `.bin` que incluye modelo, tokenizer y umbral de respuesta. La ventana de lectura es de 1.024 tokens incluyendo la pregunta, lo que equivale a unos 3.500 caracteres de ficha de producto.

Su relevancia radica en el nicho: QA extractivo de latencia muy baja (0,3 s para paginas cortas, 1,2 s para paginas largas en un solo nucleo de CPU), sin llamadas a API, ejecutable en navegador o Node mediante WebAssembly a traves del paquete npm `@aparte/product-reader`. Esta pensado para despliegues offline y on-device donde la privacidad y el coste por consulta son criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo tipo transformer para QA extractivo, segun descripcion funcional) |
| Parametros totales | 11,7 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (pregunta incluida; ~3.500 caracteres de ficha) |
| Tipos de cuantizacion | Cuerpo a 2 bits, tabla de palabras a 4 bits (formato propietario `.bin`) |
| Idiomas soportados | Ingles y frances (un modelo por idioma) |
| Licencia | MIT |
| Formato de pesos | `.bin` propietario (modelo, tokenizer y umbral en un solo fichero); `manifest.json` con hashes SHA-256 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de su comportamiento: el modelo lee primero la pregunta y despues la pagina, y sobre esa unica lectura comparte dos cabezas. La primera, denominada puntero, marca el pasaje de la pagina que responde o la ausencia de respuesta; la diferencia entre ambas probabilidades constituye la confianza, y el modelo solo responde por encima de un umbral almacenado en el propio fichero. La segunda cabeza, denominada eleccion, clasifica el pasaje como si, no o ninguno, y el veredicto solo se muestra cuando su probabilidad es al menos 0,9.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La evaluacion se realizo sobre paginas de producto reales de multiples tiendas con cinco tipos de preguntas (directas, de si/no, reformuladas, trampas donde la pagina dice algo parecido pero distinto, y preguntas sobre otro producto), con 1.777 preguntas en ingles (1.105 respondidas por la pagina) y el mismo conjunto traducido al frances por un LLM (1.702; 1.033 respondidas). La innovacion principal es el diseno extractivo estricto con doble cabeza y umbral calibrado para minimizar respuestas inventadas.

## Capacidades

- Question answering extractivo sobre texto de fichas de producto: localiza y cita la frase exacta que responde.
- Veredicto si/no cuando la confianza supera 0,9, con cita literal del fragmento que lo justifica.
- Abstenccion explicita cuando la pagina no contiene la respuesta, en lugar de generar una respuesta plausible.
- Extraccion literal sin reescritura: precios, tallas y numeros de modelo se conservan tal cual aparecen en la pagina.
- Ejecucion on-device en navegador y Node mediante WebAssembly, sin llamadas a API ni conexion de red tras la descarga del modelo.
- Verificacion de integridad del modelo mediante SHA-256 al cargarlo.
- Soporte bilingue limitado a ingles y frances, con un modelo independiente por idioma.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Atencion al comprador en tienda online: responder preguntas frecuentes sobre una ficha de producto (tallas, materiales, cuidados, origen) citando el texto exacto de la ficha, lo que reduce el riesgo de dar informacion incorrecta sobre precios o especificaciones.
- Widget de preguntas en la pagina de producto sin backend: al ejecutarse en WebAssembly en el navegador, el comercio puede ofrecer un buscador de respuestas sin coste de inferencia por consulta ni infraestructura de servidor.
- Verificacion de compatibilidad antes de la compra: responder preguntas del tipo "es apto para bebes" o "se puede lavar en maquina" con veredicto si/no respaldado por la cita literal, util en categorias con requisitos de seguridad (textil infantil, electronica).
- Comercio con requisitos de privacidad: al no enviar el texto de la ficha ni la pregunta a un servidor externo, encaja en despliegues donde el catalogo o las consultas no pueden salir del dispositivo del usuario.
- Aplicaciones de escritorio o moviles offline: integrable en apps Electron o entornos Node que necesiten responder sobre catalogos de producto sin conectividad.
- Control de calidad de fichas de producto: usar el modelo para detectar fichas que no responden preguntas habituales (devuelve silencio), lo que senala campos que faltan en el catalogo.
- Asistencia en puntos de venta o kioscos: consulta rapida sobre especificaciones de producto en un terminal con CPU modesta, gracias a los 0,3-1,2 s de latencia en un solo nucleo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre paginas de producto reales, con umbral que limita a un maximo del 5 % de respuestas inventadas sobre preguntas que la pagina no responde:

| Metrica | Ingles | Frances |
|---|---|---|
| Correctas (sobre preguntas que la pagina responde) | 78,7 % | 71,8 % |
| Silencios erroneos | 15,8 % | 23,0 % |
| Inventadas (sobre las que la pagina no responde) | 4,9 % | 4,9 % |
| Correctas con umbral mas permisivo (8 % inventadas) | 84,0 % | 78,7 % |

Rendimiento por longitud del texto:

| Caracteres | Ingles correctas | Ingles inventadas | Frances correctas | Frances inventadas |
|---|---|---|---|---|
| < 1.000 | 79,1 % (388) | 3,9 % (232) | 77,1 % (297) | 5,5 % (183) |
| 1.000-2.000 | 79,8 % (381) | 4,7 % (232) | 74,9 % (354) | 3,5 % (228) |
| 2.000-3.700 | 77,1 % (336) | 6,2 % (208) | 66,5 % (319) | 5,1 % (215) |
| 4.500-6.000 | 51,2 % (301) | 7,1 % (183) | 42,5 % (285) | 8,2 % (183) |
| 6.000-8.000 | 35,5 % (406) | 5,0 % (242) | 31,1 % (392) | 6,8 % (251) |
| 8.000-10.000 | 32,8 % (393) | 6,1 % (244) | 29,2 % (356) | 7,2 % (235) |

Las filas de 4.500 caracteres en adelante corresponden a bloques alargados artificialmente con otros productos del conjunto de test; el modelo no lee mas alla de los primeros ~3.500 caracteres. La cifra francesa presenta una variacion de aproximadamente ±3,7 puntos segun el muestreo bootstrap. La evaluacion de correccion la realizo un LLM (Gemma) contra la respuesta esperada.

## Requisitos de hardware

- VRAM: no aplica; el modelo corre en CPU. Peso de 3,87 MB por idioma, sin necesidad de GPU.
- GPU recomendadas: ninguna; el despliegue objetivo es CPU de un solo nucleo.
- Cabe en cualquier dispositivo consumer: navegador de escritorio o movil, Node, Electron, siempre que soporte WebAssembly.
- Opciones de despliegue: paquete npm `@aparte/product-reader` con WebAssembly; descarga el modelo desde Hugging Face y verifica su SHA-256. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia: aproximadamente 0,3 s para una pagina corta (250 tokens) y 1,2 s para una pagina leida completa (930 tokens) en un nucleo de CPU. En navegador se recomienda ejecutar `ask` en un Web Worker para no bloquear el hilo principal.
- Throughput: no disponible.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparaciones con modelos alternativos. Como referencia de categoria, los modelos de QA extractivo tipo BERT-base o DistilBERT suelen tener entre 66 y 110 millones de parametros y pesos en safetensors de decenas o cientos de MB, mientras que aparte-product-reader declara 11,7 M de parametros y 3,87 MB por idioma con cuantizacion a 2 y 4 bits, orientado a ejecucion en navegador. No se dispone de datos de rendimiento de esos modelos sobre el mismo conjunto de evaluacion, por lo que no es posible una comparacion cuantitativa.

## Limitaciones y advertencias

- Ventana de lectura limitada: no procesa mas alla de los primeros ~3.500 caracteres; el final de fichas largas no se lee y el modelo puede citar un producto vecino si se le pasa una pagina con productos relacionados.
- Caida acusada del rendimiento con textos largos: la precision baja del 77-79 % en fichas de hasta 3.700 caracteres al 32-51 % en textos de 4.500 a 10.000 caracteres.
- Los veredictos "no" son menos fiables que los "si", de ahi la regla de probabilidad minima 0,9; los veredictos por debajo de ese umbral no se muestran.
- El modelo frances se queda en silencio con mas frecuencia (23,0 % de silencios erroneos frente a 15,8 % en ingles) y su precision es menor.
- Riesgo de silencio erroneo: en el 15,8 % (ingles) y 23,0 % (frances) de las preguntas que la pagina si responde, el modelo no contesta.
- Riesgo de respuesta inventada acotado pero no nulo: 4,9 % sobre preguntas que la pagina no responde con el umbral por defecto.
- Cobertura limitada a dos idiomas; no hay soporte de otros idiomas ni capacidad multilingue dentro de un mismo modelo.
- El conjunto de evaluacion no es publico (las paginas pertenecen a sus propietarios), lo que dificulta la reproduccion independiente de las cifras.
- No es un modelo generativo: no redacta respuestas nuevas, no resume ni reformula; solo cita fragmentos de la pagina.
- Licencia MIT, sin restricciones conocidas para uso comercial, pero conviene verificar las condiciones del paquete npm y de los datos de entrenamiento no publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/apartejs/aparte-product-reader
- Paquete npm: https://www.npmjs.com/package/@aparte/product-reader
