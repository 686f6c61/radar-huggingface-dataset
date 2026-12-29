# ggufvault/gemma-4-26B-A4B-it-assistant-GGUF

## Resumen

`ggufvault/gemma-4-26B-A4B-it-assistant-GGUF` es una colección de cuantizaciones GGUF estáticas (K-Quants) del modelo base `google/gemma-4-26B-A4B-it-assistant`, publicada por el usuario ggufvault el 29 de diciembre de 2026. El objetivo es permitir la ejecución local del modelo en entornos con recursos limitados mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin necesidad de infraestructura de GPU de datacenter.

El nombre del repositorio y las etiquetas de la model card lo presentan como la variante MoE "26B-A4B" (26.000 millones de parámetros totales con 4.000 millones activos) del asistente Gemma 4, con modalidad any-to-any. Sin embargo, los metadatos del Hub indican `419.711.492` parámetros de pesos completos (~420M) y un tamaño de repositorio de 0,8 GB, lo que coincide con el badge "Params 420M" de la propia tarjeta. Esta discrepancia entre la nomenclatura del modelo base y los metadatos reales del repositorio debe tenerse en cuenta al planificar el despliegue.

La relevancia actual reside en que los pesos GGUF Q4_K_M y Q5_K_M permiten probar localmente un asistente multimodal e instruccional con una huella de memoria mínima estimada de unos 1,0 GB, lo que lo hace apto para portátiles y equipos de escritorio sin GPU dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma4AssistantForCausalLM (`gemma4_assistant`), familia Gemma 4 Assistant |
| Parámetros totales | 419.711.492 según metadatos del Hub (~420M); el nombre del modelo base referencia 26B-A4B |
| Parámetros activos | no disponible (el nombre "A4B" sugiere 4B activos, sin confirmación en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF K-Quants estáticas: Q5_K_M y Q4_K_M (IQ4_NL, IQ4_XS, IQ3_M disponibles en el repo hermano `-i1-GGUF`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `Gemma4AssistantForCausalLM` con identificador de arquitectura `gemma4_assistant`, derivada del modelo base `google/gemma-4-26B-A4B-it-assistant`. La modalidad declarada en las etiquetas es any-to-any y la tabla de benchmarks copiada del modelo base incluye métricas de visión, audio y contexto largo, lo que apunta a un modelo multimodal. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF, DPO o etapas de razonamiento con etiquetas think, ni innovaciones técnicas de atención o decodificación.

Se trata de una conversión de cuantización estática realizada con llama.cpp sobre los pesos del modelo base, sin reentrenamiento adicional. La model card documenta el formato de prompt Gemma 4 Turn Format con tokens de parada `<turn|>` y `<eos>`, y unos valores por defecto de generación de `temperature=1.0`, `top_p=0.95` y `top_k=64`.

## Capacidades

- Generación de texto e instrucciones conversacionales multivuelta con el formato de turnos de Gemma 4.
- Razonamiento matemático y de resolución de problemas, según las métricas de AIME 2026 y BigBench Extra Hard reportadas para el modelo base.
- Generación de código y competitivo, con métricas heredadas de LiveCodeBench v6 y Codeforces.
- Capacidad multimodal any-to-any según las etiquetas del repositorio (texto, visión y audio en el modelo base).
- Contexto largo, con métricas de MRCR v2 a 128k reportadas para el modelo base.
- Capacidad de razonamiento con etiquetas think en el modelo base, aunque la model card no detalla la configuración concreta.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede exponerse mediante el servidor OpenAI de llama.cpp.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información proporcionada.

## Casos de uso

- Asistente local de escritorio: ejecución en Ollama o LM Studio con Q4_K_M (0,39 GB) para integrar un asistente conversacional en un portátil sin GPU dedicada, usando unos 1,0 GB de RAM/VRAM mínimos.
- Prototipado de agentes en entornos de desarrollo: exposición del GGUF mediante el servidor OpenAI de llama.cpp para conectar herramientas de cliente y validar flujos de conversación antes de escalar al modelo base completo.
- Desarrollo de aplicaciones offline: despliegue en equipos industriales o entornos aislados sin conexión a internet, aprovechando el tamaño reducido de los pesos y las licencias Apache 2.0.
- Evaluación de cuantizaciones: comparativa directa entre Q5_K_M y Q4_K_M para elegir el equilibrio calidad/velocidad óptimo en un pipeline concreto.
- Integración en aplicaciones web locales: uso con Open WebUI o Jan para habilitar una interfaz conversacional sobre el modelo sin infraestructura adicional.
- Investigación sobre modelos cuantizados: punto de partida para estudios de degradación de calidad entre cuantizaciones estáticas y las variantes IQ del repositorio hermano.
- Despliegue en edge computing: modelos con huella inferior a 1 GB son candidatos para Kubernetes ligeros o contenedores con restricciones estrictas de memoria.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base `google/gemma-4-26B-A4B-it-assistant` antes de la cuantización, copiados en la model card:

| Benchmark | Gemma 4 26B A4B | Gemma 4 31B | Gemma 4 12B Unified | Gemma 3 27B (no think) |
|---|---|---|---|---|
| MMLU Pro | 82,6% | 85,2% | 77,2% | 67,6% |
| AIME 2026 no tools | 88,3% | 89,2% | 77,5% | 20,8% |
| LiveCodeBench v6 | 77,1% | 80,0% | 72,0% | 29,1% |
| Codeforces ELO | 1718 | 2150 | 1659 | 110 |
| GPQA Diamond | 82,3% | 84,3% | 78,8% | 42,4% |
| Tau2 (media de 3) | 68,2% | 76,9% | 69,0% | 16,2% |
| HLE no tools | 8,7% | 19,5% | 5,2% | no disponible |
| HLE with search | 17,2% | 26,5% | no disponible | no disponible |
| BigBench Extra Hard | 64,8% | 74,4% | 53,0% | 19,3% |
| MMMLU | 86,3% | 88,4% | 83,4% | 70,7% |
| MMMU Pro (visión) | 73,8% | 76,9% | 69,1% | 49,7% |
| MATH-Vision | 82,4% | 85,6% | 79,7% | 46,0% |
| MedXPertQA MM | 58,1% | 61,3% | 48,7% | no disponible |
| MRCR v2 8 needle 128k | 44,1% | 66,4% | 43,4% | 13,5% |

No se han publicado en la información disponible benchmarks medidos sobre los ficheros GGUF cuantizados de este repositorio.

## Requisitos de hardware

- VRAM/RAM estimada: unos 1,0 GB mínimos para ambos ficheros según la tabla de la model card (Q4_K_M 0,39 GB, Q5_K_M 0,41 GB).
- GPU recomendadas: cualquier GPU consumer con al menos 1 GB de VRAM libre, incluidas RTX 4000 y superiores o iGPU con memoria compartida; no es un modelo que requiera A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier tarjeta moderna; también en CPU por su tamaño reducido.
- Opciones de despliegue: llama.cpp (`llama serve`), Ollama, LM Studio, Jan y Open WebUI; la model card incluye ejemplos de `llama serve -hf` y `ollama run hf.co/...`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Nota: dadas las discrepancias de parámetros (~420M frente a la nomenclatura 26B-A4B), conviene verificar el comportamiento real del modelo antes de fijar expectativas de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `ggufvault/gemma-4-26B-A4B-it-assistant-GGUF` (Q4_K_M) | ~420M según Hub | no disponible | Apache 2.0 | GGUF llama.cpp/Ollama/LM Studio |
| `gemma-4-26B-A4B-it-assistant-i1-GGUF` (mismo autor) | ~420M según Hub | no disponible | Apache 2.0 | GGUF con cuantización IQ |
| `google/gemma-4-26B-A4B-it-assistant` (modelo base) | 26B-A4B (nombre) | no disponible | Apache 2.0 | Transformers/weights originales |
| `google/gemma-4-12B-Unified` | 12B (nombre) | no disponible | Apache 2.0 | Transformers/weights originales |

La comparativa se limita a los elementos referenciados en la información disponible; no se han encontrado modelos externos comparables documentados.

## Limitaciones y advertencias

- Discrepancia de metadatos: el nombre del modelo base referencia 26B-A4B (26B totales, 4B activos) mientras que los metadatos del Hub y los badges del repositorio indican ~420M parámetros; es imprescindible validar el tamaño real antes de usarlo en producción.
- No se documentan sesgos, tasas de alucinación ni limitaciones de idioma específicas.
- La longitud de contexto no se especifica en la información del repositorio, aunque el modelo base reporta métricas a 128k; conviene confirmar el contexto efectivo del GGUF.
- La cuantización Q4_K_M introduce pérdida de precisión frente a los pesos originales; los benchmarks reportados corresponden al modelo base sin cuantizar.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene revisar la licencia del modelo base de Google por si impone condiciones adicionales.
- La model card no documenta soporte de tool calling, agentes o función de visión/audio en el GGUF; la compatibilidad multimodal debe verificarse en tiempo de ejecución.
- Los ficheros IQ (IQ4_NL, IQ4_XS, IQ3_M) están en un repositorio separado y no se ofrecen en este.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación comunitaria de su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/gemma-4-26B-A4B-it-assistant-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Repositorio de cuantizaciones IQ: https://huggingface.co/ggufvault/gemma-4-26B-A4B-it-assistant-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Descarga directa Q4_K_M: https://huggingface.co/ggufvault/gemma-4-26B-A4B-it-assistant-GGUF/resolve/main/gemma-4-26B-A4B-it-assistant-Q4_K_M.gguf
- Descarga directa Q5_K_M: https://huggingface.co/ggufvault/gemma-4-26B-A4B-it-assistant-GGUF/resolve/main/gemma-4-26B-A4B-it-assistant-Q5_K_M.gguf
