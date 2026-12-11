# eschatialabs/Deixis-4B-Games

## Resumen

Deixis-4B-Games es un modelo de visión-lenguaje especializado en grounding de pantalla y de tableros de juego, desarrollado por Eschatia Labs (Mert Kaya, con Berk Demirci de TED University). Se trata de un fine-tune de Deixis-4B/0.5 (rama `alpha-0.5`), que a su vez deriva de Hcompany/Holo-3.1-4B, sobre cuatro juegos de tablero renderizados como si fueran pantallas de aplicación y emparejados con solvers exactos. El modelo resuelve el problema de localizar elementos en una captura de pantalla —clic, caja, arrastre o rechazo explícito cuando el objetivo no está presente— devolviendo un único objeto JSON sobre una rejilla normalizada de 0 a 1.000.

La relevancia del modelo está en su tamaño: 4.539 millones de parámetros (4,54 B) que caben en una sola GPU de consumo, con licencia Apache-2.0 para pesos, generadores de juegos y solvers, y CC BY 4.0 para el benchmark DeixisBench. Frente a su modelo padre, mejora la precisión de punto en tableros del 62,5 % al 92,6 % y la IoU50 de caja del 20,7 % al 69,5 %, manteniendo las mismas cuatro formas de respuesta y el mismo prompt que Deixis-4B.

El modelo está pensado para agentes GUI, automatización de escritorio (RPA), pruebas de interfaz, accesibilidad y agentes que juegan a juegos de tablero a partir de capturas. Soporta instrucciones en inglés, turco, alemán, japonés, coreano y chino, y mantiene las capacidades de clic, caja, arrastre y rechazo sobre pantallas de aplicación además de sobre tableros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (arquitectura Qwen3.5) |
| Parametros totales | 4.539.265.536 (4,54 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el ecosistema transformers permite cuantizacion posterior, no documentada por el autor) |
| Idiomas soportados | en, tr, de, ja, ko, zh |
| Licencia | Apache-2.0 (benchmark DeixisBench bajo CC BY 4.0) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un vision-language model basado en la arquitectura Qwen3.5, con 4,54 B de parametros totales. Parte de Deixis-4B/0.5 (rama `alpha-0.5` de eschatialabs/Deixis-4B), que a su vez es un fine-tune de Hcompany/Holo-3.1-4B. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible.

La innovacion principal es el pipeline de datos: los cuatro juegos (Fourfall, Stickrows, Threefold y Minefield) se renderizan con el mismo estilo que las pantallas de aplicacion y se emparejan con solvers exactos, de modo que las etiquetas de grounding son verificables. El modelo conserva las cuatro formas de respuesta del modelo padre sobre una rejilla de 0 a 1.000: clic (`{"x": ..., "y": ...}`), caja (`{"box": [x1, y1, x2, y2]}`), arrastre (`{"start": {...}, "end": {...}}`) y rechazo (`{"not_found": true}`). Los generadores de juegos y los solvers se publican bajo Apache-2.0, lo que permite reproducir el entrenamiento.

## Capacidades

- Grounding de tableros de juego: localiza celdas, fichas, columnas y casillas en Fourfall (cuatro en raya, 7x6), Stickrows (Nim con filas de 1, 3, 5 y 7 palos), Threefold (tres en raya, 3x3) y Minefield (buscaminas logico, 9x9 y 16x16).
- Grounding de pantalla de aplicacion: clic, caja y arrastre sobre capturas de interfaz, con el mismo prompt y formato de respuesta que Deixis-4B.
- Rechazo de objetivos ausentes: devuelve `{"not_found": true}` cuando el elemento solicitado no esta en la imagen, con una tasa de rechazo correcto del 97,0 % en tableros y del 81,1 % en pantallas.
- Multilingue: instrucciones en ingles, turco, aleman, japones, coreano y chino.
- Salida estructurada: cada respuesta es un unico objeto JSON sobre una rejilla normalizada de 0 a 1.000, facil de parsear en pipelines de agentes.
- Orientado a agentes GUI: pensado para bucles de accion-observacion sobre capturas de pantalla (clic, arrastre, caja) dentro de agentes de navegador, escritorio o juegos.
- No se documentan capacidades de tool calling, function calling, vision general (mas alla de grounding), audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Agentes que juegan a juegos de tablero desde capturas: el modelo identifica la celda o ficha objetivo (92,6 % de precision de punto en el track de juegos) y devuelve coordenadas normalizadas que un bucle de agente convierte en clics; es adecuado porque los tableros se renderizan igual que las pantallas y el solver permite validar cada accion.
- Automatizacion de escritorio y RPA: dado un screenshot y una instruccion en lenguaje natural ("pulsa en test_api.py"), el modelo devuelve el clic o el arrastre en coordenadas de pixel (multiplicando por ancho/1000 y alto/1000), lo que permite sustituir selectores fragiles por grounding visual.
- Pruebas de interfaz automatizadas: el modelo puede localizar elementos y dibujar cajas sobre ellos (47,5 % de IoU50 en el test v2 de DeixisBench), util para generar assertions visuales o verificar que un elemento aparece en la posicion esperada.
- Agentes de navegador web: con instrucciones multilingues y salida JSON, se integra en bucles de navegacion que hacen clic en enlaces, campos o botones a partir de capturas de pagina.
- Accesibilidad: un asistente que, dada una captura de pantalla y una peticion en lenguaje natural, senala o describe la ubicacion del elemento solicitado, con rechazo explicito cuando el elemento no esta visible.
- Deteccion de elementos ausentes en flujos de QA: la alta tasa de rechazo correcto en tableros (97,0 %) y el rechazo del 81,1 % en pantallas permiten usar el modelo como verificador de que un elemento esperado no aparece, reduciendo falsos positivos en pruebas de regresion.
- Despliegue en el borde: con 4,54 B de parametros y pesos safetensors de 9,1 GB en el repositorio, el modelo cabe en una GPU de consumo y la familia Deixis incluye una variante de 0,8 B pensada para ejecutarse en el navegador.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| GUI grounding | DeixisBench test v2 | Click accuracy (refusal prompt) | 50,9 |
| GUI grounding | DeixisBench test v2 | Box IoU50 | 47,5 |
| GUI grounding | DeixisBench test v2 | Drag accuracy | 42,3 |
| GUI grounding | DeixisBench test v2 | Absent targets refused | 81,1 |
| GUI grounding | DeixisBench test v2 | Present targets refused (menor es mejor) | 12,9 |
| Game board grounding | DeixisBench games track | Point accuracy | 92,6 |
| Game board grounding | DeixisBench games track | Box IoU50 | 69,5 |
| Game board grounding | DeixisBench games track | Absent targets refused | 97,0 |

