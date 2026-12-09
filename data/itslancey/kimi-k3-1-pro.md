# itslancey/Kimi-K3.1-Pro

## Resumen

Kimi K3.1 Pro es un modelo de pesos abiertos, nativamente multimodal y orientado a tareas de agente, desarrollado por Moonshot AI. Se presenta como el modelo mas capaz de la clase 3T de la compania y como el primer miembro de la serie K3.1. Se obtiene mediante post-entrenamiento a partir de Kimi K3 con aprendizaje por refuerzo conjunto a gran escala sobre cientos de dominios de aplicacion, y anade mejoras sustanciales en programacion, creacion 3D, investigacion financiera, exactitud factica y capacidades agenticas.

Arquitectura Mixture-of-Experts (MoE) con 2,8 billones de parametros totales (2.780.110.363.392 segun los pesos en safetensors) y 104.000 millones de parametros activos por token. Consta de 93 capas (1 densa) y una composicion de atencion hibrida de 69 capas KDA y 24 capas Gated DSA. La ventana de contexto alcanza 1 millon de tokens, lo que lo situa en la liga de modelos de contexto ultralargo.

El repositorio publicado por el usuario `itslancey` ocupa 1.561,4 GB y usa cuantizacion de 8 bits mediante `compressed-tensors`, con pesos en safetensors y codigo personalizado. Es relevante ahora porque combina escala de 3T, contexto de 1M y multimodalidad nativa en un unico checkpoint abierto, algo poco habitual en modelos de esta categoria. No obstante, la licencia es propia (`kimi-k3.1-pro`) y el despliegue exige infraestructura muy especializada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion hibrida: 69 capas KDA + 24 capas Gated DSA |
| Parametros totales | 2,8 T (2.780.110.363.392) |
| Parametros activos | 104 B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 8 bits (compressed-tensors); no se detallan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | kimi-k3.1-pro (licencia propia, `license: other`) |
| Formato de pesos | safetensors (con `compressed-tensors`), codigo personalizado |

Otros datos de arquitectura relevantes: 93 capas (1 densa), dimension oculta de atencion 7168, 96 cabezas de atencion, dimension de cabeza de indice DSA 128, 32 cabezas de indice DSA, top-K DSA de 2048, dimension latente MoE 3584, dimension oculta MoE por experto 3072, 896 expertos, 16 expertos seleccionados por token, 2 expertos compartidos y vocabulario de 160K tokens.

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 896 expertos, de los cuales se activan 16 por token mas 2 compartidos, lo que da los 104.000 millones de parametros activos sobre un total de 2,8 billones. La atencion no es uniforme: combina 69 capas KDA (atencion lineal) con 24 capas Gated DSA, una atencion dispersa con indice que selecciona un top-K de 2048 posiciones. Esta mezcla busca mantener coste subcuadratico en contextos de hasta 1 millon de tokens, donde una atencion densa clasica seria prohibitiva en memoria y computo. La dimension latente MoE de 3584 y la dimension por experto de 3072 indican un diseno de expertos relativamente estrechos para contener el coste de activacion.

El entrenamiento parte de Kimi K3 y aplica post-entrenamiento con aprendizaje por refuerzo conjunto a gran escala sobre cientos de dominios downstream, segun la model card. No se especifican en la informacion disponible el numero de tokens de preentrenamiento, la composicion exacta del dataset ni los detalles del pipeline de RLHF/DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa. La multimodalidad es nativa (pipeline `image-text-to-text`), aunque la model card no detalla la arquitectura del codificador visual.

## Capacidades

- Generacion de texto y razonamiento de proposito general con contexto de hasta 1 millon de tokens.
- Capacidades de programacion reforzadas mediante RL sobre dominios de codigo.
- Creacion 3D, segun la model card.
- Investigacion financiera y analisis de documentos extensos.
- Mejora declarada en exactitud factica.
- Capacidades agenticas: razonamiento multi-paso y ejecucion de tareas de agente.
- Entrada de imagen y texto (pipeline image-text-to-text), con salida de texto.
- Conversacional multi-turno (tag `conversational`).
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (thinking mode): no confirmado en la informacion disponible.

## Casos de uso

