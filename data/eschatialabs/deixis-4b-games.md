# eschatialabs/Deixis-4B-Games

## Resumen

Deixis-4B-Games es un modelo de visión-lenguaje especializado en *grounding* visual sobre pantallas e interfaces: localiza elementos en una imagen y devuelve coordenadas en forma de clic, caja delimitadora, arrastre o rechazo explícito cuando el objetivo no existe. Lo desarrollan Mert Kaya (Eschatia Labs) con Berk Demirci (TED University) y se presenta como un ajuste fino de Deixis-4B/0.5 sobre cuatro juegos de tablero (Fourfall, Stickrows, Threefold y Minefield), manteniendo además las capacidades generales de *grounding* sobre pantallas de aplicación.

El modelo parte de una arquitectura Qwen3.5 con atención lineal, tiene 4.539.265.536 parámetros (4,54 B) en bfloat16 y se distribuye bajo licencia Apache-2.0, con pesos, generadores de juegos y solucionadores exactos abiertos. Es relevante porque demuestra que un modelo de menos de 5 B puede alcanzar precisión alta en tareas de *pointing* estructurado sobre tableros (92,6 % de precisión de punto) sin perder la capacidad de caja, arrastre y rechazo sobre pantallas de aplicación, algo que lo sitúa como candidato para agentes de *computer use* que corren en una sola GPU de consumo.

