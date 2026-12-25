# JuicyKaraageNo1/kenbunshoku-onepiece

## Resumen

Kenbunshoku One Piece es un par de modelos ONNX muy ligeros (detector YOLOX-Nano de 3,7 MB y extractor MobileNetV3-Small de 4,0 MB) orientados a la deteccion y el reconocimiento de cartas del juego de cartas coleccionables One Piece Card Game en fotogramas de video de gameplay. Lo desarrolla JuicyKaraageNo1 como parte de Kenbunshoku, una extension de Chrome con licencia Apache-2.0 que muestra el arte oficial de una carta al pasar el puntero sobre ella en videos de YouTube o Twitch.

El sistema combina deteccion de objetos (cara o dorso de carta), extraccion de embeddings de 128 valores por recorte y recuperacion por similitud sobre un banco de 5.874 vectores de cartas agrupados en 3.057 identidades. La version B2.7 anade 385 impresiones desde B2, cubriendo los mazos iniciales ST-37 y ST-38, la promo P-162 y las primeras cartas de EB-06. Es relevante porque demuestra un pipeline de reconocimiento de cartas en tiempo real completamente local y de codigo abierto, ejecutable en navegador, sin generar imagenes ni distribuir arte con derechos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLOX-Nano (2 clases: cara y dorso de carta) + extractor de caracteristicas MobileNetV3-Small con proyeccion a vector de 128 valores |
| Parametros totales | No disponible en la model card (los ficheros pesan 3,7 MB y 4,0 MB en fp32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en fp32 |
| Idiomas soportados | No disponible (reconocimiento visual de cartas; el catalogo incluye algunas impresiones solo en japones, lo que no implica soporte de cartas japonesas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`detector.onnx`, `recognizer.onnx`) mas `bank.json` (vectores), `bank.identity-groups.json`, `catalog.json`, `accept.json` y `release.json` |

## Arquitectura y entrenamiento

El pipeline tiene dos etapas. Primero, `detector.onnx` (YOLOX-Nano, 3,7 MB, fp32, dos clases) localiza las cartas en el fotograma y devuelve caja, puntuacion y clase (cara o dorso). Segundo, `recognizer.onnx` (MobileNetV3-Small con proyeccion, 4,0 MB, fp32) convierte cada recorte de cara de carta en un vector de 128 valores. La identificacion se hace por recuperacion: se compara el vector contra `bank.json` (5.874 vectores, uno por carta) y se aplica una regla de aceptacion con tau 0.62, delta 0.05 y reintento por rotacion.

Los modelos se entrenaron con el toolkit de codigo abierto `ryangswe/riftsight-vision` (paquete `cardvision` en PyPI y runtime TypeScript `cardvision-browser` para paginas web). Las etiquetas estan en el dataset companero `ryangdev/kenbunshoku-onepiece-labels`. Las comprobaciones de cada version se hicieron sobre 23 fotogramas etiquetados y 400 escenas generadas; cada ampliacion de catalogo se valido frente a una referencia de 200 impresiones no vistas, lo que el autor califica explicitamente como chequeos de desarrollo, no de test retenido. No se detalla numero de tokens ni proceso de RLHF/DPO, al no ser un modelo de lenguaje.

## Capacidades

- Deteccion de cartas en fotogramas de video: localiza cara y dorso con cajas y puntuaciones de confianza.
- Reconocimiento por recuperacion de embeddings: identifica la carta contra un banco de 5.874 vectores y 3.057 identidades.
- Gestion de identidades y reimpresiones: agrupa una carta y sus otras impresiones bajo una misma identidad mediante `bank.identity-groups.json`; todas las variantes de cartas DON!! son una identidad.
- Reintento por rotacion: la regla de aceptacion reintenta la comparacion con rotacion activada.
- Catalogo estructurado: `catalog.json` incluye IDs, nombres, tipos y facetas de 5.887 cartas (13 sin arte, ausentes del banco).
- Ejecucion en navegador: runtime TypeScript (`cardvision-browser`) para integracion en extensiones Chrome.
- No genera imagenes ni incluye arte de cartas: solo lectura e identificacion.

## Casos de uso

- Extension de navegador para gameplay: al pasar el puntero sobre una carta en YouTube o Twitch, el detector localiza la carta y el recognizer devuelve la identidad para mostrar su arte oficial en un panel, usando los dos modelos ONNX en cliente.
- Herramientas de analisis de contenido: procesar videos grabados para extraer la lista de cartas jugadas en cada turno, aprovechando la deteccion de dorso/cara para inferir momentos de reveal.
- Catalogacion y registro de colecciones: fotografiar cartas fisicas y mapear cada una a su identidad y conjunto de reimpresiones mediante la recuperacion de embeddings.
- Comparacion de listas y decklists: dado un fotograma o captura, reconocer las cartas presentes y cruzar contra bases de mazos usando `catalog.json` y los grupos de identidad.
- Moderacion y etiquetado de video: identificar automaticamente que cartas aparecen con mayor frecuencia en un canal o torneo para indexar clips.
- Integracion en pipelines de vision en navegador: los ONNX de 3,7 MB y 4,0 MB son lo bastante pequenos para ejecutarse en cliente con WebGPU/WASM, habilitando apps de analisis sin backend.

## Benchmarks y rendimiento

Las metricas disponibles corresponden a la release B2 (no a B2.7, cuyos resultados no se remidieron en el conjunto retenido). Las cifras proporcionadas son parciales:

| Prueba | Resultado |
|---|---|
| Release B2.7: escenas generadas con las 93 impresiones anadidas (1.865 caras legibles), acierto de nombre | 57,9 % sin etapa geometrica; 73,5 % con etapa geometrica |
| Referencia de 200 impresiones no vistas, acierto de nombre | 58,8 % sin etapa geometrica; 73,0 % con etapa geometrica |
| Release B2.7: errores de nombre sobre mostradas (wrong of shown) | 6,1 % (sin etapa geometrica) |
| Replay B2.7 frente a B2.6: eventos etiquetados (408 hovers) | 0 hovers empeorados sin etapa geometrica y 0 con ella |
| Replay B2.7 frente a B2.6: escenas generadas (4.064 eventos) | 0 empeorados sin etapa geometrica y 0 con ella |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks de lenguaje, al no tratarse de un modelo generativo de texto.

## Requisitos de hardware

- VRAM estimada: muy reducida; los pesos suman 7,7 MB en fp32 mas el banco de vectores (`bank.json`), por lo que cabe en cualquier GPU consumer e incluso en CPU o WASM.
- GPU recomendadas: no requiere GPU discreta; ejecutable en CPU, WebAssembly o WebGPU. No hay datos especificos de latencia.
- Cabe en consumer GPU: si, en practicamente cualquier GPU integrada o dedicada.
- Opciones de despliegue: runtime ONNX (onnxruntime en Python o navegador) y el runtime TypeScript `cardvision-browser` para paginas web; pipeline `object-detection` de Hugging Face con `library_name: onnx`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kenbunshoku One Piece (este) | Detector YOLOX-Nano + recognizer MobileNetV3-Small, recuperacion 128-d | 3,7 MB + 4,0 MB ONNX + banco de 5.874 vectores | no aplica | Apache-2.0 | Hugging Face y extension Chrome |
| Modelos de object detection genericos (p. ej. YOLO de ultralytics) | Detector generico | no disponible | no aplica | depende del modelo | amplia |
| Sistemas de reconocimiento de cartas propietarios (aplicaciones comerciales) | cerrados | no disponible | no aplica | no disponible | no disponible |

No hay otros modelos comparables especificos de reconocimiento de One Piece Card Game en la informacion disponible; los detalles de los alternativos genericos no se especifican en la ficha.

## Limitaciones y advertencias

- Proyecto no oficial: no esta afiliado ni respaldado por Bandai ni por ningun editor; los nombres y artes de cartas pertenecen a sus propietarios.
- No genera imagenes ni incluye arte de cartas: solo lee e identifica; las imagenes no se distribuyen en el repositorio.
- Rendimiento modesto y no medido en B2.7: los resultados de acierto de nombre (73,5 % con etapa geometrica) son sobre escenas generadas y desarrollo; B2.7 no se remidio en el conjunto retenido, y pesos y banco identicos no garantizan salidas identicas al anadir o reagrupar cartas.
- Riesgo de confusion entre cartas: un nuevo candidato o runner-up puede alterar el match de otras cartas.
- Catalogo en evolucion: las 24 cartas de EB-06 se obtuvieron de imagenes publicadas en X y seran reemplazadas cuando Bandai publique el set completo; algunas impresiones del catalogo son solo japonesas y no implican soporte de cartas japonesas.
- Licencia Apache-2.0 permite uso comercial de los pesos, pero el arte y las marcas de las cartas quedan fuera de esa licencia.
- El banco agrupa impresiones por identidad: la imagen mostrada puede ser una impresion distinta de la identificada.

## Enlaces

- Hugging Face: https://huggingface.co/JuicyKaraageNo1/kenbunshoku-onepiece
- Repositorio del proyecto: https://github.com/ryangswe/kenbunshoku
- Toolkit de entrenamiento: https://github.com/ryangswe/riftsight-vision (paquete PyPI `cardvision`, runtime `cardvision-browser`)
- Dataset de etiquetas: https://huggingface.co/datasets/ryangdev/kenbunshoku-onepiece-labels
