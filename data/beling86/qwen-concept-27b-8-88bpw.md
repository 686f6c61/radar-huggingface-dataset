# Beling86/Qwen-Concept-27B-8.88BPW

## Resumen

Qwen-Concept-27B-8.88BPW es una cuantizacion W8A8 INT8 mixta del modelo inclusionAI/Qwen-Concept-27B, publicada por el usuario Beling86. El modelo base emplea una arquitectura hibrida de atencion lineal y atencion completa con una cabeza de prediccion multi-token (MTP), y esta cuantizacion combina SmoothQuant con GPTQ sensible a activaciones para reducir el peso en disco a unos 28 GB manteniendo el 97,10 % de coincidencia top-1 con los logits de referencia en BF16.

La ficha resulta relevante para desarrolladores que necesitan servir un modelo de ~27B en una unica GPU de 32 o 48 GB sin renunciar a precisiones razonables de generacion. Al estar empaquetado en formato `compressed-tensors`, es compatible de forma nativa con vLLM (>= 0.28) y SGLang en GPUs Ampere, Ada y Hopper, e incluye soporte para decodificacion especulativa mediante la cabeza MTP.

La licencia declarada es Apache-2.0, lo que faculta el uso comercial siempre que se respeten los terminos de dicha licencia. El numero de parametros totales y activos no esta verificado en la informacion disponible y no debe inferirse a partir del tamano de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida de atencion lineal y atencion completa (qwen3_5_text), con cabeza Multi-Token Prediction (MTP) |
| Parametros totales | no disponible (recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de vLLM usa `--max-model-len 32768` |
| Tipos de cuantizacion | W8A8 INT8 mixta: 288 modulos con activaciones INT8 dinamicas por token y 112 modulos con activaciones BF16 (W8A16); capas no cuantizadas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (arquitectura base); cuantizacion creada por @Beling86 con `compressed-tensors` y `llm-compressor` |
| Formato de pesos | Safetensors en formato `compressed-tensors` (incluye `model-mtp.safetensors`); repo de 29,9 GB |

## Arquitectura y entrenamiento

El modelo base inclusionAI/Qwen-Concept-27B presenta una arquitectura hibrida que intercala mecanismos de atencion lineal y atencion completa, junto con una cabeza de Multi-Token Prediction (MTP) que permite decodificacion especulativa. La cuantizacion aplicada respeta esa estructura: los modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y los `linear_attn` de entrada usan INT8 simetrico por canal con activaciones INT8 dinamicas por token (W8A8), mientras que `mlp.down_proj` y `linear_attn.out_proj` se mantienen con activaciones BF16 (W8A16) por su sensibilidad. Los embeddings, `lm_head`, LayerNorms, `conv1d` y sesgos GDN quedan en BF16.

La cuantizacion aplica SmoothQuant para suprimir valores atipicos de activacion y GPTQ sensible a activaciones para los pesos. No se dispone de informacion sobre el corpus, numero de tokens, composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo original en la informacion proporcionada. La fidelidad declarada frente a la referencia BF16 sobre 24 x 512 = 12264 posiciones es de 97,10 % de coincidencia top-1, KLD media 0,00726 (mediana 0,00422, P99 0,0421), PPL de 26,615 frente a 26,614, y KLD P99.9 clavada en 0,1491.

## Capacidades

- Generacion de texto autoregresiva con ventana de contexto configurable (el ejemplo oficial usa 32768 tokens).
- Decodificacion especulativa nativa mediante la cabeza Multi-Token Prediction (hasta 2 tokens especulados en la configuracion de ejemplo).
- Atencion hibrida que combina atencion lineal y completa, orientada a mayor eficiencia en contextos largos.
- Inferencia en precision mixta INT8 con motores compatibles con `compressed-tensors`.
- Compatibilidad con endpoints estandar de Hugging Face e integracion con pipeline de text-generation de transformers.
- Capacidades multilingues, de codigo, razonamiento o tool calling: no disponibles en la informacion proporcionada.
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Servicio de chat conversacional en produccion: el modelo se sirve con vLLM o SGLang en una unica GPU de 32-48 GB usando entre 32 y 64 GB totales de VRAM; su naturaleza conversacional permite atender sesiones multi-turno con contexto largo.
- Asistente interno sobre documentacion corporativa: la ventana de 32768 tokens configurable permite inyectar manuales o expedientes extensos como prefijo y obtener respuestas sin recortes agresivos.
- Generacion de codigo en pipelines automatizados: el modelo puede insertarse en un endpoint OpenAI-compatible expuesto por vLLM para integrarse con editores y herramientas internas.
- Razonamiento sobre documentacion tecnica en lotes: mediante SGLang y decodificacion especulativa MTP se pueden procesar volantos de prompts a traves de inferencia continua.
- Despliegues con requisitos de coste de VRAM: la cuantizacion W8A8 reduce el peso a ~28 GB, permitiendo evitar GPUs de 80 GB y usar tarjetas como RTX 6000 Ada o RTX 5090.
- Investigacion de compresion de modelos: los datos de fidelidad (top-1 agreement, KLD y PPL) sirven como referencia publica para comparar tecnicas SmoothQuant + GPTQ sobre modelos hibridos con MTP.
- Aplicaciones de baja latencia mediante especulacion: activar la cabeza MTP reduce el numero de pasos de decodificacion cuando el servidor es compatible con `--speculative-config`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion declarada corresponde a metricas de fidelidad frente a la referencia BF16:

| Metrica | Valor |
|---|---|
| Top-1 next-token agreement | 97,10 % |
| KLD mean | 0,00726 |
| KLD median | 0,00422 |
| KLD P99 | 0,0421 |
| KLD P99.9 | 0,1491 |
| Max worst-case logit drift | 0,7987 |
| PPL BF16 -> cuantizado | 26,635 -> 26,614 |

## Requisitos de hardware

- Peso en disco: ~28 GB (repo de safetensors de 29,9 GB).
- VRAM estimada: una GPU de 32 GB o 48 GB si se retiene el modelo completo con overhead de KV cache y el `--gpu-memory-utilization 0.92` recomendado.
- Opcion de dos GPUs de 24 GB: `--tensor-parallel-size 2`.
- GPUs compatibles oficialmente: Ampere (RTX 3090, A10, A100), Ada (RTX 4090, L40S, RTX 6000 Ada) y Hopper (H100, H200).
- La model card cita como opciones de memoria: RTX 5090 de 32 GB, RTX 6000 Ada de 48 GB, A100 40/80 GB y CMP 170HX de 64 GB.
- Motores de despliegue: vLLM >= 0.28 y SGLang de forma nativa; compatibilidad con transformers mediante `trust-remote-code`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Formato / precision | Tamano en disco | Contexto | Licencia | Compatibilidad de servicio |
|---|---|---|---|---|---|
| Beling86/Qwen-Concept-27B-8.88BPW | W8A8 INT8 mixta, `compressed-tensors` | ~28 GB | no disponible (ejemplo a 32768) | Apache-2.0 (arquitectura base) | vLLM >= 0.28, SGLang |
| inclusionAI/Qwen-Concept-27B | BF16 sin cuantizar | no disponible | no disponible | no disponible | transformers, motores estandar |
| ConceptCountry/qwen-concept-27b | BF16 (referencia en la model card) | no disponible | no disponible | no disponible | referencia de evaluacion declarada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de terceros (por ejemplo, otros modelos de 27B con cuantizacion INT8) en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; no se debe inferir el numero de parametros ni la VRAM a partir del tamano del peso.
- La model card de la cuantizacion usa un identificador distinto en el ejemplo de `vllm serve` (Beling86/Qwen-Concept-27B-SmoothQuant-W8A8-v2) frente al ID real del repo, lo que puede generar errores si se copia sin corregir.
- Los `linear_attn.out_proj` y `mlp.down_proj` mantienen activaciones BF16; el resto de modulos W8A8 requiere kernels compatibles (Ampere o superiores). En GPUs mas antiguas o entornos sin soporte de `compressed-tensors`, la inferencia puede fallar.
- La longitud maxima de contexto efectiva del modelo base no se documenta en la informacion disponible; 32768 es solo un valor de ejemplo del comando de servicio.
- No hay informacion sobre sesgos, calidad en idiomas concretos, soporte de tool calling o riesgo de alucinacion especificos; deben evaluarse empiricamente antes de llevarlo a produccion.
- La licencia Apache-2.0 cubre la arquitectura base; las condiciones moleculares del modelo base inclusionAI/Qwen-Concept-27B no se detallan en el README y conviene verificarlas antes de un uso comercial.
- El modelo tiene 68 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopcion o pruebas de terceros.
- La cuantizacion W8A8 introduce deriva de logits no nula (max worst-case logit drift 0,7987); en tareas de razonamiento estricto o salida estructurada puede requerir validacion adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Beling86/Qwen-Concept-27B-8.88BPW
- Modelo base declarado: https://huggingface.co/inclusionAI/Qwen-Concept-27B
- Modelo referenciado en la model card: https://huggingface.co/ConceptCountry/qwen-concept-27b
- Identificador citado en el ejemplo de `vllm serve`: https://huggingface.co/Beling86/Qwen-Concept-27B-SmoothQuant-W8A8-v2
