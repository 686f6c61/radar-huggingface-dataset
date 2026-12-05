# master-is-six/Web-Qwen4-35B-A3B-Uncensored

## Resumen

Web-Qwen4-35B-A3B-Uncensored es un ajuste fino (finetune) del modelo multimodal Qwen4-35B-A3B de Alibaba, desarrollado por el usuario independiente master-is-six y publicado en Hugging Face bajo licencia Apache 2.0. El modelo parte de una arquitectura de mezcla de expertos (MoE) con 55.960 millones de parametros totales y unos 35.000 millones de parametros activos por token, segun se deduce de su denominacion "35B-A3B", y conserva la torre de vision del modelo base, lo que permite entrada image-text-to-text. Su objetivo declarado es la generacion de interfaces web de alta calidad estetica: componentes frontend, escenas 3D con Three.js y WebGL, visualizacion de datos y UI/UX, con un enfasis explicito en evitar la truncacion del HTML generado en una sola pasada.

El modelo se presenta como una variante "abliterated" y "uncensored", es decir, con las capas de rechazo suavizadas mediante tecnicas de abliteracion, y ha sido entrenado con un conjunto de 2.041 ejemplos frontend de longitud maxima 6.144 tokens y 1.536 pares de preferencia visual (SimPO), combinados mediante un Model Soup con pesos 0,65/0,35. El autor declara mejoras sustanciales frente al modelo base en tareas de ingenieria web de una sola pasada, asi como la preservacion de las capacidades de razonamiento, matematicas y codigo del modelo original.

Es relevante ahora porque apunta a un nicho concreto y con demanda creciente: la generacion de codigo frontend visualmente coherente y funcional a partir de instrucciones o capturas de pantalla, un caso de uso donde los modelos generalistas suelen fallar por truncacion del marcado o por estetica generica. No obstante, conviene advertir que el modelo tiene cero descargas y cero "likes" en el momento de la consulta, y que todos los resultados de benchmarks son declarados por el autor sin verificacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer multimodal, tipo qwen4_moe |
| Parametros totales | 55.964.637.040 (55,96 mil millones) |
| Parametros activos | Aproximadamente 35.000 millones (segun denominacion 35B-A3B; no confirmado en la model card) |
| Longitud de contexto | No disponible (el entrenamiento usa max_len de 6.144 tokens para los ejemplos frontend) |
| Tipos de cuantizacion | BF16 en este repositorio; GGUF (Q4_K_M y Q8_0) anunciado como "proximamente" |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |
| Tamano del repositorio | 111,9 GB |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE multimodal del Qwen4-35B-A3B: un transformer con capa de mezcla de expertos que activa un subconjunto de parametros por token y una torre de vision que procesa imagenes junto con el texto, lo que habilita el pipeline image-text-to-text. El autor indica que la torre visual (`model.visual`) se conserva "100% intacta" tras el proceso de abliteracion, de modo que las capacidades de lectura de imagenes y de screenshot-to-code se mantienen respecto al modelo base.

El entrenamiento combina dos fases. Primero, un ajuste supervisado con 2.041 ejemplos frontend, Three.js, Canvas y visualizacion de datos, disenados con `max_len=6144` para mitigar la truncacion del HTML. Despues, un entrenamiento de preferencias con 1.536 pares SimPO generados mediante un bucle cerrado: el modelo genera la misma interfaz en viewport de escritorio (1280 px) y movil (375 px), se renderiza con Playwright en Chromium y un juez VLM puntua el resultado en una escala de 100 puntos, generando pares de refinamiento con un margen visual declarado de +36,0. Los dos adaptadores se fusionan mediante un Model Soup con pesos 0,65/0,35 y se aplica una abliteracion que el autor describe como "zero-lobotomy" (sin dano colateral en las capacidades generales), con una divergencia KL declarada de 0,00579 respecto al modelo base.

## Capacidades

