# IteraCompute/GLM-OCR-MXFP4

## Resumen

GLM-OCR-MXFP4 es una cuantizacion arquitectura-consciente en formato MXFP4 y `compressed-tensors` del modelo vision-lenguaje GLM-OCR, desarrollado originalmente por Zhipu AI (repositorio `zai-org/GLM-OCR`) y adaptada por IteraCompute. Esta pensada para tareas de OCR y comprension de documentos (image-text-to-text), preservando sin tocar los modulos sensibles del tower visual, embeddings, `lm_head` y normalizaciones en BF16/FP32 mientras se cuantizan 102 matrices lineales a 4 bits.

El artefacto reduce el peso desde los 2,47 GiB del original BF16 hasta 1,75 GiB (un 28,9% menor), lo que permite desplegarlo en entornos edge con una unica GPU de 2-4 GB o en portatiles. La reconstruccion de pesos medida alcanza una SQNR media de 19,017 dB (minima de 18,91 dB), equivalente a un RMSE del 11,20%. Se distribuye bajo licencia MIT heredada del modelo base y soporta inferencia mediante transformers y vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM `GlmOcrForConditionalGeneration` con tower visual y cuantizacion MXFP4 en matrices lineales |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (OCP MXFP4, perfiles W4A4 / W4A16) via `compressed-tensors`; modulos sensibles en BF16/FP32 |
| Idiomas soportados | Ingles (`en`), chino (`zh`) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,9 GB, 1 shard) |

## Arquitectura y entrenamiento

El modelo base `zai-org/GLM-OCR` emplea la arquitectura `GlmOcrForConditionalGeneration`, un modelo vision-lenguaje con un tower visual (`model.visual.*`) seguido de un merger/downsample visual y un backbone de lenguaje. La version MXFP4 de IteraCompute aplica cuantizacion solo a pesos en 102 matrices lineales (0,26 GiB empaquetados), mientras que 1,50 GiB de modulos sensibles -tower visual, merger visual, embeddings, `lm_head` y normas- se mantienen en BF16/FP32 sin alterar.

La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si se emplearon tecnicas de RLHF o DPO. Tampoco indica innovaciones especificas como decodificacion especulativa o atencion lineal. La verificacion publicada se limita a la integridad estructural (formas de tensores de escala, ausencia de NaN/Inf, SHA256SUMS) y a la SQNR de reconstruccion por tensor, sin evaluacion de precision a nivel de tarea.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes y documentos.
- Comprension de documentos (document understanding) a partir de pares imagen-texto.
- Generacion de texto conversacional con entrada multimodal (pipeline image-text-to-text).
- Soporte multilingue limitado a ingles y chino.
- Compatible con endpoints por la etiqueta `endpoints_compatible`.
- Capacidades de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision adicional, audio o video: no disponible.

## Casos de uso

