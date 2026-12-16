# Gautam6/Kimi-K3.1-Pro

## Resumen

Kimi K3.1 Pro es un modelo multimodal nativo de pesos abiertos desarrollado por Moonshot AI, presentado como su modelo mas capaz de la clase 3T hasta la fecha. Se trata de un transformer de tipo Mixture-of-Experts (MoE) con 2,8 billones de parametros totales y 104.000 millones activados por token, post-entrenado a partir de Kimi K3 mediante aprendizaje por refuerzo conjunto a gran escala en cientos de dominios downstream. Es el primer modelo de la serie K3.1.

El modelo destaca por su ventana de contexto de un millon de tokens y por una arquitectura de atencion hibrida compuesta por 69 capas KDA (atención lineal) y 24 capas Gated DSA (atención dispersa con indexado top-K de 2048), lo que reduce el coste computacional en contextos muy largos. Incorpora ademas capacidades de vision (pipeline image-text-to-text) y esta orientado a tareas agenticas: programacion, creacion 3D, investigacion financiera y precision factual.

La ficha corresponde a la copia publicada por el usuario Gautam6 en Hugging Face (ID `Gautam6/Kimi-K3.1-Pro`), con un tamano de repositorio de 1561,4 GB y pesos en formato safetensors cuantizados a 8 bits mediante `compressed-tensors`. El modelo original pertenece a Moonshot AI y su licencia es la licencia propia "kimi-k3.1-pro".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion hibrida (69 capas KDA + 24 capas Gated DSA) |
| Parametros totales | 2,8 T (2.8T) |
| Parametros activos | 104 B (104B) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 8-bit (compressed-tensors) |
| Idiomas soportados | no disponible |
| Licencia | kimi-k3.1-pro (license: other) |
| Formato de pesos | safetensors |
| Numero de capas | 93 (1 capa densa) |
| Dimension oculta de atencion | 7168 |
| Cabezas de atencion | 96 |
| DSA index head dim / heads / top-K | 128 / 32 / 2048 |
| Dimension latente MoE | 3584 |
| Dimension oculta MoE por experto | 3072 |
| Numero de expertos | 896 |
| Expertos seleccionados por token | 16 |
| Expertos compartidos | 2 |
| Tamano de vocabulario | 160K |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Tamano del repositorio | 1561,4 GB |

## Arquitectura y entrenamiento

Kimi K3.1 Pro es un transformer de tipo Mixture-of-Experts con 93 capas, de las cuales solo 1 es densa. La composicion de atencion combina 69 capas KDA (atención lineal, orientada a eficiencia en contexto largo) y 24 capas Gated DSA (atención dispersa con indexado top-K de 2048 sobre 32 cabezas de indice de dimension 128). La dimension oculta de atencion es 7168 con 96 cabezas. El bloque MoE emplea 896 expertos con dimension oculta de 3072 por experto, seleccionando 16 expertos por token mas 2 expertos compartidos, sobre una dimension latente de 3584. El vocabulario es de 160K tokens.

Segun la model card, el modelo se post-entrena a partir de Kimi K3 con aprendizaje por refuerzo conjunto a gran escala en cientos de dominios downstream, lo que explica las mejoras declaradas en programacion, creacion 3D, investigacion financiera y precision factual. No se detallan en la informacion disponible el numero de tokens de preentrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO mas alla del RL conjunto mencionado. La copia en Hugging Face esta cuantizada a 8 bits con `compressed-tensors` y requiere `custom_code` para cargarse con transformers.

## Capacidades

