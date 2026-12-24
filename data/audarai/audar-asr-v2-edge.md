# audarai/Audar-ASR-V2-Edge

## Resumen

Audar-ASR-V2-Edge es un modelo de reconocimiento automático del habla (ASR) desarrollado por AudarAI, especializado en árabe hablado (árabe estándar moderno y dialectos regionales) con soporte adicional de inglés y de conversaciones con alternancia de código árabe-inglés. Su propuesta central es llevar una precisión competitiva en transcripción árabe a dispositivos locales: el checkpoint ocupa 1,73 GiB y está pensado para inferencia totalmente offline en Apple Silicon, con runtimes también para PyTorch CUDA.

El modelo se publica como un checkpoint compacto en formato safetensors bajo la librería MLX, orientado a despliegue en el borde (edge) y a escenarios con requisitos de privacidad o de recursos limitados. Según la model card, alcanza un WER medio del 17,60 % y un CER medio del 6,84 % sobre un conjunto de evaluación de 46 848 clips procedentes de seis benchmarks de ASR en árabe, lo que el autor presenta como una reducción relativa del 24,0 % frente a Audar-ASR-V1-Turbo.

Es relevante ahora por su combinación de tamaño reducido, cobertura dialectal (golfo, levantino, egipcio, norteafricano y otros), soporte de streaming en tiempo real y una evaluación clínica específica (10,15 % de WER en conversaciones clínicas de Emiratos Árabes Unidos). La licencia es propia (AudarAI Community License v1.0), no abierta estándar, lo que condiciona su uso comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de ASR; la model card no detalla la arquitectura interna) |
| Parametros totales | No disponible (checkpoint de 1,73 GiB; número de parámetros no publicado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card menciona "quantized" en las etiquetas, sin detallar esquemas) |
| Idiomas soportados | Árabe (estándar moderno y dialectos: golfo, levantino, egipcio, norteafricano, emiratí, saudí) e inglés; conversaciones con alternancia de código árabe-inglés |
| Licencia | AudarAI Community License v1.0 (licencia propia, "other") |
| Formato de pesos | Safetensors (librería MLX); runtimes nativos en C++20, Python MLX y PyTorch CUDA |

## Arquitectura y entrenamiento

La model card no publica la arquitectura interna del modelo (tipo de encoder, decoder, número de capas o parámetros). Lo que sí se documenta es que se trata de un modelo de reconocimiento automático del habla orientado a árabe dialectal, con checkpoint de 1,73 GiB, optimizado para inferencia en Apple Silicon mediante MLX sobre Metal y con soporte de streaming y baja latencia. También se mencionan runtimes nativos en C++20, Python MLX y PyTorch CUDA, lo que sugiere un diseño pensado para despliegue en el borde más que para servicio en la nube.

En cuanto a entrenamiento, no se detallan el número de tokens de audio, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO (no aplicables de forma habitual en ASR, pero no se confirma el procedimiento). La model card sí menciona evaluación reproducible con scripts, configuraciones de decodificación y resultados en formato legible por máquina, y reporta una mejora del 24,0 % de WER relativo frente a Audar-ASR-V1-Turbo. No se documentan innovaciones técnicas concretas como decodificación especulativa o atención lineal.

## Capacidades

- Transcripción de voz a texto en árabe estándar moderno y en múltiples dialectos (golfo, levantino, egipcio, norteafricano, emiratí, saudí, entre otros).
- Reconocimiento de inglés y de conversaciones con alternancia de código árabe-inglés.
- Inferencia totalmente offline y local, sin envío de audio a servicios externos.
- Streaming y transcripción en tiempo real con baja latencia.
- Reconocimiento clínico de voz en árabe (evaluado sobre conversaciones clínicas de Emiratos Árabes Unidos).
- Ejecución en Apple Silicon (MLX/Metal) y en NVIDIA CUDA mediante PyTorch.
- Evaluación reproducible con scripts y configuraciones de decodificación incluidas.
- No se documentan capacidades de visión, audio más allá de ASR, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripción de reuniones y notas de voz en dispositivo: el modelo puede ejecutarse localmente en un Mac con Apple Silicon, transcribiendo audio sin conexión y sin enviar datos a la nube, lo que encaja en entornos con requisitos de privacidad.
- Documentación clínica en la región del golfo: con un WER del 10,15 % en conversaciones clínicas de Emiratos Árabes Unidos, es adecuado para dictado y transcripción de consultas médicas en árabe, siempre con revisión humana posterior.
- Atención al cliente en árabe dialectal: la cobertura de dialectos (golfo, levantino, egipcio) permite transcribir llamadas o mensajes de voz de usuarios que hablan en su variedad local en lugar de árabe estándar.
- Subtitulado y transcripción de contenido multimedia: el soporte de streaming y la inferencia en tiempo real facilitan generar subtítulos en directo o transcripciones de vídeo en árabe e inglés.
- Aplicaciones móviles o de escritorio con dictado por voz: el checkpoint de 1,73 GiB y la ejecución offline permiten integrar dictado en árabe en aplicaciones locales sin depender de APIs externas.
- Análisis de llamadas y cumplimiento normativo: la transcripción local de grabaciones permite auditar conversaciones sin sacar el audio de la infraestructura propia.
- Investigación en ASR árabe: al incluir scripts de evaluación y configuraciones de decodificación, sirve como referencia reproducible para comparar modelos en benchmarks de árabe.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Conjunto de evaluación | Métrica | Valor |
|---|---|---|
| Open Universal Arabic ASR Benchmark (6 datasets, 46 848 clips) | WER medio (%) | 17,60 |
| Open Universal Arabic ASR Benchmark (6 datasets, 46 848 clips) | CER medio (%) | 6,84 |
| Open Universal Arabic ASR Benchmark (normalización no_ta_ya) | WER medio (%) | 16,09 |
| Casablanca - árabe emiratí (813 clips) | WER (%) | 16,31 |
| Casablanca - árabe emiratí (813 clips) | CER (%) | 5,08 |
| SADA - árabe saudí (6 188 clips) | WER (%) | 26,89 |
| SADA - árabe saudí (6 188 clips) | CER (%) | 12,23 |
| Open Clinical Conversations - árabe de EAU (10 clínicas) | WER clínico (%) | 10,15 |

