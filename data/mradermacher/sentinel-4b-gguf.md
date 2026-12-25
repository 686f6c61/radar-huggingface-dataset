# mradermacher/Sentinel-4B-GGUF

## Resumen

Sentinel-4B-GGUF es la colección de cuantizaciones en formato GGUF del modelo Sentovara/Sentinel-4B, publicada por mradermacher. El modelo base es un transformer de 4.326.350.848 parámetros (aproximadamente 4,3 mil millones) etiquetado con la arquitectura qwen3_5, especializado en function calling, tool use, agentes y conversaciones multi-turno.

El modelo está orientado al uso de herramientas y a la interacción multi-turno en inglés. Se ha ajustado sobre una mezcla de datasets de function calling: Sentovara/tool-worlds-v1, Salesforce/xlam-function-calling-60k, Team-ACE/ToolACE, prem-research/Funcdex-MT-Function-Calling, NousResearch/hermes-function-calling-v1 y glaiveai/glaive-function-calling-v2.

La relevancia de esta publicación radica en que permite ejecutar un modelo de 4,3B especializado en agentes en hardware de consumo mediante llama.cpp u Ollama, con cuantizaciones desde Q2_K (2,1 GB) hasta f16 (8,8 GB), bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta qwen3_5 según el autor) |
| Parámetros totales | 4.326.350.848 |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, más mmproj Q8_0 y f16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en transformers/safetensors) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base Sentovara/Sentinel-4B emplea una arquitectura de tipo transformer, etiquetada como qwen3_5, con 4.326.350.848 parámetros. La model card de la cuantización no detalla el número de capas, dimensión de atención, ni si incorpora mecanismos como atención lineal o decodificación especulativa.

