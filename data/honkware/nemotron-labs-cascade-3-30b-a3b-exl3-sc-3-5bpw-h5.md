# Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-SC-3.5bpw-H5

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B es un modelo de lenguaje de arquitectura híbrida (atención + Mamba-2 + mezcla de expertos) desarrollado por NVIDIA Labs, orientado a razonamiento, programación agéntica y uso de herramientas. Esta ficha corresponde a una cuantización de terceros realizada por Honkware con el formato EXL3 de ExLlamaV3, a 3,5 bits por peso en modo SC (self-sampled calibration), que reduce el repositorio a 15,0 GB y el requisito de VRAM a unos 13,9 GiB.

La cuantización es relevante porque permite ejecutar un modelo MoE de 30B parámetros totales en GPUs de consumo con 16 GB de VRAM, manteniendo una degradación de perplejidad del +2,32 % frente al modelo sin cuantizar (PPL 8,55 frente a 8,36 en wiki2, 10x2048). El modelo base está publicado por NVIDIA bajo licencia OpenMDW 1.1.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: atención (transformer) + Mamba-2 + MoE (etiqueta `nemotron_h`) |
| Parámetros totales | 30B (según el nombre del modelo base); 7.473.381.440 parámetros en los pesos del repositorio cuantizado |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | EXL3 a 3,5 bpw (SC); la colección del autor ofrece 2,0, 2,5, 3,0, 4,0, 5,0 y 6,0 bpw en SC, además de variantes EXL3 estándar |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 (hereda la del modelo base; la cuantización no añade restricciones) |
| Formato de pesos | safetensors con formato EXL3 (librería `exllamav3`, `custom_code`) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida que combina capas de atención con capas Mamba-2 (state space model) y una mezcla de expertos con expertos compartidos y expertos enrutados. La asignación de bits de la cuantización SC refleja esta estructura: los tensores de atención (`q/k/v/o_proj`, 24 tensores) reciben 6,67 bpw de media; los de Mamba-2 (`in/out_proj`, 46 tensores) 6,24 bpw; los expertos compartidos (`up/down_proj`, 46 tensores) 5,96 bpw; y los expertos MoE enrutados (`up/down_proj`, 5888 tensores) solo 3,37 bpw. Esta distribución concentra la precisión en las capas más sensibles y comprime agresivamente los expertos enrutados, que son la mayor parte del peso.

La receta de cuantización usa EXL3 con codebook `mul1`, 5 bits de cabeza, out-scales automáticos, 250 filas y 2048 columnas de calibración con traza auto-muestreada, y ExLlamaV3 1.7.4. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional y razonamiento, con etiquetas think para modos de razonamiento extendido.
- Programación agéntica (`agentic-coding`) y uso de herramientas (`tool-use`), con soporte de function calling.
- Razonamiento multi-paso y ejecución de agentes.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente de programación local: el modelo puede generar, revisar y refactorizar código en un entorno de desarrollo integrado sin conexión, con tool calling para consultar el sistema de archivos o ejecutar pruebas, gracias a su orientación agéntica y a que cabe en una GPU de 16 GB.
- Agente de automatización de tareas: encadenar llamadas a herramientas (APIs, scripts, consultas a bases de datos) en flujos multi-paso; la arquitectura MoE mantiene un coste de inferencia bajo al activar solo una fracción de los expertos.
- Servidor compatible con OpenAI en local: desplegado con TabbyAPI, actúa como sustituto directo de clientes OpenAI en prototipos, pruebas y entornos con requisitos de privacidad.
- Evaluación de modelos y benchmarking: al ofrecerse en una colección de cuantizaciones de 2,0 a 6,0 bpw con métricas KL y PPL publicadas, sirve para estudiar el impacto de la cuantización en tareas de razonamiento y código.
- Chat conversacional con contexto largo: el modelo base está diseñado para conversaciones multi-turno; la ventana exacta no está disponible, pero conviene verificar su tamaño antes de desplegar.
- Investigación en arquitecturas híbridas: su combinación de atención, Mamba-2 y MoE lo hace útil para experimentos sobre eficiencia de inferencia y estrategias de cuantización selectiva por tipo de módulo.
- Generación de código en pipelines de integración continua: integrado vía la API de Python de ExLlamaV3, puede generar parches o documentación en procesos automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización frente al modelo sin cuantizar (PPL de referencia 8,36 en wiki2, 10x2048):