- Digitalizacion masiva de documentos en un portatil o equipo edge: al caber en una GPU de 2-4 GB, el modelo puede ejecutarse localmente para extraer texto de facturas, recibos o formularios sin depender de la nube.
- Procesamiento de documentos en entornos con restricciones de privacidad: el despliegue local con pesos cuantizados permite tratar informacion sensible (expedientes, contratos) sin enviar imagenes a un servicio externo.
- Pipeline de extraccion de texto en aplicaciones de escritorio: al integrarse con transformers y vLLM, puede servir como backend de OCR en asistentes locales o herramientas de gestion documental.
- Indexacion y busqueda sobre archivos escaneados: el modelo convierte imagenes de paginas en texto consultable para sistemas de busqueda interna o RAG sobre corpus de documentos.
- Automatizacion de la entrada de datos en back-office: transcripcion de formularios y tablas escaneados hacia estructuras procesables, reduciendo la revision manual.
- Soporte bilingue ingles-chino en flujos documentales: adecuado para organizaciones que manejan documentacion en ambos idiomas, por ejemplo en comercio internacional o soporte tecnico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara unicamente metricas de compresion y reconstruccion: huella del artefacto de 1,75 GiB frente a 2,47 GiB del BF16 (-28,9%), 102 matrices cuantizadas, 1,50 GiB de modulos protegidos en BF16/FP32 y SQNR media de 19,017 dB (minima 18,91 dB, RMSE equivalente del 11,20%). La model card indica explicitamente que no se afirma ninguna mejora de precision a nivel de tarea respecto al modelo upstream.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto de pesos ocupa 1,75 GiB; con overhead de activaciones y KV cache, el autor apunta a una GPU edge de 2-4 GB como minimo.
- GPU recomendadas: GPUs edge o de portatil con 2-4 GB de VRAM; no se especifican modelos concretos como A100, H100 o RTX 4090 en la informacion disponible.
- Compatibilidad con GPU de consumo: si, cabe en GPUs de consumo de gama de entrada y media con al menos 4 GB de VRAM.
- Opciones de despliegue: transformers (libreria declarada) y vLLM (etiqueta `vllm`); compatibilidad con llama.cpp, Ollama o TGI no disponible en la informacion proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamano de pesos | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| IteraCompute/GLM-OCR-MXFP4 | MXFP4 (`compressed-tensors`) | 1,75 GiB | en, zh | MIT | Tower visual y embeddings en BF16/FP32; SQNR media 19,017 dB |
| zai-org/GLM-OCR (upstream) | BF16 nativo | 2,47 GiB | en, zh | MIT | Modelo base sin cuantizar; 1,3 M+ descargas/mes y 2.268 likes segun la model card |
| IteraCompute/GLM-OCR-NVFP4 | NVFP4 | no disponible | no disponible | MIT (heredada) | Variante alternativa del mismo autor para GPUs con soporte NVFP4 |
| Otros modelos OCR/VLM de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion MXFP4 introduce perdida de precision: la reconstruccion de pesos tiene un RMSE equivalente del 11,20% y una SQNR minima de 18,91 dB, lo que puede degradar la precision en tareas OCR finas. Hay que evaluar en el hardware y dominio objetivo antes de produccion.
- No se han publicado resultados de benchmarks de tarea (precision OCR, exactitud en documentos); la model card no reclama ninguna mejora sobre el upstream.
- Idiomas limitados a ingles y chino; no hay soporte declarado para castellano u otros idiomas.
- Longitud de contexto no disponible, lo que impide valorar el tratamiento de documentos muy extensos.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; como todo VLM, puede generar texto no presente en la imagen, especialmente con entradas de baja calidad.
- Restricciones de licencia: MIT permite uso comercial, pero conviene conservar los avisos de copyright y verificar la licencia del modelo upstream `zai-org/GLM-OCR`.
- El modelo se publico con 0 descargas y 0 likes; no existe validacion de la comunidad ni informes de produccion.
- Para ejecutar el formato `compressed-tensors` MXFP4 se requiere un runtime compatible (transformers reciente o vLLM con soporte de compressed-tensors); otros runtimes pueden no cargar los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/GLM-OCR-MXFP4
- Modelo base: https://huggingface.co/zai-org/GLM-OCR
- Revision upstream fijada: `2e85a62840ccac27daa451df36c736c4636b8628`
- Variante NVFP4: https://huggingface.co/IteraCompute/GLM-OCR-NVFP4
- Hub de IteraCompute: https://huggingface.co/IteraCompute
- Repositorio `compressed-tensors`: https://github.com/vllm-project/compressed-tensors
- Plataforma de IteraCompute: https://iteracompute.com/
- Catalogo de modelos: https://iteracompute.com/models/
- Documentacion de la API: https://iteracompute.com/docs.html
- IteraBot: https://iteracompute.com/harness/
- IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
- Releases de IteraBot: https://github.com/IteraCompute/IteraBot-Releases
