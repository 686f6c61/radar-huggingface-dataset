# esatapedico/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored-NVFP4-GGUF

## Resumen

Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored-NVFP4-GGUF es una familia de seis archivos GGUF publicados por el usuario esatapedico a partir del modelo DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored. El modelo subyacente es un ajuste fino de tipo "uncensored/heretic" sobre Qwen3.8-27B, un modelo denso de 27.320.698.304 parámetros con arquitectura híbrida que combina Gated DeltaNet con Gated Attention cada cuarta capa, contexto nativo de 262K tokens, torre de visión y cabeza MTP (multi-token prediction) integrada para decodificación especulativa. El trabajo de esatapedico se limita a la conversión numérica: transformar el checkpoint NVFP4 original a GGUF y construir una escalera de precisión para lm_head, token_embd y la cabeza MTP.

La relevancia de esta publicación es doble. Por un lado, permite ejecutar un modelo de 27B con backbone cuantizado en NVFP4 (W4A16, escalas FP8 E4M3, tamaño de grupo 16) en GPUs Blackwell con sm_120, manteniendo los tensores más sensibles a la calidad en precisiones superiores. Por otro, integra la cabeza MTP en cada archivo, de modo que la decodificación especulativa funciona sin un drafter separado mediante `--spec-type draft-mtp` en llama.cpp.

Los seis niveles comparten un backbone NVFP4 de 448 tensores byte-idéntico y difieren solo en la precisión de lm_head, embeddings y cabeza MTP, con tamaños que van de 14,86 GB (VERY-LOW) a 19,69 GB (VERY-HIGH). La licencia declarada es Apache 2.0 y el modelo está etiquetado para inglés y multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet + Gated Attention cada cuarta capa; cabeza MTP integrada; torre de visión |
| Parametros totales | 27.320.698.304 (27,3B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262K tokens (contexto nativo) |
| Tipos de cuantizacion | NVFP4 (W4A16, escalas FP8 E4M3, grupo 16) en backbone; Q2_K, Q3_K, IQ4_XS, Q5_0, Q6_K, Q8_0 y BF16 en lm_head/embeddings/MTP según nivel; seis archivos GGUF |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (1.314 tensores por archivo; 1.122 originales + 192 compañeros `.scale`, 856 de ellos F32) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de 27,3B parámetros que intercala capas de Gated DeltaNet (atención lineal con estado recurrente) con capas de Gated Attention cada cuarta capa, lo que reduce el coste de atención en contextos largos manteniendo capacidad expresiva. Incluye una torre de visión nativa que permite entrada multimodal y una cabeza MTP de predicción multi-token (`block_count` 65, `nextn_predict_layers` 1) que actúa como drafter interno para decodificación especulativa. El contexto nativo es de 262K tokens.

El ajuste TWIN-TURBO de DavidAU combina las técnicas Fable, Cold Fusion y Heretic/Uncensored sobre Qwen3.8-27B, con el objetivo declarado de reducir de forma marcada los tokens de razonamiento manteniendo la calidad. No se dispone en la información proporcionada de datos sobre volumen de tokens de entrenamiento, composición del dataset ni si se emplearon RLHF o DPO. La conversión de esatapedico preserva un backbone NVFP4 byte-idéntico en los seis niveles y varía únicamente la precisión de lm_head, token_embd y la cabeza MTP, de modo que la calidad y la velocidad de decodificación se escalan de forma controlada sin alterar el resto de los pesos.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de 262K tokens.
- Razonamiento con modo thinking; el ajuste está orientado a reducir tokens de razonamiento a calidad comparable.
- Entrada multimodal: visión e imagen a través de la torre de visión nativa y del proyector de visión original de Qwen3.8.
- Tool calling / function calling: la plantilla de chat corregida preserva `tool_calls`, incluye guardas del escáner REASON y una guarda para argumentos en forma de cadena; el autor recomienda modo razonamiento con temperatura 0,6-0,7 para tool calling.
- Decodificación especulativa con la cabeza MTP integrada (`--spec-type draft-mtp`), sin necesidad de drafter externo.
- Soporte multilingüe además del inglés.
- Capacidad de agentes y razonamiento multi-paso, condicionada a la calidad del template y al modo de razonamiento.

## Casos de uso

- Asistente conversacional de contexto largo: con 262K tokens de ventana puede mantener hilos extensos con documentación adjunta o historiales completos sin truncar, usando el nivel MEDIUM o MID-HIGH para equilibrar VRAM y calidad.
- Análisis de documentos e imágenes: la torre de visión y el proyector permiten procesar capturas, diagramas o páginas escaneadas junto a texto en una misma conversación, útil en herramientas de extracción de información.
- Automatización con tool calling: integrable en pipelines donde el modelo invoca funciones externas (APIs, bases de datos, calculadoras); conviene operar en modo razonamiento con temperatura 0,6-0,7 según la recomendación del autor.
- Generación de código y explicaciones técnicas: el modelo puede producir y revisar código dentro de flujos de CI/CD o asistentes de IDE, apoyándose en la ventana larga para incluir varios archivos de contexto.
- Despliegue en estación de trabajo Blackwell: los niveles LOW y MEDIUM caben en GPUs de 16-24 GB con cuantización agresiva de cabezas, permitiendo inferencia local con decodificación especulativa.
- Investigación sobre cuantización: la escalera de seis niveles con backbone idéntico sirve para estudiar el impacto de la precisión de lm_head y embeddings en calidad y velocidad de decodificación de forma aislada.
- Prototipado de agentes multi-paso: la combinación de contexto largo, tool calling y modo razonamiento permite construir agentes que planifican y ejecutan subtareas con verificación intermedia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: VERY-LOW ~14,86 GB, LOW ~15,53 GB, MEDIUM ~16,38 GB, MID-HIGH ~16,91 GB, HIGH ~17,57 GB, VERY-HIGH ~19,69 GB (tamaños decimales de archivo; hay que sumar KV cache y overhead).
- VERY-HIGH requiere aproximadamente 18 GiB de VRAM más KV cache, por lo que tarjetas de 16 GB caerán en offload a CPU.
- GPU recomendadas: Blackwell con sm_120 para aprovechar NVFP4 de forma nativa; en otras arquitecturas el rendimiento del backbone NVFP4 puede degradarse o requerir emulación.
- Cabe en GPUs de consumo de 24 GB (RTX 4090, RTX 3090) en los niveles LOW a MID-HIGH; en 16 GB solo los niveles más bajos con offload parcial.
- Despliegue: llama.cpp (soporte de `--spec-type draft-mtp` para la cabeza MTP); no se indica soporte de vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles; la decodificación especulativa con MTP integrada está pensada para mejorar la velocidad de decode, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen3.8-27B TWIN-TURBO NVFP4 GGUF) | 27,3B denso | 262K | Apache 2.0 | GGUF (6 niveles) | Híbrido Gated DeltaNet + Gated Attention, MTP integrada, visión |
| DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored (base) | 27,3B denso | 262K | Apache 2.0 | safetensors | Modelo original sin cuantizar; misma arquitectura y ajuste |
| esatapedico/...-NVFP4 (safetensors, compressed-tensors) | 27,3B denso | 262K | Apache 2.0 | safetensors NVFP4 | Checkpoint NVFP4 fuente de esta conversión GGUF |
| Qwen3.8-27B (upstream) | 27,3B denso | 262K | Apache 2.0 | safetensors | Modelo base sin el ajuste TWIN-TURBO ni la modificación Heretic |