- Analisis de repositorios completos: con 1M de tokens de contexto, el modelo puede ingerir una base de codigo entera y responder preguntas de arquitectura, dependencias o deuda tecnica sin trocear el codigo.
- Agentes de ingenieria de software: integrado en pipelines de CI/CD para revisar pull requests, proponer parches y ejecutar razonamiento multi-paso sobre el historial de errores, aprovechando sus capacidades agenticas y de codigo.
- Investigacion financiera: procesar informes anuales, transcripciones de resultados y estados financieros de varios ejercicios en una sola ventana y extraer comparativas con trazabilidad de fuentes.
- Atencion al cliente con contexto largo: gestionar conversaciones multi-turno con historial extenso y documentacion de producto adjunta, gracias a la ventana de 1M tokens y a la mejora en exactitud factica.
- Creacion 3D asistida: generar y describir escenas o assets 3D a partir de especificaciones textuales e imagenes de referencia, aprovechando la multimodalidad nativa.
- Procesamiento de documentos escaneados: combinar entrada de imagen y texto para extraer datos de facturas, contratos o formularios junto con su interpretacion semantica.
- Asistentes de investigacion academica: resumir y relacionar decenas de papers en una unica pasada de contexto, con razonamiento multi-paso sobre las citas cruzadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1.561,4 GB en cuantizacion de 8 bits. La inferencia requiere un cluster multi-GPU; no cabe en ninguna GPU individual.
- GPU recomendadas: nodos con multiples H100 (80 GB) o H200; el checkpoint de 8 bits exige del orden de 20 GPU de 80 GB solo para los pesos, mas memoria para KV cache y activaciones.
- GPU de consumo: no es viable en RTX 4090, RTX 3090 ni similares, ni siquiera con cuantizaciones agresivas dadas las dimensiones del modelo.
- Opciones de despliegue: la model card apunta a `transformers` con codigo personalizado y a la API de Kimi; el soporte en vLLM, llama.cpp, Ollama o TGI no esta confirmado en la informacion disponible.
- Latencia y throughput: no disponibles. El coste por token vendra dominado por los 104.000 millones de parametros activos y por el mecanismo de atencion dispersa en contextos largos.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi K3.1 Pro | 2,8 T | 104 B | 1M | kimi-k3.1-pro (propia) | Pesos abiertos en HF |
| Kimi K3 (base) | no disponible | no disponible | no disponible | no disponible | Referenciado como base del post-entrenamiento |
| Alternativas de clase 3T | no disponible | no disponible | no disponible | no disponible | No disponible |

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos competidores comparables, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Licencia propia `kimi-k3.1-pro` con `license: other`: es imprescindible revisar los terminos antes de cualquier uso comercial; no es una licencia open source estandar.
- Riesgo de alucinacion: aunque la model card declara mejoras en exactitud factica, no hay benchmarks publicados que lo verifiquen de forma independiente.
- Idiomas soportados no documentados: no se puede garantizar calidad fuera de los idiomas principales sin evaluacion propia.
- Requisitos de infraestructura extremos: 1,5 TB de pesos en 8 bits y necesidad de multiples aceleradores; el coste operativo es muy alto.
- Contexto de 1M tokens: la atencion dispersa Gated DSA y KDA mitiga el coste, pero la calidad en el extremo de la ventana no esta validada con datos publicos.
- Soporte de tool calling y modo thinking no confirmados: conviene validarlos antes de disenar agentes en produccion.
- Repositorio de terceros: el checkpoint esta publicado por el usuario `itslancey`, no por la organizacion oficial `moonshotai`, con 0 descargas y 0 likes; conviene verificar integridad y procedencia frente al repositorio oficial.
- Codigo personalizado (`custom_code`): requiere `trust_remote_code` y revision del codigo antes de ejecutarlo en entornos sensibles.

## Enlaces

- Hugging Face (repositorio consultado): https://huggingface.co/itslancey/Kimi-K3.1-Pro
- Organizacion oficial en Hugging Face: https://huggingface.co/moonshotai
- Blog tecnico: https://www.kimi.ai/blog/kimi-k3-1-pro
- Quickstart de API: https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart
- Web oficial: https://www.kimi.ai
- Pagina de Moonshot AI: https://www.moonshot.ai
- X (Twitter): https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
- ModelScope: https://modelscope.cn/organization/moonshotai
- Licencia: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
