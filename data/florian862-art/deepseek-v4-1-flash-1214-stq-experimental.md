# florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Experimental

## Resumen

DeepSeek-V4.1-Flash-1214-STQ-Experimental es una cuantización extrema (formato STQ, variante PAIR1 v8, 1.550 bits por peso de media) del modelo multimodal DeepSeek-V4.1-Flash-1214, publicada por el usuario florian862-art el 23 de diciembre de 2026. El modelo base es una arquitectura Mixture-of-Experts (MoE) de DeepSeek con torre de visión y pipeline `image-text-to-text`, pensada para tareas de generación de texto multimodales en inglés y chino.

El objetivo de este paquete es conseguir que el modelo completo quepa en una única NVIDIA DGX Spark con memoria unificada de 128 GB (unos 121,7 GiB visibles en Linux), o en un PC de escritorio con 96–128 GB de RAM y una GPU discreta de 16 GB o más. El autor declara un uso activo de 109,44 GiB con el modelo de borrador especulativo DSpark y 107,04 GiB sin él (`--spec 0`).

La relevancia del proyecto radica en que demuestra que es posible ejecutar un MoE multimodal de escala de cientos de miles de millones de parámetros en un solo nodo de memoria unificada, sin cluster, mediante cuantización agresiva por experto, decodificación especulativa y una tabla Engram de 768 millones de filas transmitida por streaming desde NVMe.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts) multimodal, con torre de visión y proyecto `mmproj`; backbone denso nativo en MXFP8/BF16 |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (el paquete documenta 40 capas × 384 expertos enrutados) |
| Longitud de contexto | no disponible (se mencionan pruebas con contexto de 32.768 tokens: `pp32768`) |
| Tipos de cuantización | STQ 1.550 bpw (PAIR1 v8) con asignación mixta por experto entre 1.125 y 2.625 bpw; backbone en MXFP8/BF16; borrador DSpark en Q8_0; tabla Engram en Q6_K |
| Idiomas soportados | inglés y chino (etiquetados oficialmente); pruebas del autor mencionan fluidez en español, francés y ruso con mayor degradación |
| Licencia | MIT |
| Formato de pesos | Basalt (`.basalt`, librería `basalt`), no safetensors ni GGUF |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 286,5 GB |
| Memoria activa | 109,44 GiB con DSpark; 107,04 GiB con `--spec 0` |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |

Desglose de memoria activa declarado por el autor:

| Componente | RAM activa | Tamaño en disco | Notas |
|---|---:|---:|---|
| Backbone denso nativo MXFP8/BF16 | 8,32 GiB | 9,55 GiB | Atención, expertos compartidos, embeddings y `lm_head` sin cuantizar |
| Expertos enrutados STQ 1.550 bpw (40 × 384) | 98,72 GiB | 98,72 GiB | Bitrate por experto entre 1.125 y 2.625 bpw |
| Borrador especulativo DSpark Q8_0 (32/128 expertos) | 2,40 GiB | 7,41 GiB | Opcional; `--spec 0` lo elimina |
| Proyector de visión BF16 (`mmproj`) | 0 GiB en reposo | 0,91 GiB | Se carga con `--vision dynamic` solo al codificar imagen |
| Tabla Engram Q6_K (768 M filas) | 0 GiB | 150,21 GiB | Streaming desde NVMe mediante `--ple-io direct` |
| Total | 109,44 GiB (107,04 GiB sin spec) | 286,5 GB | — |

## Arquitectura y entrenamiento