La model card afirma además que el resultado medio de 17,60 % de WER supera el mejor resultado publicado en la instantánea del 9 de diciembre de 2026 del Open Universal Arabic ASR Leaderboard, y que supone una reducción relativa del 24,0 % de WER frente a Audar-ASR-V1-Turbo. No se han proporcionado resultados de benchmarks adicionales (por ejemplo, MMLU o HumanEval, no aplicables a un modelo ASR).

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 1,73 GiB, por lo que la inferencia cabe holgadamente en GPUs con 4 GB o más de memoria unificada o dedicada; no se publican cifras exactas de consumo en inferencia.
- GPU recomendadas: Apple Silicon (ruta nativa MLX/Metal) y NVIDIA CUDA mediante PyTorch; no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, dado el tamaño del checkpoint (1,73 GiB), aunque el autor destaca Apple Silicon como plataforma principal.
- Opciones de despliegue: runtime nativo en C++20, Python MLX y PyTorch CUDA; se mencionan etiquetas de sglang-omni y PyTorch. No se documenta soporte explícito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: hasta 10,5 veces tiempo real en pruebas de serving nativo en Apple Silicon, según la model card. No se publican cifras de latencia absoluta.

## Comparativa con modelos similares

| Modelo | Desarrollador | Tamaño | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Audar-ASR-V2-Edge | AudarAI | 1,73 GiB | Árabe (dialectos) e inglés | AudarAI Community License v1.0 | WER medio 17,60 % en el benchmark de 6 datasets |
| Audar-ASR-V1-Turbo | AudarAI | No disponible | Árabe e inglés | No disponible | Referencia interna del autor; V2-Edge reporta 24,0 % menos WER relativo |
| Otros modelos ASR árabes del leaderboard | No disponible | No disponible | Árabe | No disponible | La model card cita el Open Universal Arabic ASR Leaderboard sin nombrar modelos concretos |

No se dispone en la información proporcionada de datos detallados de modelos comparables de terceros (tamaño, contexto, licencia o rendimiento) para establecer una comparativa cuantitativa adicional.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados; no hay evaluación independiente publicada en la información disponible.
- El WER en árabe saudí (26,89 %) es notablemente superior al de árabe emiratí (16,31 %), lo que indica variabilidad de rendimiento entre dialectos.
- No se documenta el comportamiento del modelo en idiomas distintos del árabe y el inglés.
- Riesgo de alucinación y errores de transcripción en audio ruidoso, con acentos poco representados o con alternancia de código compleja; no se publican tasas de error específicas para esos casos.
- La licencia es propia (AudarAI Community License v1.0) y no una licencia abierta estándar; es necesario revisar sus términos antes de cualquier uso comercial.
- El soporte nativo principal es Apple Silicon; el despliegue en CUDA existe vía PyTorch, pero no se detalla su rendimiento comparativo.
- No se publican detalles de arquitectura, número de parámetros ni datos de entrenamiento, lo que limita la reproducibilidad del entrenamiento.
- La evaluación clínica se realizó con segmentación de referencia, por lo que el rendimiento en producción con segmentación automática puede diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/audarai/Audar-ASR-V2-Edge
- Organización AudarAI en Hugging Face: https://huggingface.co/audarai
- Sitio web de AudarAI: https://www.audarai.com/
- Licencia AudarAI Community License v1.0: https://www.audarai.com/license/audarai-community-license-v1.0
