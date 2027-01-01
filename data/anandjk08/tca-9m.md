# Anandjk08/TCA-9M

## Resumen

TCA-9M (Tiny Cognitive Architecture, versión TCA v5.4) es un modelo de lenguaje de escalas muy reducidas desarrollado por el usuario Anandjk08 y publicado en Hugging Face. Se trata de una arquitectura modular escrita desde cero en Rust, sin frameworks externos de aprendizaje automático ni autograd, pensada para ejecutarse exclusivamente en CPU. Su diseño no busca memorizar conocimiento del mundo en los pesos, sino separar capacidades en módulos especializados que comparten un espacio de trabajo común.

El núcleo neuronal es un transformer con recurrencia encadenada (looped transformer) de 6,92 millones de parámetros, articulado en un preludio de 2 capas, un núcleo recurrente compartido de 4 capas y una coda de 2 capas, con profundidad configurable (K = 4, 6 u 8). Sobre él se añaden capas de integración (2,17 millones de parámetros con codificador de ranuras bidireccional, gating MAG, atención cruzada y copia por puntero), cabezales especializados de extracción de extractos, verificación de preguntas de opción múltiple y enrutamiento, y un almacén factual externo en RAM de 168,24 MB con 214.184 pasajes.

Es relevante principalmente por su enfoque técnico: demuestra un pipeline completo de entrenamiento e inferencia en Rust puro, ejecutable en 6 núcleos de CPU con aproximadamente 3,8 ms por consulta de recuperación y menos de 1,5 GB de RSS máximo. Su licencia MIT y sus imágenes de 38 MB lo hacen apto para experimentación en entornos sin GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tiny Cognitive Architecture (TCA v5.4): transformer con recurrencia encadenada (2L Prelude + 4L Tied Core + 2L Coda), cabezales modulares y FactStore externo |
| Parámetros totales | 9.509.488 neuronales (6.928.192 de núcleo + 2.581.296 de cabezales); 6.928.192 en el archivo de pesos del Hub |
| Parámetros activos | No es MoE; la profundidad recurrente es configurable con K = 4, 6 u 8 |
| Longitud de contexto | 2.048 tokens (RoPE nativo) |
| Tipos de cuantización | No disponible (inferencia en f32; pesos sin cuantizar) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (modelo principal para transformers), binarios propios .bin (TCACX002, TCAI, TCAMV003, TCASP004, TCAFB), tokenizador JSON |
| Tamaño de ocultación / atención | d_model = 320, GQA 10Q / 2KV (head_dim = 32), d_ff = 448 con SwiGLU, RMSNorm, QK-Norm |
| Tokenizador | BPE GPT-2 personalizado de 4.096 tokens con tokens atómicos de control |
| Precisión y tiempo de ejecución | f32 en Rust puro, atención Flash-Lite con AVX2 + FMA, caché KV compartida |
| Tamaño total de pesos neuronales | 38,0 MB (5 archivos .bin y tokenizador) |
| Almacén factual externo | 2B-Academic: 154,0 MB en disco / 168,24 MB en RAM, 214.184 pasajes, 248.802 entidades, 550.000 aristas de grafo |

## Arquitectura y entrenamiento

La arquitectura es un transformer con recurrencia encadenada y pesos compartidos en el núcleo: un preludio de 2 capas, un núcleo recurrente de 4 capas aplicado K veces (valor inferior en la evaluación hasta K = 8) y una coda de 2 capas. La atención usa GQA con 10 cabeceras de consulta y 2 de clave-valor, con head_dim de 32, QK-Norm y RoPE. La caché KV es compartida entre iteraciones del bucle recurrente, lo que permite reducir la memoria y acelerar la evaluación. El modelo usa un tokenizador BPE propio de 4.096 tokens con tokens atómicos para control, entre ellos etiquetas think y etiquetas calc.

