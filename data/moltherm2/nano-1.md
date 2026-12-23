# moltherm2/nano-1

## Resumen

Zoo Nano-1 es un modelo de lenguaje causal de 4.000 millones de parametros (3.600 millones sin contar los embeddings) publicado por moltherm2 bajo el identificador `moltherm2/nano-1`. La model card lo presenta como una adaptacion de la arquitectura Qwen3-4B cuantizada a 4 bits en formato MLX, orientada a computacion en el borde (edge computing) y entornos con recursos limitados, con una huella de memoria declarada de aproximadamente 700 MB.

El modelo se distribuye en la libreria `mlx`, lo que lo hace directamente ejecutable en hardware Apple Silicon mediante `mlx_lm` (version 0.25.2 o superior). Su propuesta principal es ofrecer un unico modelo capaz de alternar entre modo de razonamiento (thinking) y modo directo (non-thinking) mediante el parametro `enable_thinking` del chat template, con una ventana de contexto nativa de 32.768 tokens ampliable a 131.072 mediante YaRN.

Es relevante ahora porque combina un tamano de 4B con cuantizacion 4-bit y soporte de razonamiento conmutable, lo que permite desplegar inferencia local en portatiles y dispositivos edge sin depender de GPU de centro de datos. No obstante, el repositorio no registra descargas ni likes en el momento de la consulta y la model card conserva referencias cruzadas a Qwen y a `zooai/nano-1`, lo que conviene tener en cuenta al evaluar su procedencia y soporte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivada de Qwen3-4B) con GQA |
| Parametros totales | 4,0B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | 100+ idiomas y dialectos segun la model card (sin lista detallada) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |
| Capas | 36 |
| Cabezas de atencion | 32 para Q, 8 para KV (GQA) |
| Tamano del repo | 2,1 GB |
| Huella de memoria declarada | ~700 MB |

## Arquitectura y entrenamiento

La model card describe un transformer causal con 36 capas y atencion con query grouping (32 cabezas de consulta y 8 de clave/valor), coherente con la arquitectura Qwen3. La cuantizacion a 4 bits en formato MLX reduce el peso en disco y en memoria hasta el entorno de los 700 MB declarados, lo que permite ejecutar el modelo en equipos Apple Silicon con memoria unificada modesta. El contexto nativo es de 32.768 tokens y puede extenderse a 131.072 mediante interpolacion YaRN.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La model card indica que el modelo pasa por etapas de pretraining y post-training, y atribuye a Qwen3 mejoras en razonamiento, alineacion con preferencias humanas y capacidades de agente, pero no aporta cifras propias de entrenamiento para esta variante. Tampoco se documenta si la cuantizacion 4-bit se aplico unicamente a los pesos lineales o tambien a los embeddings.

## Capacidades

- Generacion de texto conversacional con soporte de plantilla de chat.
- Razonamiento conmutable: modo thinking (etiquetas think) para logica compleja, matematicas y codigo, y modo non-thinking para dialogo general, controlables mediante `enable_thinking`.
- Generacion de codigo y resolucion de problemas matematicos segun las capacidades heredadas de Qwen3.
- Soporte de tool calling y function calling en ambos modos.
- Capacidades de agente y razonamiento multi-paso para tareas con integracion de herramientas externas.
- Multilingue: la model card declara soporte de mas de 100 idiomas y dialectos, con instrucciones y traduccion.
- Escritura creativa, role-playing y seguimiento de instrucciones en conversaciones multi-turno.

## Casos de uso

