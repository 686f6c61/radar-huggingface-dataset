# Harsha001/NemoChonk-Flash-422B-A24B-Uncensored-ROCmFPX

## Resumen
NemoChonk-Flash-422B-A24B-Uncensored-ROCmFPX es una cuantizacion GGUF del modelo Mistral 5 Flash (NemoChonk-Flash-422B-A24B-Preview) en su variante sin rechazos (abliterated), publicada por el usuario Harsha001. Se trata de un modelo de mezcla de expertos (MoE) con 422.000 millones de parametros totales y 24.000 millones activos por token, que conserva los 512 expertos por capa sin podar. El archivo unico de 91,5 GB esta disenado para caber en una maquina AMD Strix Halo con 128 GB de memoria unificada.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo de gran escala (422B MoE), una edicion de abliteracion que elimina los mecanismos de rechazo del modelo base, y una cuantizacion agresiva a 1,69 bits por peso mediante el formato ROCmFP4/ROCmIQ1_S del fork ROCmFPX de llama.cpp. El resultado es un modelo que puede ejecutarse en hardware de consumo de gama alta (Strix Halo) pero que exige un runtime especifico y no es compatible con llama.cpp estandar, LM Studio ni Ollama.

Es importante senalar que se trata de un modelo de vista previa (preview), construido sobre pesos preliminares de Mistral, solo texto, y probado unicamente en CPU por el autor. No es un lanzamiento oficial de Mistral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, con 512 expertos por capa e indexador de atencion dispersa |
| Parametros totales | 433.775.172.924 (~422B) |
| Parametros activos | 24B |
| Longitud de contexto | 32.768 tokens recomendados en maquina de 128 GB (ampliable segun memoria) |
| Tipos de cuantizacion | GGUF con receta Q4_0_ROCMFP4_STRIX (expertos en ROCmIQ1_S, indexador en BF16, embedding Q6_K); 1,69 bits por peso |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (un unico archivo de 91,5 GB) |

## Arquitectura y entrenamiento
El modelo base es Mistral 5 Flash (NemoChonk-Flash-422B-A24B-Preview), una arquitectura de mezcla de expertos con 422B parametros totales y 24B activos, que incluye un indexador de atencion dispersa (sparse attention indexer) y 512 expertos por capa. La variante publicada aqui parte de la version abliterated de mrfakename, que elimina los rechazos del modelo original mediante edicion de tensores; el autor verifica que esa edicion sobrevive a la conversion a GGUF en precision completa, aunque no se ha comprobado aun en el archivo cuantizado.

El proceso de cuantizacion consistio en convertir los pesos de mrfakename a GGUF con el conversor del fork ROCmFPX, generar una matriz de importancia (imatrix) a partir de conversaciones de razonamiento y tool-calling escritas por NemoChonk Nano, y cuantizar con `llama-quantize` a la receta Q4_0_ROCMFP4_STRIX: los expertos en ROCmIQ1_S (menos de 2 bits por peso), el indexador de atencion dispersa en BF16, el embedding de tokens en Q6_K y escalas de tensor ROCmFPX. El modelo incluye modo de razonamiento configurable mediante `reasoning_effort` (low/high) y requiere el template de chat propio (`--jinja`) para tool calling.

## Capacidades
- Generacion de texto conversacional y de razonamiento en 12 idiomas.
- Modo de pensamiento (thinking) configurable con `reasoning_effort` en niveles low y high.
- Soporte de tool calling / function calling mediante el template de chat nativo activado con `--jinja`.
- Capacidad de agentes y razonamiento multi-paso, segun los datos de evaluacion del autor sobre chats de tool-calling.
- Generacion de codigo y matematicas (capacidades inferidas del modelo base Mistral 5 Flash; no hay benchmarks publicados en la informacion disponible).
- Modelo solo texto: no hay soporte de vision ni audio en la informacion disponible.
- Variante abliterated: sin mecanismos de rechazo, lo que amplia el rango de respuestas pero elimina salvaguardas de seguridad.

## Casos de uso
- Agentes de tool calling en produccion: el modelo soporta function calling con el template nativo (`--jinja`) y razonamiento multi-paso, adecuado para pipelines de automatizacion que encadenan llamadas a herramientas con contexto de hasta 32K tokens.
- Asistente de programacion local: con 24B parametros activos y modo de razonamiento, puede generar y revisar codigo en entornos sin conexion, siempre que se usen los parametros de muestreo recomendados (temp 1.0, top-p 1.0, min-p 0.005, top-k 0) para evitar repeticiones.
- Investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar el comportamiento de un modelo sin rechazos a gran escala, comparando sus respuestas con el modelo base.
- Despliegue en hardware AMD Strix Halo: el archivo de 91,5 GB cabe en 128 GB de memoria unificada, lo que permite ejecutar un MoE de 422B en una maquina de consumo de gama alta con ROCmFPX.
- Procesamiento multilingue en 12 idiomas: atencion al cliente o generacion de contenido en en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi con un unico modelo.
- Evaluacion de cuantizacion extrema: sirve como caso de estudio de cuantizacion a 1,69 bits por peso con todos los expertos conservados, util para investigar el compromiso entre tamano y calidad (perplejidad 3,091 frente a 2,239 en precision completa en chats de agentes).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de fidelidad de la cuantizacion frente a los pesos de precision completa de mrfakename, medidas en CPU:

| Metrica | Precision completa | Strix build 91,5 GB |
|---|---:|---:|
| Perplejidad (chats de agentes y tool-calling) | 2,239 | 3,091 |
| KL divergence (chats de agentes) | 0 | 0,438 |
| Mismo token top (chats de agentes) | 100% | 81,2% |
| Perplejidad (texto en ingles) | 3,037 | 7,795 |
| KL divergence (texto en ingles) | 0 | 1,097 |
| Mismo token top (texto en ingles) | 100% | 65,7% |

El autor indica que, con menos de 2 bits por peso en los expertos, el archivo es un paso claro por debajo del modelo completo, especialmente en prosa en ingles.

## Requisitos de hardware
- VRAM/memoria: 91,5 GB para el archivo de pesos; en una maquina de 128 GB de memoria unificada se recomienda empezar con contexto de 32K y aumentarlo si la memoria lo permite.
- GPU recomendadas: AMD Strix Halo con 128 GB de memoria unificada (objetivo principal del build); el autor solo ha probado en CPU.
- Compatibilidad con GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPU consumer convencionales; esta disenado para memoria unificada de 128 GB.
- Opciones de despliegue: exclusivamente el fork ROCmFPX de llama.cpp (Vulkan o HIP/ROCm, con `-DAMDGPU_TARGETS=gfx1151` para Strix Halo), version `main` del 18 de diciembre de 2026 o posterior. No es compatible con llama.cpp estandar, LM Studio ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Uncensored-ROCmFPX | 422B totales / 24B activos | 32K recomendado | mistral-5-ecosystem-open-weight-license | GGUF solo para ROCmFPX |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | no disponible | mistral-5-ecosystem-open-weight-license | Pesos oficiales de vista previa |
| mrfakename/NemoChonk-Flash-422B-A24B-Preview-abliterated | 422B totales / 24B activos | no disponible | mistral-5-ecosystem-open-weight-license | Pesos abliterated en precision completa |

Los tres modelos comparten arquitectura y licencia; la diferencia principal es el formato (GGUF cuantizado a 1,69 bits frente a precision completa) y la compatibilidad de runtime (ROCmFPX frente a llama.cpp estandar). No se dispone de datos de benchmarks comparativos entre ellos en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo de vista previa: construido sobre pesos preliminares de Mistral; el autor actualizara el repositorio si se publican los pesos finales.
- Solo texto: sin capacidades de vision ni audio.
- Compatibilidad restringida: requiere ROCmFPX `main` del 18 de diciembre de 2026 o posterior; no carga en llama.cpp estandar, LM Studio ni Ollama.
- Calidad reducida por la cuantizacion: perplejidad 7,795 frente a 3,037 en texto en ingles (2,6 veces mayor) y solo 65,7% de coincidencia en el token top; el autor lo describe como un paso claro por debajo del modelo completo, especialmente en prosa.
- Variante abliterated: sin mecanismos de rechazo; puede generar contenido danino y no es adecuada para aplicaciones con requisitos de seguridad sin filtros adicionales.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluaciones especificas publicadas.
- Licencia restrictiva: la Mistral 5 Ecosystem Open-Weight License exige licencia de Mistral a empresas con mas de 1.000 millones de USD de ingresos anuales y a cualquiera que ofrezca el modelo como servicio.
- La edicion de abliteracion no se ha verificado en el archivo cuantizado (solo en precision completa).
- Parametros de muestreo obligatorios: si no se aplican temp 1.0, top-p 1.0, min-p 0.005 y top-k 0, el modelo puede repetirse en prompts largos de codigo.
- Solo probado en CPU por el autor; el rendimiento en GPU Strix Halo no esta documentado.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Harsha001/NemoChonk-Flash-422B-A24B-Uncensored-ROCmFPX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Version abliterated de mrfakename: https://huggingface.co/mrfakename/NemoChonk-Flash-422B-A24B-Preview-abliterated
- Fork ROCmFPX de llama.cpp: https://github.com/HV3002/ROCmFPX
- Licencia: LICENSE.md en el repositorio de Hugging Face