Alrededor del núcleo se sitúa una capa de integración 6C-320 (2.167.428 parámetros) con codificador de ranuras bidireccional, gating MAG, atención cruzada y mecanismo de copia por puntero. Hay además cabezales ligeros independientes: SpanV4 (111.107 parámetros) para extracción de extractos, McVerifyV3 (260.385 parámetros) para verificación de respuestas de opción múltiple, y RouterV3-320 (42.376 parámetros) con seis intenciones (ChatDirect, QueryRam, Query128k, InvokeSolver, WebSearch y Abstain). El conocimiento factual no reside en los pesos, sino en un FactStore externo 2B-Academic con índice BM25, grafo de conocimiento en formato CSR y embeddings int8, construido a partir de cuatro fuentes disjuntas.

Los datos de entrenamiento declarados proceden de cuatro conjuntos: HuggingFaceFW/fineweb-edu, HuggingFaceTB/smollm-corpus, HuggingFaceTB/openstax_paragraphs y wikimedia/wikipedia. No se ha publicado en la información disponible el número total de tokens, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO. Sí se describe el uso de una estrategia de evaluación y ajuste de puntuaciones (calibración de scorer) que, según el autor, resultó más determinante que actualizaciones de pesos a esta escala. También se menciona una optimización de sufijo compartido por lotes sin asignaciones dinámicas (8 ranuras KV en lugar de 36) y prefill multi-vista por lotes, con una aceleración aproximada de 6,5 veces en evaluación.

## Capacidades

- Generación de texto autoregresiva con ventana de 2.048 tokens.
- Recuperación factual aumentada (RAG) mediante el FactStore 2B-Academic: búsqueda BM25, grafo de conocimiento (550.000 aristas) y embeddings int8, con una latencia declarada de unos 3,8 ms por consulta.
- Extracción de extractos (span extraction) mediante el cabezal SpanV4, con umbral de abstención no_ans_thresh = 0,56.
- Verificación de respuestas de opción múltiple con McVerifyV3 (dos cabeceras, parámetros alpha_p = 0,70, alpha_2b = 2,50 y alpha_mmlu = 0,50).
- Enrutamiento de intenciones con seis salidas (chat directo, consulta a RAM, consulta a contexto de 128k, invocación de solver, búsqueda web y abstención).
- Modo de razonamiento estructurado indicado en la model card con etiquetas think y de cálculo con etiquetas calc.
- Ciclo de cálculo inline para operaciones aritméticas (evaluado en GSM8K con 0-shot y etiquetas calc).
- Copia por puntero sobre contexto recuperado para preservar fragmentos literales.
- Ejecución íntegra en CPU, en Rust puro, sin dependencias de GPU ni de frameworks de deep learning.
- Solo inglés: no se declara soporte multilingüe.

## Casos de uso

- Preguntas y respuestas sobre una base documental académica cerrada: el FactStore incluye 214.184 pasajes de fineweb-edu, smollm-corpus, openstax_paragraphs y Wikipedia; mediante búsqueda BM25, grafo de conocimiento y verificación con McVerifyV3 se pueden responder preguntas con evidencia extraíble y abstención controlada (umbral 0,56).
- Clasificación y filtrado en pipelines de ingestión de datos: el enrutador RouterV3-320 (42.376 parámetros, 6 clases de intención) permite clasificar consultas entrantes con un coste de CPU mínimo, como paso previo a sistemas de búsqueda o de respuesta.
- Despliegue en dispositivos de borde sin GPU: el requisito de 6 núcleos de CPU, menos de 1,5 GB de RSS y 38 MB de pesos neuronales lo hace viable en mini-PC, Raspberry Pi de gama alta o servidores sin acelerador.
- Verificación de respuestas en sistemas de evaluación de opciones múltiples: el cabezal McVerifyV3, con puntuación calibrada sobre respuestas candidatas, permite reevaluar salidas de otros modelos más pequeños con un coste de inferencia muy reducido.
- Extracción de respuestas literales sobre contexto recuperado: el mecanismo de copia por puntero y el extractor SpanV4 garantizan que los fragmentos devueltos procedan textualmente del contexto proporcionado, lo que resulta útil en tareas de trazabilidad documental.
- Prototipado e investigación de arquitecturas recurrentes: la implementación en Rust puro con profundidad K configurable (4, 6, 8) permite estudiar el efecto de la recurrencia en peso compartido sin infraestructura de GPU.
- Enrutado de consultas dentro de un sistema mixto: el modelo puede decidir entre responder directamente, consultar memoria, invocar un solver, lanzar una búsqueda web o abstenerse, actuando como primer salto de un pipeline con varios componentes.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en Rust puro sobre 6 núcleos de CPU con la configuración fija --best-run. La suite de 12 benchmarks se ejecutó en 320,1 segundos; GPQA Diamond y AA-LCR se evaluaron en pasadas únicas. Las referencias de Pythia-70M y SmolLM2-135M proceden de tablas publicadas (modelos 7x y 14x mayores), no fueron reejecutados en el arnés de n=300 del autor.

