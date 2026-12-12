# localangle/cite

## Resumen

Cite es un encoder pequeno especializado en citacion de parrafos: dado un par formado por una pregunta y una lista ordenada de parrafos, devuelve una probabilidad calibrada por parrafo y dos umbrales (`needed` y `contributing`) que indican que fragmentos son necesarios para responder. No genera texto: su funcion es seleccionar y ordenar evidencia dentro de un documento ya existente, lo que lo hace util como componente de recuperacion en pipelines RAG o de respuesta extractiva sobre noticias.

Lo desarrolla el usuario localangle y se construye sobre Ettin-encoder-32m de JHU-CLSP, un encoder de arquitectura ModernBERT. El paquete publicado pesa unos 42 MB (vocabulario recortado, embeddings en int8 y el resto en fp16), con una variante de 68M disponible en el subdirectorio `68m` y paquetes ONNX para ejecucion en navegador mediante WebAssembly.

Su relevancia actual radica en el despliegue en dispositivo: cabe en CPU y en el navegador, con un tope blando de 2048 tokens en la version WASM, y ofrece umbrales ya calibrados (Platt scaling en carga) sin necesidad de ajuste por parte del usuario. La licencia es MIT y el idioma soportado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (Ettin), con cabeza de ranking por parrafo |
| Parametros totales | No disponible de forma explicita; builds de 32M y 68M segun modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (tope blando del grafo ONNX en WASM); no se especifica el maximo del encoder |
| Tipos de cuantizacion | Embeddings de tokens en int8, resto en fp16; ONNX int8 (~36 MB en 32M, ~88 MB en 68M) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) y ONNX (web) |

## Arquitectura y entrenamiento

El modelo parte de Ettin-encoder-32m (y Ettin-encoder-68m para la variante grande), un encoder ModernBERT adaptado por JHU-CLSP. Sobre esa base se anade una cabeza que produce un logit por parrafo, posteriormente transformado en probabilidad mediante escalado de Platt aplicado en tiempo de carga. La tokenizacion usa `[MASK]` como marcador de bloque, lo que permite delimitar los parrafos dentro de la secuencia de entrada.

El entrenamiento se realizo mediante destilacion desde un profesor (teacher) con los mismos datos y pasos en ambos tamanos. La version 0.2.0 se ajusto con reescrituras amplias de preguntas reales generadas por un LLM; la 0.3.0 anade articulos sinteticos cortos donde casi todos los parrafos comparten el termino del tema, con negativos dificiles, y promedia los pesos 0.75/0.25 con la 0.2.0 para preservar el punto de operacion en preguntas especificas. Los umbrales empaquetados son 0.76 (`needed`) y 0.17 (`contributing`) en el build de 32M, y 0.79 y 0.17 en el de 68M.

## Capacidades

- Citacion de parrafos: asigna una probabilidad calibrada a cada parrafo de una lista ordenada y marca los necesarios para responder.
- Deteccion de conjunto vacio: identifica cuando ningun parrafo responde a la pregunta (exactitud de 0.897 en el conjunto de evaluacion).
- Preguntas especificas de busqueda factual y preguntas amplias o abstractas, con mejora progresiva entre versiones.
- Ejecucion en CPU con PyTorch y en navegador con ONNX Runtime WASM.
- Dos tamanos intercambiables (32M y 68M) con la misma interfaz de paquete.
- No soporta generacion de texto, tool calling, agentes ni vision; es exclusivamente un ranker de evidencia.

## Casos de uso

- Respuesta extractiva sobre noticias: dado un articulo y una pregunta del lector, Cite senala los parrafos que contienen la respuesta, lo que permite construir interfaces de lectura asistida sin generar texto.
- Componente de recuperacion en RAG: filtra y ordena los fragmentos recuperados antes de pasarlos a un LLM generador, reduciendo el contexto enviado y el coste por consulta.
- Verificacion de atribucion: comprueba si un parrafo citado por un sistema generativo respalda realmente la afirmacion, usando el umbral `needed` como criterio.
- Procesamiento en el navegador: con el paquete `web/` y ONNX WASM, permite resaltar evidencia en una pagina sin enviar el texto a un servidor, util para privacidad y para contenido editorial estatico.
- Moderacion y curaduria de contenido: detecta que bloques de un documento son relevantes para una consulta concreta en flujos de revision editorial.
- Filtrado de conjuntos vacios: descarta preguntas que ningun parrafo del documento responde, evitando respuestas forzadas en sistemas de atencion automatizada sobre documentacion.
- Indexacion ligera en dispositivos: al ocupar unos 42 MB y ejecutarse en CPU, puede integrarse en aplicaciones de escritorio o moviles con recursos limitados.

