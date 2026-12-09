# enver/rootformers_stage_v15.2

## Resumen

Rootformer Stage 15.2 (`rootformers_stage_v15.2`) es un motor de traducción árabe-inglés y de análisis morfosintáctico desarrollado por el usuario enver. Se presenta como un paquete de despliegue autónomo orientado a la traducción académica de árabe clásico, fundamentado en la teoría morfológica no concatenativa de al-Khalīl ibn Aḥmad al-Farāhīdī, el sistema de rección sintáctica de 16 estados de Sībawayh y la teoría de *al-Naẓm* de ʿAbd al-Qāhir al-Jurjānī. La relevancia del proyecto radica en su enfoque: prescinde del tokenizador BPE para el árabe y factoriza morfológicamente las palabras en raíz, plantilla, proclíticos y enclíticos.

El modelo se construye sobre Qwen3-1.7B como base declarada, con 1.720.574.976 parámetros reales según los pesos en safetensors, aunque la model card menciona también Qwen3.8-27B como modelo base y describe un esquema asimétrico de 64 capas para el *prefill* en árabe y decodificación especulativa en inglés. Incorpora capas `GatedDeltaNet`, un adaptador residual de rango 64 (`HidhaAlAlfazResidualAdapter`) y una cabeza de lenguaje recortada (`SibawayhSlicedLMHead`) que elimina 99.429 tokens CJK no utilizados.