| Benchmark | n | Configuración óptima | Puntuación base | Fusionada / primaria | Pythia-70M (ref.) | SmolLM2-135M (ref.) |
|---|---:|---|---:|---:|---:|---:|
| BoolQ | 300 | K=4, bypass PMI binario Y/N | 63,0 % | 61,3 % | 60,1 % | 60,31 % |
| MMLU-Pro | 300 | K=8, ciclo de 4 turnos Letter A..J (cyc4) | 15,3 % | 14,0 % | no disponible | 10,8 % |
| GPQA Diamond | 198 | K=8, cyc4 + query_split_mc | 24,2 % | 24,2 % | no disponible | 20,71 % |
| GSM8K | 100 | K=6, 0-shot, etiquetas calc inline | no disponible | 2,0 % | 0,3 % (5-shot) | 1,4 % (5-shot) |
| WinoGrande | 300 | K=4, PMI normalizado | 50,7 % | no disponible | 52,9 % | 51,3 % |
| ARC-Easy | 300 | K=6, 2B-Academic + McVerifyV3 | 29,7 % | 38,0 % | 39,1 % | 58,54 % |
| ARC-Challenge | 300 | K=4, 2B-Academic + McVerifyV3 | 26,3 % | 26,0 % | 21,8 % | 29,61 % |
| HellaSwag | 300 | K=6, PMI normalizado | 32,3 % | no disponible | 33,8 % | 42,1 % |
| OpenBookQA | 300 | K=8, 2B-Academic + McVerifyV3 | 21,7 % | 23,7 % | 25,8 % | 34,6 % |
| PIQA | 300 | K=8, PMI normalizado | 52,3 % | no disponible | 59,5 % | 68,4 % |

Hallazgos técnicos publicados: la caché KV compartida en lotes sin asignaciones (8 ranuras KV en lugar de 36) junto con Flash-Lite de prefijo con AVX2+FMA logró una aceleración aproximada de 6,5x; la calibración del scorer igualó o superó el efecto de actualizaciones de pesos a esta escala (el bypass PMI binario Y/N elevó BoolQ en 26,3 puntos; el cambio de PMI de QA al ciclo de 4 turnos Letter A..J elevó MMLU-Pro de 6,0 % a 15,3 %, 9,3 puntos). La información menciona además el prefill multi-vista por lotes como superior a la generación autoregresiva, sin datos numéricos completos en el extracto disponible.

## Requisitos de hardware

