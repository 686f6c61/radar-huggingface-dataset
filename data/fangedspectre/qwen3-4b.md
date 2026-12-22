# FangedSpectre/Qwen3-4B

## Resumen

Qwen3-4B es un modelo de lenguaje causal denso de 4.022 millones de parametros (3.6B sin contar los embeddings) desarrollado por el equipo Qwen de Alibaba y publicado bajo licencia Apache 2.0. Esta ficha corresponde a la reproduccion alojada por el usuario FangedSpectre en Hugging Face, derivada del checkpoint base `Qwen/Qwen3-4B-Base`, con el mismo pipeline de generacion de texto y pesos en formato safetensors.

El modelo destaca por soportar conmutacion sin friccion entre modo de razonamiento (etiquetas think) y modo de respuesta directa dentro de una misma arquitectura, con una ventana de contexto nativa de 32.768 tokens ampliable a 131.072 mediante YaRN. Su arquitectura es un transformer causal de 36 capas con atencion por grupos (GQA) de 32 cabezas de consulta y 8 de clave-valor, lo que reduce el coste de memoria en inferencia respecto a atencion multi-cabeza completa.

Es relevante ahora porque combina un tamano de 4B parametros, apto para GPU de consumo, con capacidades de razonamiento, uso de herramientas y multilingue (mas de 100 idiomas y dialectos segun la model card), lo que lo convierte en una opcion practica para despliegues locales y entornos con presupuesto de VRAM limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (decoder-only) con GQA |
| Parametros totales | 4.022.468.096 (4.0B); 3.6B sin embeddings |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (compatible con GGUF, MLX y cuantizaciones de llama.cpp segun la model card) |
| Idiomas soportados | Mas de 100 idiomas y dialectos (segun model card); lista detallada no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 8.1 GB) |
| Capas | 36 |
| Cabezas de atencion | 32 para Q y 8 para KV (GQA) |
| Libreria | transformers (requiere transformers >= 4.51.0) |
| Modelo base | Qwen/Qwen3-4B-Base |

## Arquitectura y entrenamiento

Qwen3-4B es un transformer causal denso con 36 capas y atencion por grupos (GQA) de 32 cabezas de consulta frente a 8 de clave-valor. Esta configuracion reduce el tamano de la cache KV en inferencia, lo que facilita el despliegue en GPU de gama media y permite manejar contextos largos con menor huella de memoria. El modelo se entrena en dos etapas: preentrenamiento y postentrenamiento, segun la model card.