## Benchmarks y rendimiento

Evaluacion de bloques necesarios sobre noticias reales (v59, 1.800 preguntas de medios locales, umbral elegido en una particion de calibracion separada):

| Metrica | Cite-32M (paquete) | ONNX navegador |
|---|---|---|
| Cobertura | 0.692 | 0.687 |
| Coincidencia exacta de conjunto | 0.725 | 0.722 |
| Exactitud de conjunto vacio | 0.897 | 0.902 |
| Tasa de extras | 0.066 | No disponible |

Sonda manual de 117 items (pregunta especifica frente a reescritura abstracta; 92 tras auditoria):

| Metrica | v0.1.0 | v0.2.0 | v0.3.0 |
|---|---|---|---|
| Top-1 (117 items) | 0.650 | 0.744 | 0.752 |
| Recall de necesarios (117) | 0.402 | 0.752 | 0.761 |
| Top-1 (92 auditados) | 0.826 | 0.848 | 0.859 |
| Top-3 (92 auditados) | No disponible | 0.957 | 0.978 |

Top-1 en preguntas especificas de la sonda: 0.949 (v0.2.0) y 0.966 (v0.3.0). El autor advierte que la sonda es pequena y escrita por una sola persona, por lo que debe tratarse como comprobacion de regresion y no como benchmark.

## Requisitos de hardware

- VRAM: no requiere GPU; el paquete de 32M ocupa unos 42 MB en disco y se expande a fp32 en memoria al cargar con PyTorch.
- GPU recomendadas: no necesarias; cualquier CPU moderna es suficiente. La variante de 68M es aproximadamente 3 veces mas lenta.
- GPU de consumo: irrelevante para el caso de uso; cabe en cualquier equipo, incluidos navegadores.
- Despliegue: PyTorch con `transformers`, ONNX Runtime WASM para navegador, y el playground local `deploy/cite_playground.py` del repositorio.
- Latencia y throughput: no se publican cifras concretas; el unico dato es la relacion de velocidad 3x entre 32M y 68M y el tope de 2048 tokens en WASM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cite 32M | ~32M (base) | 2048 en WASM | Citacion de parrafos | MIT | Hugging Face, ONNX |
| Cite 68M | ~68M (base) | No disponible | Citacion de parrafos | MIT | Hugging Face, ONNX |
| Ettin-encoder-32m | 32M | No disponible | Encoder generico | No disponible | Hugging Face |
| Cross-encoders de ranking (p. ej. MiniLM) | 22M-110M | 512 tipico | Ranking de pasajes | Variable | Hugging Face |

No se dispone de comparaciones directas con otros modelos de citacion de parrafos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: no soporta otros idiomas, incluido el castellano.
- No genera respuestas; si se necesita texto final, debe combinarse con un modelo generativo.
- Riesgo de confusion en articulos saturados de tema: en el ejemplo del autor, el parrafo de mejoras sube del puesto 4 (18%) al 2 (60%) pero sigue por detras de un parrafo que repite la palabra "renovation".
- Los umbrales estan calibrados para el paquete publicado; reajustarlos sin recalibrar degrada la precision.
- La evaluacion se limita a noticias locales y a una sonda manual pequena; la generalizacion a otros dominios no esta validada.
- El tope de 2048 tokens en la version WASM limita documentos largos en navegador.
- Licencia MIT permite uso comercial, pero no se documentan sesgos especificos del corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/localangle/cite
- Demo en navegador: https://huggingface.co/spaces/localangle/cite-demo
- Repositorio GitHub: https://github.com/localangle/cite
- Pesos v0.3.0: https://huggingface.co/localangle/cite/tree/v0.3.0
- Paquete web: https://huggingface.co/localangle/cite/tree/main/web
- Build 68M: https://huggingface.co/localangle/cite/tree/main/68m
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Modelo base 68M: https://huggingface.co/jhu-clsp/ettin-encoder-68m