La especialización en juegos de tablero con solucionadores exactos permite entrenar y evaluar el *grounding* con una señal de verdad objetiva, lo que reduce el ruido típico de los datasets de pantallas anotados manualmente. El modelo mantiene el mismo formato de respuesta que su predecesor (JSON sobre una rejilla de 0 a 1.000), lo que facilita la sustitución directa en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer, arquitectura Qwen3.5 con atención lineal |
| Parametros totales | 4.539.265.536 (4,54 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | inglés, turco, alemán, japonés, coreano, chino simplificado |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un VLM de la familia Qwen3.5 que combina un codificador visual con un *decoder* de lenguaje que emplea atención lineal, lo que reduce el coste computacional en secuencias largas y hace viable la inferencia en GPUs de gama media. Los pesos se guardan en bfloat16 y los *kernels* de atención lineal de Qwen3.5 requieren una GPU posterior a la T4; las evaluaciones del autor se hicieron en L4 y A100. El modelo se inicializa desde Deixis-4B/0.5 (rama `alpha-0.5` de eschatialabs/Deixis-4B), que a su vez deriva de Hcompany/Holo-3.1-4B, y se ajusta finamente sobre cuatro juegos de tablero renderizados con el mismo estilo visual que las pantallas de aplicación, cada uno emparejado con un solucionador exacto que genera la respuesta correcta.

La salida se estructura siempre como un objeto JSON sobre una rejilla de 0 a 1.000 sobre la captura: `{"x": ..., "y": ...}` para clic, `{"box": [x1, y1, x2, y2]}` para caja, `{"start": {...}, "end": {...}}` para arrastre y `{"not_found": true}` para rechazo. Esta consistencia de formato, idéntica a la de Deixis-4B, es una decisión de diseño que permite reutilizar *prompts*, parsers y validadores entre ambos modelos. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- *Grounding* de punto sobre tableros de juego con precisión alta (92,6 % en la pista de juegos de DeixisBench).
- *Grounding* de caja delimitadora sobre tableros (69,5 % de IoU50) y sobre pantallas de aplicación (47,5 % de IoU50 en DeixisBench test v2).
- Arrastre (*drag*) de elementos sobre pantallas de aplicación (42,3 % de precisión).
- Rechazo explícito de objetivos ausentes mediante `{"not_found": true}`, con 81,1 % de rechazos correctos en pantallas y 97,0 % en tableros.
- Capacidad de clic sobre pantallas de aplicación (50,9 % de precisión con *prompt* de rechazo).
- Multilingüismo en instrucciones: inglés, turco, alemán, japonés, coreano y chino simplificado.
- Formato de respuesta JSON unificado para las cuatro formas de respuesta (clic, caja, arrastre, rechazo).
- Soporte de *tool calling* / *function calling*: no disponible en la información proporcionada.
- Modo *thinking*, visión general, audio o razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Agentes de *computer use* sobre escritorio: el modelo puede recibir una captura de pantalla y una instrucción en lenguaje natural y devolver coordenadas de clic o caja para interactuar con iconos, menús y entradas de archivos, con rechazo cuando el elemento no está visible, lo que evita acciones erróneas en pipelines autónomos.
- Automatización de pruebas de interfaz (UI testing): integrado en un *framework* de pruebas, el modelo localiza elementos por descripción textual en lugar de por selectores frágiles, y su capacidad de arrastre permite cubrir interacciones de *drag and drop* en suites de regresión.
- Asistentes de accesibilidad: dado que devuelve cajas delimitadoras y puntos sobre la pantalla, puede usarse para guiar a usuarios con discapacidad visual hacia elementos concretos o para generar descripciones espaciales de la interfaz.
- Agentes que juegan a juegos de tablero: con 92,6 % de precisión de punto en Fourfall, Stickrows, Threefold y Minefield, el modelo puede actuar como módulo de percepción que traduce el estado visual del tablero a coordenadas de jugada, combinado con un motor de reglas o un solucionador externo.
- Automatización de tareas repetitivas en aplicaciones de escritorio: rellenar formularios, mover archivos entre carpetas o seleccionar entradas de menú usando instrucciones en varios idiomas, aprovechando el soporte multilingüe para equipos internacionales.
- *Grounding* en asistentes conversacionales con contexto visual: el modelo puede integrarse en un chat que recibe capturas y responde con la ubicación del elemento solicitado, manteniendo el formato JSON para que el *frontend* dibuje la caja o el punto directamente.
- Despliegue en el navegador o en dispositivos de gama baja: la variante de 0,8 B de la familia está pensada para ejecutarse en el navegador, y el modelo de 4 B cabe en una GPU de consumo, lo que habilita demos y prototipos sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados declarados por el autor en el *model-index* de la model card (no verificados de forma independiente):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| GUI grounding | DeixisBench test v2 | Click accuracy (refusal prompt) | 50,9 |
| GUI grounding | DeixisBench test v2 | Box IoU50 | 47,5 |
| GUI grounding | DeixisBench test v2 | Drag accuracy | 42,3 |
| GUI grounding | DeixisBench test v2 | Absent targets refused | 81,1 |
| GUI grounding | DeixisBench test v2 | Present targets refused (menor es mejor) | 12,9 |
| Game board grounding | DeixisBench games track | Point accuracy | 92,6 |
| Game board grounding | DeixisBench games track | Box IoU50 | 69,5 |
| Game board grounding | DeixisBench games track | Absent targets refused | 97,0 |

El autor compara además el modelo base Deixis-4B con nueve modelos en un subconjunto compartido de DeixisBench: Deixis-4B alcanza 46,2 % de box IoU50 y 37,0 % de precisión de arrastre, el más alto de los nueve, y rechaza el 70,6 % de objetivos ausentes con un 4,3 % de falsos rechazos, frente al 73,9 % de rechazo y 34,2 % de falsos rechazos de Qwen3-VL-4B. Dos modelos UI-Venus-1.5 superan a Deixis en precisión de clic. Estos datos corresponden al modelo base, no a la variante Games.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 9-10 GB solo para pesos (4,54 B × 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda al menos 16 GB para contexto moderado.
- Cuantización: no se publican versiones GGUF ni cuantizadas oficiales; al ser un modelo de 4,5 B, una cuantización a 4 bits (no oficial) lo situaría en torno a 2,5-3 GB de pesos.
- GPU recomendadas: L4 y A100 son las usadas por el autor en evaluación; H100 válida; RTX 4090 y GPUs con 24 GB o más son adecuadas para bfloat16.
- GPU de consumo: cabe en RTX 4090, RTX 3090 y, con cuantización, en GPUs de 8-12 GB; no es compatible con T4 porque los *kernels* de atención lineal de Qwen3.5 requieren una GPU más nueva.
- Opciones de despliegue: vLLM 0.34.0 o superior (ruta recomendada por el autor) y transformers 5.26.0 con flash-linear-attention 0.6.1; no se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialidad | Licencia | Datos de rendimiento |
|---|---|---|---|---|---|
| Deixis-4B-Games | 4,54 B | no disponible | Grounding de pantalla y tableros, multilingüe | Apache-2.0 | 92,6 % point accuracy en juegos; 47,5 % box IoU50 en GUI |
| Deixis-4B (base) | 4 B | no disponible | Grounding de pantalla, multilingüe | Apache-2.0 | 46,2 % box IoU50, 37,0 % drag accuracy en subconjunto DeixisBench |
| Qwen3-VL-4B | 4 B | no disponible | VLM generalista | no disponible | 73,9 % de rechazo con 34,2 % de falsos rechazos en el mismo subconjunto |
| UI-Venus-1.5 | no disponible | no disponible | Grounding de interfaz | no disponible | Supera a Deixis en precisión de clic según el autor |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de contexto, cuantizaciones ni resultados adicionales de los competidores en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- La precisión de clic en pantallas de aplicación es moderada (50,9 %), por lo que no es adecuado como único mecanismo de interacción en producción sin verificación posterior.
- El modelo está especializado en *grounding* visual; no se documentan capacidades de razonamiento general, matemáticas o generación de código.
- El rechazo de objetivos presentes tiene una tasa de falsos rechazos del 12,9 % en pantallas, lo que puede provocar que el agente no actúe cuando debería.
- Requiere GPU posterior a la T4 por los *kernels* de atención lineal; no funciona en hardware antiguo.
- No se publican datos sobre sesgos, composición del dataset de entrenamiento ni evaluación de robustez ante interfaces no vistas.
- La licencia Apache-2.0 permite uso comercial, pero el benchmark DeixisBench se distribuye bajo CC BY 4.0, con obligación de atribución.
- No se detalla la longitud de contexto soportada, lo que impide planificar conversaciones multi-turno largas o capturas de alta resolución con muchas regiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eschatialabs/Deixis-4B-Games
- Modelo base: https://huggingface.co/eschatialabs/Deixis-4B
- Modelo del que deriva el base: https://huggingface.co/Hcompany/Holo-3.1-4B
- Dataset de evaluación: https://huggingface.co/datasets/eschatialabs/DeixisBench
- Sitio web: https://deixisai.com
- Demo: https://demo.deixisai.com
- Paper (submission ICAIIC 2027): https://deixisai.com/research
- Repositorio GitHub: https://github.com/EschatiaLabs/Deixis
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
