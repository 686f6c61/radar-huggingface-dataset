# litert-community/MiniCPM5-2B

## Resumen

MiniCPM5-2B (LiteRT-LM) es la conversion al formato LiteRT-LM (anteriormente TensorFlow Lite) del modelo openbmb/MiniCPM5-2B, desarrollado por OpenBMB y empaquetado por la comunidad litert-community para inferencia totalmente en dispositivo. Se trata de un transformer denso de 2.516 millones de parametros (2,5B), disenado especificamente para despliegue local en moviles y hardware de borde, con una ventana de contexto nativa de 131.072 tokens.

El modelo resuelve el problema de ejecutar un LLM con capacidades de razonamiento y uso de herramientas en hardware con recursos limitados, sin depender de la nube. Su relevancia actual radica en que combina razonamiento hibrido (modo rapido y modo deliberativo mediante etiquetas think), tool calling nativo y contexto largo en un unico checkpoint de menos de 2 GB en cuantizacion int4, lo que permite su ejecucion en telefonos Android de gama alta y en GPUs de consumo.

El repositorio ofrece dos artefactos principales: una version int4 de 1,55 GB orientada a moviles y respuestas directas, y una version int8 de 2,55 GB recomendada para cadenas de razonamiento que deben completarse, ya que sus trazas de pensamiento son entre 3 y 4 veces mas cortas que las de int4 en las mismas preguntas. La licencia es Apache 2.0 y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (LlamaForCausalLM) |
| Parametros totales | 2.516.756.480 (~2,5B) |
| Parametros activos | no aplica (modelo denso) |
| Parametros sin embeddings | 1.981.982.720 |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | int4 blockwise-32 + OCTAV en lineales con embedding int8; int8 dinamico channelwise (dynamic_wi8_afp32); mixta int4/int8 con activaciones FP32 (exploracion CPU) |
| Idiomas soportados | ingles, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | .litertlm (LiteRT-LM); modelo base en safetensors |
| Capas | 42 |
| Cabezas de atencion (GQA) | 16 (Q) / 2 (KV), dimension de cabeza 128 |
| Tamano oculto / intermedio | 2048 / 6144 |
| Tamano de vocabulario | 130.560 |
| Tamano de los artefactos | int4: 1,55 GB; int8: 2,55 GB |
| Tamano del repositorio | 16,7 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal estandar tipo Llama, con 42 capas, atencion con grouped-query attention (16 cabezas de consulta y 2 de clave-valor, dimension de cabeza 128), tamano oculto de 2048 y capa intermedia de 6144. El vocabulario es amplio (130.560 tokens), lo que favorece la compresion de texto multilingue y codigo. La ventana de contexto nativa alcanza los 131.072 tokens.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card si documenta el proceso de conversion a LiteRT-LM: la version int8 se genero con el comando oficial de conversion usando la receta `dynamic_wi8_afp32` (cuantizacion dinamica channelwise en lineales, embeddings y lm_head), mientras que la version int4 emplea cuantizacion blockwise-32 con OCTAV en las capas lineales y embedding int8. Una innovacion destacable es la separacion del canal de pensamiento mediante etiquetas think, que el runtime interpreta con `ThinkingConfig`, permitiendo alternar entre respuestas directas y razonamiento deliberativo sin cambiar de checkpoint.

## Capacidades

- Generacion de texto y razonamiento hibrido: un mismo checkpoint actua como asistente rapido o como razonador deliberado segun el parametro `enable_thinking`.
- Razonamiento multi-paso mediante cadenas de pensamiento encapsuladas en etiquetas think, con separacion entre razonamiento y respuesta final.
- Tool calling nativo: la plantilla de chat declara el tipo de modelo minicpm5 y el runtime parsea llamadas de herramienta con la sintaxis `<function name=...>`.
- Soporte de agentes y flujos con multiples pasos, adecuado para asistentes locales y agentes de codigo.
- Contexto largo de 131.072 tokens, util para documentos extensos o historiales de conversacion prolongados.
- Capacidades multilingues limitadas a ingles y chino segun la model card.
- Inferencia totalmente en dispositivo, sin conexion de red, en Android (Edge Gallery) y en escritorio mediante CLI.

## Casos de uso