La innovacion principal de la familia Qwen3 es el soporte nativo de dos modos de operacion en un unico conjunto de pesos: modo de razonamiento (thinking), que genera contenido intermedio envuelto en etiquetas think antes de la respuesta final, y modo no-thinking para dialogo directo y eficiente. El cambio se controla mediante el parametro `enable_thinking` en `apply_chat_template` y tambien esta expuesto en los servidores SGLang y vLLM. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO; esos datos figuran como no disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y dialogo conversacional multi-turno.
- Razonamiento logico y matematico en modo thinking, con mejora declarada frente a QwQ y Qwen2.5 instruct en matematicas, generacion de codigo y razonamiento de sentido comun.
- Generacion y comprension de codigo.
- Soporte de tool calling / function calling en ambos modos (thinking y no-thinking), orientado a tareas de agente.
- Capacidades de agente y razonamiento multi-paso con integracion de herramientas externas.
- Multilingue: mas de 100 idiomas y dialectos, con instrucciones y traduccion.
- Alineacion con preferencias humanas orientada a escritura creativa, role-playing y seguimiento de instrucciones.
- Conmutacion entre modo thinking y modo no-thinking mediante `enable_thinking`.
- Ventana de contexto ampliable a 131.072 tokens con YaRN.
- No se mencionan capacidades de vision ni de audio en la informacion disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto nativo, ejecutandose en una GPU de consumo con cuantizacion de 4 u 8 bits, lo que lo hace adecuado para asistentes de escritorio o entornos sin conexion.
- Generacion de codigo integrada en IDE: con 4B parametros y soporte de tool calling, puede completar funciones, explicar codigo y llamar a herramientas de analisis estatico dentro de extensiones de editor o pipelines de CI/CD.
- Agentes automatizados con herramientas: la combinacion de modo thinking y function calling permite construir agentes que planifican, invocan APIs y verifican resultados en tareas de varios pasos.
- Analisis de documentos largos: con la extension YaRN hasta 131.072 tokens, es viable resumir contratos, informes o transcripciones extensas en una sola pasada, aunque con mayor coste de memoria.
- Atencion al cliente automatizada: el modo no-thinking ofrece respuestas rapidas y naturales para dialogo general, con alineacion orientada a multi-turno y seguimiento de instrucciones.
- Traduccion y procesamiento multilingue: el soporte de mas de 100 idiomas permite tareas de traduccion, clasificacion y extraccion de informacion en entornos internacionales.
- Tutoria matematica y resolucion de problemas: el modo thinking genera un razonamiento intermedio antes de la respuesta, util para explicar pasos de un problema a un estudiante.
- Prototipado de investigacion: al ser Apache 2.0 y de 4B parametros, sirve como modelo de referencia para experimentos de fine-tuning o evaluacion de tecnicas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blog y a la documentacion de Qwen para obtener las evaluaciones detalladas, pero no incluye cifras concretas de MMLU, HumanEval, GSM8K u otros conjuntos en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en precision BF16/FP16 para los 4.022 millones de parametros mas la cache KV; en cuantizacion de 8 bits, en torno a 4-5 GB; en 4 bits, alrededor de 2,5-3 GB. Estas cifras son estimaciones basadas en el tamano de los pesos, no datos publicados en la informacion disponible.
- GPU recomendadas: A100, H100 o L40S para despliegues de alta concurrencia y contextos largos; RTX 4090 o RTX 3090 para uso individual con precision completa.
- GPU de consumo: cabe en tarjetas con 8 GB o mas en cuantizacion de 4 u 8 bits (por ejemplo RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 4070); con contexto extendido a 131.072 tokens la cache KV aumenta considerablemente y puede requerir mas memoria.
- Opciones de despliegue: vLLM (>= 0.8.5) y SGLang (>= 0.4.6.post1) con soporte de parser de razonamiento; Ollama, LM Studio, MLX-LM, llama.cpp y KTransformers para uso local; tambien es compatible con text-generation-inference y endpoints compatibles segun los tags del Hub.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-4B (esta ficha) | 4.0B denso | 32.768 nativos / 131.072 con YaRN | Apache 2.0 | Modo thinking conmutable, tool calling, mas de 100 idiomas |
| Qwen2.5-3B-Instruct | 3.1B denso | 32.768 nativos | Apache 2.0 | Generacion anterior, sin modo thinking nativo |
| Llama 3.2 3B Instruct | 3.2B denso | 131.072 | Llama 3.2 Community License | Contexto largo nativo, licencia con restricciones de uso |
| Gemma 3 4B | 4B denso | 131.072 | Gemma Terms of Use | Multimodal en algunas variantes, licencia con condiciones |

Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo modelo generativo de 4B parametros, puede producir contenido factualmente incorrecto, especialmente en modo no-thinking y en dominios especializados.
- Repeticiones infinitas: la model card advierte explicitamente de que pueden aparecer repeticiones sin fin si no se ajustan los parametros de muestreo; recomienda `presence_penalty` de 1.5 y seguir las practicas recomendadas de temperatura y top-p.
- Sesgos: no se documentan sesgos especificos en la informacion disponible, pero el modelo hereda los sesgos de los datos de preentrenamiento, no detallados.
- Limitaciones de contexto: el contexto nativo es de 32.768 tokens; superarlo requiere activar YaRN, lo que incrementa el consumo de memoria y puede degradar la calidad en posiciones muy lejanas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, esta reproduccion concreta pertenece a un tercero (FangedSpectre) y no al equipo Qwen, por lo que conviene verificar la integridad de los pesos frente al checkpoint oficial.
- Caveat de produccion: la model card oficial indica que se requiere transformers >= 4.51.0; versiones anteriores fallan con `KeyError: 'qwen3'`. Ademas, el repositorio tiene 54 descargas y 0 likes en el momento de la consulta, por lo que es una copia de bajo uso y sin validacion comunitaria.
- El modo thinking consume mas tokens de salida, lo que aumenta latencia y coste; para dialogos simples conviene desactivarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FangedSpectre/Qwen3-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Modelo oficial Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub: https://github.com/QwenLM/Qwen3
- Documentacion: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Licencia: https://huggingface.co/Qwen/Qwen3-4B/blob/main/LICENSE
- Paper referenciado (arxiv:2309.00071): https://arxiv.org/abs/2309.00071
- Paper referenciado (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
