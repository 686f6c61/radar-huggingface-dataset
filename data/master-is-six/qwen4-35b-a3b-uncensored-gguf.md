# master-is-six/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una distribucion de cuantizaciones GGUF del modelo Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. Esta version concreta la publica el usuario master-is-six y aplica una modificacion de tipo "abliterated" (tambien etiquetada como "uncensored" y "zero-lobotomy"), orientada a eliminar los mecanismos de rechazo y alineacion excesiva del modelo base, manteniendo el resto de capacidades intactas.

El modelo parte de un total declarado de 55.518.065.792 parametros en safetensors, aunque la nomenclatura comercial "35B-A3B" indica 35 mil millones de parametros totales con aproximadamente 3 mil millones activos por token, un patron habitual en arquitecturas MoE eficientes. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y los idiomas declarados son ingles y chino.

La relevancia de esta publicacion radica en su enfoque practico: ofrece cuantizaciones calibradas con imatrix (Q4_K_M, Q8_0 y variantes de precision mixta con sensibilidad) pensadas para ejecutarse en GPUs de consumo como la RTX 3090 o la RTX 4090, con comandos de despliegue listos para llama.cpp, Ollama y LM Studio. El autor reporta velocidades de hasta 191 t/s en Q4_K_M y tecnicas de offload de la tabla de embeddings por capa (PLE) a RAM del sistema para reducir el consumo de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), variante qwen4exp con Hyper-Connection |
| Parametros totales | 55.518.065.792 (segun safetensors); nomenclatura comercial 35B |
| Parametros activos | Aproximadamente 3B (denominacion A3B) |
| Longitud de contexto | Hasta 32.768 tokens en los ejemplos de despliegue; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0, DP-20GB-RTX4090-PLE-CPU, DP-24GB-RTX4090-Ultra (precision mixta con sensibilidad) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivos imatrix de calibracion y SHA256SUMS.txt) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con enrutamiento por token, en la que solo una fraccion de los parametros totales (del orden de 3B) se activa en cada paso de inferencia, lo que reduce el coste computacional manteniendo una capacidad de representacion elevada. La variante qwen4exp incorpora lo que el autor denomina "Hyper-Connection-Aware", un mecanismo de conexiones entre capas que el proceso de cuantizacion debe preservar cuidadosamente para no degradar la calidad.

La modificacion "abliterated" o "zero-lobotomy" consiste en una intervencion sobre las direcciones de rechazo en el espacio de activaciones, que elimina la tendencia del modelo a declinar peticiones sin reentrenar los pesos desde cero. El autor no detalla el dataset de calibracion mas alla de indicar que las cuantizaciones usan imatrix con calibracion verificada mediante perplejidad en WikiText-2 y evaluaciones out-of-distribution (codigo, JSON, CJK y matematicas), comparando el Logit-KL frente a la referencia sin perdida Q8_0. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre las etapas de RLHF o DPO aplicadas por el equipo original de Qwen.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento y resolucion de problemas de matematicas (el autor reporta GSM8K al 96 % en su poster de benchmarks).
- Generacion de codigo, con HumanEval reportado al 95 %.
- Razonamiento de sentido comun y conocimiento general (ARC reportado al 99 %).
- Soporte de tool calling y function calling heredado del modelo base Qwen4.
- Capacidad de razonamiento multi-paso y uso como agente, segun las caracteristicas del modelo base.
- Modo sin censura: responde a peticiones que el modelo base rechazaria, manteniendo el resto de capacidades.
- Compatibilidad con llama.cpp, Ollama y LM Studio mediante formato GGUF.
- Soporte de decodificacion con atencion flash (`-fa on`) y cuantizacion de cache KV (`-ctk q8_0`, `-ctv q8_0`).
- Vision multimodal, MTP nativo y soporte para GPUs de 6 GB no estan incluidos en esta distribucion; el autor remite a sus variantes Jumping-Omni para esas funciones.

## Casos de uso

- Asistente conversacional sin filtros para investigacion: el modelo permite estudiar el comportamiento de un LLM sin las capas de rechazo, util para analisis de seguridad, red teaming y evaluacion de sesgos en entornos controlados.
- Generacion de codigo en produccion: con HumanEval reportado al 95 % y soporte de tool calling, puede integrarse en pipelines de CI/CD para autocompletar, revisar y generar pruebas unitarias, ejecutandose en una unica RTX 4090 con la variante DP-24GB-Ultra.
- Razonamiento matematico y analisis cuantitativo: GSM8K al 96 % lo hace adecuado para resolver problemas aritmeticos y algebraicos en herramientas educativas o de analisis financiero.
- Despliegue en estaciones de trabajo con una sola GPU: la variante DP-20GB-RTX4090-PLE-CPU permite ejecutar el modelo completo en 20,49 GiB de VRAM mas 10,7 GiB de RAM, con 3,5 GiB libres para cache KV de 16K tokens, ideal para prototipado local sin infraestructura cloud.
- Atencion al cliente automatizada en ingles y chino: la ventana de contexto de hasta 32K tokens permite gestionar conversaciones multi-turno con historial extenso y documentacion adjunta.
- Generacion de contenido creativo y escritura asistida sin restricciones tematicas: util para guionismo, ficcion y redaccion donde el modelo base impondria filtros.
- Servicio de inferencia de alto rendimiento: con 191 t/s en Q4_K_M segun el autor, es viable para servir multiples usuarios concurrentes en un solo servidor con llama-server o vLLM (este ultimo requiere conversion a otro formato).
- Experimentacion con tecnicas de cuantizacion: las variantes de precision mixta con sensibilidad y los archivos imatrix incluidos permiten reproducir y comparar metodologias de cuantizacion.

