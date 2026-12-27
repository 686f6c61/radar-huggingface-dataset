# HadrianLabs/Qwen4-35B-A3B-Single-GPU-Aether

## Resumen

Qwen4-35B-A3B-Single-GPU-Aether es una edición cuantizada del modelo Qwen/Qwen4-35B-A3B, publicada por Hadrian Labs, un laboratorio de IA con sede en Nueva Zelanda. Se trata de una arquitectura MoE (mixture of experts) multilingüe con capacidad de visión (pipeline image-text-to-text), empaquetada en el formato propietario `.aether` mediante el cuantizador STQ-PAIR1 v8 de Trellis, que asigna a cada experto su propia tasa de bits entre 2,50 y 4,00 bpw, con una media de 3,102 bpw.

La propuesta diferencial es la residencia completa en una única GPU Blackwell de 16 GB: el checkpoint ocupa 27,38 GiB (de ellos 11,78 GiB de expertos enrutados) frente a los 32,81 GiB de la versión cuantizada completa a 4 bits del mismo autor, con un 0,0 GiB de desbordamiento a RAM. Esto habilita grafos CUDA sin doorbell, decodificación especulativa DFlash2 con `--spec 12`, visión dinámica con 0 GiB de pesos de visión residentes en VRAM y contexto largo verificado de 134K tokens sobre una sola tarjeta. El modelo está orientado a desarrolladores que necesitan inferencia de un MoE de 35B en hardware de consumo (RTX 5060 Ti, 5070 Ti o 5080), y se publica bajo licencia Apache 2.0.

