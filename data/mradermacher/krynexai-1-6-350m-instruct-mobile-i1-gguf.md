# mradermacher/KrynexAI-1.6-350M-Instruct-Mobile-i1-GGUF

## Resumen

KrynexAI-1.6-350M-Instruct-Mobile-i1-GGUF es la version cuantizada en formato GGUF del modelo KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile, una familia de modelos de lenguaje causal de 350 millones de parametros orientada a despliegue en dispositivo (on-device) y entornos edge. La cuantizacion ha sido realizada por mradermacher empleando calibracion con matriz de importancia (imatrix) para producir variantes i1 en un rango amplio de precisiones, desde IQ1_S hasta Q6_K.

El modelo base esta etiquetado como "krynex-ai" y "llama", con arquitectura transformer causal y ajuste fino mediante LoRA a partir de una variante instruct. Sus tags indican soporte para ingles y ruso, enfoque conversacional y una licencia Apache 2.0 permisiva. La relevancia actual reside en su tamano reducido: con cuantizaciones de 0,3 a 0,4 GB, puede ejecutarse en moviles, navegadores o hardware sin GPU dedicada, lo que lo convierte en una opcion practica para prototipos de asistentes locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (etiquetado como llama) |
| Parametros totales | 350M (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, IQ3_S, IQ3_XS, Q2_K, Q3_K_S, IQ3_M, IQ4_XS, IQ4_NL, Q4_0, Q3_K_M, Q3_K_L, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K; incluye fichero imatrix |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors/PyTorch |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de 350 millones de parametros etiquetado como "llama", con ajuste fino mediante LoRA sobre una variante instruct y una orientacion conversacional. Los tags del repositorio confirman "instruct", "lora", "fine-tuned" y "chat", lo que indica un proceso de instruccion supervisada tras el entrenamiento base.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion i1 emplea una matriz de importancia (imatrix) generada a partir de datos de calibracion, lo que mejora la retencion de calidad en cuantizaciones de baja precision respecto a las cuantizaciones estaticas disponibles en el repositorio hermano KrynexAI-1.6-350M-Instruct-Mobile-GGUF.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y ruso.
- Ajuste fino instruct con formato de chat.
- Ejecucion en dispositivo (edge-ai, on-device) gracias a pesos de 0,3-0,4 GB en cuantizaciones bajas.
- Compatible con endpoints (tag endpoints_compatible).
- Capacidades de tool calling, agentes o razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades de vision, audio o modo thinking: no disponibles.

## Casos de uso

- Asistente conversacional local en moviles: con cuantizaciones Q4_K_S o Q4_K_M (0,4 GB), el modelo cabe en memoria de un smartphone moderno y ofrece respuestas basicas sin conexion.
- Prototipado rapido en navegador: mediante llama.cpp compilado a WebAssembly, permite demos de chat interactivas en cliente sin servidor.
- Clasificacion y etiquetado de texto ligero: su tamano permite generar resumenes cortos o etiquetas en pipelines de bajo coste.
- Automatizacion de soporte en ingles o ruso: gestion de preguntas frecuentes con respuestas predecibles en entornos de recursos limitados.
- Filtrado previo en pipelines RAG: como etapa rapida de reformulacion de consultas o seleccion de chunks antes de invocar un modelo mayor.
- Educacion y experimentacion: ideal para estudiar tecnicas de cuantizacion i1/imatrix comparando la degradacion entre IQ2 y Q5 sobre un modelo pequeno.
- Generacion de texto en dispositivos IoT con CPU: inferencia en Raspberry Pi o similares con llama.cpp y cuantizaciones Q3 o Q4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 0,3 GB en cuantizaciones IQ1-IQ3, 0,4 GB en Q4/Q5, hasta aproximadamente 0,5-0,7 GB considerando la ventana de contexto.
- GPU recomendadas: innecesaria; cualquier CPU moderna ejecuta el modelo. En GPU, funciona en GTX 1060 o superiores, pero el cuello de botella no es el hardware.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con mas de 1 GB de VRAM e incluso en CPU pura.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, llama-cpp-python y bindings WebAssembly; tambien puede importarse con transformers si se usa el modelo base en safetensors.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| KrynexAI-1.6-350M-Instruct-Mobile-i1 | 350M | No disponible | Apache 2.0 | GGUF i1 en HF |
| KrynexAI-1.6-350M-Instruct-Mobile-GGUF | 350M | No disponible | Apache 2.0 | GGUF estatico en HF |
| Qwen2.5-0.5B-Instruct (referencia) | 500M | 32K | Apache 2.0 | GGUF, safetensors |
| SmolLM2-360M-Instruct (referencia) | 360M | 8K | Apache 2.0 | GGUF, safetensors |

Los modelos de referencia son alternativas conocidas del mismo rango de tamano, pero no se dispone de comparativas de rendimiento para KrynexAI-1.6-350M en la informacion proporcionada.

## Limitaciones y advertencias

- Al tratarse de un modelo de 350M, la coherencia en tareas complejas, razonamiento y codigo es limitada.
- Riesgo elevado de alucinacion, especialmente con cuantizaciones IQ1/IQ2, que el propio autor etiqueta como "for the desperate" o "very low quality".
- Cobertura linguistica restringida a ingles y ruso; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no disponible; no se debe asumir una ventana amplia.
- La licencia Apache 2.0 es permisiva para uso comercial, pero se recomienda verificar las condiciones del modelo base KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile.
- El recuento de parametros no esta verificado; los tamanos de pesos son los indicados por el cuantizador.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Para produccion, conviene preferir Q4_K_M o superiores y validar el comportamiento en el dominio concreto.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/KrynexAI-1.6-350M-Instruct-Mobile-i1-GGUF
- Repositorio GGUF estatico: https://huggingface.co/mradermacher/KrynexAI-1.6-350M-Instruct-Mobile-GGUF
- Modelo base: https://huggingface.co/KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#KrynexAI-1.6-350M-Instruct-Mobile-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