## Benchmarks y rendimiento

El autor publica resultados en el poster y en la model card, aunque no se especifica la metodologia completa de cada evaluacion.

| Benchmark | Resultado reportado |
|---|---|
| ARC | 99 % |
| GSM8K | 96 % |
| HumanEval | 95 % |
| Velocidad Q4_K_M | 191 t/s |

Comparativa de cuantizaciones (perplejidad y divergencia frente a Q8_0):

| Variante | Tamano en disco | VRAM | WikiText-2 PPL | OOD PPL | OOD Logit-KL vs Q8 |
|---|---|---|---|---|---|
| DP-20GB-RTX4090-PLE-CPU | 31,20 GiB | 20,49 GiB (+10,7 GiB RAM) | 6,4624 | 2,2102 | 0,017159 |
| DP-24GB-RTX4090-Ultra | 22,51 GiB | 22,51 GiB | 7,3295 | 2,3752 | 0,101156 |
| IQ4_XS uniforme | 28,40 GiB | 28,40 GiB | 6,6092 | 2,2672 | 0,038418 |
| IQ3_XS uniforme | 24,41 GiB | 24,41 GiB | 7,6818 | 2,5499 | 0,171134 |
| Q3_K_M uniforme | 26,55 GiB | 26,55 GiB | 11,2331 | 3,4210 | 0,464824 |

## Requisitos de hardware

- VRAM estimada: desde 20,49 GiB con la variante DP-20GB (mas 10,7 GiB de RAM del sistema para la tabla PLE) hasta 55,01 GiB con Q8_0.
- GPUs recomendadas: RTX 3090 o RTX 4090 (24 GB) para las variantes DP-20GB y DP-24GB; A100 40/80 GB o H100 para Q6_K y Q8_0.
- Cabe en GPU de consumo: si, en RTX 3090 y RTX 4090 con las variantes de precision mixta o IQ4_XS; Q4_K_M requiere 24-32 GB y Q5_K_M 32-40 GB.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama, LM Studio. vLLM y TGI no soportan GGUF de forma nativa en esta configuracion.
- Latencia y throughput: 191 t/s reportados en Q4_K_M; el resto de tasas no estan disponibles.
- Ajuste recomendado: usar `-ot per_layer_token_embd=CPU` para mover la tabla de embeddings por capa a RAM y liberar 10-20 GB de VRAM sin perdida apreciable de velocidad.
- Cache KV: se recomienda cuantizar a q8_0 (`-ctk q8_0 -ctv q8_0`) para maximizar la ventana de contexto en 24 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 35B totales / ~3B activos | hasta 32K en ejemplos | Apache 2.0 | GGUF en HF | Variante sin censura, cuantizaciones calibradas con imatrix |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors en HF | Modelo original con alineacion y filtros |
| Qwen4-35B-A3B-Uncensored (safetensors) | 35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors en HF | Version abliterated sin cuantizar del mismo autor |
| Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF en HF | Variante del mismo autor con vision multimodal, MTP y soporte de 6 GB |

## Limitaciones y advertencias

- La modificacion abliterated elimina los mecanismos de rechazo, lo que puede producir contenido ofensivo, ilegal o peligroso; no se recomienda su despliegue en aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion inherente a los LLM, agravado por la ausencia de capas de seguridad que en el modelo base podrian limitar afirmaciones no verificadas.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- La ventana de contexto practica depende de la VRAM disponible; en configuraciones de 24 GB con 16K tokens de cache KV el margen es ajustado.
- El autor advierte de que no debe descargarse el repositorio completo (367 GB) sino un unico archivo GGUF; los archivos `*.imatrix.gguf` son metadatos de calibracion y no modelos ejecutables.
- Los benchmarks reportados (ARC 99 %, GSM8K 96 %, HumanEval 95 %) no incluyen detalles de metodologia ni comparacion con el modelo base, por lo que deben tomarse con cautela.
- La licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado por una variante sin censura.
- No se dispone de informacion sobre sesgos especificos medidos ni sobre evaluaciones de seguridad independientes.
- El modelo base Qwen4-35B-A3B y sus fechas de publicacion no estan verificados en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo sin cuantizar del mismo autor: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante con vision y MTP: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Variante para 6 GB: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-Strata
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