No se dispone de datos de rendimiento comparado con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored/heretic": el ajuste elimina filtros de seguridad, por lo que puede generar contenido inapropiado, ofensivo o dañino sin rechazo; no es apto para aplicaciones de cara al público sin moderación adicional.
- Riesgo de alucinación inherente a los modelos de lenguaje; la reducción de tokens de razonamiento puede aumentar la tasa de errores en tareas que requieren verificación paso a paso.
- Tool calling en modo instruct sigue siendo deficiente según el propio autor; se recomienda modo razonamiento con temperatura 0,6-0,7 y validar las llamadas en producción.
- La plantilla de chat ha requerido varias correcciones (tool-call el 2026-09-12, multimodal el 2026-09-15); versiones anteriores pueden fallar al renderizar mensajes con imagen o vídeo.
- NVFP4 requiere hardware Blackwell (sm_120) para rendimiento nativo; en otras GPUs el backbone puede ejecutarse con menor eficiencia o requerir rutas alternativas.
- El nivel VERY-HIGH no cabe en GPUs de 16 GB sin offload a CPU, con la penalización de latencia correspondiente.
- Idiomas: el etiquetado declara inglés y multilingüe, pero no se especifica la cobertura ni la calidad por idioma; el castellano no está garantizado.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de seguridad traslada al desplegador toda la responsabilidad legal y ética sobre el contenido generado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/esatapedico/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored-NVFP4-GGUF
- Repositorio safetensors NVFP4: https://huggingface.co/esatapedico/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored-NVFP4
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored
- Sitio del autor de la conversión: https://www.esatapedico.com