La propuesta técnica incluye decodificación especulativa con elisión de bloques de atención lineal (`K` entre 4 y 12), un puente de "maestría de libros" de 12 ranuras, un MoE de 6 pilares y seguimiento de anáfora pronominal. El repositorio ocupa 32,3 GB y se distribuye bajo licencia Apache 2.0, con soporte declarado para árabe e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas `GatedDeltaNet` (atención lineal) y atención completa; prefill asimétrico de 64 capas y decodificación con elisión de bloques |
| Parámetros totales | 1.720.574.976 (según safetensors); la model card referencia Qwen3.8-27B como base del pipeline de 64 capas |
| Parámetros activos | no disponible (se menciona un MoE de 6 pilares, sin cifra de parámetros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit NF4 (usada en los benchmarks publicados); el resto no disponible |
| Idiomas soportados | árabe (clásico y estándar moderno) e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura combina capas de atención lineal `GatedDeltaNet` con atención completa en un esquema asimétrico. Durante el *prefill* en árabe (secuencias de más de 16 tokens) se ejecutan las 64 capas del modelo base Qwen3.8-27B junto con el puente de 12 ranuras (escala 0,65), el MoE de 6 pilares y el mecanismo de anáfora *Sabk*, de modo que la caché KV/recurrente almacena el estado semántico completo. Durante la decodificación en inglés (secuencias de 16 tokens o menos) se eliden entre 4 y 12 bloques superiores de atención lineal, sustituyéndolos por un adaptador residual de rango 64 de 120 MB distribuido en 24 capas, condicionado a un resumen semántico en caché de las capas 31 y 47.

El modelo incorpora una cabeza de lenguaje recortada que conserva 148.891 tokens de inglés y árabe con divergencia de logits declarada de 0,000000 y elimina 99.429 tokens CJK, con un ahorro de 1,95 GB de VRAM. Incluye además un kernel Triton nativo `causal_conv1d` para las capas `GatedDeltaNet` sin compilación de wheels en C++. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO; esa información no está disponible.

## Capacidades

- Traducción árabe-inglés de textos académicos clásicos, con anclas parentéticas en escritura árabe original.
- Factorización morfológica no concatenativa: descomposición de palabras en 10.899 raíces trilíteras y cuadrilíteras, 160 plantillas morfológicas, proclíticos y enclíticos, mediante una tabla de consulta de 329.695 entradas.
- Desambiguación de participio activo frente a pasivo en homógrafos no vocalizados (por ejemplo, `محدث` como *muḥdith* frente a *muḥdath*), con precisión declarada del 100 % en 25 de 25 casos.
- Seguimiento de rección sintáctica de 16 estados (Ibtidāʾ, Khabar, Fāʿil, Mafʿūl bihi, Nāʾib al-Fāʿil, Iḍāfah, ʿAṭf) y voz pasiva, con precisión declarada del 100 %.
- Separación de registros clásicos (Kalām, Uṣūl al-Fiqh, Fiqh mālikí, Taṣawwuf, Manṭiq, Balāghah) frente a árabe estándar moderno, con deriva polisémica declarada del 0,00 %.
- Resolución de anáfora pronominal entre cláusulas (*Sabk*) en cadenas de varias oraciones, con resultado declarado de 8 de 8.
- Decodificación especulativa con modos `--ultra-fidelity` (K=4), `--27b` (K=8) y `--turbo` (K=12).
- Interfaces de despliegue: interfaz web de escritorio y móvil, API REST JSON, CLI y SDK de Python.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Traducción académica de textos de Kalām y Uṣūl al-Fiqh: el modelo está entrenado para preservar terminología técnica clásica y evitar la deriva hacia acepciones modernas, lo que lo hace adecuado para traducir tratados teológicos y jurídicos con vocabulario polisémico.
- Análisis morfológico de corpus árabes: la factorización en raíz, plantilla y clíticos permite generar anotaciones morfológicas estructuradas para investigación lingüística o para construir léxicos derivados.
- Desambiguación de homógrafos en edición digital: la distinción entre participio activo y pasivo resulta útil en pipelines de vocalización y anotación de manuscritos no vocalizados.
- Publicación de ediciones bilingües: la API REST JSON y el SDK de Python permiten integrar la traducción en flujos editoriales que generen texto árabe con anclas parentéticas y su versión inglesa alineada.
- Investigación en lingüística computacional árabe: el enfoque libre de BPE y la tabla de consulta de raíces ofrecen una alternativa reproducible para experimentos de morfología no concatenativa.
- Despliegue en servidores sin GPU: el paquete incluye un script de instalación y un servidor autónomo que puede ejecutarse en CPU, adecuado para entornos de demostración o evaluación interna.
- Procesamiento de documentación jurídica islámica: el seguimiento de rección sintáctica y de anáfora pronominal facilita la resolución de referencias en textos legales de estructura compleja.

## Benchmarks y rendimiento

Resultados declarados en la model card con Qwen3.8-27B en 4-bit NF4 sobre NVIDIA A40, sobre 10 pasajes clásicos de referencia:

| Modo de decodificación | Profundidad activa | Velocidad media (tok/s) | Velocidad pico (tok/s) | Tiempo total | Aceleración | chrF++ clásico | BLEU clásico | chrF++ MSA-12 |
|---|---|---|---|---|---|---|---|---|
| Autoregresivo puro (K=0) | 64L / 64L | 11,03 | 11,24 | 124,03 s | 1,00x | 60,102 | 32,52 | 92,090 |
| Ultra-fidelidad (K=4) | 64L prefill / 60L decode | 28,82 | 52,87 | 50,02 s | 2,48x | 60,599 | 33,67 | 92,090 |
| Equilibrado por defecto (K=8) | 64L prefill / 56L decode | 30,36 | 38,61 | 43,77 s | 2,83x | 59,734 | 32,86 | 92,090 (BLEU 81,85) |
| Turbo (K=12) | 64L prefill / 52L decode | 34,57 | 49,50 | 37,32 s | 3,32x | 58,822 | 33,39 | 92,090 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; la model card indica un ahorro de 1,95 GB por el recorte de tokens CJK y un adaptador residual de 120 MB. Los benchmarks se ejecutaron en 4-bit NF4 sobre una NVIDIA A40 (48 GB).
- GPU recomendadas: NVIDIA A40 según los datos publicados; no se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: no se especifica si el modelo cabe en tarjetas de consumo; el tamaño del repositorio (32,3 GB) y la referencia a un modelo base de 27B sugieren requisitos elevados en precisión completa.
- Opciones de despliegue: paquete autónomo con `install.sh` y `run_standalone_server.sh`; servidor con interfaz web, API REST JSON, CLI y SDK de Python; compatible con text-generation-inference y endpoints según los tags. No se documenta soporte explícito de vLLM, llama.cpp u Ollama.
- Latencia y throughput: entre 11,03 y 34,57 tok/s de media según el modo de decodificación, con picos de hasta 52,87 tok/s en el modo de ultra-fidelidad, medidos en A40.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rootformer Stage 15.2 | 1,72B (base declarada Qwen3-1.7B; pipeline sobre Qwen3.8-27B) | no disponible | Traducción árabe-inglés y morfología no concatenativa sin BPE | Apache 2.0 | Hugging Face (114 descargas) |
| Qwen3-1.7B | 1,7B | no disponible en esta ficha | Modelo generalista multilingüe | Apache 2.0 | Hugging Face |
| Qwen3.8-27B | 27B | no disponible en esta ficha | Modelo generalista de mayor escala usado como base del pipeline | no disponible en esta ficha | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas especializadas en traducción árabe clásica en la información proporcionada.

## Limitaciones y advertencias

- La model card declara métricas de precisión del 100 % en varias tareas (participios, voz pasiva, anáfora) sin documentar el conjunto de evaluación ni el protocolo, por lo que deben tratarse con cautela.
- Existe una discrepancia entre los parámetros reales de safetensors (1,72B) y la referencia a Qwen3.8-27B como base del pipeline de 64 capas; conviene verificar qué pesos se cargan realmente en cada modo.
- No se documentan sesgos conocidos, volumen de entrenamiento ni composición del dataset, lo que dificulta evaluar riesgos de alucinación y cobertura lingüística.
- El soporte se limita a árabe e inglés; no hay evidencia de otras lenguas.
- El dominio está muy especializado en textos clásicos islámicos; el rendimiento fuera de ese registro (por ejemplo, árabe técnico contemporáneo o dialectal) no está documentado.
- El repositorio ocupa 32,3 GB y el despliegue completo requiere scripts propios; no se documenta compatibilidad con ecosistemas de inferencia estándar más allá de text-generation-inference.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad de las traducciones en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enver/rootformers_stage_v15.2
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
