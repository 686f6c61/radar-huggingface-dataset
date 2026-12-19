# florian862-art/Hy4-flash-STQ-Basalt

## Resumen

Hy4-flash-STQ-Basalt es una cuantizacion experimental del modelo multimodal tencent/Hy4-flash, publicada por el usuario florian862-art en Hugging Face. Se trata de un empaquetado en formato `.basalt` (runtime Basalt) que aplica cuantizacion STQ (structured trellis quantization, variante PAIR1 v8) a los 41 x 512 expertos enrutados de la arquitectura MoE del modelo base, manteniendo el tronco denso en Q8_0/BF16 y un flujo Engram F8_E4M3_RAW de 59,01 GiB. El resultado es un archivo de 138,59 GiB con una tasa media de 4,000 bits por peso (bpw) para los expertos.

El modelo resuelve el problema de desplegar un modelo MoE multimodal de gran tamano en estaciones de trabajo con GPU de consumo (por ejemplo, 2 x RTX 5070 Ti de 16 GB) mediante compresion con codificacion trellis sobre tiles rotados con Hadamard y compensacion de error consciente de activaciones. Es relevante ahora porque demuestra que es posible reducir el peso de los expertos a ~69,55 GiB manteniendo una calidad cercana al BF16 (KLD-100 de 0,1741, Top-1 del 87,05 %, perplejidad WikiText-2 de 19,66 frente a 18,42 en BF16) y velocidades de decodificacion de 58-102 tok/s.

La advertencia principal es que el paquete es experimental: el motor upstream Basalt todavia no soporta hy4flash STQ PAIR1 v8 y no existe un PR publico para compilarlo o probarlo, por lo que no debe usarse en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base tencent/Hy4-flash), con arquitectura mHC de 4 streams segun la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible (la model card indica 41 x 512 expertos enrutados, sin cifra de parametros activos) |
| Longitud de contexto | no disponible (se cita una prueba NIAH de 26K tokens superada) |
| Tipos de cuantizacion | STQ PAIR1 v8 a 4,000 bpw en expertos enrutados; tronco denso en Q8_0/BF16; Engram en F8_E4M3_RAW |
| Idiomas soportados | en, zh, de, multilingual |
| Licencia | tencent-hy-license (Tencent Hy License v1.0) |
| Formato de pesos | `.basalt` (runtime Basalt); tamano del repo 148,8 GB |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4-flash es un transformer de mezcla de expertos (MoE) con arquitectura mHC de 4 streams, segun la model card. Esta publicacion no entrena el modelo: cuantiza los pesos BF16 oficiales de tencent/Hy4-flash mediante un pipeline STQ calibrado con compensacion de error consciente de activaciones. Los 41 x 512 expertos enrutados se comprimen a 4,000 bpw con codificacion trellis estructurada sobre tiles de pesos rotados con Hadamard (variante PAIR1 v8), mientras que el tronco denso se mantiene en Q8_0/BF16 y el flujo Engram (59,01 GiB, F8_E4M3_RAW) se transmite desde NVMe con `--engram-io direct`, sin ocupar RAM ni VRAM adicional.

La innovacion tecnica principal es el uso de STQ frente a cuantizadores escalares o por bloques tipo GGUF IQ/Q_K: segun la model card, preserva mejor el detalle fino de los expertos sensibles de la arquitectura mHC. Ademas, el autor ha contribuido al motor Basalt con kernels de decodificacion optimizados para CUDA y AVX2, integracion de STQ PAIR1/v8, modo multi-GPU `--gpu-mode peer` y enrutado por niveles de VRAM. La decodificacion especulativa DFly2 aparece activada en las mediciones de rendimiento. No se dispone de datos sobre el dataset de entrenamiento del modelo base, tokens vistos ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto multimodal: el pipeline declarado es image-text-to-text, con soporte de vision en vivo (`--vision`).
- Razonamiento y generacion de texto en modo conversacional, estructurado y prosa (la model card reporta velocidades diferenciadas para `conv`, `struct` y `prose`).
- Capacidades multilingues en ingles, chino, aleman y otros idiomas (etiqueta `multilingual`).
- Soporte de contexto largo: se reporta una prueba NIAH (needle in a haystack) de 26K tokens superada sin bucles.
- Decodificacion especulativa DFly2 para acelerar la generacion.
- No se documenta en la informacion disponible soporte de tool calling, function calling, agentes o modo de razonamiento explicito.

## Casos de uso

- Inferencia local multimodal en estaciones de trabajo: el paquete permite ejecutar un MoE multimodal de gran tamano en 2 x RTX 5070 Ti de 16 GB con el modo `--gpu-mode split`, manteniendo la arena de expertos activa (71,2 GiB) residente en 128 GB de RAM sin derrame a disco.
- Analisis de imagenes y documentos en local: al ser un modelo image-text-to-text con vision en vivo, puede usarse para describir imagenes, extraer informacion de capturas o documentos escaneados sin enviar datos a la nube.
- Procesamiento de contexto largo: la ventana verificada de 26K tokens con NIAH permite resumir o consultar documentos extensos, contratos o informes tecnicos en una sola pasada.
- Generacion de texto estructurado: la velocidad medida en modo `struct` (102,5 tok/s) lo hace adecuado para producir JSON, tablas o salidas con formato fijo en pipelines locales.
- Experimentacion e investigacion en cuantizacion: el paquete sirve como referencia reproducible para estudiar STQ PAIR1 v8 frente a cuantizaciones GGUF IQ/Q_K, con metricas publicadas de KLD, Top-1 y perplejidad.
- Evaluacion de arquitecturas MoE con decodificacion especulativa: permite medir el impacto de DFly2 y del enrutado por niveles de VRAM en un MoE real con expertos comprimidos a 4 bpw.
- Despliegue multilingue en ingles, chino y aleman: util para prototipos de atencion o traduccion en esos idiomas en entornos con GPU de consumo.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en 2 x RTX 5070 Ti de 16 GB, Linux, `--gpu-mode split --kv fp8`, con DFly2 activado:

| Metrica | Valor |
|---|---|
| BF16 KLD-100 (mediana) | 0,1741 (0,0241) |
| BF16 Top-1 | 87,05 % |
| WikiText-2 PPL | 19,66 (BF16 de referencia: 18,42) |
| Prefill pp8192 | 1.265,5 tok/s |
| Decode struct | 102,5 tok/s |
| Decode conv | 58,4 tok/s |
| Decode prose | 61,9 tok/s |
| NIAH 26K | superado, 0 bucles |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el paquete coloca 5.945 slots de expertos directamente en VRAM con 2 x 16 GB; el tronco denso va en Q8_0/BF16 y el Engram (59,01 GiB) se transmite desde NVMe sin ocupar VRAM ni RAM extra con `--engram-io direct`.
- RAM recomendada: 128 GB para mantener la arena de expertos activa (71,2 GiB) residente al 100 % y evitar derrame a disco.
- GPU recomendadas: 2 x RTX 5070 Ti de 16 GB es la configuracion medida; no hay datos publicados para A100, H100 u otras GPU.
- Cabe en GPU de consumo: si, en el par de RTX 5070 Ti citado (32 GB totales en modo split).
- Almacenamiento: archivo `.basalt` de 138,59 GiB (repo de 148,8 GB) mas el flujo Engram en NVMe.
- Opciones de despliegue: exclusivamente el runtime Basalt (github.com/jesdga95/basalt) con soporte STQ PAIR1 v8, que todavia no esta integrado en upstream. No hay soporte de vLLM, llama.cpp, Ollama ni TGI documentado.
- Latencia y throughput: 1.265,5 tok/s de prefill (pp8192) y 58,4-102,5 tok/s de decodificacion segun el modo, en la configuracion medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash-STQ-Basalt (esta ficha) | no disponible (MoE 41 x 512 expertos) | no disponible (NIAH 26K) | KLD-100 0,1741; Top-1 87,05 %; PPL 19,66 | Tencent Hy License v1.0 | Experimental, sin PR publico de motor |
| Hy4-flash-Hybrid-Q4_K-Q3_K-Basalt | no disponible | no disponible | no disponible | Tencent Hy License v1.0 | Ejecutable hoy en Basalt upstream |
| Hy4-flash-Hybrid-Q6_K-NVFP4-Basalt | no disponible | no disponible | no disponible | Tencent Hy License v1.0 | Ejecutable hoy en Basalt upstream |
| tencent/Hy4-flash (BF16) | no disponible | no disponible | PPL WikiText-2 18,42 (referencia) | Tencent Hy License v1.0 | Modelo base oficial |

## Limitaciones y advertencias

- Estado experimental: no hay soporte en el motor Basalt upstream ni PR publico para compilar o probar el archivo; la model card desaconseja explicitamente descargarlo para produccion o pruebas generales.
- Licencia Tencent Hy License v1.0: es una licencia "other" con condiciones propias; hay que revisar el texto antes de cualquier uso comercial.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o tasas de alucinacion; la perplejidad de 19,66 frente a 18,42 en BF16 indica una degradacion moderada de calidad respecto al modelo original.
- Dependencia de hardware especifico: las metricas se han medido solo en 2 x RTX 5070 Ti con 128 GB de RAM y NVMe; el rendimiento en otras configuraciones no esta documentado.
- Dependencia del runtime Basalt y de kernels propios (CUDA/AVX2): sin esos parches no es posible ejecutar el paquete.
- Cobertura de idiomas: solo se declaran en, zh, de y multilingual; no hay evaluacion por idioma.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento, por lo que no deben asumirse en produccion.
- El modelo base puede heredar sesgos de sus datos de entrenamiento, no detallados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/florian862-art/Hy4-flash-STQ-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Repositorio Basalt: https://github.com/jesdga95/basalt
- PR de integracion STQ PAIR1/v8: https://github.com/jesdga95/basalt/pull/1793
- PR de integracion STQ PAIR1/v8 (segundo): https://github.com/jesdga95/basalt/pull/1887
- PR multi-GPU peer: https://github.com/jesdga95/basalt/pull/2215
- PR kernels AVX2 y enrutado VRAM: https://github.com/jesdga95/basalt/pull/2422
- Contribuciones del autor: https://github.com/jesdga95/basalt/pulls?q=is%3Apr+is%3Amerged+author%3Aflorian862-art
- Perfil del autor: https://huggingface.co/florian862-art
- Alternativa ejecutable Q4_K/Q3_K: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q4_K-Q3_K-Basalt
- Alternativa ejecutable Q6_K/NVFP4: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q6_K-NVFP4-Basalt
- Ko-fi del autor: https://ko-fi.com/florian862art
