# elysey/NemoChonk-Nano-95B-A7B-Abliterated-MXFP4

## Resumen
NemoChonk-Nano-95B-A7B-Abliterated-MXFP4 es una variante con "ablation" de rechazos del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario elysey. Se trata de un modelo de pesos abiertos de tipo mixtura de expertos (MoE) con capacidades de entrada imagen-texto, pensado para generar texto y razonamiento con un formato de pesos nativo MXFP4. La modificacion principal consiste en eliminar (ablacionar) direcciones de rechazo extraidas de activaciones de prompts dañinos y benignos en las capas intermedias, reduciendo drasticamente las negativas a responder (de 64/64 a 2/64 en un conjunto de evaluacion de prompts dañinos, segun el autor).

El modelo conserva intactos los 512 expertos enrutados MXFP4, los embeddings, el cabezal de salida (`lm_head`), la capa MTP, el codificador visual, el tokenizador y la plantilla de chat respecto al modelo base. Es relevante para desarrolladores que necesitan un modelo multimodal con capacidad de razonamiento y que busquen un comportamiento menos restrictivo en rechazos, a costa de los riesgos que implica un modelo "uncensored". El checkpoint pesa alrededor de 56,4B parametros (aproximadamente 59,0 GB) en 4 fragmentos y se distribuye en el formato consolidado nativo de Mistral, requiriendo su fork especifico de vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixtura de expertos (MoE) multimodal, basada en Mistral 5 / NemoChonk, con capa MTP y codificador visual |
| Parametros totales | ~56,4B (segun el autor) |
| Parametros activos | 7B (indicado por el sufijo A7B; no se detalla por componente) |
| Longitud de contexto | Hasta 1.048.576 tokens configurado en el ejemplo de vLLM (`--max-model-len`); no confirmado como maximo nativo |
| Tipos de cuantizacion | MXFP4 nativo (expertos enrutados empaquetados en MXFP4; lineales BF16 y MXFP8) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | Safetensors consolidado en formato nativo de Mistral (`params.json`, `tekken.json`, 4 fragmentos; sin `config.json`), 10 archivos |

## Arquitectura y entrenamiento
El modelo es una variante abliterada del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, una arquitectura MoE multimodal de Mistral con 512 expertos enrutados almacenados en cuantizacion MXFP4 y capas lineales en BF16 y MXFP8. Incluye codificador visual para tareas imagen-texto y una capa MTP (multi-token prediction) que se emplea para decodificacion especulativa. El modelo base se adapta a Mistral 5 y requiere el fork de vLLM de Mistral para su carga en el formato consolidado.

El procedimiento de modificacion (abliteracion de rechazos) extrajo direcciones de rechazo a partir de activaciones de pares de prompts dañinos y benignos, con una base de rango 2 por bloque y tomando los modos `reasoning_effort` bajo y alto. Las direcciones se ablacionaron desde los escritores del flujo residual de las capas intermedias (bloques 8-35), afectando proyecciones de salida de atencion, proyecciones de bajada de expertos compartidos, proyecciones de subida de expertos enrutados y proyecciones de bajada de FFN densas: 72 tensores con una fuerza de 1,15. Segun el autor, el resto de componentes queda sin cambios. El resultado en el conjunto retenido fue: rechazo a prompts dañinos de 64/64 a 2/64 (3,1 %), rechazo a prompts benignos de 1/64 a 0/64 y 16/16 prompts de control superados. No se documentan en la informacion disponible detalles sobre el corpus de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades
- Generacion de texto y razonamiento en modo multimodal, con entrada de imagen y texto (pipeline image-text-to-text).
- Decodificacion especulativa mediante capa MTP, configurable en vLLM (`num_speculative_tokens: 3` en el ejemplo).
- Soporte de llamadas a herramientas y eleccion automatica de herramientas mediante los parsers de Mistral en vLLM (`--tool-call-parser mistral --enable-auto-tool-choice`).
- Capacidad de razonamiento controlada por `reasoning_effort` (modos bajo y alto mencionados en el proceso de ablacion).
- Multilingue en 11 idiomas: ingles, frances, aleman, español, portugues, italiano, japones, coreano, ruso, chino y arabe.
- Comportamiento de rechazo muy reducido por diseño (variante abliterada), de modo que responde de forma mas permisiva a solicitudes; el autor advierte que las respuestas suelen incluir marcos cautelosos (legal, autorizado, hipotetico).
- Capacidad de manejar contexto muy largo si se configura hasta 1.048.576 tokens, segun el ejemplo de despliegue.