| BPW (SC) | Tamaño | VRAM | med KL | mean KL | p95 KL | PPL | ΔPPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2,0 | 9,0 GB | 8,3 GiB | 0,1455 | 0,3067 | 1,1501 | 9,66 | +15,6 % |
| 2,5 | 10,9 GB | 10,2 GiB | 0,0849 | 0,1775 | 0,6509 | 8,98 | +7,43 % |
| 3,0 | 13,0 GB | 12,1 GiB | 0,0423 | 0,0917 | 0,3292 | 8,62 | +3,08 % |
| 3,5 (este repo) | 15,0 GB | 13,9 GiB | 0,0254 | 0,0560 | 0,1950 | 8,55 | +2,32 % |
| 4,0 | 17,0 GB | 15,8 GiB | 0,0146 | 0,0333 | 0,1160 | 8,42 | +0,76 % |
| 5,0 | 21,0 GB | 19,5 GiB | 0,0072 | 0,0168 | 0,0581 | 8,38 | +0,28 % |
| 6,0 | 24,9 GB | 23,1 GiB | 0,0045 | 0,0119 | 0,0389 | 8,37 | +0,16 % |

## Requisitos de hardware

- VRAM estimada para inferencia: 13,9 GiB para la cuantización de 3,5 bpw, más el espacio de caché KV y de contexto; el autor indica 15,0 GB de tamaño de repositorio.
- GPU recomendadas: tarjetas con al menos 16 GB de VRAM (RTX 4080, RTX 4090, RTX 5080/5090, A4000, L4). Para despliegues de mayor concurrencia, A100 40/80 GB o H100.
- Cabe en GPU de consumo: sí, en modelos con 16 GB o más usando la variante de 3,5 bpw; la de 2,0 bpw (8,3 GiB) cabe en GPUs de 10-12 GB.
- Opciones de despliegue: ExLlamaV3 (API de Python), TabbyAPI (servidor HTTP compatible con OpenAI) y text-generation-webui con el loader ExLlamaV3. No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI para este formato EXL3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B EXL3 3,5 bpw (este) | 30B totales (MoE), 15,0 GB cuantizado | No disponible | PPL 8,55 (+2,32 % vs base) | OpenMDW 1.1 | Hugging Face, formato EXL3 |
| Nemotron-Labs-Cascade-3-30B-A3B EXL3 4,0 bpw | 30B totales (MoE), 17,0 GB | No disponible | PPL 8,42 (+0,76 %) | OpenMDW 1.1 | Hugging Face, formato EXL3 |
| Nemotron-Labs-Cascade-3-30B-A3B sin cuantizar | 30B totales (MoE) | No disponible | PPL 8,36 (referencia) | OpenMDW 1.1 | Hugging Face, safetensors |
| Otros modelos de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La cuantización a 3,5 bpw introduce una degradación medible: +2,32 % de perplejidad y KL medio de 0,0560; para tareas sensibles conviene valorar las variantes de 4,0 o 5,0 bpw.
- Los expertos MoE enrutados se comprimen a 2,5-4 bpw, lo que puede afectar de forma desigual a dominios especializados.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación del modelo base en la documentación disponible; deben consultarse los términos y la documentación de seguridad del repositorio de NVIDIA.
- Restricciones de licencia: se rige por OpenMDW 1.1 del modelo base; es necesario revisar los términos exactos antes de uso comercial.
- El formato EXL3 solo es compatible con ExLlamaV3 y sus frontends (TabbyAPI, text-generation-webui); no es portable a vLLM, llama.cpp u otros motores sin reconversión.
- El repositorio tiene pocas descargas (30) y ningún "like" en el momento de la consulta; es una cuantización comunitaria sin validación externa publicada.
- La longitud de contexto no está documentada en esta ficha; verificarla en el repositorio base antes de desplegar aplicaciones con ventanas largas.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-SC-3.5bpw-H5
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Colección de cuantizaciones SC: https://huggingface.co/collections/Honkware/nemotron-labs-cascade-3-30b-a3b-exl3-sc-6b26d2fb240dc30859631da2
- Colección de cuantizaciones EXL3 estándar: https://huggingface.co/collections/Honkware/nemotron-labs-cascade-3-30b-a3b-exl3-6b26d2fbb00bd45ef861e713
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- BlockQuant: https://github.com/Honkware/blockquant
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
