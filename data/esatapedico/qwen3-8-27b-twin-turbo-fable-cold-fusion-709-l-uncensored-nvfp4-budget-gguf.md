# esatapedico/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored-NVFP4-BUDGET-GGUF

## Resumen

Este repositorio contiene dos cuantizaciones GGUF de bajo presupuesto del modelo DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored, un ajuste fino de la clase 709-L sobre una base Qwen3.8-27B. El autor, esatapedico, publica estas variantes como los miembros mas ligeros de una familia NVFP4, con el objetivo declarado de que usuarios con una sola GPU Blackwell de 16 GB de VRAM puedan servir el modelo. La arquitectura subyacente es un transformer denso hibrido de 26.896 millones de parametros (26,9B) que combina Gated DeltaNet con Gated Attention, incorpora una torre de vision nativa y declara una longitud de contexto nativa de 262.144 tokens.

La caracteristica tecnica central es que ambos ficheros comparten una columna vertebral NVFP4 nativa de 448 tensores, identica byte a byte con el resto de la familia, y difieren unicamente en la precision del lm_head y del token embedding. Respecto a las variantes superiores, se ha eliminado el cabezal MTP (multi-token prediction) y se han fijado los tensores restantes a los tipos mas pequenos, de modo que no hay decodificacion especulativa. El resultado son ficheros de unos 14,6-14,7 GB que caben en tarjetas consumer de 16 GB.

El modelo base es un tune "uncensored" (sin censura) del autor DavidAU, con licencia Apache 2.0. La relevancia actual reside en la combinacion de contexto muy largo, vision y un formato NVFP4 optimizado para Blackwell en un tamano que cabe en una unica GPU consumer, aunque con concesiones claras de precision en las capas de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido: Gated DeltaNet + Gated Attention, con torre de vision nativa |
| Parametros totales | 26.895.998.912 (26,9B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | NVFP4 (W4A16) en la columna vertebral; lm_head en Q3_K (BUDGET) o Q2_K (STARVED); token embedding en Q2_K; normas, escalas y gates en F32 |
| Idiomas soportados | Ingles y multilingue (segun etiquetas del autor) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: BUDGET y STARVED) |

## Arquitectura y entrenamiento

El modelo base es un ajuste de clase 709-L sobre Qwen3.8-27B, descrito por el autor como un hibrido denso que alterna capas de Gated DeltaNet (atencion lineal con estado recurrente) y capas de Gated Attention clasica, con 64 capas en total y una torre de vision nativa. La longitud de contexto nativa declarada es de 262.144 tokens. El proceso de cuantizacion descrito en la model card parte del modelo BF16, que se autocaustiza a NVFP4 con tensores comprimidos (W4A16, sin calibracion), manteniendo en BF16 el lm_head, el cabezal MTP y las capas de vision y atencion lineal durante esa fase; despues se convierte el checkpoint NVFP4 a GGUF y se construyen los ficheros finales sobre la columna vertebral compartida.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La innovacion destacable de esta publicacion no esta en el entrenamiento sino en el empaquetado: la columna vertebral NVFP4 de 448 tensores se preserva identica byte a byte en toda la familia, se eliminan los 15 tensores del bloque MTP (dejando `block_count` 64 y `nextn_predict_layers` 0) y se fijan los tensores de cabeza a los tipos mas pequenos. Cada fichero contiene 1.299 tensores: los 448 del backbone NVFP4, 849 tensores F32 de normas, escalas y gates (657 originales mas 192 companeros `.scale` anadidos en la rerelease del 11 de diciembre de 2026) y los dos tensores de cabeza. Al no incluir cabezal MTP no hay decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto nativa de 262.144 tokens.
- Razonamiento y modo de razonamiento explicito (el autor recomienda modo reasoning con temperatura 0,6-0,7 para tool calling).
- Tool calling y function calling, con plantilla de chat corregida en septiembre de 2026 (preserva `tool_calls`, guardas del escaner de razonamiento y guarda de argumentos de tipo string). El propio autor advierte que el tool calling en modo instruct sigue siendo pobre.
- Capacidades multimodales: torre de vision nativa compatible con el proyector de vision original de Qwen3.8; la plantilla corregida renderiza tokens de vision para mensajes de imagen y video.
- Soporte multilingue segun las etiquetas del autor (ingles y multilingue).
- Modelo sin censura (uncensored): el ajuste base reduce los rechazos en contenido sensible.
- Sin decodificacion especulativa: al haberse eliminado el cabezal MTP, no se beneficia del camino `draft-mtp` de llama.cpp.

## Casos de uso