El autor compara ademas con el modelo padre Deixis-4B/0.5: la precision de punto en los cuatro juegos sube del 62,5 % al 92,6 %, la IoU50 de caja del 20,7 % al 69,5 % y el rechazo de objetivos ausentes en tableros del 37,0 % al 97,0 %. En un subconjunto compartido de DeixisBench, Deixis-4B alcanza 46,2 % de IoU50 de caja y 37,0 % de precision de arrastre, el mejor de nueve modelos, con un 70,6 % de rechazo de objetivos ausentes y un 4,3 % de falsos rechazos, frente al 73,9 % y 34,2 % de Qwen3-VL-4B. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de orden de magnitud, los pesos en safetensors ocupan 9,1 GB en el repositorio, por lo que la inferencia en precision completa requiere al menos ese espacio mas overhead; una cuantizacion a 8 bits o 4 bits reduciria el requisito, aunque el autor no publica cifras.
- GPU recomendadas: no especificadas por el autor. Por tamano, el modelo encaja en GPUs de consumo de gama alta (por ejemplo, RTX 4090 con 24 GB) y en GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, segun el propio autor ("small enough to run on one consumer GPU"); la variante de 0,8 B de la familia esta pensada para ejecutarse en el navegador.
- Opciones de despliegue: la model card indica la libreria transformers y la pipeline `image-text-to-text`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Grounding de pantalla | Rechazo de ausentes | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Deixis-4B-Games | 4,54 B | No disponible | 47,5 % IoU50 de caja y 50,9 % de clic en DeixisBench test v2; 92,6 % de punto en tableros | 81,1 % en pantallas y 97,0 % en tableros | Apache-2.0 | Pesos en Hugging Face |
| Deixis-4B (modelo padre) | No disponible en la informacion | No disponible | 46,2 % IoU50 de caja y 37,0 % de arrastre en un subconjunto de DeixisBench | 70,6 % con 4,3 % de falsos rechazos | Apache-2.0 | Pesos en Hugging Face |
| Qwen3-VL-4B | 4 B (segun denominacion) | No disponible | No disponible en detalle | 73,9 % con 34,2 % de falsos rechazos | No disponible en la informacion | Disponible |
| UI-Venus-1.5 | No disponible | No disponible | Mejor precision de clic que Deixis, segun el autor | No disponible | No disponible | Disponible |

El autor situa a Deixis-4B como uno de los modelos abiertos pequenos mas fuertes para pointing de pantalla, con mejor caja y arrastre que cualquier modelo abierto probado hasta 32 B, y senala que dos variantes de UI-Venus-1.5 hacen clic con mas precision. Los datos de la comparativa con Qwen3-VL-4B y UI-Venus-1.5 provienen del autor y no estan verificados de forma independiente.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre capturas de pantalla y tableros renderizados, puede generalizar peor a interfaces con estilos visuales muy distintos.
- Riesgo de alucinacion: el modelo puede devolver coordenadas para elementos que no existen; el rechazo no es perfecto (81,1 % de acierto en pantallas y 12,9 % de falsos rechazos sobre objetivos presentes en el test v2).
- Limitaciones de contexto e idioma: la longitud de contexto no esta disponible; el soporte multilingue se limita a en, tr, de, ja, ko y zh, y no se documenta su calidad por idioma.
- Restricciones de licencia: los pesos, generadores de juegos y solvers son Apache-2.0, lo que permite uso comercial; el benchmark DeixisBench es CC BY 4.0 y requiere atribucion.
- Caveats para produccion: los benchmarks son declarados por el autor y no estan verificados de forma independiente; el modelo tiene 45 descargas y 0 likes en el momento de la consulta, por lo que la validacion en produccion corre por cuenta del integrador. La salida es JSON sobre una rejilla de 0 a 1.000, por lo que es necesario convertir a pixeles con las dimensiones de la captura y validar el parseo. No se documentan tool calling, function calling ni modo de razonamiento explicito, lo que limita su uso como modelo generalista fuera del grounding.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eschatialabs/Deixis-4B-Games
- Modelo base: https://huggingface.co/eschatialabs/Deixis-4B
- Modelo del que deriva el base: https://huggingface.co/Hcompany/Holo-3.1-4B
- Benchmark DeixisBench: https://huggingface.co/datasets/eschatialabs/DeixisBench
- Sitio web: https://deixisai.com
- Demo: https://demo.deixisai.com
- Paper (submission a ICAIIC 2027): https://deixisai.com/research
- Repositorio GitHub: https://github.com/EschatiaLabs/Deixis
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