- Generacion de texto y razonamiento en contextos de hasta un millon de tokens.
- Capacidades multimodales nativas de entrada imagen-texto (pipeline image-text-to-text).
- Programacion y generacion de codigo, con mejoras declaradas respecto a Kimi K3.
- Creacion 3D y tareas de diseno asistido.
- Investigacion financiera y analisis de documentos extensos.
- Capacidades agenticas: razonamiento multi-paso y ejecucion de tareas encadenadas.
- Precision factual mejorada segun la model card.
- Soporte de conversacion multi-turno (tag `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios completos: con 1M de tokens de contexto, el modelo puede ingerir un codebase entero y responder preguntas de arquitectura, localizar bugs o proponer refactorizaciones sin trocear el codigo.
- Agentes de programacion autonomos: su orientacion agentica y el razonamiento multi-paso permiten integrarlo en bucles de edicion de codigo, ejecucion de tests y correccion iterativa.
- Investigacion financiera sobre documentacion extensa: informes anuales, prospectos y transcripciones de earnings de cientos de paginas caben en una sola ventana, lo que permite extraccion de cifras y comparativas sin perdida de contexto.
- Creacion 3D asistida: generacion y edicion de descripciones o scripts para pipelines de modelado 3D, aprovechando las mejoras declaradas en esta area.
- Asistentes multimodales de documentacion: al aceptar imagen y texto, puede procesar capturas, diagramas y documentos escaneados junto con instrucciones textuales.
- Analisis de contratos y due diligence: revision de expedientes legales largos con preguntas cruzadas entre secciones separadas por cientos de paginas.
- Chat de atencion al cliente de largo recorrido: conversaciones multi-turno con historial extenso gracias a la ventana de 1M tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona mejoras cualitativas en programacion, creacion 3D, investigacion financiera y precision factual, pero no incluye cifras de MMLU, HumanEval, GSM8K ni de otros conjuntos de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio ocupa 1561,4 GB en pesos safetensors cuantizados a 8 bits, por lo que la carga completa requiere del orden de 1,5 TB de memoria agregada.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del modelo, el despliegue realista exige clusters multi-GPU de clase H100/B200 o superior.
- Cabe en GPU consumer: no. Ni siquiera con cuantizacion agresiva, los 2,8T de parametros totales quedan muy por encima de la VRAM de cualquier GPU consumer.
- Opciones de despliegue: transformers con `custom_code` y `compressed-tensors`; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi K3.1 Pro | 2,8T totales / 104B activos | 1M tokens | Texto + imagen | kimi-k3.1-pro (other) | Pesos abiertos en HF (copia Gautam6) |
| Kimi K3 | no disponible | no disponible | no disponible | no disponible | Referencia citada como base del post-entrenamiento |
| Alternativas de la misma clase 3T | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- La copia analizada es un repositorio de terceros (Gautam6) con 0 descargas y 0 likes; no es la publicacion oficial de Moonshot AI y no hay verificacion de integridad de los pesos.
- La licencia "kimi-k3.1-pro" es de tipo `other`; no se detallan en la informacion disponible las restricciones de uso comercial, por lo que deben consultarse los terminos oficiales antes de desplegar en produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, requiere verificacion factual en dominios sensibles como el financiero.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano u otros idiomas distintos del ingles.
- El despliegue exige infraestructura de gran escala (del orden de 1,5 TB de pesos en 8 bits), lo que limita su uso a entornos con clusters multi-GPU.
- La carga requiere `custom_code` y `compressed-tensors`, lo que anade dependencias y puede complicar la integracion en stacks estandar.
- No se confirma soporte de tool calling ni de motores de inferencia habituales (vLLM, TGI), lo que afecta a pipelines de produccion.
- El repositorio se creo y actualizo el mismo dia (2026-12-16), sin historial de mantenimiento.

## Enlaces

- Hugging Face (copia Gautam6): https://huggingface.co/Gautam6/Kimi-K3.1-Pro
- Organizacion oficial en Hugging Face: https://huggingface.co/moonshotai
- Modelo oficial de referencia: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Licencia oficial: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
- Blog tecnico: https://www.kimi.ai/blog/kimi-k3-1-pro
- Quickstart de API: https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart
- Web oficial: https://www.kimi.ai
- Homepage de Moonshot AI: https://www.moonshot.ai
- X (Twitter): https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
- ModelScope: https://modelscope.cn/organization/moonshotai
