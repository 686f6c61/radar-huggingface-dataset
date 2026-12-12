# joelinator/dflow-novo-model

## Resumen

DFlowNovo es un modelo generativo para secuenciación *de novo* de péptidos a partir de espectros de masas en tándem (MS/MS). Lo desarrolla Joël Gédéon como tesis de máster en el African Institute for Mathematical Sciences (AIMS South Africa) y se publica bajo licencia Apache 2.0. El modelo aborda un problema clásico en proteómica: inferir la secuencia de aminoácidos de un péptido directamente desde su espectro de fragmentación, sin depender de una base de datos de referencia.

La innovación principal es el uso de *discrete flow matching* sobre cadenas de Markov en tiempo continuo (CTMC) para generar secuencias de péptidos, en lugar de los enfoques autorregresivos o de *beam search* habituales en herramientas como Casanovo o DeepNovo. El repositorio incluye tres checkpoints: un modelo de producción congelado (454 MB) entrenado con péptidos sintéticos de HC-PT y ajustado con el benchmark Nine-Species, un modelo preentrenado en ~28M espectros humanos de MassIVE-KB (227 MB) y un modelo base con vocabulario extendido de modificaciones postraduccionales (476 MB).

Es relevante porque explora una familia de modelos generativos (flow matching discreto) poco aplicada en proteómica y porque publica checkpoints y una demo interactiva en Gradio, lo que facilita su reproducibilidad y evaluación por parte de la comunidad. El tamaño del repo (2,1 GB) incluye pesos y artefactos auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching discreto sobre CTMC (encoder, predictor de longitud, decoder y módulo de guiado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el checkpoint MassIVE-KB soporta péptidos de hasta 50 residuos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés, según model card); el dominio real es secuencias de aminoácidos |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoints PyTorch (`.ckpt`); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

DFlowNovo se compone de cuatro módulos: un encoder que procesa el espectro MS/MS, un predictor de longitud de péptido, un decoder generativo basado en flow matching discreto sobre CTMC y un módulo de guiado (*guidance*). La generación se plantea como una transformación continua entre una distribución trivial y la distribución de secuencias de péptidos, muestreando trayectorias sobre un espacio discreto de tokens (aminoácidos y modificaciones). El vocabulario se extrae del checkpoint y se pasa a `build_models` en el código de ejemplo.

El entrenamiento combina dos fuentes: péptidos sintéticos generados con HC-PT del dataset `InstaDeepAI/ms_proteometools` y el benchmark `InstaDeepAI/ms_ninespecies_benchmark`, con ajuste sobre 8 especies y evaluación en levadura. El checkpoint `dfm_massive_kb.ckpt` se entrena exclusivamente con ~28M espectros humanos de MassIVE-KB (MSV000084075) sin *fine-tuning*. El checkpoint `ptm_extended_warmstart.ckpt` amplía el vocabulario con modificaciones postraduccionales. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta de las mezclas ni si se aplicaron RLHF o DPO (poco probable en este dominio).

## Capacidades

- Secuenciación *de novo* de péptidos a partir de espectros MS/MS, devolviendo la secuencia de aminoácidos.
- Predicción de longitud de péptido como tarea auxiliar integrada en el pipeline.
- Soporte de modificaciones postraduccionales en el checkpoint `ptm_extended_warmstart.ckpt`.
- Generación de secuencias de hasta 50 residuos en el checkpoint MassIVE-KB.
- Evaluación con métricas específicas de proteómica: *peptide accuracy* (exact match y tolerante a I/L) y *amino acid F1*.
- No se documenta soporte de *tool calling*, *function calling*, agentes multi-paso, visión, audio ni modo *thinking*.
- Capacidades multilingües: no aplica; el modelo opera sobre un vocabulario de residuos y modificaciones, no sobre lenguaje natural.

## Casos de uso

