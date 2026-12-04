# moonbox-dev/MeanVC2-MLX

## Resumen

MeanVC2-MLX es la conversión al framework MLX del modelo MeanVC2, un sistema de conversión de voz (voice conversion) zero-shot y en streaming desarrollado originalmente por ASLP-lab. Esta variante, publicada por moonbox-dev, reempaqueta los pesos del modelo base en formato MLX para su ejecución nativa en Macs con Apple Silicon, manteniendo la arquitectura y el comportamiento del modelo original pero adaptando el grafo de cómputo y las operaciones a la librería de Apple.

El modelo resuelve el problema de transformar la identidad vocal de un audio de entrada (el timbre del hablante) hacia la de un hablante de referencia, preservando el contenido lingüístico y la prosodia. Incorpora un extractor de representaciones basado en WavLM, un módulo de contenido, un modelo de difusión (DiT) con dos variantes temporales (40 ms y 120 ms) y un vocoder, lo que permite conversión de voz de baja latencia apta para streaming.

Es relevante ahora porque acerca la conversión de voz zero-shot al ecosistema local de Apple, sin depender de GPUs NVIDIA ni de servicios en la nube. El repositorio ocupa 2,8 GB e incluye cuatro precisiones (bf16, fp16, 8bit y 6bit), con métricas de fidelidad respecto al modelo PyTorch original y factores de tiempo real (RTF) medidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de conversión de voz: extractor WavLM + módulo de contenido + DiT (difusión) en dos variantes temporales (40 ms y 120 ms) + vocoder + encoder de hablante |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantización | bf16, fp16, 8bit, 6bit |
| Idiomas soportados | multilingüe (según tags); lista concreta no disponible |
| Licencia | apache-2.0-and-cc-by-sa-3.0 (ver NOTICE) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

MeanVC2 es un sistema de conversión de voz zero-shot y en streaming. El pipeline combina un extractor de características WavLM para las representaciones de contenido, un módulo de contenido dedicado, un modelo de difusión basado en transformer (DiT) que genera las características acústicas y un vocoder que sintetiza la forma de onda final. El modelo incluye además un encoder de hablante (speaker.safetensors, 647,8 MB en bf16/fp16) que captura la identidad vocal de referencia para la conversión zero-shot.

La variante MLX conserva los componentes del modelo original y solo convierte las partes indicadas en la model card; el resto del pipeline proviene del repositorio original de ASLP-lab. Se ofrecen dos variantes del DiT con distinta ventana temporal (40 ms y 120 ms), lo que permite ajustar el compromiso entre latencia y calidad. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Conversión de voz audio-a-audio: transforma el timbre de un audio de entrada hacia el de un hablante de referencia.
- Conversión zero-shot: no requiere entrenamiento específico por hablante.
- Streaming: las variantes DiT de 40 ms y 120 ms permiten procesamiento de baja latencia.
- Multilingüe: los tags indican soporte multilingüe, aunque no se detalla la lista de idiomas.
- Preservación de contenido: el pipeline mantiene el contenido lingüístico y la prosodia del audio original.
- Ejecución en Apple Silicon mediante MLX.
- Cuatro niveles de precisión para ajustar calidad, memoria y velocidad.

## Casos de uso

- Anonimización de voz en producción: convertir la voz de un hablante a una identidad de referencia permite publicar grabaciones sin exponer el timbre original, manteniendo inteligible el contenido.
- Doblaje y localización de contenido: transformar la voz de un actor hacia una voz de referencia consistente a lo largo de un proyecto, con la variante de 120 ms para máxima calidad.
- Prototipado de voice cloning en local: desarrolladores en Mac pueden experimentar con conversión zero-shot sin GPU NVIDIA ni servicios en la nube, usando los pesos 8bit o 6bit para reducir memoria.
- Streaming de voz en tiempo real: con RTF de 0,055–0,066 en la variante de 120 ms, el modelo puede integrarse en pipelines de baja latencia para aplicaciones interactivas.
- Investigación en conversión de voz: servir de base reproducible en MLX para comparar fidelidad y latencia entre precisiones y ventanas temporales.
- Generación de datasets de voz sintética: producir variaciones de una misma locución con distintas identidades vocales para aumentar datos de entrenamiento de otros sistemas de audio.
- Evaluación de robustez de sistemas ASR: generar audio convertido con distintas identidades para medir la estabilidad del reconocimiento automático del habla.