El ajuste se realizó sobre seis datasets de function calling y tool use: Sentovara/tool-worlds-v1, Salesforce/xlam-function-calling-60k, Team-ACE/ToolACE, prem-research/Funcdex-MT-Function-Calling, NousResearch/hermes-function-calling-v1 y glaiveai/glaive-function-calling-v2. No se especifica el número total de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron fases de RLHF o DPO. Esta publicación de mradermacher contiene únicamente cuantizaciones estáticas del modelo base, sin cuantizaciones ponderadas ni imatrix disponibles en el momento de su publicación.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Function calling y tool use: el ajuste sobre datasets específicos de llamadas a funciones sugiere capacidad para generar llamadas estructuradas a herramientas.
- Soporte para agentes y razonamiento multi-paso, según las etiquetas agents y multi-turn.
- Compatibilidad con endpoints de inferencia (etiqueta endpoints_compatible).
- Capacidades multimodales: el repositorio incluye ficheros mmproj (Q8_0 y f16) descritos como "multi-modal supplement", lo que indica soporte de entrada multimodal en formato GGUF, aunque la model card no detalla qué modalidades concretas.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Orquestación de agentes con llamadas a funciones: el modelo puede generar llamadas estructuradas a APIs y herramientas gracias a su ajuste sobre datasets como xlam-function-calling-60k y ToolACE, integrándose como planificador en pipelines de agentes.
- Asistentes conversacionales multi-turno: las etiquetas multi-turn y conversational indican que el modelo mantiene el estado de conversaciones con múltiples intercambios y llamadas a herramientas intermedias.
- Automatización de flujos con herramientas externas en local: al disponer de cuantizaciones GGUF de 2,1 a 8,8 GB, puede desplegarse en estaciones de trabajo sin GPU de datacenter para ejecutar agentes que consultan APIs internas.
- Prototipado rápido de sistemas de function calling: con cuantizaciones Q4_K_S y Q4_K_M (2,7-2,9 GB) se puede validar el comportamiento de llamadas a funciones en un portátil antes de escalar a modelos mayores.
- Enrutamiento de consultas a herramientas en asistentes de desarrollo: el modelo puede decidir qué función invocar (búsqueda, ejecución de código, consulta a base de datos) en pipelines de CI/CD o entornos de IDE.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece doce cuantizaciones distintas del mismo modelo, lo que permite medir el impacto de la cuantización en la precisión de las llamadas a funciones en un caso de uso concreto.
- Servicio de inferencia compatible con endpoints: la etiqueta endpoints_compatible facilita su despliegue tras una API compatible con el esquema de endpoints de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~2,1 GB; Q3_K_S ~2,2 GB; Q3_K_M ~2,5 GB; Q3_K_L e IQ4_XS ~2,7 GB; Q4_K_S ~2,7 GB; Q4_K_M ~2,9 GB; Q5_K_S ~3,2 GB; Q5_K_M ~3,3 GB; Q6_K ~3,7 GB; Q8_0 ~4,7 GB; f16 ~8,8 GB. A estos tamaños hay que sumar el espacio de la caché KV según la longitud de contexto y, si se usa entrada multimodal, los ficheros mmproj (0,5-0,8 GB).
- GPU recomendadas: no hay recomendaciones publicadas. Por tamaño, las cuantizaciones Q4_K_M y Q5_K_M caben en GPUs de consumo con 6-8 GB de VRAM; Q8_0 requiere alrededor de 6-8 GB; f16 requiere GPUs de 12 GB o superiores (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090) o GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: sí, al menos con cuantizaciones Q2_K a Q5_K_M en GPUs de 4-8 GB de VRAM, y Q8_0/f16 en GPUs de 8-12 GB o superiores.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF; el modelo base también puede servirse con transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la información proporcionada. La única referencia directa es el modelo base sin cuantizar Sentovara/Sentinel-4B, del que esta publicación es una conversión a GGUF.

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sentinel-4B-GGUF (esta publicación) | 4.326.350.848 | No disponible | Apache 2.0 | GGUF | Cuantizaciones estáticas de Sentinel-4B |
| Sentovara/Sentinel-4B | 4.326.350.848 | No disponible | Apache 2.0 | transformers (safetensors) | Modelo base original |

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de inglés (en); el rendimiento en castellano u otros idiomas no está documentado.
- Sesgos conocidos: no se documentan sesgos específicos, pero los datasets de function calling pueden introducir sesgos en los esquemas de herramientas y en los dominios cubiertos (Xlam, ToolACE, Glaive, Hermes, Funcdex y tool-worlds-v1).
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; en modelos especializados en llamadas a funciones, el riesgo principal es la generación de llamadas a herramientas inexistentes o con argumentos incorrectos.
- Contexto: la longitud de contexto no está especificada, lo que impide garantizar el comportamiento en conversaciones largas o con muchas herramientas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de ajuste (especialmente los de terceros como Salesforce, Team-ACE, NousResearch y glaiveai) si se planea redistribución.
- Cuantizaciones: las cuantizaciones Q2_K y Q3_K pueden degradar la precisión de las llamadas a funciones; el autor recomienda Q4_K_S y Q4_K_M como opciones rápidas y Q6_K/Q8_0 como mejores en calidad. Las cuantizaciones ponderadas/imatriz no estaban disponibles en el momento de la publicación.
- Soporte multimodal: los ficheros mmproj están presentes, pero la model card no documenta qué modalidades ni qué calidad ofrece el soporte multimodal.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente (creada y actualizada el 2026-12-25) sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Sentinel-4B-GGUF
- Modelo base: https://huggingface.co/Sentovara/Sentinel-4B
- Página de resumen de cuantizaciones del autor: https://hf.tst.eu/model#Sentinel-4B-GGUF
- Guía de uso de ficheros GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Página de solicitudes de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
- Dataset Sentovara/tool-worlds-v1: https://huggingface.co/datasets/Sentovara/tool-worlds-v1
- Dataset Salesforce/xlam-function-calling-60k: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Dataset Team-ACE/ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE
- Dataset prem-research/Funcdex-MT-Function-Calling: https://huggingface.co/datasets/prem-research/Funcdex-MT-Function-Calling
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset glaiveai/glaive-function-calling-v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
