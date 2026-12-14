# MediaAtlas/Qwen4-35B-A3B-Slovenian

## Resumen
Qwen4-35B-A3B-Slovenian es un ajuste fino del modelo base Qwen/Qwen4-35B-A3B, desarrollado por MediaAtlas. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, especializado en esloveno mediante preentrenamiento continuado sobre textos eslovenos y posterior entrenamiento de instrucciones sobre un corpus con licencia limpia para uso comercial.

El modelo resuelve la brecha de calidad del esloveno en un modelo de gran tamano: parte de un base multilingue de Qwen y lo adapta a tareas de conversacion, traduccion EN↔SL, razonamiento, morfologia, codigo y llamada de herramientas (tool calling). Mantiene las capacidades multimodales del base (pipeline image-text-to-text) y conserva vision y MTP bit a bit respecto al original.

Es relevante ahora porque demuestra que un ajuste fino selectivo (LoRA de rango 256 sobre atencion y Gated DeltaNet, fusionado en los pesos base) puede mejorar sustancialmente tareas especificas del esloveno, superando en tool calling y morfologia a un modelo esloveno dedicado de 27B (Sraka v3), aunque queda por detras en comprension lectora y razonamiento. La licencia Apache 2.0 y la ausencia de datos NC en el corpus lo hacen apto para produccion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4, con Gated DeltaNet, atencion dispersa e indexador) |
| Parametros totales | 56.823.261.843 (pesos completos en el Hub); 35B segun model card |
| Parametros activos | 3B por token |
| Longitud de contexto | no disponible (entrenamiento con filas de hasta 16.384 tokens en instrucciones) |
| Tipos de cuantizacion | no disponible (pesos en BF16; safetensors) |
| Idiomas soportados | Esloveno (sl), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); pesos completos fusionados, sin adaptador |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Qwen4 MoE con 35B parametros totales y 3B activos, incluyendo mecanismos de atencion Gated DeltaNet, enrutador de expertos, indexador de atencion dispersa, vision y Multi-Token Prediction (MTP). El ajuste se realizo en dos fases. Primero, preentrenamiento continuado sobre Wikipedia eslovena, Wikipedia traducida automaticamente e identidad, durante 1 epoca, con documentos empaquetados en filas de 2048 tokens sin cruzar limites de documento, usando LoRA BF16 de rango 256 en atencion y Gated DeltaNet y rango 16 por cada uno de los 256 expertos, posteriormente fusionado en la base.

Segundo, entrenamiento de instrucciones sobre 151.940 conversaciones (206M tokens), con conversaciones completas empaquetadas en filas de hasta 16.384 tokens y perdida solo en respuestas del asistente, durante 1 epoca. Las trayectorias agenticas largas (Nemotron, Toucan) se incluyeron completas sin truncar. Se dejaron intactos los embeddings de tokens, la tabla n-gram, el enrutador de expertos, el indexador de atencion dispersa, la vision y el MTP; vision y MTP son identicos bit a bit a la base (MTP de la actualizacion de Qwen del 2026-12-07).

## Capacidades
- Generacion de texto y conversacion multi-turno en esloveno e ingles.
- Traduccion bidireccional EN↔SL.
- Razonamiento y comprension de texto (con modo de razonamiento controlable via `reasoning_effort`).
- Tool calling y function calling con esquemas de funciones y herramientas MCP reales.
- Razonamiento agentico de multiples pasos (trayectorias agenticas).
- Morfologia eslovena: formacion de formas, reconocimiento, uso en oracion y correccion.
- Generacion de codigo.
- Capacidades multimodales de imagen a texto (heredadas del base, sin modificar).
- Modo de razonamiento desactivable (`reasoning_effort: off`) para respuestas directas.