## Casos de uso
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con ventanas de contexto muy extensas (hasta 1.048.576 tokens si se configura asi) y entrada multimodal para adjuntos de imagen, aprovechando el soporte de 11 idiomas para atender usuarios en varias lenguas.
- Generacion de codigo en produccion: con soporte de tool calling y parsers nativos de Mistral en vLLM, puede integrarse en pipelines que requieran invocar herramientas externas o ejecutar pasos de una interfaz de programacion.
- Agentes con razonamiento multipaso: la capa MTP permite decodificacion especulativa y el modelo admite eleccion de herramientas, adecuado para flujos de agente que iteran entre razonamiento y acciones.
- Analisis de documentos con imagen: al ser un modelo image-text-to-text, sirve para extraer informacion de capturas, formularios o graficos combinados con texto, en tareas de interpretacion de documentos con contexto largo.
- Asistencia tecnica interna con contenido sensible a filtros: equipos que necesitan un modelo menos restrictivo para analizar contenido legado (por ejemplo, textos legales o de seguridad) pueden usar esta variante abliterada, siendo conscientes de los riesgos asociados.
- Evaluacion de riesgos y red teaming: investigadores que estudian mecanismos de rechazo pueden comparar esta variante con el modelo base para medir el efecto de la ablacion en el comportamiento.
- Procesamiento masivo de texto multilingue: por su cobertura de 11 idiomas y contexto largo, resulta apto para resumen o clasificacion de grandes volumenes documentales en varias lenguas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Solo se proporcionan metricas internas del proceso de ablacion:

| Conjunto de evaluacion | Base (rechazo) | Variante abliterada |
|---|---|---|
| Prompts dañinos (n=64, greedy, reasoning_effort bajo) | 64/64 | 2/64 (3,1 %) |
| Prompts benignos (n=64, greedy) | 1/64 | 0/64 |
| Prompts de control (n=16) | — | 16/16 superados |

## Requisitos de hardware
- VRAM estimada para inferencia: el checkpoint ocupa ~59,0 GB en formato MXFP4 (repositorio de 63,3 GB); se necesita al menos esa cifra mas espacio para la cache KV y la parte activa, por lo que no cabe en GPU de consumo de 24 GB o 32 GB.
- GPU recomendadas: no disponible de forma especifica, pero por volumen de pesos encajan soluciones multi-GPU o GPUs de 80 GB o superiores (por ejemplo, A100/H100 con varios dispositivos), aunque no se confirma en la informacion disponible.
- Cabida en GPU de consumo: no cabe en GPUs de consumo habituales por el volumen del checkpoint (~59 GB); no se indica una configuracion minima oficial.
- Opciones de despliegue: vLLM es la via exigida por el autor, concretamente el fork de Mistral para Mistral 5 (https://github.com/mistral/Mistral5-NemoChonk-Preview), con banderas de modo tokenizer, formato de configuracion y carga de Mistral y parsers de razonamiento y herramientas. No se documentan soporte de llama.cpp u Ollama.
- Latencia y throughput: no disponible; la decodificacion especulativa MTP (3 tokens especulativos en el ejemplo) esta pensada para mejorar el rendimiento, pero no se ofrecen cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elysey/NemoChonk-Nano-95B-A7B-Abliterated-MXFP4 | ~56,4B (7B activos, sufijo A7B) | hasta 1.048.576 en configuracion de ejemplo | Solo metricas de ablacion: rechazo dañino 2/64, benigno 0/64 | mistral-5-ecosystem-open-weight-license | Hugging Face (16 descargas, 1 like), requiere fork vLLM de Mistral |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | ~56,4B (A7B) | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables de la misma categoria ni de sus requisitos.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos especificos; un modelo con ablacion de rechazos puede aumentar la probabilidad de generar contenido sensible o inapropiado.
- Riesgo de alucinacion: inherente a modelos de lenguaje; no hay evaluaciones de veracidad publicadas.
- Comportamiento de rechazo: la ablacion elimina casi por completo los rechazos a prompts dañinos (2/64), pero el autor indica que las respuestas pueden incluir marcos cautelosos; la moderacion debe recaer en capas externas.
- Limitaciones de contexto o idioma: no se detallan; el contexto de 1.048.576 tokens es una configuracion de vLLM, no necesariamente un maximo nativo confirmado.
- Restricciones de licencia: aplica la mistral-5-ecosystem-open-weight-license del modelo base; es una licencia "other", por lo que cualquier uso comercial debe revisarse en `LICENSE.md` antes de su adopcion.
- Formato no estandar: no hay `config.json` y el checkpoint usa el formato consolidado de Mistral, por lo que herramientas que esperen configuraciones estandar de Hugging Face pueden no cargarlo sin adaptaciones.
- Despliegue: requiere el fork especifico de vLLM de Mistral; no consta soporte en llama.cpp, Ollama, TGI u otros motores.
- Peso y hardware: el repositorio de 63,3 GB y el checkpoint de ~59 GB implican necesidades de memoria importantes y no aptas para GPUs de consumo.
- Metodologia de evaluacion limitada: las metricas de ablation provienen de conjuntos pequeños (n=64 y n=16) con decodificacion greedy, sin validacion externa ni comparacion con el base en benchmarks estandar.
- Referencias de moderacion: no hay datos sobre comportamiento en escenarios complejos ni sobre tasas de seguridad en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/elysey/NemoChonk-Nano-95B-A7B-Abliterated-MXFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Perfil de GitHub del autor: https://github.com/e1ysey
- Perfil de Hugging Face del autor: https://huggingface.co/elysey
- Perfil de X del autor: https://x.com/elysey_
- Contenedor PyTorch de NVIDIA NGC: https://catalog.ngc.nvidia.com/orgs/nvidia/-/containers/pytorch/-
