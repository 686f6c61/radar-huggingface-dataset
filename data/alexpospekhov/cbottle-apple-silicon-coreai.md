# alexpospekhov/cBottle-Apple-Silicon-CoreAI

## Resumen

cBottle-Apple-Silicon-CoreAI es una conversión nativa para Apple Silicon del modelo generativo climático nvidia/cbottle, desarrollada por alexpospekhov. Se trata de un modelo de difusión basado en SongUNetHPX64 con 148,82 millones de parámetros que predice 45 campos atmosféricos y oceánicos globales sobre una malla esférica HEALPix de nivel 6 (12 caras de 64x64). El paquete compila el backbone de denoising grueso en formato Core AI ahead-of-time para GPU Metal, sin dependencias de PyTorch ni CUDA en tiempo de inferencia.

La relevancia de esta conversión es práctica: permite ejecutar un modelo de simulación climática generativa de NVIDIA Earth-2 íntegramente en un Mac con chip M3 Max, algo que hasta ahora requería hardware NVIDIA. El autor documenta el proceso de portado, incluida la sustitución de la extensión CUDA de padding esférico HEALPix por un grafo de dos gathers geodésicos y la corrección del GroupNorm por cara a un GroupNorm global de 12 caras, que eleva la correlación de SST oceánica de 0,887 a 0,9850.

El modelo base es obra de NVIDIA (Brenowitz, Mardani y el equipo Earth-2) y está publicado bajo licencia Apache 2.0, que esta conversión preserva. El repo ocupa 0,9 GB e incluye únicamente paquetes compilados .aimodelc, sin ficheros pickle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SongUNetHPX64 (UNet de difusion sobre malla HEALPix, EDM) |
| Parametros totales | 148,82 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo generativo espacial, no de texto) |
| Tipos de cuantizacion | FP16 y FP32 compilados (variantes separadas) |
| Idiomas soportados | en (metadatos del modelo) |
| Licencia | Apache 2.0 |
| Formato de pesos | .aimodelc (Core AI compilado), variantes FP16 y FP32 |

## Arquitectura y entrenamiento

El modelo es una red UNet de difusión (SongUNetHPX64) que opera sobre la cuadrícula esférica HEALPix de nivel 6: 12 caras de 64x64 píxeles. Recibe un estado de 12x78x64x64 (canales de entrada más ruido) y produce una predicción de 12x45x64x64, es decir, 2.211.840 valores de salida correspondientes a 45 campos atmosféricos y oceánicos globales. El muestreo sigue el esquema EDM de segundo orden Heun; una generación completa de "Planet Earth" requiere 18 pasos (35 evaluaciones de función de red, NFEs) más la planificación en el host.

Durante el portado a Core AI el autor introdujo dos cambios técnicos destacables. Primero, sustituyó la extensión CUDA/C++ de padding esférico HEALPix por un grafo de dos gathers geodésicos de halo sobre las 12 caras, con 0 discrepancias frente a earth2grid en 71.232 índices de halo. Segundo, reemplazó el GroupNorm por cara (que normalizaba cada cara de forma independiente) por un GroupNorm global de 12 caras con forma [1, C, 12, H*W], lo que mejoró la correlación oceánica real frente a SST de AMIP de 0,887 a 0,9850. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni el uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de campos climáticos globales: predice 45 variables atmosféricas y oceánicas sobre malla HEALPix (temperatura a 2 m, contenido de vapor de agua, radiación de onda larga saliente, SST, etc.).
- Difusión generativa con muestreo EDM de segundo orden Heun (18 pasos, 35 NFEs).
- Ejecución on-device en GPU Metal de Apple Silicon sin PyTorch ni CUDA.
- Inferencia en FP16 y FP32 con paridad verificada en float64 frente a PyTorch FP32 (coseno 0,999999 en FP16 y 1,000000 en FP32).
- Generación de globos 3D de la Tierra a partir de SST reales de AMIP.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step.
- No es un modelo de texto ni multilingüe; los metadatos declaran solo inglés.

## Casos de uso

- Simulación climática en estación de trabajo Mac: investigadores sin acceso a GPU NVIDIA pueden ejecutar el backbone de denoising completo en un M3 Max y generar campos atmosféricos globales en unos 25 s por escenario de 18 pasos.
- Prototipado rápido de visualizaciones climáticas: el modelo produce globos 3D de temperatura, vapor de agua y nubosidad que pueden integrarse en dashboards o herramientas de divulgación sin infraestructura de servidor.
- Validación de pipelines de datos HEALPix: el grafo de padding geodésico con paridad verificada frente a earth2grid sirve como referencia para portar otros modelos esféricos a Metal.
- Docencia y experimentación en modelos generativos climáticos: al no requerir CUDA, se puede desplegar en aulas con portátiles Apple para estudiar difusión sobre mallas esféricas.
- Investigación en downscaling y superresolución: el backbone grueso nivel 6 puede combinarse con etapas de superresolución en el host para estudios de alta resolución.
- Benchmarking de portabilidad: sirve como caso de estudio de conversión CUDA a Core AI, comparando latencias y precisión numérica entre FP16 y FP32 en hardware Apple.