- VRAM: no aplica en su modo de ejecución nativo, que es solo CPU. El modelo se distribuye en f32 y no se han publicado recetas de cuantización.
- Memoria RAM: pico de menos de 1,5 GB de RSS, de los cuales 168,24 MB corresponden al FactStore 2B-Academic cargado en RAM y 38,0 MB a los pesos neuronales y al tokenizador.
- CPU: probado con 6 núcleos y soporte AVX2 + FMA; la ruta Flash-Lite de atención depende de estas extensiones.
- GPU: el autor no documenta ejecución en GPU; la inferencia en Rust es solo CPU. El checkpoints de PyTorch en safetensors puede cargarse con transformers (trust_remote_code=True) y ejecutarse en GPU para el núcleo, pero no hay cifras de rendimiento publicadas en esa ruta.
- Despliegue: la implementación de referencia es Rust puro con archivos .bin propios y la variante safetensors + modeling_tca.py para Hugging Face transformers. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 3,8 ms por consulta de recuperación en 6 núcleos; no se publican métricas de tokens por segundo en generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Rendimiento publicado relevante |
|---|---|---:|---|---|---|
| TCA-9M | 9,5 M neuronales (6,93 M en safetensors) | 2.048 | MIT | Inglés | BoolQ 63,0 %, WinoGrande 50,7 %, ARC-C 26,3 %, HellaSwag 32,3 % |
| Pythia-70M | 70 M (7x mayor) | 2.048 | Apache 2.0 (referencia) | Inglés | BoolQ 60,1 %, WinoGrande 52,9 %, ARC-C 21,8 %, HellaSwag 33,8 % |
| SmolLM2-135M | 135 M (14x mayor) | 8.192 (referencia de la familia) | Apache 2.0 (referencia) | Inglés | BoolQ 60,31 %, WinoGrande 51,3 %, ARC-Easy 58,54 %, HellaSwag 42,1 %, ARC-C 29,61 % |

Comparado con Pythia-70M, TCA-9M queda por integración neuronal 7,5x por debajo y mantiene cifras próximas en BoolQ, ARC-Challenge y WinoGrande, aunque con n=300 en lugar de los splits completos. Frente a SmolLM2-135M, TCA-9M está por detrás en ARC-Easy, HellaSwag y PIQA (diferencias superiores a 20 puntos en ARC-Easy y PIQA), pero adelanta en MMLU-Pro y GPQA Diamond. La comparación no es homogénea: los datos de Pythia-70M y SmolLM2-135M no se reejecutaron en el arnés del autor.

## Limitaciones y advertencias

- Escala muy reducida: 9,5 millones de parámetros. Las puntuaciones en razonamiento y conocimiento general son bajas (MMLU-Pro 15,3 %, GSM8K 2,0 %, OpenBookQA 23,7 %), lo que limita su uso como modelo generalista.
- Dependencia de conocimiento externo: parte del rendimiento en ARC y OpenBookQA proviene del FactStore 2B-Academic; en dominios fuera de sus cuatro fuentes el rendimiento no está documentado.
- Solo inglés: no se declara soporte de castellano ni de otros idiomas.
- Ventana de contexto corta: 2.048 tokens nativos; las consultas de contexto largo dependen del FactStore y del enrutador (que menciona Query128k), pero no se detallan mecanismos de ventana extendida.
- Riesgo de alucinación: a pesar de los mecanismos de copia por puntero y abstención, no se publican tasas de falsos positivos ni evaluaciones de alucinación.
- Evaluación limitada: n=300 (n=100 en GSM8K, n=198 en GPQA Diamond) frente a splits completos de los modelos de referencia; los resultados no son directamente comparables con los harnesses estándar.
- Carga con código remoto: el uso en transformers requiere trust_remote_code=True con modeling_tca.py, lo que implica revisar el código antes de ejecutarlo en producción.
- Estabilidad del repositorio: creado el 30 de diciembre de 2026 con 0 descargas y 0 me gusta en la información disponible; no hay evidencia de mantenimiento o de comunidad activa.
- Licencia MIT: permite uso comercial y modificación, con la obligación habitual de conservar el aviso de copyright; no se declaran restricciones adicionales.
- Arquitectura no estándar: los archivos .bin (TCACX002, TCAI, TCAMV003, TCASP004, TCAFB) y el runtime no forman parte de bibliotecas de inferencia convencionales; el soporte en vLLM, llama.cpp u Ollama no se menciona, lo que complica el despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Anandjk08/TCA-9M
- Conjuntos de datos referenciados en la model card:
  - https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
  - https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
  - https://huggingface.co/datasets/HuggingFaceTB/openstax_paragraphs
  - https://huggingface.co/datasets/wikimedia/wikipedia
- No se han encontrado en la información disponible papers, blogs, repositorios independientes ni demos adicionales.