- Proteómica *de novo* en muestras sin base de datos: el modelo infiere secuencias directamente del espectro, útil en organismos no secuenciados o en muestras con contaminación desconocida, donde los motores de búsqueda contra base de datos fallan.
- Descubrimiento de péptidos novedosos: al no depender de una base de referencia, permite identificar secuencias no catalogadas en estudios de venenos, microbiomas o tejidos poco anotados.
- Análisis de modificaciones postraduccionales: el checkpoint `ptm_extended_warmstart.ckpt` amplía el vocabulario para estudiar fosforilaciones u otras modificaciones en flujos de proteómica dirigida.
- *Re-scoring* y validación cruzada: las predicciones del modelo pueden combinarse con motores clásicos (p. ej. búsqueda contra base de datos) para priorizar candidatos en experimentos de descubrimiento.
- Investigación metodológica en modelos generativos: el uso de flow matching discreto sobre CTMC sirve como base para estudiar alternativas a decodificación autorregresiva en datos biológicos discretos.
- Docencia y prototipado: la demo Gradio y los checkpoints pequeños (227–476 MB) permiten experimentar en entornos académicos con GPUs modestas.
- Procesamiento por lotes de espectros MassIVE-KB: el checkpoint preentrenado en ~28M espectros humanos está pensado para inferencia directa sobre datos humanos sin ajuste adicional.

## Benchmarks y rendimiento

La model card define las métricas de evaluación (*peptide accuracy* y *amino acid F1*) pero no publica valores numéricos en la información disponible. Tampoco se incluyen comparaciones cuantitativas con Casanovo, DeepNovo u otras herramientas.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los checkpoints pesan entre 227 MB y 476 MB, por lo que la inferencia cabe holgadamente en GPUs de consumo (8 GB o menos), aunque el consumo real depende del *batch size* y de la longitud de los espectros.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; para lotes grandes se recomienda A100 o H100, aunque no se documentan cifras de *throughput*.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: el código de ejemplo usa PyTorch y `huggingface_hub`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (el modelo no es un LLM de texto estándar pese al tag `text-generation`).
- Latencia y *throughput*: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Contexto / longitud | Licencia | Disponibilidad |
|---|---|---|---|---|
| DFlowNovo | Flow matching discreto (CTMC) | Hasta 50 residuos (checkpoint MassIVE-KB) | Apache 2.0 | Checkpoints en HF + demo Gradio |
| Casanovo | Transformer autorregresivo | No disponible en esta ficha | No disponible en esta ficha | Código y pesos públicos |
| DeepNovo | Red neuronal con *beam search* | No disponible en esta ficha | No disponible en esta ficha | Código público |

No se dispone de datos cuantitativos comparativos (parámetros, precisión, contexto) en la información proporcionada para establecer una comparación rigurosa con Casanovo o DeepNovo. Los datos de la tabla anterior reflejan únicamente lo documentado en esta ficha.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks en la información disponible, por lo que el rendimiento real frente a alternativas consolidadas es desconocido.
- El ajuste del modelo de producción se realiza sobre 8 especies y se evalúa en levadura; la generalización a otras especies o a espectros con condiciones experimentales distintas no está documentada.
- El checkpoint MassIVE-KB está entrenado solo con espectros humanos y sin *fine-tuning*; su rendimiento en otras especies puede degradarse.
- Riesgo de alucinación: como modelo generativo, puede producir secuencias plausibles pero incorrectas; en proteómica esto se traduce en péptidos falsos positivos, por lo que se recomienda validación con métricas de confianza o *re-scoring*.
- Limitación de longitud: el checkpoint MassIVE-KB soporta péptidos de hasta 50 residuos; péptidos más largos quedan fuera de su alcance documentado.
- El vocabulario de modificaciones solo se amplía en el checkpoint `ptm_extended_warmstart.ckpt`; los demás pueden no cubrir modificaciones poco frecuentes.
- Sesgos: no documentados, pero el entrenamiento con datasets concretos (MassIVE-KB, Nine-Species) puede introducir sesgos hacia la composición de esas muestras.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar la tesis y el código asociado antes de desplegar en producción.
- El tag `text-generation` del pipeline no debe interpretarse como capacidad de generación de lenguaje natural; el modelo genera secuencias de péptidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joelinator/dflow-novo-model
- Demo Gradio: https://huggingface.co/spaces/joelinator/dflow-novo
- Dataset HC-PT (ms_proteometools): https://huggingface.co/datasets/InstaDeepAI/ms_proteometools
- Benchmark Nine-Species: https://huggingface.co/datasets/InstaDeepAI/ms_ninespecies_benchmark
- Dataset MassIVE-KB (MSV000084075): https://massive.ucsd.edu/ProteoSAFe/dataset.jsp?task=86ee46be220f4f9f9ce6d0ef06a7be7c
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