## Casos de uso
- Atencion al cliente en esloveno: el modelo gestiona conversaciones multi-turno con contexto amplio y puede desactivar el razonamiento para respuestas rapidas, adecuado para entornos de soporte con usuarios eslovenoparlantes.
- Traduccion EN↔SL en produccion: entrenado especificamente en pares de traduccion, util para localizacion de documentacion, contenido web y comunicaciones internas.
- Agentes con tool calling: la mejora en seleccion de herramienta (0,843 frente a 0,704 del base) y en argumentos (0,594 frente a 0,481) lo hace apto para pipelines de agentes que invocan APIs y herramientas MCP en esloveno.
- Correccion y generacion morfologica: con 0,703 en Sloleks estricto frente a 0,213 del base, sirve para herramientas de edicion, correctores ortograficos y generacion de formas flexionadas en esloveno.
- Generacion de codigo asistida: soporta codigo y tool calling, integrable en pipelines de CI/CD y asistentes de desarrollo.
- Procesamiento de documentos con imagen: al conservar la vision del base, puede extraer y describir contenido de imagenes en flujos documentales en esloveno.
- Razonamiento agentico multi-paso: las trayectorias largas sin truncar durante el entrenamiento permiten tareas de planificacion y ejecucion encadenada.

## Benchmarks y rendimiento
Resultados de la model card (conjuntos congelados, razonamiento desactivado, decodificacion greedy):

| Benchmark | Qwen4-35B-A3B | Qwen4-35B-A3B-Slovenian | Sraka v3 (27B) |
|---|---:|---:|---:|
| SLE loglik | 0,603 | 0,654 | 0,671 |
| SLE generativo | 0,796 | 0,842 | 0,874 |
| SI-NLI loglik | 0,748 | 0,759 | 0,848 |
| SI-NLI generativo (F1) | 0,794 | 0,796 | 0,838 |
| Tool calling: seleccion de herramienta | 0,704 | 0,843 | 0,798 |
| Tool calling: argumentos | 0,481 | 0,594 | 0,566 |
| Sloleks (estricto) | 0,213 | 0,703 | 0,467 |

En el conjunto completo con fuente apigen (n=2413): seleccion de herramienta 0,821 / argumentos 0,651 (base 0,700 / 0,549; Sraka v3 0,745 / 0,588). Sraka v3 se midio sobre una version algo mas antigua del mismo conjunto (n=2471).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial; con 56.823 millones de parametros en BF16 los pesos ocupan aproximadamente 113,7 GB, por lo que la inferencia en precision completa requiere multiples GPU.
- GPU recomendadas: para BF16, configuraciones multi-GPU tipo A100 80GB o H100; el despliegue de referencia usa vLLM con `vllm/vllm-openai:qwen4`.
- Cabe en GPU de consumo: no en BF16; requeriria cuantizacion (no documentada en la informacion disponible) para acercarse a GPUs de consumo.
- Opciones de despliegue: vLLM (documentado en la model card); llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles; al ser MoE con 3B activos por token, el coste computacional por token es menor que el de un denso de 35B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Tool calling (sel./args) | Sloleks | Licencia |
|---|---|---:|---|---|---|---|
| Qwen4-35B-A3B-Slovenian | 35B (56,8B en Hub) | 3B | no disponible | 0,843 / 0,594 | 0,703 | Apache 2.0 |
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible | 0,704 / 0,481 | 0,213 | Apache 2.0 |
| Sraka v3 | 27B | denso | no disponible | 0,798 / 0,566 | 0,467 | no disponible |

Frente al base, mejora en todas las metricas reportadas. Frente a Sraka v3, gana en tool calling y morfologia, pero pierde en comprension lectora (SLE) y razonamiento (SI-NLI).

## Limitaciones y advertencias
- Inferior a Sraka v3 en comprension de texto (SLE) y razonamiento (SI-NLI), segun los propios resultados del autor.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas.
- Cobertura limitada a esloveno e ingles; otros idiomas no estan garantizados.
- Longitud de contexto no especificada; el entrenamiento uso filas de hasta 16.384 tokens, lo que puede condicionar el rendimiento mas alla de esa longitud.
- El corpus se selecciono para uso comercial excluyendo conjuntos NC, pero no se detalla la composicion completa ni posibles sesgos heredados del base.
- Pesos completos fusionados (sin adaptador): el repo ocupa 113,7 GB, lo que encarece el almacenamiento y el despliegue.
- Vision y MTP no fueron ajustados; su comportamiento en esloveno depende del base.

## Enlaces
- Hugging Face: https://huggingface.co/MediaAtlas/Qwen4-35B-A3B-Slovenian
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Conjunto SI-NLI: https://huggingface.co/datasets/cjvt/si_nli
- Repositorio vLLM (imagen `vllm/vllm-openai:qwen4`): https://github.com/vllm-project/vllm
