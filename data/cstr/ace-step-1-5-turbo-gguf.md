# cstr/ace-step-1.5-turbo-GGUF

## Resumen

ACE-Step 1.5 Turbo en formato GGUF es una conversión del modelo de generación musical ACE-Step 1.5, desarrollado por ACE Studio y StepFun, realizada por el usuario cstr para el runtime CrispASR. El repositorio empaqueta en GGUF dos componentes separados: un autoencoder VAE estéreo de 168,7 millones de parámetros y un DiT (Diffusion Transformer) turbo de 24 capas y 2,39 mil millones de parámetros que opera con flow-matching en 8 pasos. Los pesos completos del DiT suman 2.393.872.518 parámetros, y el repositorio ocupa 5,1 GB.

El modelo base está publicado bajo licencia MIT, lo que permite uso comercial sin restricciones significativas. La conversión emplea precisión F16 con normas 1D, sesgos y tablas AdaLN en F32, y se verificó numéricamente frente a la referencia en PyTorch FP32 con similitudes coseno superiores a 0,99999. Es relevante para desarrolladores que necesitan ejecutar generación musical local en hardware modesto (CPU o Apple Silicon) sin depender de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de 24 capas con flow-matching de 8 pasos + VAE estéreo 1D AutoencoderOobleck |
| Parametros totales | 2.393.872.518 (DiT); VAE adicional de 168,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (normas 1D, sesgos y Snake en F32; weight-norm plegada) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF v3 |

## Arquitectura y entrenamiento

La parte generativa es un Diffusion Transformer (DiT) de 24 capas y 2,39 mil millones de parámetros que funciona como modelo turbo de flow-matching con solo 8 pasos de muestreo. El decodificador de audio es un AutoencoderOobleck VAE estéreo 1D de 168,7 millones de parámetros que opera a 48 kHz. La conversión a GGUF se realizó a partir de safetensors BF16 sin PyTorch, mediante el script `models/convert-acestep-to-gguf.py`, y las capas 1D (normas, sesgos, tablas AdaLN y activaciones Snake) se mantienen en F32 para preservar la paridad numérica.

No se dispone de información detallada sobre el dataset de entrenamiento, el número de tokens o si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de música y audio estéreo a 48 kHz a partir de prompts.
- Muestreo rápido mediante flow-matching turbo en 8 pasos.
- Ejecución local en CPU (multihilo) y Apple Silicon con backend Metal.
- Integración con el runtime CrispASR.
- No se dispone de información sobre tool calling, agentes, capacidades multilingües ni modos de razonamiento.

## Casos de uso

- Generación de bandas sonoras para vídeo y juegos: el DiT turbo de 8 pasos permite producir clips musicales en segundos en Apple M1 Metal (1,197 s por paso), adecuado para prototipado y pipelines de contenido.
- Creación musical asistida en local: el VAE F16 a 48 kHz estéreo decodifica audio de calidad sin depender de servicios en la nube, útil para artistas que necesitan privacidad sobre sus prompts.
- Investigación en modelos de difusión de audio: la paridad numérica verificada (similitud coseno ≥ 0,99999 frente a PyTorch FP32) permite usar la conversión como referencia reproducible en experimentos.
- Despliegue en estaciones de trabajo sin GPU dedicada: la ejecución en CPU con 4 hilos (10,49 s por segundo de audio estéreo) hace viable la generación offline en entornos con recursos limitados.
- Aplicaciones educativas y demos interactivas: el tamaño de 5,1 GB del repositorio y el formato GGUF simplifican la distribución y la integración en herramientas de escritorio.
- Evaluación de conversiones GGUF: las métricas de paridad publicadas (MAE, máxima diferencia absoluta) sirven como plantilla para validar otras conversiones de modelos de audio.

## Benchmarks y rendimiento

| Componente | Backend | Similitud coseno | Max Abs Diff | MAE | Latencia |
|---|---|---:|---:|---:|---:|
| AutoencoderOobleck VAE (F16) | CPU (4 hilos) | 0,99999956 | 0,001598 | 0,000104 | 10,49 s / 1 s estéreo 48 kHz |
| AutoencoderOobleck VAE (F16) | Apple M1 Metal | 0,99999935 | 0,001707 | 0,000130 | 5,72 s (en frío) |
| Turbo 24L DiT (F16) | Apple M1 Metal | 0,99999139 | 0,009391 | 0,002127 | 1,197 s / paso |

No se han publicado resultados de benchmarks de calidad musical (FAD, CLAP, MOS) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el DiT F16 ocupa ~4,5 GiB; el VAE F16 ~322 MB. En total, unos 5 GB de memoria para cargar ambos componentes.
- GPU recomendadas: no se especifican; la validación se realizó en Apple M1 Metal y CPU.
- Cabe en GPU de consumo con al menos 6-8 GB de VRAM (por ejemplo, RTX 3060 o superiores), aunque no se ha verificado en la información disponible.
- Opciones de despliegue: CrispASR (runtime objetivo); no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 1,197 s por paso del DiT en M1 Metal (8 pasos ≈ 9,6 s de cómputo del DiT); VAE a 10,49 s por segundo de audio en CPU de 4 hilos y 5,72 s en M1 Metal en frío.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Step 1.5 Turbo GGUF (este) | 2,39 B (DiT) + 168,7 M (VAE) | no disponible | MIT | GGUF | Hugging Face |
| ACE-Step/Ace-Step1.5 (original) | 2,39 B (DiT) + 168,7 M (VAE) | no disponible | MIT | safetensors BF16 | Hugging Face |
| Otras alternativas de generación musical local | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026: es una conversión reciente sin validación comunitaria.
- Solo se publican pesos en F16; no hay cuantizaciones de menor precisión (Q8, Q4) que reduzcan el requisito de memoria.
- La salida es audio generado por un modelo de difusión: puede contener artefactos, repeticiones o incoherencias musicales.
- No se dispone de información sobre sesgos, idiomas ni contenido del dataset de entrenamiento.
- La licencia MIT permite uso comercial, pero conviene verificar los términos del modelo base ACE-Step/Ace-Step1.5.
- La compatibilidad se limita a CrispASR según la model card; no se garantiza funcionamiento en otros runtimes GGUF.
- El pipeline de Hugging Face no está disponible, lo que dificulta la integración automática con herramientas estándar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/cstr/ace-step-1.5-turbo-GGUF
- Modelo base: https://huggingface.co/ACE-Step/Ace-Step1.5
- Runtime CrispASR: https://github.com/CrispStrobe/CrispASR
