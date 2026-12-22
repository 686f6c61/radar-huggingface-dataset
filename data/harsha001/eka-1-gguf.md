# Harsha001/EKA-1-GGUF

## Resumen

EKA-1 GGUF es la version cuantizada a formato GGUF del modelo EKA-1, un modelo hibrido de 26.300 millones de parametros (3.600 millones activos por token) desarrollado por Soket AI en el marco del proyecto EKA con apoyo de la IndiaAI Mission. Esta pensado para matematicas, codigo y razonamiento, y destaca por un vocabulario Unigram de 256.000 tokens especialmente eficaz en lenguas indias.

La arquitectura combina capas Mamba-2, Multi-head Latent Attention (MLA) y un mixture of experts latente con 128 expertos (6 activos por token). Esta publicacion concreta es una cuantizacion IQ4_NL con imatrix de 15,5 GB, orientada a portatiles y equipos con memoria limitada. Su relevancia actual radica en que permite ejecutar un modelo MoE de 26B en hardware consumer, aunque requiere compilar una bifurcacion especifica de llama.cpp porque la arquitectura aun no esta soportada en las versiones estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Mamba-2 + Multi-head Latent Attention (MLA) + mixture of experts latente |
| Parametros totales | 26,3B (25.272.149.184 pesos en metadatos del Hub) |
| Parametros activos | 3,6B por token |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de ejecucion usa 16384 tokens) |
| Tipos de cuantizacion | IQ4_NL (expertos) con Q8_0 y embedding Q4_0; no hay builds de 2 o 3 bits validos por la forma de las matrices |
| Idiomas soportados | Ingles, hindi, bengali, tamil, telugu, marati, kannada, malayalam, gujarati y punyabi |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

EKA-1 es un modelo hibrido que intercala capas Mamba-2 (state space model) con Multi-head Latent Attention y un mixture of experts latente de 128 expertos con 6 activos por token. El vocabulario es Unigram de 256.000 tokens, disenado para cubrir con eficiencia las escrituras indias. El checkpoint original incluye una capa de multi-token prediction que no se ha incluido en esta conversion GGUF porque llama.cpp no la utiliza para este modelo.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La cuantizacion se ha generado con imatrix calculada sobre texto general en ingles mas texto generado por el propio modelo en lenguas indias, matematicas y codigo, de modo que los expertos especializados en idiomas indios tambien quedan calibrados. Las anchuras de matriz del modelo (2688, 1344, 1856 y 3712) no son multiplos de 256, lo que impide usar cuantizaciones K-quant o IQ de bloques grandes sin caer silenciosamente en Q4_0 o IQ4_NL.

## Capacidades

- Generacion de texto conversacional con plantilla de chat embebida.
- Razonamiento con modo de pensamiento activado por defecto (etiquetas think a esfuerzo MAX) y posibilidad de desactivarlo mediante `enable_thinking: false` o `reasoning_effort: low`.
- Matematicas y generacion de codigo, con respuestas verificadas en hindi, ingles y Python segun la model card.
- Capacidades multilingues en diez idiomas, con enfasis en lenguas indias.
- Soporte de plantilla Jinja con tokens de chat y de herramientas.
- Inferencia en CPU viable gracias a que solo 3,6B parametros estan activos por token.

## Casos de uso

- Atencion al cliente multilingue en India: el modelo puede gestionar conversaciones en hindi, tamil, bengali, telugu y otros idiomas indios con un unico modelo y un vocabulario de 256.000 tokens que reduce el coste de tokenizacion en esas escrituras.
- Asistente de programacion en portatil: con 15,5 GB de pesos y 3,6B parametros activos, puede ejecutarse en un equipo sin GPU dedicada para autocompletado, explicacion de codigo y generacion de pruebas.
- Resolucion de problemas matematicos paso a paso: el modo de razonamiento con etiquetas think permite obtener cadenas de razonamiento extensas antes de la respuesta final.
- Traduccion y localizacion entre ingles y lenguas indias: el vocabulario Unigram de 256k y la calibracion de imatrix sobre texto indic lo hacen adecuado para tareas de traduccion en esos pares.
- Despliegue en servidor local con API compatible con OpenAI mediante `llama-server`, util para prototipos internos sin depender de servicios en la nube.
- Procesamiento de documentos largos: aunque la longitud de contexto no se detalla en la informacion disponible, el ejemplo de ejecucion con `-c 16384` indica soporte practico de ventanas de al menos 16k tokens para resumenes y extraccion de informacion.
- Educacion y tutoria automatizada en idiomas regionales, aprovechando el modo de razonamiento para explicar conceptos de matematicas y ciencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si incluye metricas de calidad de cuantizacion medidas como divergencia KL frente al modelo BF16:

| Build | Tamano | KLD wiki | KLD Indic + math/code | Mismo token top wiki / Indic + math/code |
|---|---|---|---|---|
| Q8_0 estandar | 26,9 GB | 0,004 | 0,002 | 97,2 % / 98,4 % |
| Q4_K_M estandar | 19,0 GB | 0,030 | 0,019 | 92,0 % / 94,9 % |
| Este archivo (IQ4_NL) | 15,5 GB | 0,017 | 0,010 | 93,4 % / 96,0 % |

La KLD se calcula sobre 40 fragmentos de 512 tokens de Wikipedia en ingles y texto generado por el modelo en hindi, tamil, bengali y telugu, mas respuestas de matematicas y codigo. En la comparacion de la implementacion de llama.cpp frente a la referencia de Hugging Face en fp32, los cinco tokens siguientes mas probables coinciden y la divergencia KL es como maximo 0,0008 en BF16.

## Requisitos de hardware

- VRAM estimada: 15,5 GB para el archivo IQ4_NL, mas overhead de contexto KV; con `-ngl 0` puede ejecutarse solo en CPU.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; la compilacion de la bifurcacion ROCmFPX admite CUDA, Vulkan y Metal.
- Cabe en GPU consumer de 16 GB o mas (por ejemplo, series RTX 4080, 4090 o superiores) si se descarga el modelo completo en VRAM; en GPUs de 8-12 GB conviene descarga parcial de capas.
- Opciones de despliegue: llama.cpp (bifurcacion ROCmFPX, rama `main` desde el 19 de diciembre de 2026 o rama `eka-1` como alternativa), con `llama-cli` y `llama-server` (API compatible con OpenAI). LM Studio, Ollama y llama.cpp estandar no cargan esta arquitectura todavia.
- Latencia y throughput: no disponibles para EKA-1 en la informacion proporcionada. Como referencia externa, la model card menciona unos 21 tokens por segundo para otro modelo (DeepSeek-V4.1-Flash-1214) en un Strix Halo de 128 GB, dato no aplicable a EKA-1.
- Muestreo recomendado: temperatura 0,7 y top-p 1,0.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables de la misma categoria en la informacion disponible. Como referencia interna de la propia publicacion, se compara la cuantizacion IQ4_NL con builds Q8_0 y Q4_K_M del mismo modelo (ver tabla de benchmarks).

## Limitaciones y advertencias

- La arquitectura no es compatible con llama.cpp estandar, LM Studio ni Ollama; es obligatorio compilar la bifurcacion ROCmFPX, lo que anade friccion en produccion.
- No existen builds validos de 2 o 3 bits: las anchuras de matriz no son multiplos de 256 y los K-quants o IQ-quants de bloque grande caen silenciosamente a Q4_0 o IQ4_NL, por lo que un archivo etiquetado como Q2_K o IQ2_XXS seria en realidad de unos 4,6 bits por peso.
- La capa de multi-token prediction del checkpoint original no se incluye en esta conversion GGUF.
- La cuantizacion IQ4_NL introduce divergencia respecto al BF16 (KLD 0,017 en wiki y 0,010 en Indic/math/code), con un 93,4 % y 96,0 % de coincidencia en el token top; puede afectar a tareas sensibles a la precision.
- La longitud de contexto maxima no se documenta en la informacion proporcionada; los ejemplos usan 16k tokens.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas en la informacion disponible.
- El modo de razonamiento viene activado por defecto a esfuerzo MAX, lo que incrementa la latencia y el consumo de tokens si no se ajusta.
- Licencia Apache-2.0, permisiva para uso comercial, pero conviene verificar los terminos del modelo base soketlabs/EKA-1 y las dependencias de la bifurcacion de llama.cpp.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Harsha001/EKA-1-GGUF
- Modelo base: https://huggingface.co/soketlabs/EKA-1
- Proyecto EKA (Soket AI): https://soket.ai/project-eka
- Informe tecnico de EKA-1: https://soket.ai/reports/eka-1-technical-report.pdf
- Bifurcacion de llama.cpp (ROCmFPX): https://github.com/HV3002/ROCmFPX
- Modelo mencionado en la model card (DeepSeek-V4.1-Flash-1214, Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