## Benchmarks y rendimiento

Métricas reportadas en la model card, comparadas con el modelo PyTorch original sobre las mismas entradas. Se muestran WER/CER, similitud de hablante, DNSMOS y RTF para las dos ventanas temporales.

| Precisión | Ventana | WER | CER | Similitud | DNSMOS | RTF |
|---|---|---|---|---|---|---|
| bf16 | 120 ms | 3,16 % | 25,0 % | 0,932 / 0,904 | 3,36 / 3,22 | 0,066 |
| bf16 | 40 ms | 5,26 % | 18,8 % | 0,924 / 0,870 | 3,00 / 3,12 | 0,12 |
| fp16 | 120 ms | 3,16 % | 22,9 % | 0,930 / 0,906 | 3,33 / 3,27 | 0,063 |
| fp16 | 40 ms | 4,21 % | 10,4 % | 0,919 / 0,882 | 3,06 / 3,08 | 0,12 |
| 8bit | 120 ms | 3,16 % | 22,9 % | 0,929 / 0,905 | 3,33 / 3,25 | 0,055 |
| 8bit | 40 ms | 4,21 % | 10,4 % | 0,921 / 0,881 | 3,10 / 3,06 | 0,11 |
| 6bit | 120 ms | 3,16 % | 22,9 % | 0,930 / 0,901 | 3,36 / 3,25 | 0,057 |
| 6bit | 40 ms | 4,21 % | 10,4 % | 0,922 / 0,879 | 3,08 / 3,04 | 0,12 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al tratarse de un modelo de audio.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (MLX); no se contemplan GPUs NVIDIA en esta variante.
- VRAM/memoria unificada estimada: el repo completo ocupa 2,8 GB; cada carpeta de precisión contiene speaker (647,8 MB en bf16/fp16, 364,2 MB en 8bit), vocoder (16,6 MB), content y DiT (unos 35 MB cada uno). El uso en memoria es moderado y cabe en Macs con 16 GB o más.
- GPU recomendadas: chips Apple M-series (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, en el ecosistema Apple Silicon; no está pensado para GPUs NVIDIA de consumo.
- Opciones de despliegue: MLX (librería mlx); el resto del pipeline proviene del repositorio original de ASLP-lab.
- Latencia y throughput: RTF de 0,055–0,066 en la ventana de 120 ms y 0,11–0,12 en la de 40 ms, según precisión. Un RTF inferior a 1 indica procesamiento más rápido que tiempo real.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| MeanVC2-MLX | Conversión de voz zero-shot, streaming | DiT 40 ms / 120 ms | apache-2.0-and-cc-by-sa-3.0 | MLX, Apple Silicon |
| MeanVC2 (ASLP-lab) | Conversión de voz zero-shot, streaming | DiT 40 ms / 120 ms | no disponible | PyTorch (modelo base) |
| MeanVC2-ONNX | Conversión de voz zero-shot | no disponible | apache-2.0-and-cc-by-sa-3.0 | ONNX |

No se dispone de datos de benchmarks de modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- Modelo de conversión de voz, no de texto: no genera lenguaje ni responde a prompts textuales.
- Riesgo de uso indebido: la conversión zero-shot puede emplearse para suplantación de identidad; es responsabilidad del usuario cumplir la normativa aplicable.
- Sesgos: no se documentan sesgos conocidos en la información disponible; al depender de WavLM y de un encoder de hablante, puede heredar sesgos de esos componentes.
- Idiomas: aunque los tags indican multilingüe, no se detalla la lista ni la calidad por idioma.
- Licencia: apache-2.0-and-cc-by-sa-3.0, con restricciones específicas recogidas en el NOTICE; revisar antes de uso comercial.
- Dependencia de Apple Silicon: la variante MLX no se ejecuta en GPUs NVIDIA ni en CPU de forma nativa sin adaptación.
- Fidelidad: las métricas reportadas son respecto al modelo PyTorch original; no se ofrecen comparaciones con otros sistemas de conversión de voz.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moonbox-dev/MeanVC2-MLX
- Modelo base: https://huggingface.co/ASLP-lab/MeanVC2
- Variante ONNX y NOTICE: https://huggingface.co/moonbox-dev/MeanVC2-ONNX/blob/main/NOTICE
- Paper de referencia (arXiv:2606.09050): https://arxiv.org/abs/2606.09050