El modelo subyacente es un Mixture-of-Experts multimodal de DeepSeek, con tour de visión y cabecera de proyección `mmproj` para la tarea image-text-to-text. La ficha del paquete identifica 40 capas de expertos enrutados con 384 expertos cada una, además de expertos compartidos, atención, embeddings y `lm_head` mantenidos en precisión nativa MXFP8/BF16. No se proporcionan datos sobre el número total de parámetros, el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica principal del paquete es la cuantización **STQ (PAIR1 v8)** con asignación de bits variable por experto: en lugar de comprimir todos los expertos de forma uniforme a 1,55 bpw, el autor reduce a 1,125 bpw los expertos considerados de baja prioridad (CJK, español, francés, ruso y trivia enciclopédica rara) y reserva entre 1,75 y 2,625 bpw para los expertos críticos en código, razonamiento, matemáticas y llamadas a herramientas. Se suma un borrador especulativo DSpark en Q8_0 (32 de 128 expertos) para acelerar la generación mediante decodificación especulativa, y una tabla Engram de 768 millones de filas en Q6_K que se transmite directamente desde SSD con `--ple-io direct`, sin ocupar RAM. La verificación de calidad se apoya en la herramienta Skalith, que el autor describe como auditoría local de KLD y deriva de logits en CPU.

## Capacidades

- Generación de texto multimodal: acepta imagen y texto como entrada y produce texto (pipeline `image-text-to-text`).
- Razonamiento, matemáticas y lógica, con foco de preservación de precisión en este cuantizado.
- Generación de código, con calidad reforzada mediante la asignación de mayor bitrate a los expertos correspondientes.
- Llamada a herramientas y función en modo agéntico multi-turno.
- Salida estructurada y generación de JSON.
- Multilingüe: inglés y chino oficiales; el autor declara fluidez en español, francés y ruso, aunque con mayor KLD que la variante de 1.750 bpw.
- Decodificación especulativa con borrador DSpark incluido (desactivable con `--spec 0`).
- Visión dinámica: el proyector de visión se carga bajo demanda (0 GiB en reposo).
- No se documentan capacidades de audio ni modo de pensamiento explícito («thinking»).

## Casos de uso

- Asistente de programación en local para estaciones de trabajo con 128 GB de memoria unificada: el paquete preserva con alta precisión los expertos de código y soporta tool calling, lo que permite integrarlo en flujos de edición y revisión de código sin salir del nodo.
- Agente autónomo multi-paso con llamada a herramientas: el entrenamiento orientado a agentes y la salida JSON estructurada permiten orquestar pipelines que encadenan consultas, ejecución de comandos y verificación de resultados.
- Análisis de documentos con imágenes en entornos sin conexión: al ser multimodal y ejecutarse en un DGX Spark o un PC de gama alta, es apto para extraer información de capturas, diagramas o páginas escaneadas en organismos con requisitos de privacidad.
- Atención al cliente en inglés y chino en despliegue on-premise: la ventana observada de 32.768 tokens permite gestionar conversaciones multi-turno largas, aunque la ficha no confirma el máximo soportado.
- Generación de documentación técnica y resúmenes estructurados: la preservación de precisión en inglés y alemán y la salida JSON lo hacen adecuado para pipelines de extracción de campos.
- Razonamiento matemático y resolución de problemas en entornos educativos o de investigación: los expertos de matemáticas y lógica están en el grupo de mayor bitrate.
- Prototipado de investigación sobre cuantización extrema: el paquete sirve como referencia reproducible para estudiar el impacto de la asignación por experto en calidad y en velocidad, con verificación KLD mediante Skalith.

## Benchmarks y rendimiento

El autor publica métricas de rendimiento de inferencia verificadas por la comunidad en una DGX Spark (GB10, 128 GB UMA) con el paquete de 109,4 GiB:

| Métrica | Valor | Condiciones |
|---|---|---|
| Ocupación de VRAM/UMA | 100,0 % (0,0 % de spill) | GB10, 128 GB UMA |
| Prefill (`pp32768`) | 1.226 t/s | Contexto de 32.768 tokens |
| Generación estructurada (`tg struct`) | 61,2 t/s (97,4 % de aceptación DSpark) | Con decodificación especulativa |
| Generación conversacional (`tg conv`) | 29,4 t/s | — |
| Puertas de calidad/estabilidad | 6/6 PASS | — |