- Asistente local en portatil Apple Silicon: con ~700 MB de huella en 4-bit, el modelo puede ejecutarse integramente en memoria unificada y responder en modo non-thinking para consultas cotidianas sin coste de API.
- Razonamiento matematico y depuracion de codigo en modo thinking: activando `enable_thinking=True` con los parametros recomendados (Temperature 0.6, TopP 0.95, TopK 20, MinP 0) se obtienen cadenas de razonamiento para problemas de logica y generacion de codigo.
- Agente con tool calling en entornos edge: el soporte de function calling permite integrar el modelo en flujos que consultan APIs locales o ficheros sin salir del dispositivo.
- Procesamiento de documentos largos: la ventana de 32.768 tokens nativa, ampliable a 131.072 con YaRN, permite resumir o extraer informacion de contratos, informes o transcripciones extensas.
- Traduccion y atencion multilingue: los 100+ idiomas declarados lo hacen util para soporte en varios idiomas o traduccion de contenido en aplicaciones locales.
- Prototipado rapido de chatbots: la plantilla de chat y la API de `mlx_lm` permiten levantar un asistente conversacional en pocas lineas de codigo para demos o pruebas internas.
- Clasificacion y extraccion estructurada en pipelines offline: al poder desactivar el razonamiento, se reduce la latencia en tareas de extraccion de entidades o etiquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card atribuye a la familia Qwen3 mejoras frente a QwQ y Qwen2.5-Instruct en matematicas, codigo y razonamiento logico, pero no incluye tablas numericas propias para esta variante cuantizada.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 700 MB en 4-bit segun la model card; el repo ocupa 2,1 GB en disco.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por usar la libreria MLX; no se documenta soporte nativo en GPU NVIDIA.
- Cabe en hardware consumer: si, en equipos Apple con memoria unificada de 8 GB o superior, al ser un modelo de 4B en 4-bit.
- Opciones de despliegue: `mlx_lm` (version >= 0.25.2) es el camino documentado. La model card menciona `enable_thinking` en APIs de SGLang y vLLM, pero esos enlaces apuntan a la documentacion de Qwen y no se confirma que esta variante MLX sea compatible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Zoo Nano-1 (moltherm2/nano-1) | 4,0B | 32.768 (131.072 con YaRN) | Apache 2.0 | MLX 4-bit | Derivado de Qwen3-4B, enfoque edge, 0 descargas |
| Qwen3-4B | 4,0B | 32.768 (131.072 con YaRN) | Apache 2.0 | safetensors, GGUF, MLX | Modelo base de referencia, ampliamente soportado |
| Llama 3.2 3B Instruct | 3,2B | 131.072 | Llama Community License | safetensors, GGUF | Licencia con restricciones para uso comercial |
| Phi-4-mini | 3,8B | 128.000 | MIT | safetensors, GGUF | Buen rendimiento en razonamiento y codigo |

La comparativa se basa en especificaciones publicas de los modelos alternativos; no hay datos de benchmarks de Zoo Nano-1 que permitan comparar rendimiento cuantitativo.

## Limitaciones y advertencias

- Procedencia y soporte: el repositorio registra 0 descargas y 0 likes, y la model card mezcla referencias a Qwen y a `zooai/nano-1` (en el `license_link`), lo que sugiere una adaptacion no oficial; conviene verificar la autoria antes de uso en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion para esta variante cuantizada.
- Cuantizacion 4-bit: la cuantizacion puede degradar la precision en tareas de razonamiento y codigo respecto al modelo Qwen3-4B original; no hay datos comparativos publicados.
- Modo thinking: la model card advierte explicitamente de no usar decodificacion greedy en modo thinking, ya que puede provocar repeticiones infinitas y degradacion del rendimiento.
- Compatibilidad: requiere `transformers >= 4.52.4` y `mlx_lm >= 0.25.2`; versiones anteriores lanzan `KeyError: 'qwen3'`.
- Dependencia de plataforma: el formato MLX limita la ejecucion a hardware Apple; no se documenta conversion a GGUF ni soporte en CUDA.
- Idiomas: aunque se declaran 100+ idiomas, no se aporta lista ni evaluaciones por idioma.
- Licencia: Apache 2.0 permite uso comercial, pero el `license_link` de la model card apunta a un repositorio distinto (`zooai/nano-1`), lo que conviene aclarar legalmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moltherm2/nano-1
- Licencia referenciada en la model card: https://huggingface.co/zooai/nano-1/blob/main/LICENSE
- Sitio de Zoo AI: https://zoo.ngo/ y https://zoo.ai
- Repositorio GitHub de Zoo: https://github.com/zoo-ai
- Documentacion de SGLang para modos thinking: https://qwen.readthedocs.io/en/latest/deployment/sglang.html#thinking-non-thinking-modes
- Documentacion de vLLM para modos thinking: https://qwen.readthedocs.io/en/latest/deployment/vllm.html#thinking-non-thinking-modes
- Paper referenciado en tags (arXiv:2309.00071): https://arxiv.org/abs/2309.00071
