# florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Experimental

## Resumen

DeepSeek-V4.1-Flash-1214-STQ-Experimental es una cuantización experimental del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario florian862-art el 23 de diciembre de 2026. El paquete emplea el formato propietario Basalt (contenedor `.basalt` v2) y la técnica STQ con asignación de bits por experto, con una tasa media de 1,550 bpw en los expertos enrutados. Su objetivo es comprimir el modelo original hasta un pack activo de 109,4 GiB para que quepa en una única NVIDIA DGX Spark (GB10, 128 GB de memoria unificada) o en equipos de sobremesa con 96-128 GB de RAM y al menos 16 GB de VRAM dedicada.

El modelo es un transformer MoE multimodal (entrada imagen-texto) con backbone denso nativo en MXFP8/BF16 (8,32 GiB activos), expertos enrutados cuantizados entre 1,125 y 2,625 bpw, un borrador especulativo DSpark opcional (2,40 GiB activos) y una tabla Engram de 768 millones de filas en Q6_K (150,21 GiB) que se transmite desde NVMe. El repositorio ocupa 286,5 GB. La cuantización prioriza calidad en código, razonamiento, matemáticas y tool calling, sacrificando fidelidad en idiomas CJK y en trivia enciclopédica.

Es relevante ahora porque demuestra que un modelo MoE de gran tamaño puede ejecutarse íntegramente en hardware de un solo nodo de escritorio con memoria unificada, con cifras verificadas por la comunidad (61,2 t/s en generación estructurada y 29,4 t/s en conversacional sobre GB10). No obstante, se trata de un experimento con solo 2 likes y 5.639 descargas, por lo que su madurez en producción está por confirmar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con backbone denso MXFP8/BF16 |
| Parámetros totales | No disponible (el repo ocupa 286,5 GB; 40 capas × 384 expertos enrutados según la model card) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (benchmark medido con `pp32768`, es decir, prompt de 32.768 tokens) |
| Tipos de cuantización | STQ con asignación mixta por experto: 1,125 a 2,625 bpw (media 1,550 bpw); Q8_0 para el borrador DSpark; Q6_K para la tabla Engram; MXFP8/BF16 nativo en el backbone denso; BF16 en el proyector de visión |
| Idiomas soportados | Inglés (en) y chino (zh) declarados; el autor indica fluidez adicional en alemán, español, francés, ruso, japonés y coreano a costa de mayor KLD |
| Licencia | MIT |
| Formato de pesos | `.basalt` v2 (formato propietario de la librería Basalt); no hay GGUF ni safetensors publicados |

## Arquitectura y entrenamiento

La model card describe un transformer MoE con 40 capas y 384 expertos enrutados. El backbone denso (mecanismo de atención, expertos compartidos, embeddings y `lm_head`) se conserva en MXFP8/BF16 nativo (8,32 GiB). Los expertos enrutados se cuantizan con un esquema de asignación mixta por experto que, según el autor, desciende hasta 1,125 bpw en expertos de baja prioridad y sube a 2,625 bpw en los críticos, con una media aritmética de 1,5500 bpw. El autor señala explícitamente que la compresión uniforme a 1,55 bpw degradaba código y razonamiento de forma perceptible, de modo que el escalado selectivo es una decisión de diseño.