No se publican resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. El autor indica que este paquete ocupa el puesto número 1 en la categoría de 128 GB (1× Spark) de QuantMark, pero no se detallan las puntuaciones concretas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 109,44 GiB activos con DSpark; 107,04 GiB con `--spec 0`. En disco, el repositorio ocupa 286,5 GB (la tabla Engram de 150,21 GiB se transmite desde SSD).
- GPU recomendada: NVIDIA DGX Spark (GB10, 128 GB de memoria unificada), único hardware con verificación comunitaria declarada.
- Equipos alternativos: PC de escritorio con 96–128 GB de RAM y GPU discreta de 16 GB o más; el autor señala que la variante de 1.750 bpw (122,1 GiB) queda ajustada en estos equipos.
- GPU de consumo: cabe en configuraciones con 128 GB de RAM del sistema más GPU de 16 GB o superior; no se detalla el reparto entre RAM y VRAM.
- Almacenamiento: se recomienda NVMe para el streaming directo de la tabla Engram (`--ple-io direct`).
- Motor de inferencia: requiere Basalt `main` actualizado (o la siguiente release oficial); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1.226 t/s de prefill a 32.768 tokens, 61,2 t/s en generación estructurada y 29,4 t/s en conversacional, según las cifras del autor en GB10.
- Visión: activable con `--vision dynamic`; el proyector `mmproj` ocupa 0,91 GB en disco y 0 GiB en reposo.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El autor menciona dos variantes del mismo modelo como referencia interna:

| Modelo | Bitrate / memoria activa | Foco de precisión | Licencia |
|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-STQ-Experimental (este paquete) | 1.550 bpw / 109,44 GiB | Código, agentes, razonamiento, inglés y alemán; CJK y otros idiomas comprimidos | MIT |
| DeepSeek-V4.1-Flash-1214-STQ-Basalt (1.750 bpw-v2) | 1.750 bpw / 122,1 GiB | Mayor fidelidad multilingüe y CJK | MIT |
| Variantes 2.250 / 2.750 / 3.250 bpw | No detallado | Mayor fidelidad general | MIT |

No se incluyen comparaciones con otros modelos de la misma categoría (por ejemplo, otros MoE multimodales) porque la información disponible no las aporta.

## Limitaciones y advertencias

- La cuantización a 1.550 bpw implica una degradación medible: el autor reconoce mayor KLD que en la variante de 1.750 bpw, especialmente en chino, japonés, coreano, español, francés y ruso, y en trivia enciclopédica poco frecuente.
- Los idiomas oficialmente declarados en la ficha son solo inglés y chino; el uso en español debe validarse con pruebas propias antes de producción.
- El paquete depende de una build concreta de Basalt `main`; versiones antiguas del motor no soportan bitrates inferiores a 24 en PAIR1 y fallarán al cargar.
- El autor advierte explícitamente contra repacks de terceros no verificados o paquetes STQ con parches selectivos sin mediciones de KLD y deriva de logits, por riesgo de degradación silenciosa y de reducción de la aceptación del borrador especulativo.
- La tabla Engram de 150,21 GiB se lee desde disco en streaming: el rendimiento depende de la velocidad del NVMe y de la configuración de `--ple-io direct`.
- Riesgo de alucinación: no se publican evaluaciones de factualidad ni de tasas de alucinación para este cuantizado.
- El tamaño del repositorio (286,5 GB) exige espacio en disco considerable además de la memoria activa.
- Aunque la licencia del paquete es MIT, deben revisarse los términos del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` antes de un uso comercial.
- No se documentan límites máximos de contexto ni comportamiento con prompts muy largos más allá de la prueba a 32.768 tokens.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Experimental
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante de mayor bitrate (STQ-Basalt): https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Skalith (especificaciones y benchmarks): https://florian862-art.github.io/skalith/
- Repositorio Skalith: https://github.com/florian862-art/skalith
- Perfil del autor: https://huggingface.co/florian862-art
- Licencia: https://huggingface.co/florian862-art/DGX-Spark-DeepSeek-V4.1-1214-STQ-Exp/blob/main/LICENSE
- Apoyo al autor: https://ko-fi.com/florian862art
