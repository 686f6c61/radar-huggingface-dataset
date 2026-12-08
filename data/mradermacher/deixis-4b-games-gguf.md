# mradermacher/Deixis-4B-Games-GGUF

## Resumen

Deixis-4B-Games es un modelo vision-language de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) especializado en *GUI grounding* y *screen grounding*: la tarea de localizar elementos concretos en una captura de pantalla y devolver sus coordenadas o cajas delimitadoras. Lo desarrolla Eschatia Labs y esta versión concreta es una cuantización GGUF publicada por mradermacher a partir del modelo base `eschatialabs/Deixis-4B-Games`. El modelo se presenta bajo la etiqueta `qwen3_5`, lo que sugiere una base derivada de la familia Qwen 3.5, aunque la model card no detalla la arquitectura interna.

El problema que resuelve es el de los agentes de interfaz: sistemas capaces de interpretar una pantalla (web, escritorio o videojuego) y decidir dónde hacer clic, qué campo rellenar o qué botón pulsar. Frente a modelos generalistas mucho mayores, Deixis-4B-Games apuesta por un tamaño reducido que permite despliegue en dispositivo (*on-device*) y en el borde (*edge*), con etiquetas explícitas de `small-model`, `edge` y `on-device`. Es relevante ahora porque la automatización de interfaces (RPA, pruebas de UI, accesibilidad, agentes de navegador) demanda modelos especializados que quepan en hardware modesto y respondan con latencia baja.

El modelo es multilingüe (inglés, turco, alemán, japonés, coreano y chino), admite rechazo explícito (*refusal*) cuando la instrucción no es resoluble, y se distribuye con licencia Apache 2.0, lo que facilita su uso comercial. La versión GGUF incluye el proyector multimodal (`mmproj`) necesario para procesar imágenes en llama.cpp y derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vision-language basada en `qwen3_5` (detalle interno no disponible) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; proyector multimodal mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en, tr, de, ja, ko, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas) y safetensors en el modelo base |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna. Las etiquetas indican que se trata de un modelo vision-language con base `qwen3_5`, es decir, un transformer multimodal que combina un codificador de imágenes con un decodificador de lenguaje. La tarea principal es el *grounding* sobre capturas de pantalla: el modelo recibe una imagen y una instrucción textual y devuelve una referencia espacial (punto o caja delimitadora) sobre el elemento solicitado. La etiqueta `pointing` confirma esta capacidad de apuntar a coordenadas.

El entrenamiento se apoya en el dataset `eschatialabs/DeixisBench`, un benchmark propio orientado a la evaluación de *grounding* de interfaz. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del corpus ni si se aplicaron etapas de RLHF o DPO. Tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal. La etiqueta `refusal` sugiere que el modelo fue ajustado para abstenerse cuando la instrucción no es ejecutable sobre la pantalla, un comportamiento relevante para agentes que no deben actuar a ciegas.

## Capacidades

- *GUI grounding* y *screen grounding*: localización de elementos en capturas de pantalla mediante coordenadas o cajas delimitadoras.
- Comprensión de imágenes de interfaz: ventanas de escritorio, páginas web, aplicaciones y pantallas de videojuegos.
- Generación de acciones de agente: apuntar, seleccionar y decidir el siguiente paso en flujos de automatización.
- Rechazo controlado (*refusal*): capacidad de indicar que una instrucción no es resoluble sobre la imagen dada.
- Multilingüismo en seis idiomas: inglés, turco, alemán, japonés, coreano y chino.
- Soporte de *tool calling* / *function calling*: no disponible en la información proporcionada.
- Razonamiento multi-paso y agentes autónomos: las etiquetas `agents`, `web-agent`, `browser-agent` y `game-agent` apuntan a este uso, aunque no se detalla el mecanismo.
- Capacidad especial de juego (*game-agent*): orientado a interactuar con videojuegos mediante visión de pantalla.

## Casos de uso

