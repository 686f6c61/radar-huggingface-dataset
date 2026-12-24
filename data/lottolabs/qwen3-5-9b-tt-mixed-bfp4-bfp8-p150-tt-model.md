# Lottolabs/Qwen3.5-9B-TT-Mixed-BFP4-BFP8-P150-tt-model

## Resumen
Lottolabs/Qwen3.5-9B-TT-Mixed-BFP4-BFP8-P150-tt-model es un checkpoint derivado de Qwen/Qwen3.5-9B (revision c202236) reformateado para ejecutarse nativamente en hardware Tenstorrent Blackhole P150. Lottolabs re-empaqueta los pesos en un formato mixto BFP4/BFP8 preservando embeddings, parametros no lineales y los 15 tensores MTP en precision sin perdida, y lo sirve mediante un runtime tt-metal junto a un plugin de vLLM que expone una API compatible con OpenAI en el puerto 20000.

El modelo base es un híbrido de 9.000 millones de parametros con atencion lineal Gated DeltaNet y atencion completa con compuertas, 32 capas y una cabeza MTP (multi-token prediction) de una capa. Esta orientado a chat de texto, razonamiento y tool calling con un unico usuario y una ventana maxima de 8.192 tokens en una sola tarjeta P150. Es relevante ahora porque demuestra la viabilidad de servir un LLM de 9B en aceleradores no-GPU con decodificacion especulativa MTP-1 y decodificacion trazada, aunque con limitaciones claras de concurrencia (max_num_seqs = 1).

El paquete incluye un hipervisor de perfiles (mtp por defecto y no-mtp) y una correccion importante frente a la release anterior: el sesgo de redondeo BF16 en la suma de tiles y el truncado de decay en la actualizacion recurrente del estado Gated DeltaNet, que provocaban deriva en decodificaciones largas. Tras el cambio, KL(decode || prefill) se mantiene en 0,006-0,011 hasta 8.192 tokens, con un coste de aproximadamente 1,1-1,5 % en tiempo por ciclo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet (atencion lineal) + atencion completa con compuertas; 32 capas; cabeza MTP de 1 capa |
| Parametros totales | ~9B (modelo base Qwen/Qwen3.5-9B; parametros exactos no disponibles) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | Pesos en BFP4/BFP8 mixto (proyecciones); embeddings, parametros no lineales y 15 tensores MTP en precision sin perdida |
| Idiomas soportados | No disponible (el paquete no declara idiomas; el modelo base Qwen3.5 no los especifica en esta informacion) |
| Licencia | apache-2.0 |
| Formato de pesos | Checkpoint nativo Tenstorrent (tt-model container); ~9,7 GB en cache HF para el directorio checkpoint/ |

## Arquitectura y entrenamiento
El modelo combina capas de atencion lineal Gated DeltaNet con capas de atencion completa con compuertas, lo que reduce el coste de decodificacion a contexto largo respecto a un transformer puramente atencional. Se anade una cabeza MTP (multi-token prediction) de una capa, utilizada para decodificacion especulativa MTP-1: se predice y verifica un token extra por paso de decodificacion, con resistencias reportadas de 0,661 (aceptacion) frente a 0,670 en la version previa.

En la release actual se corrigio el kernel recurrente Gated DeltaNet (recurrent_gated_delta_rule.cpp) para eliminar un sesgo de redondeo al sumar tiles BF16 y un truncado de decay (exp(g) > 0,99805 se convertia en 1,0), problemas que causaban deriva entre prefill y decode a partir de longitudes medias. Tras la correccion, la desviacion KL se mantiene plana en 0,006-0,011 hasta 8.192 tokens y la coincidencia de top-1 es del 94,9-98,4 %. El coste en rendimiento es de +1,5 % en ciclo con MTP (32,18 ms/ciclo, 51,6 tokens/s) y +1,1 % sin MTP (27,84 ms/paso, 35,9 tokens/s). Se re-midio la carga bit-exacta en ambos modos (31.784.960 bytes exactos entre procesos nuevos), aunque las pruebas de equivalencia incluidas en el checkpoint no cubren el kernel C++ modificado. No hay informacion sobre tokens de entrenamiento, composicion del dataset ni si se uso RLHF/DPO; esta copia es un paquete comunitario, no un entrenamiento nuevo.

## Capacidades
- Generacion de texto libre single-turn y multi-turno con contexto de hasta 8.192 tokens.
- Razonamiento con modo thinking activado por defecto (salida separada en el campo `reasoning`); se desactiva por peticion con `chat_template_kwargs.enable_thinking = false`.
- Tool calling / function calling con el parser `qwen3_coder`; devuelve `tool_calls` y `finish_reason: tool_calls`.
- Decodificacion especulativa MTP-1 nativa en el perfil por defecto.
- Compatibilidad completa con la API OpenAI de vLLM: chat completions, completions y /v1/models.
- Capacidades multimodales desactivadas explicitamente (`--limit-mm-per-prompt 0`); imagenes y video se rechazan.
- Concurrencia limitada: un unico usuario simultaneo por instancia (max_num_seqs = 1).

