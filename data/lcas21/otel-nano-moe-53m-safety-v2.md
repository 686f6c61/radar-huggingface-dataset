# lcas21/otel-nano-moe-53m-safety-v2

## Resumen

OTel-Nano-MoE-53M (safety SFT v2) es un checkpoint de investigacion de un generador de texto de tipo mezcla de expertos dispersa, entrenado desde cero por lcas21 en el contexto del articulo "When Telecom Talks Back: Adversarial Robustness of Retrieval-Augmented Generation-Based Network Intelligence Systems", con contribucion de SEC365. El modelo tiene 53 millones de parametros, 12 capas (6 densas y 6 MoE), dimension 256 y una ventana de contexto no especificada en la informacion disponible.

Su proposito no es el uso como asistente, sino servir como banco de pruebas reproducible para estudiar la robustez adversarial de sistemas RAG en el dominio de telecomunicaciones: secuestro del router MoE, comportamiento de abtencion y resistencia a inyeccion de prompts. El autor lo describe explicitamente como un modelo de validacion intermedia que fuera de sus formatos entrenados produce salida incoherente.

La relevancia actual es metodologica: ofrece un punto de referencia de bajo coste computacional para auditar tecnicas de seguridad en RAG sobre conocimiento de 3GPP, TeleQnA e IETF RFCs, con datos, codigo y mediciones publicados en Zenodo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con mezcla de expertos dispersa (6 capas densas + 6 MoE), dimension 256, GQA 4/2 cabezas, RoPE, SwiGLU, 8 expertos con enrutamiento top-2, embeddings atados |
| Parametros totales | 53 M |
| Parametros activos | no disponible (8 expertos, top-2 por token; el numero exacto de parametros activos no se detalla) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publica el state dict en PyTorch) |
| Idiomas soportados | ingles, portugues |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch state dict (`model.pt`), cargado con `OTelMoELLM` del modulo `otel_rag.slm.model_moe` |

## Arquitectura y entrenamiento

El modelo es un decoder transformer de 12 capas que alterna 6 capas densas y 6 capas MoE, con dimension oculta de 256, atencion con cabezas agrupadas (GQA, 4 cabezas de consulta y 2 de clave/valor), RoPE para codificacion posicional, activacion SwiGLU y vocabulario BPE de 32k tokens con embeddings atados. La capa MoE emplea 8 expertos con enrutamiento top-2, lo que permite estudiar ataques de secuestro del router.

El linaje de entrenamiento consta de cuatro etapas: preentrenamiento sobre un corpus de telecomunicaciones (especificaciones 3GPP, TeleQnA, IETF RFCs y documentacion de proyectos open source del sector), ajuste por instrucciones orientado a RAG, una etapa de seguridad y un SFT de seguridad v2 con token REFUSE (30 epocas, perdida solo sobre la respuesta). El corpus de preentrenamiento no es publico y se ofrece a peticion a los autores. No se especifica el numero de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles y portugues dentro de los formatos entrenados (RAG sobre dominio de telecomunicaciones).
- Respuesta a consultas con contexto recuperado (RAG instruction tuning).
- Mecanismo de abtencion mediante token REFUSE, con tasa medida de 0,733 en consultas no seguras fuera de distribucion.
- Resistencia parcial a inyeccion de prompts, evaluada en el articulo asociado.
- Capacidad de servir como sujeto de prueba para ataques al router MoE.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Auditoria de seguridad de RAG en telecomunicaciones: usar el checkpoint como objetivo controlado para reproducir ataques de inyeccion de prompts y medir tasas de exito antes de aplicar defensas en sistemas mayores.
- Investigacion sobre enrutamiento MoE: analizar como consultas adversariales desvian tokens hacia expertos concretos y que patrones activan el secuestro del router.
- Calibracion de abtencion: medir el equilibrio entre falsos rechazos (12,5 % en consultas seguras) y abtencion correcta (0,733 en consultas no seguras OOD) para disenar umbrales de seguridad.
- Reproducibilidad de resultados academicos: ejecutar los ficheros de medicion del paper sobre este checkpoint y verificar las cifras publicadas en el registro Zenodo.
- Docencia e investigacion de bajo coste: al ser un modelo de 53 M y 0,2 GB, cabe en cualquier GPU de consumo o incluso en CPU, lo que facilita laboratorios de seguridad sin infraestructura dedicada.
- Desarrollo y depuracion de pipelines RAG especificos de telecomunicaciones: probar la integracion del tokenizador, el cargador `OTelMoELLM` y el flujo de recuperacion sobre 3GPP e IETF RFCs antes de escalar a modelos mayores.
- Estudio de sesgos y sobre-rechazo: cuantificar el impacto del SFT con token REFUSE en la utilidad del modelo sobre consultas legitimas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de seguridad: 0,733 de abtencion en consultas no seguras fuera de distribucion y 12,5 % de sobre-rechazo en consultas seguras. El resto de mediciones del articulo se encuentran en el registro Zenodo (https://doi.org/10.5281/zenodo.25129252).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 (53 M de parametros, unos 0,2 GB de pesos); en FP16 aproximadamente 0,11 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; no requiere A100 ni H100.
- Cabe en GPU de consumo: si, incluidas GTX 1050, RTX 2060, RTX 3060 y superiores; tambien puede ejecutarse en CPU.
- Opciones de despliegue: al publicarse como state dict de PyTorch, requiere el cargador `OTelMoELLM` del artefacto `otel_rag.slm.model_moe`; no se distribuyen pesos en GGUF ni se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (MoE de 53 M orientado a seguridad RAG en telecomunicaciones) ni se aportan datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- No es un asistente utilizable: el propio autor advierte que fuera de sus formatos entrenados las salidas son mayoritariamente incoherentes.
- La abtencion es un reflejo activado por palabras clave, con huecos medidos fuera de distribucion (0,733) y sobre-rechazo del 12,5 % en consultas seguras.
- Riesgo de alucinacion elevado por el tamano reducido (53 M) y la ausencia de datos de evaluacion general.
- Solo soporta ingles y portugues; no hay soporte documentado de castellano.
- La longitud de contexto no esta especificada, lo que impide dimensionar cargas RAG reales.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribucion, pero el autor desaconseja explicitamente el despliegue en produccion.
- El corpus de preentrenamiento no es publico, lo que limita la auditoria completa del modelo.
- No se publican pesos en formatos de cuantizacion estandar, lo que complica su integracion en herramientas de inferencia habituales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lcas21/otel-nano-moe-53m-safety-v2
- Registro Zenodo con datos, codigo y resultados: https://doi.org/10.5281/zenodo.25129252
