# AtomicChat/Qwen4-35B-A3B-Uncensored-Abliterated-GSQ-RCO-Strata

## Resumen

Qwen4-35B-A3B-Uncensored-Abliterated-GSQ-RCO-Strata es una cuantización en formato Strata del modelo Qwen4-35B-A3B en su variante "Uncensored" (v6), publicada por AtomicChat. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, según indica el nombre del repositorio. La variante "Uncensored" implica que se ha eliminado o reducido el filtrado de seguridad del modelo base, y "Abliterated" hace referencia a la técnica de ablación de rechazos aplicada por el autor.

La ficha del modelo destaca que los 24 builds S8_K incluyen un LoRA de reparación (Repair LoRA), de modo que solo se necesita un archivo de modelo principal, una tabla PLE compartida y el tokenizador. El repositorio incluye cuantizaciones en el formato propietario Strata (extensión `.strata`), orientado al motor Strata 0.2.29, y no en GGUF estándar; para llama.cpp el autor remite a los GGUFs GSQ-RCO con LoRA de reparación separado.

El modelo es relevante para desarrolladores que quieran ejecutar un MoE grande en local con cuantizaciones agresivas (desde IQ1_S de 36,02 GB hasta Q5_K_M) y un motor específico, con resultados de precisión medidos frente al modelo sin cuantizar. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; detalles internos no disponibles |
| Parametros totales | 35.000 millones (según nombre del repositorio; no verificado) |
| Parametros activos | 3.000 millones (según nombre del repositorio; no verificado) |
| Longitud de contexto | no disponible (en evaluación se usaron 8.192 tokens de contexto) |
| Tipos de cuantizacion | IQ1_S, IQ2_XXS, IQ2_XS, IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S, IQ4_XS, Q4_K_M, Q5_K_M; variantes GSQ y RCO |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Strata (`.strata`); GGUFs GSQ-RCO disponibles en el repositorio base |
| Tamano del repo | 877,1 GB |
| Modelo base | AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF |
| Descargas / likes | 32.523 / 116 |
| Fecha de creacion | 2026-12-11 |
| Fecha de actualizacion | 2026-12-14 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y 3.000 millones activos por token, según la nomenclatura del repositorio. No se dispone de información detallada sobre el número de expertos, la dimensión de las capas, la función de enrutamiento ni la arquitectura exacta del transformer subyacente. Tampoco se especifican los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) del modelo base Qwen4.

La variante "Uncensored-Abliterated" indica que el autor ha aplicado técnicas de ablación para eliminar comportamientos de rechazo, y la variante "v6" incorpora un LoRA de reparación (Repair LoRA) fusionado en cada build S8_K. La cuantización se ha realizado con el formato Strata y los métodos GSQ y RCO, con métricas de fidelidad frente al modelo sin cuantizar (acuerdo top-1 y divergencia KL) medidas sobre 42.987 tokens de validación. El modelo requiere una tabla PLE (Positional/Layer Embedding) compartida y un tokenizador separado en el repositorio hermano.

## Capacidades

- Generación de texto en modo conversacional y de razonamiento (se evaluó con "high reasoning effort").
- Razonamiento matemático avanzado: MATH-500 con 96/100 en la variante Q5_K_M-RCO.
- Razonamiento de sentido común y multietapa: BBH con 58/60.
- Conocimiento general: MMLU-Pro con 115/140.
- Modo de razonamiento explícito ("high reasoning effort") configurable en el motor Strata.
- Soporte de decodificación multi-token (MTP), aunque desactivada en las pruebas publicadas.
- Capacidades "uncensored": el modelo no aplica filtros de rechazo en las respuestas, lo que permite contenido que los modelos alineados rechazarían.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de visión o audio: no disponibles.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Razonamiento matemático y científico en local: el modelo obtiene 96/100 en MATH-500 en la variante Q5_K_M-RCO, por lo que es adecuado para resolver problemas de matemáticas de nivel avanzado en entornos sin conexión, con una GPU de 80 GB.
- Investigación sobre seguridad y alineación: la variante "Uncensored-Abliterated" permite estudiar el comportamiento de modelos sin filtros de rechazo, comparando respuestas frente a versiones alineadas en tareas de red-teaming y evaluación de riesgos.
- Evaluación de cuantizaciones: el repositorio publica métricas de acuerdo top-1 y KL frente al modelo sin cuantizar para 10 niveles de cuantización, lo que lo convierte en un banco de pruebas para investigar el impacto de la cuantización agresiva en modelos MoE.
- Generación de texto creativo sin restricciones: para aplicaciones de ficción, guiones o contenido editorial donde los filtros de seguridad de modelos comerciales resultan limitantes.
- Procesamiento de documentos largos: con 8.192 tokens de contexto en las pruebas publicadas, es adecuado para resumir o analizar documentos técnicos de longitud media en un único paso.
- Desarrollo y depuración de motores de inferencia: al ser un formato Strata específico, sirve para validar el motor Strata 0.2.29 y comparar variantes GSQ frente a RCO en términos de fidelidad y rendimiento.
- Despliegue en estaciones de trabajo con GPU de gran memoria: con builds desde 36,02 GB, puede ejecutarse en una H100 o A100 de 80 GB para tareas de razonamiento de alta precisión sin depender de la nube.

## Benchmarks y rendimiento