- Automatización de pruebas de interfaz (UI testing): el modelo puede localizar botones, campos y enlaces en capturas de pantalla y generar las coordenadas para que un runner de pruebas haga clic, sustituyendo selectores frágiles por *grounding* visual.
- RPA sobre aplicaciones de escritorio: en flujos donde no hay API ni DOM accesible, el modelo identifica el control objetivo a partir de la captura y permite a un orquestador ejecutar la acción.
- Agentes de navegador: integrado en un bucle de captura-acción, el modelo decide sobre qué elemento de la página web interactuar, con soporte multilingüe para sitios en inglés, alemán, japonés, coreano, chino o turco.
- Accesibilidad: asistencia a usuarios con dificultades motoras o visuales para localizar y activar elementos de la pantalla mediante instrucciones en lenguaje natural.
- Agentes de videojuegos: automatización de interacción con juegos a partir de la imagen renderizada, útil para pruebas de QA de juegos o para agentes de investigación.
- Despliegue en el borde: al ser un modelo de 4,2 mil millones de parámetros con cuantizaciones de 2,1 a 4,6 GB, puede ejecutarse en dispositivos con recursos limitados para asistentes de escritorio locales.
- Localización de elementos en documentación técnica o manuales: identificación de componentes en capturas de manuales para generar guías paso a paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El modelo referencia el dataset `eschatialabs/DeixisBench`, pero no se incluyen puntuaciones numéricas en la model card ni en los metadatos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del modelo de lenguaje): aproximadamente 2,1 GB en Q2_K, 2,7 GB en Q4_K_S/IQ4_XS, 2,8 GB en Q4_K_M, 3,6 GB en Q6_K y 4,6 GB en Q8_0.
- Proyector multimodal adicional: 0,5 GB en mmproj-Q8_0 y 0,8 GB en mmproj-f16, que debe sumarse a la VRAM del modelo.
- VRAM total orientativa: en torno a 3,2-3,6 GB con Q4_K_M más mmproj-Q8_0, y alrededor de 5,4 GB con Q8_0 más mmproj-f16.
- GPU recomendadas: cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090; también en GPUs de datacenter (A100, H100) para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, incluso en tarjetas con 6-8 GB de VRAM usando cuantizaciones Q4 o Q5 con el proyector multimodal.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio) por el formato GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone de la integración correspondiente, aunque no se confirma en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deixis-4B-Games (GGUF) | 4,2 mil millones | no disponible | GUI grounding, screen grounding, multilingüe | Apache 2.0 | GGUF en HF |
| Deixis-4B-Games (base) | 4,2 mil millones | no disponible | GUI grounding | Apache 2.0 | safetensors en HF |
| Alternativas de grounding de interfaz | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento de modelos comparables de la misma categoría, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- No se han publicado métricas de benchmarks, por lo que el rendimiento real en tareas de *grounding* no puede verificarse a partir de la información disponible.
- El modelo está especializado en *grounding* de interfaz; no debe asumirse un rendimiento generalista en texto, código o matemáticas.
- Riesgo de alucinación de coordenadas: como todo modelo de *pointing*, puede devolver una caja delimitadora plausible pero incorrecta; conviene validar las acciones antes de ejecutarlas en producción.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre capturas de interfaz, puede heredar sesgos de los datos de pantallas utilizados.
- Limitaciones de idioma: solo se declaran seis idiomas (en, tr, de, ja, ko, zh); el castellano no figura entre ellos, por lo que el rendimiento en español no está garantizado.
- Longitud de contexto no especificada: no es posible planificar conversaciones o capturas de alta resolución sin conocer el límite.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene conservar los avisos de licencia y atribución.
- Las cuantizaciones Q2_K y Q3 pueden degradar la precisión del *grounding*; para producción se recomienda Q4_K_M o superior.
- El proyector multimodal (`mmproj`) es imprescindible para procesar imágenes; usar solo el GGUF del modelo de lenguaje sin él impide la funcionalidad de visión.

## Enlaces

- Modelo GGUF: https://huggingface.co/mradermacher/Deixis-4B-Games-GGUF
- Modelo base: https://huggingface.co/eschatialabs/Deixis-4B-Games
- Dataset de evaluación: https://huggingface.co/datasets/eschatialabs/DeixisBench
- Página de descargas del cuantizador: https://hf.tst.eu/model#Deixis-4B-Games-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