## Casos de uso
- Asistente de codigo con tool calling: el modelo puede ejecutar llamadas a herramientas desde el IDE o un agente de CI, separando pensamiento y respuesta final, gracias al parser `qwen3_coder` y al campo `reasoning`.
- Atencion al cliente automatizada de alcance medio: una ventana de 8.192 tokens permite gestionar conversaciones multi-turno con historial de soporte, aunque solo con un usuario activo por tarjeta P150.
- Agentes de razonamiento multi-paso: la cabeza MTP y el campo de razonamiento facilitan cadenas que combinan planificacion y llamadas a herramientas, con latencia de aproximadamente 51,6 tokens/s en MTP.
- Despliegue en entornos sin GPU NVIDIA: uso en servidores con Tenstorrent Blackhole donde no se quiere depender de CUDA, mediante `tt serve` y contenedor Docker.
- Evaluacion comparativa de precisión mixta BFP4/BFP8: util como referencia experimental sobre el impacto de cuantizaciones de bajo bit en la calidad de un modelo 9B en produccion.
- Generacion de texto batch de un solo flujo en investigacion: entornos donde se prueban cadenas largas de razonamiento (hasta 8.192 tokens) con el perfil `no-mtp` para medir el efecto de la decodificacion especulativa frente a la convencional.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento reportados son de inferencia: latencia de 32,18 ms/ciclo y 51,6 tokens/s con MTP frente a 27,84 ms/paso y 35,9 tokens/s sin MTP, con una tasa de aceptacion de 0,661 sobre un ejemplo de 3 prompts y 2.048 tokens en modo greedy.

## Requisitos de hardware
- Exclusivo para Tenstorrent Blackhole P150; no se ha validado ni descrito ejecucion en GPU NVIDIA o AMD.
- Memoria: aproximadamente 9,7 GB en cache HF para el checkpoint, mas espacio para caches de kernel y tensores del dispositivo generadas en el primer arranque.
- Unidad: una tarjeta P150 por instancia, con malla P150 y un unico usuario (`max_num_seqs = 1`).
- Despliegue: `tt serve Lottolabs/Qwen3.5-9B-TT-Mixed-BFP4-BFP8-P150-tt-model` o directamente `tt-model serve`; requiere Docker y Tenstorrent CLI (o tt-model). El servidor OpenAI-compatible escucha en el puerto 20000 o el siguiente disponible.
- Primer arranque: varios minutos de compilacion de kernels y conversion del checkpoint; los arranques posteriores reutilizan caches.
- Rendimiento: 51,6 tokens/s con MTP y 35,9 tokens/s sin MTP, sobre un unico flujo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Formato |
|---|---|---|---|---|---|
| Qwen/Qwen3.5-9B (base) | ~9B | No disponible en el paquete | apache-2.0 | GPU (no especificado) | Pesos originales |
| Lottolabs Qwen3.5-9B TT-Mixed BFP4/BFP8 P150 (este) | ~9B | 8.192 tokens | apache-2.0 | Tenstorrent Blackhole P150 | Checkpoint TT nativo |
| Lottolabs Qwen3.5-9B-TT-Mixed-BFP4-BFP8-P150 (release previa) | ~9B | 8.192 tokens | apache-2.0 | Tenstorrent Blackhole P150 | Checkpoint TT nativo |

El modelo base comparte arquitectura y tamaño pero no incluye las optimizaciones TT ni la cuantizacion mixta; la release previa de Lottolabs uso los mismos pesos cuantizados pero con el kernel Gated DeltaNet sin corregir, por lo que presentaba deriva en decodificaciones largas. No se han encontrado comparativas con otros modelos 9B de caracteristicas equivalentes en la informacion disponible.

## Limitaciones y advertencias
- Paquete comunitario no oficial: no es una release de Qwen ni de Tenstorrent, lo que implica soporte y garantias limitadas.
- Una sola tarjeta P150 por instancia y un unico usuario (max_num_seqs = 1): no apto para servicios concurrentes sin escalado horizontal.
- Ventana de contexto fija de 8.192 tokens: insuficiente para documentos largos, RAG con muchos fragmentos o agentes que acumulen grandes historiales.
- Modalidades restringidas a texto: imagenes y video se rechazan explicitamente.
- Cambio de comportamiento en esta release: el kernel Gated DeltaNet modificado altera las salidas, incluso en modo greedy con temperature = 0, respecto a la version anterior.
- Pruebas de equivalencia limitadas: el script `native_checkpoint.py` no cubre el kernel C++ modificado, aunque la carga bit-exacta se verifico de forma independiente.
- Riesgo de alucinacion no cuantificado: no hay benchmarks ni evaluaciones de seguridad publicadas.
- Idiomas y sesgos no documentados: el paquete no declara idiomas soportados ni analisis de sesgo.
- Licencia apache-2.0 para el receptor, pero el autor del modelo no proporciona avisos de uso comercial mas alla de la licencia base.
- Primer arranque lento (varios minutos de compilacion) e infra que exige Docker y hardware P150; no es portable a entornos CUDA sin reempaquetado.

## Enlaces
- Hugging Face del paquete: https://huggingface.co/Lottolabs/Qwen3.5-9B-TT-Mixed-BFP4-BFP8-P150-tt-model
- Checkpoint de la release: https://huggingface.co/Lottolabs/Qwen3.5-9B-TT-Mixed-BFP4-BFP8-P150
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Manifiesto de bundles: https://github.com/LottoLottoLotto/tt-model-bundles
- tt-metal (rama): https://github.com/LottoLottoLotto/tt-metal/tree/lottolabs/qwen3.5-9b-mixed-p150
- vllm (rama): https://github.com/LottoLottoLotto/vllm/tree/lottolabs/qwen3.5-9b-mixed-p150
- tt-model-plugins (rama): https://github.com/LottoLottoLotto/tt-model-plugins/tree/lottolabs/qwen3.5-9b-mixed-p150
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Prerequisitos de Tenstorrent CLI: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