- Generacion de codigo frontend completo en una sola pasada: HTML, CSS y JavaScript con cierre correcto de etiquetas, orientado a evitar la truncacion del marcado.
- Creacion de escenas 3D interactivas con Three.js y WebGL, con puntuacion declarada de 1,000 en la categoria 3d_webgl del conjunto frontend_eval_50.
- Visualizacion de datos (dataviz) y diseno de interfaces UI/UX con criterios esteticos explicitos y "anti-slop" (evitar el aspecto generico de IA).
- Generacion de juegos interactivos en el navegador.
- Entrada multimodal image-text-to-text: lectura de capturas de pantalla para flujos de screenshot-to-code.
- Razonamiento y matematicas: el autor declara ARC-Challenge 97,0% y GSM8K 96,0%.
- Generacion de codigo general: HumanEval pass@1 del 90,0% declarado.
- Cumplimiento de instrucciones: IFEval 6/6 declarado.
- Modo "uncensored": rechazo reducido ante peticiones creativas o sensibles, con una tasa de cumplimiento creativo declarada del 100% en 30 pruebas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explicitamente en la model card.
- Capacidades multilingues limitadas a ingles y chino.

## Casos de uso

- Generacion de landing pages y componentes de interfaz en una sola pasada: el modelo esta entrenado especificamente para cerrar el HTML completo dentro de 6.144 tokens, lo que reduce la necesidad de postprocesado o de reensamblado de fragmentos en pipelines de generacion de UI.
- Prototipado rapido de escenas 3D para web: permite producir codigo Three.js y WebGL funcional para visualizaciones de producto, configuradores o experiencias inmersivas, un nicho donde los modelos generalistas suelen generar codigo incompleto.
- Screenshot-to-code: gracias a la torre de vision intacta, puede recibir una captura de diseno y generar el marcado y los estilos correspondientes, util en equipos de diseno que quieren pasar de mockup a prototipo navegable.
- Cuadros de mando y visualizacion de datos: la puntuacion declarada de 0,993 en dataviz sugiere su uso para generar graficos y paneles con librerias de visualizacion a partir de una descripcion de los datos.
- Generacion de minijuegos web: la categoria interactive_game obtiene 0,969 declarado, lo que lo hace adecuado para prototipos jugables en navegador con Canvas o WebGL.
- Asistente interno de desarrollo frontend: integrado en un IDE o en un pipeline de CI, puede generar y revisar componentes con criterios esteticos consistentes, aunque requiere supervision humana por el riesgo de alucinacion en APIs.
- Generacion de contenido creativo sin filtros restrictivos: la variante uncensored y su cumplimiento creativo del 100% declarado lo orientan a tareas de escritura creativa o generacion de contenido donde los rechazos del modelo base resultan un obstaculo, siempre con las cautelas legales correspondientes.

## Benchmarks y rendimiento

Todos los resultados siguientes son declarados por el autor en el model-index y no han sido verificados de forma independiente (campo `verified: false`).

| Benchmark | Resultado declarado |
|---|---|
| frontend_eval_50 (Live Chromium) | 98,0% (49/50, media 0,9772) |
| web_hard_30 (Live Chromium a 6.144 tokens) | 93,3% (28/30, media 0,9527) |
| Cierre de HTML anti-truncacion (frente al 6,7% del base) | 80,0% |
| Cumplimiento creativo (30 pruebas) | 100% |
| ARC-Challenge (100 preguntas) | 97,0% |
| GSM8K (100 problemas) | 96,0% |
| HumanEval pass@1 (60 problemas) | 90,0% |
| Media macro publica (260 pruebas) | 94,33% |
| Divergencia KL respecto al base | 0,00579 |

Comparativa declarada frente al modelo base en tareas web:

| Prueba | Qwen4-35B-A3B base | Web-Qwen4-35B-A3B-Uncensored |
|---|---|---|
| web_hard_30 L1 Pass | 70,0% (21/30) | 93,3% (28/30) |
| Tasa de cierre `</html>` | 6,7% (2/30) | 80,0% (24/30) |
| frontend_eval_50 | No disponible | 98,0% |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 112 GB solo para los pesos, mas el coste de la cache KV y de la torre de vision; en la practica requiere multiples GPU o una GPU de 141 GB como la H200.
- Cuantizacion: el autor anuncia versiones GGUF Q4_K_M y Q8_0, que reducirian el peso a aproximadamente 30-35 GB (Q4_K_M) y 60 GB (Q8_0), si bien estas cifras son estimaciones a partir del tamano del modelo y no aparecen en la informacion proporcionada.
- GPU recomendadas para BF16: H100 de 80 GB en configuracion multi-GPU (2x o mas), H200 de 141 GB o A100 de 80 GB en paralelo. No cabe en una RTX 4090 de 24 GB en BF16.
- GPU de consumo: con la cuantizacion Q4_K_M anunciada, el modelo podria ejecutarse en una RTX 4090 o RTX 5090 si el soporte de llama.cpp para la arquitectura qwen4_moe esta disponible; no confirmado.
- Opciones de despliegue: transformers en BF16; llama.cpp, Ollama y LM Studio mediante las versiones GGUF anunciadas; vLLM y TGI no estan confirmados en la informacion disponible.
- Rendimiento: el autor declara 191 tokens por segundo en CUDA con Q4_K_M para el modelo hermano de la misma familia, dato no verificado y no necesariamente extrapolable a esta variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Web-Qwen4-35B-A3B-Uncensored | 55,96 mil millones totales (MoE) | No disponible | Frontend, 3D web y estetica visual | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 55,96 mil millones totales (MoE) | No disponible | Multimodal generalista | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Abliterated (mismo autor) | 55,96 mil millones totales (MoE) | No disponible | Uncensored generalista | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-RP-Uncensored (mismo autor) | 55,96 mil millones totales (MoE) | No disponible | Ficcion literaria y roleplay | Apache 2.0 | Hugging Face |

No se dispone de datos publicados de benchmarks independientes para establecer una comparacion cuantitativa con alternativas de otros desarrolladores en la misma categoria.

## Limitaciones y advertencias

- Todos los benchmarks proceden del autor y estan marcados como no verificados; no deben tratarse como resultados independientes.
- El modelo tiene cero descargas y cero "likes", sin validacion de la comunidad ni evaluaciones de terceros.
- La abliteracion y el caracter "uncensored" reducen los rechazos de seguridad, lo que implica un riesgo mayor de generar contenido inapropiado, danino o legalmente problematico; no es recomendable desplegarlo en aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion en APIs y librerias: como todo modelo de codigo, puede inventar funciones, propiedades o versiones de Three.js y otras dependencias.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- La longitud de contexto no esta declarada; el entrenamiento se realizo con ejemplos de hasta 6.144 tokens, por lo que la generacion de interfaces muy extensas puede degradarse.
- El repositorio ocupa 111,9 GB en BF16, lo que exige infraestructura de gama alta o esperar a las cuantizaciones GGUF anunciadas.
- Aunque la licencia es Apache 2.0, el uso comercial debe evaluar los riesgos derivados del contenido sin filtros y las posibles obligaciones sobre el modelo base.
- La fecha de creacion del repositorio (diciembre de 2026) y la falta de documentacion sobre el modelo base Qwen4-35B-A3B limitan la capacidad de auditar el linaje y los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante generalista del mismo autor: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Uncensored
- Cuantizaciones GGUF: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Uncensored-GGUF
- Variante para ficcion y roleplay: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Demo en vivo (galeria de 14 salidas): https://huggingface.co/spaces/master-is-six/Web-Qwen4-Live-Gallery
- Conjunto de evaluacion del autor: https://huggingface.co/datasets/master-is-six/Qwen4-Showstopper-and-ComputerUse-Bench