- Procesamiento de documentos largos en una sola GPU de 16 GB: con 262.144 tokens de contexto nativo, el modelo puede ingerir informes completos, expedientes o bases de codigo y responder preguntas sobre ellos sin fragmentacion, algo poco habitual en modelos que caben en VRAM consumer.
- Asistente conversacional con vision en estacion de trabajo local: la torre de vision permite describir capturas, diagramas o fotogramas de video; combinado con el contexto largo, sirve para analizar series de imagenes con su transcripcion asociada.
- Tool calling en pipelines de automatizacion: con la plantilla corregida y modo reasoning a temperatura 0,6-0,7, puede invocar funciones para consultar APIs, bases de datos o sistemas de ficheros en flujos de agentes de varios pasos.
- Generacion de codigo y explicacion tecnica: el modelo base Qwen3.8 tiene buen desempeno en codigo; esta variante permite ejecutarlo en local para autocompletado, revision de parches o generacion de tests sin enviar codigo a servicios externos.
- Investigacion sobre modelos sin censura: util para estudiar comportamiento, sesgos y robustez de modelos con rechazos reducidos en entornos controlados, con la advertencia de que la licencia Apache 2.0 no exime de responsabilidad sobre el contenido generado.
- Despliegue edge o en portatiles con GPU Blackwell de 16 GB: los ficheros de 14,6-14,7 GB permiten servir el modelo con llama.cpp en una unica tarjeta consumer, por ejemplo para prototipos offline o entornos con requisitos de privacidad estrictos.
- Evaluacion comparativa de cuantizaciones: al compartir backbone byte a byte con los niveles MTP de la familia, estos ficheros sirven para medir el impacto aislado de la precision del lm_head (Q3_K frente a Q2_K) y de la ausencia de decodificacion especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los ficheros pesan 14,72 GB (BUDGET) y 14,59 GB (STARVED); con overhead de contexto y cache KV, el objetivo declarado es una unica GPU Blackwell de 16 GB de VRAM. Contextos cercanos a los 262.144 tokens requeriran VRAM adicional significativa para la cache KV.
- GPU recomendadas: tarjetas Blackwell (sm_120) de 16 GB, como la RTX 5070 Ti o la RTX 5080; el soporte NVFP4 esta ligado a esta generacion. En GPUs sin soporte NVFP4 nativo el rendimiento sera mucho menor o la carga fallara.
- Cabe en GPU consumer: si, en el segmento Blackwell de 16 GB; no esta pensado para GPUs de generaciones anteriores ni para tarjetas con menos de 16 GB.
- Opciones de despliegue: llama.cpp con soporte NVFP4 (builds posteriores al PR #28898, segun la model card); no requiere el camino `draft-mtp` al haberse eliminado el cabezal MTP. No se mencionan otros motores (vLLM, TGI, Ollama) en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (BUDGET / STARVED) | 26,9B denso | 262.144 | NVFP4 + cabezas Q3_K/Q2_K | Apache 2.0 | GGUF en Hugging Face |
| Familia MTP de esatapedico (NVFP4-GGUF) | 26,9B denso | 262.144 | NVFP4 con cabezal MTP | Apache 2.0 | GGUF en Hugging Face |
| DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored (base) | 26,9B denso | 262.144 | BF16 (referencia) | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes de la misma familia descritas en la informacion disponible; no se han proporcionado datos de rendimiento que permitan comparar con modelos de otros autores.

## Limitaciones y advertencias

- Precision reducida en las capas de cabeza: el lm_head en Q3_K (BUDGET) o Q2_K (STARVED) y el token embedding en Q2_K introducen perdida de calidad respecto a los niveles MTP de la familia; el propio autor reconoce concesiones de precision.
- Sin decodificacion especulativa: al eliminar el cabezal MTP se renuncia a la aceleracion por speculative decoding, lo que reduce el throughput frente a las variantes MTP.
- Tool calling en modo instruct pobre segun el autor; se recomienda modo reasoning con temperatura 0,6-0,7.
- Dependencia de hardware: el backbone NVFP4 requiere GPU Blackwell (sm_120) y builds recientes de llama.cpp con soporte NVFP4; no es portable a GPUs sin esa capacidad.
- Modelo sin censura: el ajuste base reduce los rechazos, lo que aumenta el riesgo de generar contenido danino, sesgado o inexacto; requiere filtros y supervision en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como todo modelo generativo, puede producir afirmaciones falsas con aparente seguridad.
- Idiomas: las etiquetas declaran ingles y multilingue, pero no se especifica la cobertura ni la calidad por idioma; el castellano no esta verificado.
- Licencia Apache 2.0: permite uso comercial, pero no exime del cumplimiento normativo sobre el contenido generado ni de las politicas de la plataforma de despliegue.
- Fechas y versiones: el repositorio ha tenido varias rereleases (12 y 15 de septiembre y 11 de diciembre de 2026) que cambian la plantilla de chat y anaden tensores de escala; conviene verificar los SHA-256 publicados antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/esatapedico/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored-NVFP4-BUDGET-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored
- Familia NVFP4 con MTP: https://huggingface.co/esatapedico/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored-NVFP4-GGUF
- Sitio del autor: https://www.esatapedico.com