- Asistente personal en movil sin conexion: la version int4 de 1,55 GB se importa en la app Edge Gallery de Android y responde consultas directamente en el dispositivo, sin enviar datos a la nube, gracias a su tamano reducido y a la cuantizacion int4.
- Agente de codigo local: con tool calling nativo y contexto de 131.072 tokens, el modelo puede integrarse en editores o CLIs de escritorio para autocompletar, explicar y refactorizar codigo dentro de un flujo de multiples pasos.
- Procesamiento de documentos largos en el borde: contratos, manuales o informes de decenas de miles de tokens pueden analizarse en un portatil o dispositivo movil sin depender de APIs externas, aprovechando la ventana de contexto completa.
- Razonamiento deliberativo en dispositivos con mas memoria: la version int8 de 2,55 GB es adecuada cuando se necesita que las cadenas de pensamiento se completen dentro del presupuesto de tokens, por ejemplo en tareas de matematicas o logica que requieren pasos intermedios.
- Atencion al cliente en kioscos o terminales de borde: conversaciones multi-turno con historial largo y respuestas directas rapidas, ejecutadas localmente para cumplir requisitos de privacidad.
- Automatizacion de flujos con herramientas en entornos sin red: un agente local puede invocar funciones (calendario, ficheros, busquedas locales) mediante el soporte de function calling, util en entornos industriales o aislados.
- Prototipado e investigacion en IA de borde: los artefactos CPU-only con cuantizacion mixta int4/int8 permiten experimentar con tecnicas de cuantizacion y medir el equilibrio entre calidad y latencia en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,55 GB para la version int4 y 2,55 GB para la int8, a los que hay que sumar el espacio de trabajo del runtime y la cache KV para contextos largos.
- La version int8 supera los 2,54 GB en su seccion principal de pesos, lo que en iOS requiere la entitlement `com.apple.developer.kernel.increased-memory-limit` para mapearla en una sola pieza; no se ha verificado con este fichero concreto.
- GPU recomendadas: no se especifican modelos concretos; la model card indica que ambos artefactos principales son compatibles con CPU y GPU. Para escritorio se puede usar el CLI de LiteRT-LM; para movil, la app Edge Gallery en Android.
- Cabe en GPU de consumo: si, en tarjetas con al menos 4-6 GB de memoria para la version int4 y 6-8 GB para la int8, aunque no se detallan modelos verificados.
- Opciones de despliegue: LiteRT-LM (CLI `litert-lm` y runtime embebido), app Edge Gallery para Android, e importacion desde Hugging Face o desde fichero local via ADB.
- Versiones minimas del runtime: litert-lm 0.18.0 o superior para el fichero int4 (su plantilla lee el contenido de los mensajes como lista de partes) y 0.16 o superior para el int8 (canal de pensamiento y `ThinkingConfig`; la 0.15.0 no puede crear una conversacion con este modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato/despliegue |
|---|---|---|---|---|---|
| MiniCPM5-2B (LiteRT-LM) | ~2,5B denso | 131.072 | en, zh | Apache 2.0 | .litertlm, LiteRT-LM, on-device |
| openbmb/MiniCPM5-2B (base) | ~2,5B denso | 131.072 | en, zh | Apache 2.0 | safetensors, transformers |
| Alternativas de ~2-3B on-device | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar con el modelo base del que deriva esta conversion, que comparte arquitectura, parametros, contexto y licencia, pero se distribuye en safetensors para frameworks de servidor en lugar del formato LiteRT-LM optimizado para borde. No se dispone de datos de benchmarks ni de especificaciones de otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni tasas de alucinacion; como modelo de 2,5B, cabe esperar mayor propension a errores factuales que en modelos de mayor tamano.
- Sesgos: no se documenta la composicion del dataset de entrenamiento ni analisis de sesgos, por lo que no es posible evaluar sesgos conocidos.
- Razonamiento en int4: las cadenas de pensamiento de la version int4 son entre 3 y 4 veces mas largas que las de int8 y pueden agotar el presupuesto de tokens; para razonamiento que deba completarse se recomienda int8.
- Memoria en iOS: la seccion principal de pesos de int8 (2,54 GB) puede no mapearse en una sola pieza sin la entitlement de aumento de limite de memoria.
- Dependencia de version del runtime: el fichero int4 requiere litert-lm 0.18.0 o superior y el int8 la 0.16 o superior; versiones anteriores fallan al crear la conversacion.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el autor de la conversion int4 no es el autor original del modelo; conviene verificar la procedencia de los metadatos y pesos antes de un despliegue en produccion.
- Repositorio de gran tamano (16,7 GB) con multiples variantes; es necesario seleccionar cuidadosamente el artefacto adecuado al hardware y al caso de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/MiniCPM5-2B
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- LiteRT-LM: https://ai.google.dev/edge/litert-lm
- Instrucciones de conversion de MiniCPM5 en LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM/blob/main/models/minicpm5/README.md#model-conversion
- Configuracion oficial models/minicpm5: https://github.com/google-ai-edge/LiteRT-LM/tree/4a363c07/models/minicpm5
- App Edge Gallery (Google Play): https://play.google.com/store/apps/details?id=com.google.ai.edge.gallery&pli=1
- Releases de Edge Gallery: https://github.com/google-ai-edge/gallery/releases
- Wiki de Edge Gallery: https://github.com/google-ai-edge/gallery/wiki
- Repositorio de Edge Gallery: https://github.com/google-ai-edge/gallery/blob/main/README.md
- Conversion int4 original de referencia: mlboydaisuke/MiniCPM5-2B-LiteRT
- Paper referenciado (arXiv:2506.07900): https://arxiv.org/abs/2506.07900