El paquete incorpora además dos componentes auxiliares. El primero es un borrador especulativo DSpark cuantizado a Q8_0 (32 de 128 expertos), opcional y desactivable con `--spec 0`, que reduce el consumo activo de 109,44 GiB a 107,04 GiB. El segundo es una tabla Engram en Q6_K con 768 millones de filas que no se carga en RAM: se lee directamente desde SSD NVMe mediante la opción `--ple-io direct`. El proyector de visión está en BF16 y se activa dinámicamente solo durante la codificación de imágenes (`--vision dynamic`). El autor no documenta datos de entrenamiento (número de tokens, composición del dataset ni uso de RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto y razonamiento, con foco declarado en código, matemáticas, lógica y salida estructurada JSON.
- Tool calling y function calling, con calidad de agente multi-turno preservada por la asignación selectiva de bits.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`), con proyector de visión activable dinámicamente.
- Decodificación especulativa opcional mediante borrador DSpark (32 de 128 expertos).
- Multilingüismo declarado: inglés y chino como idiomas etiquetados; alemán, español, francés, ruso, japonés y coreano (CJK) reconocidos como comprimidos a nivel de expertos, con KLD superior al tier 1.750bpw-v2.
- Contexto extensible hasta al menos 32.768 tokens de prompt (verificado en el benchmark `pp32768`).

## Casos de uso

- Asistencia de código en producción integrada en CI/CD: el modelo prioriza alta precisión en código y tool calling, lo que permite usarlo como generador de parches o revisión de diffs vía función llamada desde un pipeline, siempre que la inferencia discurra sobre una DGX Spark o un equipo con 96-128 GB de RAM.
- Agentes multi-turno con herramientas: el borrador DSpark reduce la latencia de generación estructurada (61,2 t/s medidos) y la preservación de expertos de tool calling lo hace adecuado para flujos que encadenan varias llamadas a funciones y validación de JSON.
- Corrección y generación de código sobre contextos largos (hasta 32.768 tokens de prompt): útil en tareas de refactorización de repositorios medianos, donde se cargan varios ficheros como contexto.
- Prototipado en escritorio: un investigador con 96-128 GB de RAM y una GPU de 16 GB puede ejecutar el pack sin recurrir a GPU de centro de datos, a cambio de los tiempos de lectura de la tabla Engram desde NVMe.
- Evaluación comparativa de cuantizaciones MoE: el repositorio documenta KLD por sector y sirve como referencia para experimentos reproducibles de asignación mixta de bits.
- Razonamiento asistido con entrada de imagen: aunque el autor advierte del coste del código de visión, el proyector dinámico permite tareas de pregunta sobre capturas o diagramas en inglés y chino.
- Asistencia técnica en inglés y alemán: el autor sitúa a estos idiomas entre los preservados, lo que cubre un segmento europeo sin recurrir a un modelo adicional.

## Benchmarks y rendimiento

La model card publica mediciones de KLD y acierto Top-1 contra el tier STQ-1.750bpw-v2 (122,1 GiB activos) usando el mismo scorer y los mismos conjuntos de tokens. No hay resultados de MMLU, HumanEval, GSM8K ni HumanEval en la información disponible.

| Sector evaluado | STQ-1.750bpw-v2 (122,1 GiB) | STQ-1.550bpw-Core (109,4 GiB) | Delta |
|---|---|---|---|
| Núcleo priorizado (84 convs, sin `multi`) | KLD 0,0647 / Top-1 93,41 % | KLD 0,0742 / Top-1 92,95 % | KLD 1,15× (25/96 convs mejoran al 1.750-v2) |
| Panel multi-dominio completo (96 convs, 6 dominios) | KLD 0,0735 / Top-1 93,11 % | KLD 0,0923 / Top-1 92,35 % | KLD 1,25× |

Rendimiento en inferencia sobre una única DGX Spark (GB10, 128 GB UMA), verificado por la comunidad:

| Métrica | Valor |
|---|---|
| Ocupación de VRAM | 100,0 % (0,0 % de spill) |
| Prompt processing `pp32768` | 1.226 t/s |
| Generación estructurada (`tg struct`) | 61,2 t/s (97,4 % DSpark) |
| Generación conversacional (`tg conv`) | 29,4 t/s |
| Gates de calidad/estabilidad | 6/6 PASS |

## Requisitos de hardware

- VRAM/RAM activa: 109,44 GiB con DSpark; 107,04 GiB con `--spec 0`.
- Almacenamiento: 286,5 GB activos en disco (backbone 9,55 GiB, expertos 98,72 GiB, DSpark 7,41 GiB, proyector 0,91 GiB y tabla Engram 150,21 GiB).
- GPU verificada: NVIDIA DGX Spark (GB10, 128 GB UMA). En equipos con 96-128 GB de RAM y GPU discreta de 16 GB+ también funciona según el autor, con la tabla Engram en NVMe.
- GPU de centro de datos: no disponible.
- Opciones de despliegue: exclusivamente la librería Basalt (builds desde `main` upstream o la siguiente release oficial); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `.basalt` no es compatible con ellos.
- Latencia y throughput: ver tabla de benchmarks (1.226 t/s en prompt de 32.768 tokens, 61,2 t/s estructurado, 29,4 t/s conversacional en GB10).
- Requisito adicional: opción `--ple-io direct` para la lectura de la tabla Engram desde NVMe, y build de Basalt que soporte PAIR1 por debajo de 24 bits.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño activo | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-STQ-Experimental | STQ 1,550 bpw (mixta por experto) | 109,44 GiB (107,04 sin spec) | ≥ 32.768 tokens de prompt | KLD 0,0742 núcleo / 0,0923 panel | MIT | Hugging Face, 5.639 descargas |
| DeepSeek-V4.1-Flash-1214-STQ-Basalt (1.750bpw-v2) | STQ 1,750 bpw | 122,1 GiB | ≥ 32.768 tokens de prompt | KLD 0,0647 núcleo / 0,0735 panel | MIT | Hugging Face, tier principal del mismo autor |
| DeepSeek-V4.1-Flash-1214-STQ-Basalt (2.250 / 2.750 / 3.250 bpw) | STQ 2,25-3,25 bpw | No disponible | No disponible | No disponible | MIT | Hugging Face, tiers superiores |
| DeepSeek-V4.1-Flash-1214 original | No cuantizado (BF16/MXFP8) | No disponible | No disponible | Referencia | No disponible | No disponible |

## Limitaciones y advertencias

- Cuantización experimental: el propio autor reconoce que el tier 1,550bpw introduce mayor KLD que el 1.750bpw-v2, y que solo 25 de las 96 conversaciones del panel mejoran respecto a ese tier.
- Idiomas CJK (chino, japonés, coreano), español, francés y ruso deliberadamente comprimidos: aunque se mantienen fluidos, presentan mayor divergencia probabilística; no son adecuados para tareas sensibles en esos idiomas.
- Trivia enciclopédica: los expertos de conocimiento de cola larga están entre los más comprimidos.
- Dependencia de la librería Basalt: no hay convivencia con GGUF, safetensors ni motores estándar; exige un build concreto de `main` y soporte de PAIR1 sub-24, lo que limita la portabilidad.
- Dependencia de NVMe: la tabla Engram (150,21 GiB) se lee bajo demanda desde SSD, por lo que la latencia puede degradarse con almacenamiento lento o saturado.
- Riesgo de alucinación: no documentado; la cuantización con KLD superior a la del tier 1.750bpw incrementa la probabilidad de desviaciones en tareas de conocimiento abierto.
- Madurez comunitaria baja: 2 likes y 5.639 descargas; no hay verificación independiente más allá de la reportada por el autor.
- Licencia MIT declarada, pero el modelo base es de DeepSeek y sus términos de uso no se detallan en la información disponible; verificar las condiciones del modelo original antes de uso comercial.
- El tamaño de contexto no está especificado; el máximo verificado en benchmark es de 32.768 tokens de prompt.

## Enlaces

- Hugging Face: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Experimental
- Repositorio principal STQ-Basalt: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt
- Perfil del autor: https://huggingface.co/florian862-art
- Librería Basalt: https://github.com/jesdga95/basalt
- Licencia: https://huggingface.co/florian862-art/DGX-Spark-DeepSeek-V4.1-1214-STQ-Exp/blob/main/LICENSE
- Apoyo al autor (Ko-fi): https://ko-fi.com/florian862art
