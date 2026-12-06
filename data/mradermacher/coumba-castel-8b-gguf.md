# mradermacher/coumba-castel-8b-GGUF

## Resumen

Coumba-castel-8b es un modelo de traduccion automatica especializado en wolof (wo) e ingles (en), desarrollado por cifope y distribuido en formato GGUF por mradermacher. Se construye sobre una base Qwen3 de 8.190.735.360 parametros (aproximadamente 8,2 mil millones) y se afina mediante LoRA para la tarea de traduccion bidireccional entre wolof e ingles. El modelo resuelve un problema concreto: la escasez de recursos de traduccion de alta calidad para el wolof, una lengua hablada por mas de 10 millones de personas principalmente en Senegal, Gambia y Mauritania.

La relevancia actual del modelo radica en que combina una arquitectura transformer moderna (Qwen3) con un ajuste fino especifico para un par de idiomas de bajos recursos, empaquetado en cuantizaciones GGUF que permiten su despliegue en hardware de consumo. El repositorio de mradermacher ofrece 12 variantes de cuantizacion, desde Q2_K (3,4 GB) hasta f16 (16,5 GB), lo que facilita la inferencia local con llama.cpp u Ollama.

La licencia CC-BY-NC-SA-4.0 restringe el uso comercial, lo que limita su aplicacion en productos de pago sin autorizacion expresa. El modelo esta etiquetado como conversacional y compatible con endpoints, y su pipeline declarado es translation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3, ajuste fino con LoRA) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | wolof (wo), ingles (en) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3, un transformer decoder-only con atencion por causalidad estandar. Sobre esta base, cifope aplico un ajuste fino mediante LoRA (Low-Rank Adaptation) para especializar el modelo en la tarea de traduccion wolof-ingles. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en la informacion proporcionada.

La innovacion principal reside en la adaptacion de un modelo multilingue de proposito general a un par de idiomas de bajos recursos mediante LoRA, lo que reduce el coste computacional del ajuste fino y preserva las capacidades base del modelo. El repositorio de mradermacher realiza una conversion estatica a GGUF (convert_type: hf) con cuantizaciones de tipo K e IQ, sin cuantizaciones ponderadas por imatrix disponibles en el momento de la publicacion.

## Capacidades

- Traduccion bidireccional wolof-ingles e ingles-wolof.
- Generacion de texto conversacional en ambos idiomas.
- Capacidades inheridas del modelo base Qwen3, incluyendo razonamiento y generacion de texto general (no verificadas especificamente para este ajuste).
- Soporte de tool calling / function calling: no disponible (no confirmado en la informacion).
- Soporte de agentes y razonamiento multi-paso: no disponible (no confirmado).
- Capacidades multilingues limitadas a wolof e ingles segun la model card.
- Modo thinking: no disponible (no se menciona en la informacion).

## Casos de uso

- Traduccion de documentos oficiales y administrativos entre wolof e ingles: el modelo puede procesar textos legales o gubernamentales, facilitando el acceso a servicios publicos a hablantes de wolof. Su ajuste especifico supera a modelos genericos en este par de idiomas.
- Localizacion de contenido web y aplicaciones moviles al wolof: util para ONGs, medios de comunicacion y empresas que necesiten ofrecer interfaces en wolof, con cuantizaciones Q4_K_M (5,1 GB) desplegables en servidores modestos.
- Atencion al cliente en wolof: el modelo puede gestionar conversaciones multi-turno en wolof e ingles, permitiendo a empresas senegalesas atender a usuarios en su lengua materna sin depender de traductores humanos.
- Investigacion linguistica y preservacion del wolof: util para crear corpus paralelos, analizar estructuras gramaticales o generar material didactico, gracias a su especializacion en este par de idiomas.
- Subtitulado y traduccion de contenido audiovisual: el modelo puede traducir transcripciones de video o audio entre wolof e ingles, integrándose en pipelines de postproduccion con llama.cpp para procesamiento por lotes.
- Educacion y aprendizaje de idiomas: puede emplearse como herramienta de practica de traduccion para estudiantes de wolof o ingles, con cuantizaciones ligeras (Q2_K, 3,4 GB) ejecutables en portatiles.
- Traduccion en entornos con recursos limitados: las cuantizaciones Q4_K_S (4,9 GB) permiten desplegar el modelo en GPUs de consumo como la RTX 3060 o 4060, facilitando su uso en oficinas o centros educativos con hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4 GB (Q2_K), 4,9-5,1 GB (Q4_K_S/Q4_K_M), 6,8 GB (Q6_K), 8,8 GB (Q8_0) y 16,5 GB (f16), segun el tamano de cada cuantizacion.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB para cuantizaciones altas; A100 o H100 para despliegues de alta concurrencia con f16.
- Cabe en GPU de consumo: si, practicamente todas las cuantizaciones hasta Q8_0 caben en GPUs con 8-12 GB de VRAM; f16 requiere 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| coumba-castel-8b | 8,2B | no disponible | wo, en | CC-BY-NC-SA-4.0 | GGUF, safetensors |
| Qwen3-8B (base) | 8,2B | no disponible | multilingue | Apache 2.0 (tipica de Qwen) | safetensors, GGUF |
| NLLB-200 (200 idiomas) | 600M-54B | 512 tokens | 200 idiomas | CC-BY-NC-4.0 | safetensors |
| M2M-100 (418M-12B) | 418M-12B | 1024 tokens | 100 idiomas | MIT | safetensors |

La comparativa con NLLB-200 y M2M-100 es relevante porque ambos son modelos de traduccion multilingue que incluyen el wolof entre sus idiomas, aunque con menor especializacion. coumba-castel-8b ofrece un ajuste especifico para wolof-ingles que probablemente supera a estos modelos genericos en ese par, pero carece de cobertura multilingue amplia. Frente a Qwen3-8B base, coumba-castel-8b sacrifica generalidad por especializacion en traduccion.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial sin autorizacion expresa; cualquier obra derivada debe compartirse bajo la misma licencia.
- Sesgos conocidos: no se documentan en la informacion, pero al entrenarse sobre datos de wolof e ingles puede reflejar sesgos culturales y linguisticos de las fuentes utilizadas.
- Riesgo de alucinacion: inherente a los modelos generativos; en traduccion puede producir terminos inventados o traducciones inexactas, especialmente en dominios tecnicos o especializados.
- Limitaciones de contexto: no se especifica la longitud de contexto; el modelo base Qwen3 suele soportar contextos amplios, pero no se confirma para este ajuste.
- Limitaciones de idioma: solo wolof e ingles; no se garantiza un rendimiento adecuado en otros idiomas, aunque el modelo base sea multilingue.
- Caveat para produccion: las cuantizaciones Q2_K y Q3_K_M pueden degradar la calidad de traduccion; se recomienda Q4_K_M o superior para uso en produccion.
- No hay cuantizaciones ponderadas por imatrix disponibles, lo que puede afectar la calidad en comparacion con cuantizaciones optimizadas.
- El modelo esta etiquetado como conversacional, pero su pipeline principal es translation; no se confirman capacidades de tool calling o agentes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/coumba-castel-8b-GGUF
- Modelo base: https://huggingface.co/cifope/coumba-castel-8b
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#coumba-castel-8b-GGUF
- README de referencia para GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
