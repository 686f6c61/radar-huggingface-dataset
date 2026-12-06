# enver/rootformers_stage_v15.2

## Resumen

Rootformer Stage 15.2 (denominado por el autor *Bāb al-Naẓm wa-Ḥidhāʾ al-Alfāẓ*) es un modelo de traducción y análisis morfosintáctico árabe-inglés publicado por el usuario enver en Hugging Face. Se presenta como un motor especializado en árabe clásico y académico, fundamentado explícitamente en la teoría morfológica no concatenativa de al-Khalīl ibn Aḥmad al-Farāhīdī, en el sistema de rección sintáctica (*ʿAmal*) de 16 estados de Sībawayh y en la teoría de *al-Naẓm* de ʿAbd al-Qāhir al-Jurjānī. El modelo se distribuye como un paquete de despliegue autónomo con interfaz web, API REST, CLI y SDK de Python.

Según la model card, el modelo parte de Qwen3.8-27B (64 capas) y aplica una arquitectura asimétrica: durante el prefill en árabe ejecuta las 64 capas completas, mientras que en la decodificación en inglés elimina entre 4 y 12 bloques de atención lineal superiores y los sustituye por adaptadores residuales de rango 64 condicionados por un resumen semántico en caché. Incorpora además un vocabulario BPE "sin BPE" para el análisis morfológico árabe, con una tabla de consulta Farāhīdī de 329.695 entradas.