El interés inmediato radica en combinar un rendimiento competitivo con la versión completa a 4 bits del propio autor (superior o empatado en 7 de 8 benchmarks con razonamiento desactivado) con un requisito de hardware radicalmente menor y velocidades de decodificación de entre 128 y 291 tok/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con torre de visión embebida; formato `.aether` con cuantización Trellis STQ-PAIR1 v8 |
| Parametros totales | 35B (según el identificador del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (según el identificador del modelo base) |
| Longitud de contexto | Contexto largo verificado de 134.220 tokens (recall multi-needle 45/45); longitud máxima de entrenamiento no disponible |
| Tipos de cuantizacion | STQ-PAIR1 v8 con tasas mixtas por experto entre 2,50 y 4,00 bpw (media 3,102 bpw); el checkpoint ocupa 27,38 GiB |
| Idiomas soportados | en, zh, fr, de, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aether` (librería `aether-lib`); no disponible otros formatos (GGUF, safetensors) para esta versión |

## Arquitectura y entrenamiento

El modelo basa su arquitectura en Qwen4-35B-A3B, un transformer de tipo mixture of experts con 35B parámetros totales y 3B activos por token, al que Hadrian Labs añade una torre de visión en BF16 embebida en el checkpoint. La innovación técnica principal es el cuantizador STQ-PAIR1 v8 con codificación Trellis y decodificación exacta por Viterbi, diseñado para la arquitectura Blackwell (`sm_120`), que asigna de forma individual una tasa de bits entre 2,50 y 4,00 bpw a cada experto enrutado en lugar de aplicar una precisión uniforme. La versión completa a 4 bits del autor ocupa 32,81 GiB, mientras que esta edición reduce los expertos enrutados a 11,78 GiB para que el total de 27,38 GiB quepa en una GPU de 16 GB sin volcar expertos a la memoria del sistema.

No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni el uso de técnicas como RLHF o DPO. En el plano de la inferencia, la build integra mecanismos específicos: grafos CUDA sin doorbell, decodificación especulativa DFlash2 con parámetro `--spec 12`, visión dinámica con `--vision dynamic` (sin pesos de visión residentes permanentes en VRAM) y modo de razonamiento opcional con etiquetas think.

## Capacidades

- Generación de texto y razonamiento científico (GPQA Diamond 69,19% con razonamiento desactivado).
- Generación de código en Python con ejecución estricta: HumanEval 92,07%, HumanEval+ 87,20%, MBPP+ 77,78%.
- Razonamiento matemático (MATH-500 90,20% con equivalencia SymPy).
- Seguimiento de instrucciones con modo de razonamiento activado o desactivado (IFEval hasta 87,43% en métrica loose con razonamiento activado).
- Conocimiento y razonamiento general en 14 disciplinas (MMLU-Pro estratificado 83,14% con razonamiento activado).
- Capacidad multimodal de imagen a texto (pipeline `image-text-to-text`) con torre de visión dinámica.
- Soporte de JSON estructurado y tool calling: 92,50% en el benchmark de JSON & Tool-Calling.
- Contexto largo verificado hasta 134.220 tokens con 45/45 en recall multi-needle.
- Capacidades multilingües en inglés, chino, francés, alemán y japonés.
- Integración con el ecosistema `aether-lib` y despliegue optimizado para GPU Blackwell de 16 GB.

## Casos de uso

- Asistente de código en local: con HumanEval de 92,07% y 434,1 tok/s de mediana en HumanEval/HumanEval+ sobre una RTX 16 GB, el modelo es adecuado para autocompletado y generación de funciones en entornos de desarrollo sin conexión ni dependencia de servicios en la nube.
- Atención al cliente automatizada: el contexto verificado de 134.220 tokens permite mantener conversaciones multi-turno largas con historial extenso y documentación de referencia, gestionando varias sesiones simultáneas en una sola tarjeta.
- Procesamiento de documentos con imágenes: al combinar la torre de visión con el modo `--vision dynamic` (0 GiB de pesos de visión residentes), sirve para extracción de información de capturas, facturas escaneadas o diagramas técnicos sin penalizar la VRAM disponible para el modelo de lenguaje.
- Pipelines de agentes con tool calling: el 92,50% en JSON & Tool-Calling y la naturaleza MoE de 3B parámetros activos lo hacen viable para orquestación multi-paso con funciones externas en máquinas de 16 GB, manteniendo latencias de 187 a 291 tok/s.
- Revisión y generación de código en CI/CD: con pass@1 de 87,20% en HumanEval+ y 77,78% en MBPP+, puede integrarse en flujos de revisión automática de parches o generación de tests unitarios sobre hardware local del equipo de desarrollo.
- Razonamiento matemático y científico asistido: MATH-500 de 90,20% y GPQA Diamond de 69,19% habilitan uso como ayuda a estudiantes o analistas en problemas con derivación simbólica y preguntas de nivel posgrado, especialmente activando el modo de razonamiento.
- Resumen de documentos largos y búsqueda semántica: los 134K tokens de contexto permiten procesar informes extensos completos y responder preguntas sobre pasajes específicos, con recall verificado del 100% en la prueba multi-needle.
- Traducción y atención multilingüe: soporte de inglés, chino, francés, alemán y japonés en una misma build, adecuado para soporte de producto internacional en mercados europeos y asiáticos.

## Benchmarks y rendimiento

Datos declarados por el autor (model-index de la model card; métricas no verificadas de forma independiente):

| Benchmark | Métrica | Resultado |
|---|---|---|
| WikiText-2 Raw (test, ctx=512) | Perplexity | 7,6128 |
| GPQA Diamond | Accuracy pass@1, thinking=off | 69,19% |
| HumanEval | pass@1 estricto, thinking=off | 92,07% |
| HumanEval+ | pass@1 EvalPlus estricto, thinking=off | 87,20% |
| MBPP+ | pass@1 EvalPlus estricto, thinking=off | 77,78% |
| MATH-500 | Accuracy (equiv. SymPy), thinking=off | 90,20% |
| IFEval | Prompt-level strict, thinking=off | 79,67% |
| IFEval | Prompt-level loose, thinking=off | 84,66% |
| IFEval | Prompt-level strict, thinking=on | 83,36% |
| IFEval | Prompt-level loose, thinking=on | 87,43% |
| MMLU-Pro (estratificado n=700, 50/preg. × 14) | Accuracy, thinking=on | 83,14% |
| JSON & Tool-Calling | Accuracy | 92,50% |
| NIAH multi-needle (hasta 134.220 tokens) | Recall | 45/45 (100%) |

Comparaciones aportadas por el autor frente a otras precisiones de Qwen4-35B-A3B:

| Modelo | MATH-500 |
|---|---|
| Qwen4-35B-A3B-Single-GPU-Aether | 90,20% |
| Qwen4-35B-A3B-Aether (4 bits completo) | 90,40% |
| NVFP4 estándar a 4 bits | 88,60% |
| GGUF Compact-IQ4 | 89,40% |

Rendimiento de decodificación medido por el autor en una única RTX 5060 Ti 16 GB con 0,0 GiB de desbordamiento y 0 errores en 3.241 peticiones de evaluación: 187,3 tok/s en conversación, 250,1 tok/s en código, 291,2 tok/s en JSON estructurado, 128,6 tok/s en prosa y 434,1 tok/s de mediana en HumanEval/HumanEval+. Con razonamiento activado, MMLU-Pro estratificado alcanzó 83,14% (582/700, intervalo de confianza del 95% [80,2%, 85,7%]) a 210,6 tok/s de mediana.

## Requisitos de hardware

- VRAM estimada: 27,38 GiB totales del checkpoint (11,78 GiB de expertos enrutados), con 0,0 GiB de expertos derramados a RAM en el diseño de destino.
- GPU recomendadas: una única Blackwell de 16 GB: RTX 5060 Ti, RTX 5070 Ti o RTX 5080. La build está compilada para `sm_120`.
- Verificación de residencia: el autor declara 100% en VRAM con 0% de spill sobre RTX 5060 Ti 16 GB; la inclusión del total de pesos en 16 GB se consigue mediante el formato `.aether`, la visión dinámica y la gestión de pesos fuera de VRAM, aunque el rol de los 27,38 GiB desglosados no queda explicitado más allá de que 11,78 GiB corresponden a expertos enrutados.
- Opciones de despliegue: `aether-lib` con flags `--spec 12` (decodificación especulativa DFlash2) y `--vision dynamic`; grafos CUDA sin doorbell habilitados. No se mencionan integraciones oficiales con vLLM, llama.cpp, Ollama o TGI para esta build.
- Latencia y throughput estimados: 187,3 tok/s en conversación, 250,1 tok/s en código, 291,2 tok/s en JSON estructurado, 128,6 tok/s en prosa y 434,1 tok/s de mediana en HumanEval/HumanEval+, medidos sobre una única RTX 5060 Ti 16 GB.
- Requisito adicional: no hay constancia de soporte en GPU no Blackwell (Ampere, Ada) ni en configuraciones multitarjeta para esta versión concreta.

## Comparativa con modelos similares

| Modelo | Formato y precisión | Tamaño (expertos enrutados) | Hardware de destino | Licencia |
|---|---|---|---|---|
| Qwen4-35B-A3B-Single-GPU-Aether (esta build) | `.aether`, STQ-PAIR1 v8 Trellis, 3,102 bpw | 27,38 GiB (11,78 GiB) | 1× 16 GB Blackwell | Apache 2.0 |
| Qwen4-35B-A3B-Aether | `.aether`, 4 bits completo | 32,81 GiB | No disponible | No disponible en la información proporcionada |
| NVFP4 estándar a 4 bits (build de referencia del autor) | 4 bits | No disponible | No disponible | No disponible |
| GGUF Compact-IQ4 (build de referencia del autor) | GGUF, 4 bits | No disponible | No disponible | No disponible |

En los datos comparados por el autor, esta edición supera o iguala a Qwen4-35B-A3B-Aether (4 bits completo) en 7 de 8 benchmarks con razonamiento desactivado, con ganancias de +0,50 pp en GPQA Diamond, +1,22 pp en HumanEval+, +1,59 pp en MBPP+, +1,48/+2,04 pp en IFEval strict/loose y empate en HumanEval y JSON & Tool-Calling; solo cede 0,20 pp en MATH-500 (90,20% frente a 90,40%). No se dispone de comparativas independientes frente a otros modelos de la categoría MoE de 35B (modelos base o cuantizaciones alternativas no citadas por el autor).

## Limitaciones y advertencias

- Todos los resultados de benchmarks proceden del model-index del autor y están marcados como no verificados; las métricas de velocidad también son mediciones del autor sobre su propia configuración (RTX 5060 Ti).
- El formato `.aether` y la librería `aether-lib` son propietarios de Hadrian Labs; no hay soporte documentado para convertirlo a GGUF, safetensors u otros formatos estándar, lo que limita la portabilidad entre herramientas.
- La build está compilada para Blackwell `sm_120`; no se garantiza funcionamiento en GPU Ampere o Ada ni en hardware no CUDA.
- No se dispone de información sobre el proceso de entrenamiento del modelo base (dataset, número de tokens, RLHF/DPO) ni sobre sesgos conocidos.
- Riesgo de alucinación inherente a modelos de lenguaje; el autor no publica tasas de hallucination ni evaluaciones de seguridad.
- Cobertura lingüística limitada a cinco idiomas (en, zh, fr, de, ja); no hay soporte declarado para español.
- La licencia Apache 2.0 del checkpoint no exime de las obligaciones derivadas de la licencia del modelo base Qwen4-35B-A3B; debe revisarse antes de uso comercial.
- El modelo requiere activar `--vision dynamic` para evitar cargar la torre de visión en VRAM; usos que requieran visión concurrente con el modelo de lenguaje deben validar el consumo real de memoria.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia externa de adopción ni de estabilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Single-GPU-Aether
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build completa a 4 bits del mismo autor: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Aether
- Repositorio de Hadrian Labs: https://github.com/hadrian-labs