Resultados publicados por el autor en Strata 0.2.29 sobre una NVIDIA H100 SXM 80 GB, con 8.192 tokens de contexto, una petición a la vez, MTP desactivado, high reasoning effort, temperatura 0,7, top-k 20, top-p 0,9 y semilla 42, sobre 300 preguntas:

| Variante v6 con Repair | MMLU-Pro | MATH-500 | BBH | Total | Limite alcanzado |
|---|---:|---:|---:|---:|---:|
| Q5_K_M-RCO | 115/140 | 96/100 | 58/60 | 269/300 (89,7%) | 3 |
| Q5_K_M-GSQ | 114/140 | 95/100 | 58/60 | 267/300 (89,0%) | 4 |

Fidelidad de las cuantizaciones frente al modelo sin cuantizar (42.987 tokens de validación):

| Cuantizacion | Acuerdo top-1 | KL media |
|---|---:|---:|
| IQ1_S-GSQ / IQ1_S-RCO | 86,07% / 86,06% | 0,11498 / 0,11501 |
| IQ2_XXS-GSQ / IQ2_XXS-RCO | 92,03% / 92,02% | 0,04470 / 0,04470 |
| IQ2_XS-GSQ / IQ2_XS-RCO | 93,00% / 92,94% | 0,03774 / 0,03774 |
| IQ2_S-GSQ / IQ2_S-RCO | 92,19% / 92,23% | 0,04444 / 0,04439 |

No se han publicado resultados de benchmarks para las variantes IQ3_XXS, IQ3_S, IQ4_XS y Q4_K_M en la información disponible.

## Requisitos de hardware

- VRAM estimada: los builds IQ1_S, IQ2_XXS, IQ2_XS y IQ2_S ocupan 36,02 GB cada uno en disco; el resto de cuantizaciones (hasta Q5_K_M) no tienen tamaño publicado. Un modelo de 35B en Q5_K_M suele requerir del orden de 24-25 GB de pesos, pero el dato no está confirmado en la información disponible.
- GPU recomendadas: NVIDIA H100 SXM 80 GB y H100 PCIe (usadas por el autor en las pruebas). Para los builds de 36 GB, una GPU de 40 GB o superior es necesaria para cargar el modelo completo en memoria.
- GPU de consumo: no disponible; los builds de 36 GB no caben en GPUs de consumo típicas (24 GB o menos) sin offloading a RAM.
- Opciones de despliegue: motor Strata 0.2.29 (Control 0.1.78, CUDA engine 0.1.79) con driver 580.105.08. Para llama.cpp, el autor remite a los GGUFs GSQ-RCO con LoRA de reparación separado. Para Blackwell, existen builds Basalt.
- Latencia y throughput: no disponibles. Las pruebas se realizaron con una petición a la vez y MTP desactivado, sin reportar tokens por segundo.
- Nota de compatibilidad: Atomic Chat Desktop 2.6.11 en Linux rechazó el layout de archivos durante un intento de carga de IQ3_S-GSQ.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Abliterated-GSQ-RCO-Strata | 35B totales / 3B activos (MoE) | no disponible | 89,7% en 300 preguntas (Q5_K_M-RCO) | Apache 2.0 | Hugging Face, formato Strata |
| Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF | 35B totales / 3B activos (MoE) | no disponible | no disponible | Apache 2.0 | Hugging Face, formato GGUF |
| Qwen4-35B-A3B-Uncensored-Basalt | 35B totales / 3B activos (MoE) | no disponible | no disponible | Apache 2.0 | Hugging Face, builds para Blackwell |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento entre ellos.

## Limitaciones y advertencias

- La variante "Uncensored-Abliterated" elimina los filtros de rechazo del modelo base, lo que implica un riesgo elevado de generar contenido dañino, ilegal o éticamente problemático; no es adecuada para aplicaciones de cara al público sin moderación externa.
- Riesgo de alucinación no cuantificado; no se han publicado evaluaciones de fidelidad factual.
- La longitud de contexto real del modelo no está documentada; las pruebas se limitaron a 8.192 tokens.
- Los idiomas soportados no están documentados; el rendimiento multilingüe es desconocido.
- El formato Strata es propietario y requiere el motor Strata 0.2.29; no es compatible directamente con llama.cpp, vLLM, Ollama o TGI. Para esos motores debe usarse el repositorio GGUF base con LoRA de reparación separado.
- El layout de archivos (modelo principal, tabla PLE compartida y tokenizador) debe respetarse estrictamente; Atomic Chat Desktop 2.6.11 en Linux rechazó la carga de IQ3_S-GSQ.
- El tamaño del repositorio (877,1 GB) implica un coste de almacenamiento considerable para descargar todas las variantes.
- Los resultados de benchmarks provienen de una única ejecución del autor y no establecen una mejora de calidad por la conversión a Strata; el propio autor lo advierte.
- El recuento de parámetros del repositorio está marcado como no verificado; no deben inferirse tamaños de pesos ni requisitos de VRAM a partir de él.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de seguridad traslada al desplegador toda la responsabilidad legal y ética sobre el contenido generado.

## Enlaces

- Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Abliterated-GSQ-RCO-Strata
- Modelo base GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Repositorio Strata GSQ-RCO (tabla PLE y tokenizador): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Strata-GSQ-RCO
- Builds Basalt para Blackwell: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Basalt
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Discord: https://discord.gg/8wGSsvmg4V
- GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- X: https://x.com/atomic_chat_hq