## Benchmarks y rendimiento

Medidos de forma síncrona en Apple M3 Max (GPU de 40 núcleos, 48 GB de memoria unificada, macOS 27.3 RC) para un paso de denoising de una sola muestra (N=1) sobre 12 caras, verificado en float64 frente a PyTorch FP32.

| Variante | Tamano (MB) | 1 paso N=1 (ms) | Coseno FP64 | SNR (dB) |
|---|---:|---:|---:|---:|
| Core AI GPU FP16 | 298,5 | 794,4 | 0,999999 | 55,93 |
| Core AI GPU FP32 | 595,8 | 488,9 | 1,000000 | 113,46 |

Una generación completa de 18 pasos (35 NFEs más planificación en host) tarda 25,06 s en FP16 en M3 Max, recuperando una correlación de Pearson oceánica de 0,9850 frente a SST de AMIP, máximas de 34,6 C en el Sáhara y mínimas de -37,6 C en la Antártida. En un solo paso, FP16 presenta sobrecarga adicional por el cast del GroupNorm global respecto a FP32.

## Requisitos de hardware

- Memoria unificada: el paquete FP16 ocupa 298,5 MB y el FP32 595,8 MB; con estado intermedio y overhead del runtime cabe holgadamente en 16 GB de memoria unificada.
- GPU recomendada: Apple M3 Max (h15c) con GPU de 40 núcleos; el paquete está especializado para ese chip y macOS 27.3 o superior.
- No cabe en GPU de consumo NVIDIA ni AMD: el formato .aimodelc es específico de Core AI y Metal.
- Apple Neural Engine: la compilación produce un bundle de 461,6 MB, pero falla al cargar (AIModelError 1) porque el gather de 49.152 elementos por cara excede los límites del ANE; debe usarse la especialización GPU Metal.
- Despliegue: runtime coreai-core 1.0.0 con USE_OS_COREAI=1; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 488,9 ms por paso en FP32 y 794,4 ms en FP16 (N=1); 25,06 s para una generación completa de 18 pasos en FP16.

## Comparativa con modelos similares

| Modelo | Parametros | Malla / contexto | Hardware | Licencia | Formato |
|---|---|---|---|---|---|
| cBottle-Apple-Silicon-CoreAI | 148,82 M | HEALPix nivel 6 (12x64x64) | Apple Silicon Metal | Apache 2.0 | .aimodelc |
| nvidia/cbottle (base) | 148,82 M | HEALPix nivel 6 | GPU NVIDIA (CUDA) | Apache 2.0 | PyTorch |
| Otros portes Earth-2 del mismo autor | no disponible | HEALPix | Apple Silicon | Apache 2.0 | .aimodelc |

El autor mantiene una colección de 12 portes de modelos Earth-2 a Apple Silicon con métricas de colocación, latencia y paridad FP64, pero no se dispone de sus especificaciones individuales en la información proporcionada. No se conocen alternativas directas de modelos generativos climáticos portados a Core AI.

## Limitaciones y advertencias

- Solo se compila el backbone de denoising grueso nivel 6 (hp64); el muestreo EDM multi-paso y las etapas de superresolución permanecen en el host.
- El paquete está especializado para M3 Max (h15c) y macOS 27.3 o superior; no es portable a otros chips sin recompilación.
- La compilación para Apple Neural Engine falla en tiempo de ejecución; solo funciona la GPU Metal.
- El modelo base está entrenado sobre datos climáticos de simulación (AMIP); no debe usarse como sustituto de pronóstico operativo real.
- Riesgo de alucinación física: al ser un modelo generativo, puede producir campos climáticos plausibles pero no realistas fuera de la distribución de entrenamiento.
- Idiomas: metadatos solo en inglés; no es un modelo de texto.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los términos del modelo base nvidia/cbottle y citar adecuadamente a NVIDIA.
- Repo con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/alexpospekhov/cBottle-Apple-Silicon-CoreAI
- Modelo base: https://huggingface.co/nvidia/cbottle
- Paper: https://huggingface.co/papers/2505.06474 (arXiv:2505.06474)
- Repositorio de código y scripts: https://github.com/alexpospekhov/earth2-apple-silicon
- Colección Earth-2 en Apple Silicon: https://huggingface.co/collections/alexpospekhov/nvidia-earth-2-on-apple-silicon-6b1e413ca5fe652cbde2c5aa
- DOI: 10.57967/hf/12392