El modelo tiene 1.720.574.976 parámetros según los pesos safetensors del repositorio, aunque la model card describe un pipeline sobre Qwen3.8-27B de 64 capas, lo que genera una discrepancia entre el tamaño declarado en los ficheros y la arquitectura descrita. El repositorio ocupa 32,3 GB y la licencia es Apache 2.0. Es relevante para investigadores en procesamiento de árabe clásico, traducción académica y morfología computacional, aunque la documentación mezcla afirmaciones técnicas con terminología teológica que conviene tratar con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas GatedDeltaNet (atención lineal) y atención completa; prefill asimétrico de 64 capas y decodificación con eliminación de bloques (K=4/8/12) |
| Parametros totales | 1.720.574.976 (según safetensors); la model card describe un pipeline sobre Qwen3.8-27B de 64 capas |
| Parametros activos | No disponible (no se declara como MoE; menciona un "6-Pillar GSCA MoE" sin especificar parámetros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits NF4 (usado en los benchmarks del autor); no se detallan otros formatos |
| Idiomas soportados | Árabe (clásico y estándar moderno) e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

La model card describe una arquitectura híbrida basada en Qwen3.8-27B con capas GatedDeltaNet (atención lineal con decodificación especulativa) y atención completa. La innovación principal es un esquema asimétrico: en la fase de prefill (secuencias de más de 16 tokens) se ejecutan las 64 capas completas junto con un "puente de maestría de libros" de 12 ranuras (escala 0,65), un MoE de 6 pilares y anáfora *Sabk*, generando un estado semántico en caché. En la fase de decodificación (secuencias de 16 tokens o menos) se eliden K bloques de atención lineal superiores (4, 8 o 12) y se sustituyen por adaptadores residuales de rango 64 (120 MB en total a lo largo de 24 capas) condicionados por un resumen semántico extraído de las capas 31 y 47. También incluye una cabeza de lenguaje (*SibawayhSlicedLMHead*) que elimina 99.429 tokens CJK no usados y conserva 148.891 tokens, y un kernel Triton nativo `causal_conv1d` para las capas GatedDeltaNet.

En el plano morfológico, el modelo implementa una factorización no concatenativa que descompone palabras árabes en raíces trilíteras y cuadrilíteras (10.899), plantillas morfológicas (160), proclíticos y enclíticos, mediante una tabla de consulta Farāhīdī de 329.695 entradas con latencia O(1) y un mecanismo algorítmico de reserva. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. Las afirmaciones sobre precisión (100% en desambiguación de participios, voz pasiva y anáfora) proceden únicamente de la model card y no se acompañan de conjuntos de evaluación independientes.

## Capacidades

- Traducción árabe-inglés de textos académicos y clásicos, con preservación de anclas parentéticas en escritura árabe original.
- Análisis morfológico no concatenativo: descomposición en raíces, plantillas (*awzān*), proclíticos y enclíticos.
- Desambiguación de participios activos y pasivos en árabe no vocalizado (por ejemplo, *muḥdith* frente a *muḥdath*).
- Seguimiento de rección sintáctica en 16 estados sibawayhianos (ibtidāʾ, khabar, fāʿil, mafʿūl bihi, nāʾib al-fāʿil, iḍāfah, ʿaṭf) y detección de voz pasiva.
- Distinción entre árabe clásico (kalām, uṣūl al-fiqh, fiqh mālikí, taṣawwuf, manṭiq, balāghah) y árabe estándar moderno, con control de deriva polisémica.
- Resolución de anáfora pronominal (*Sabk*) a través de cadenas multi-cláusula.
- Decodificación especulativa con modos de fidelidad configurable (K=4, K=8, K=12).
- Despliegue como servidor autónomo con interfaz web, API REST JSON, CLI y SDK de Python.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Traducción académica de textos de kalām y uṣūl al-fiqh: el modelo está diseñado para preservar terminología técnica clásica y evitar la deriva hacia el árabe estándar moderno, lo que lo hace adecuado para traducir tratados teológicos y jurídicos donde la polisemia es crítica.
- Análisis morfológico de corpus árabes no vocalizados: la factorización en raíces y plantillas con tabla de consulta O(1) permite procesar grandes volúmenes de texto para lexicografía o indexación morfológica.
- Desambiguación de homógrafos en edición crítica: la distinción entre participios activos y pasivos en palabras como `محدث` o `مرجح` resulta útil para anotar manuscritos y ediciones filológicas.
- Investigación en lingüística computacional del árabe: el modelo implementa formalmente la teoría de rección de Sībawayh y la de *al-Naẓm*, lo que permite experimentar con gramáticas formales y compararlas con analizadores estadísticos.
- Enseñanza asistida de árabe clásico: la API REST y la interfaz web permiten integrar el modelo en plataformas educativas que expliquen la estructura morfológica y sintáctica de una frase.
- Servicio de traducción especializada con despliegue propio: el paquete incluye scripts de instalación y servidor autónomo, de modo que una institución puede alojarlo en su propia infraestructura GPU sin depender de servicios externos.
- Procesamiento de anáfora en documentos largos: el seguimiento de pronombres enclíticos a través de cláusulas facilita la resolución de referencias en textos jurídicos y filosóficos extensos.

## Benchmarks y rendimiento

Los datos siguientes proceden exclusivamente de la model card del autor, medidos con Qwen3.8-27B en 4 bits NF4 sobre una NVIDIA A40. No se han verificado de forma independiente.

| Modo de decodificacion | Profundidad activa | Velocidad media (tok/s) | Velocidad pico (tok/s) | Tiempo total (10 pasajes) | Aceleracion | chrF++ clasico | BLEU clasico | chrF++ MSA-12 |
|---|---|---|---|---|---|---|---|---|
| Autoregresivo puro (K=0) | 64L / 64L | 11,03 | 11,24 | 124,03 s | 1,00x | 60,102 | 32,52 | 92,090 |
| Ultra-fidelidad (K=4) | 64L prefill / 60L decode | 28,82 | 52,87 | 50,02 s | 2,48x | 60,599 | 33,67 | 92,090 |
| Equilibrado por defecto (K=8) | 64L prefill / 56L decode | 30,36 | 38,61 | 43,77 s | 2,83x | 59,734 | 32,86 | 92,090 |
| Turbo (K=12) | 64L prefill / 52L decode | 34,57 | 49,50 | 37,32 s | 3,32x | 58,822 | 33,39 | 92,090 |

No se han publicado resultados de benchmarks independientes (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El autor indica que la eliminación de tokens CJK ahorra 1,95 GB de VRAM y que los adaptadores residuales ocupan 120 MB, pero no se da una cifra total.
- GPU utilizada en los benchmarks: NVIDIA A40 (48 GB) con cuantización 4 bits NF4.
- GPU recomendadas: A40, A100 o H100 para el pipeline completo descrito; no se confirma que quepa en GPU de consumo.
- Cabe en GPU de consumo: no disponible; el repositorio ocupa 32,3 GB y la arquitectura descrita de 64 capas sugiere requisitos elevados.
- Opciones de despliegue: servidor autónomo incluido (`install.sh` y `run_standalone_server.sh`), API REST JSON, CLI, SDK de Python, transformers y text-generation-inference (según los tags). No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: entre 11,03 y 34,57 tok/s de media según el modo de decodificación, y entre 37,32 y 124,03 s para 10 pasajes de referencia en una A40.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rootformer Stage 15.2 | 1.720.574.976 (safetensors) | No disponible | Traducción y morfología árabe clásico-inglés | Apache 2.0 | Hugging Face |
| Qwen3-1.7B (modelo base declarado) | 1.700 millones aprox. | No disponible en esta ficha | LLM generalista multilingüe | Apache 2.0 | Hugging Face |
| Qwen3.8-27B (modelo base declarado) | 27.000 millones aprox. | No disponible en esta ficha | LLM generalista multilingüe | No disponible en esta ficha | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos especializados en árabe clásico en la información proporcionada.

## Limitaciones y advertencias

- Existe una discrepancia entre los 1.720.574.976 parámetros de los pesos safetensors y la descripción de un pipeline sobre Qwen3.8-27B de 64 capas; conviene verificar el contenido real del repositorio antes de usarlo en producción.
- Las cifras de precisión (100% en desambiguación, voz pasiva y anáfora) proceden únicamente de la model card y no están respaldadas por evaluaciones independientes.
- La model card mezcla terminología técnica con conceptos teológicos y filosóficos; algunas afirmaciones sobre "maestría de libros" o "pilares" no se definen con precisión operativa.
- Riesgo de alucinación en la traducción de términos polisémicos clásicos, a pesar de la afirmación de 0,00% de deriva moderna.
- Idiomas limitados a árabe e inglés; no se declara soporte para otras lenguas.
- Longitud de contexto no especificada, lo que dificulta planificar su uso en documentos largos.
- No se detallan los datos de entrenamiento ni si hubo RLHF o DPO, lo que limita la evaluación de sesgos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento ni sobre la exactitud de las traducciones.
- El repositorio de 32,3 GB y la arquitectura descrita pueden requerir hardware de gama alta; no se confirma su viabilidad en GPU de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/enver/rootformers_stage_v15.2
- Modelo base declarado Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base declarado Qwen3.8-27B: no disponible (no se ha podido verificar la existencia de esta referencia)
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
