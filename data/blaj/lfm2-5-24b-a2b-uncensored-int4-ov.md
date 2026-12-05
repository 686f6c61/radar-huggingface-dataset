# blaj/LFM2.5-24B-A2B-Uncensored-int4-ov

## Resumen

LFM2.5-24B-A2B-Uncensored-int4-ov es una conversion a formato OpenVINO IR con cuantizacion INT4 de un modelo derivado de LFM2.5-24B-A2B, el modelo de lenguaje de tipo Mixture-of-Experts desarrollado originalmente por Liquid AI. La version aqui descrita ha sido producida por el usuario blaj, que parte del checkpoint pottokao/LFM2.5-24B-A2B-Uncensored, una variante "abliterated" (sin los mecanismos de rechazo habituales) del modelo original de Liquid AI. El resultado es un artefacto optimizado para inferencia en hardware Intel, principalmente GPUs Arc, mediante el runtime OpenVINO GenAI.

El modelo resuelve el problema de desplegar un MoE de gran tamano (24 mil millones de parametros totales con aproximadamente 2 mil millones activos por token) en hardware de consumo o estaciones de trabajo Intel, gracias a la cuantizacion weight-only asimetrica en INT4 con grupo de tamano 128 y respaldo INT8. El repositorio ocupa 37,9 GB e incluye el grafo IR, tokenizer y detokenizer nativos, configuracion de origen y plantilla de chat.

La relevancia actual radica en dos aspectos: por un lado, demuestra el flujo de conversion de modelos MoE hibridos a OpenVINO con soporte de paged attention en GPU; por otro, la naturaleza "uncensored" del checkpoint base lo hace interesante para investigacion sobre alineamiento y evaluacion de sesgos, aunque con implicaciones claras de responsabilidad para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (lfm2_moe, familia LFM2.5 de Liquid AI) |
| Parametros totales | 24B (aproximado, segun nombre del modelo) |
| Parametros activos | ~2B (aproximado, segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 asimetrica weight-only, group size 128, ratio 1.0, respaldo INT8 asimetrico |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | OpenVINO IR (grafo + BIN), tokenizer y detokenizer nativos |
| Tamano del repositorio | 37,9 GB |
| Runtime | OpenVINO GenAI / OVMS (revision paged-attention) o firma Optimum (revision main) |
| Hardware objetivo | Intel Arc GPU (probado con OpenVINO/GenAI 2026.4 y OVMS 2026.4.1) |
| Precisión de KV cache | f16 (recomendado en los ejemplos) |

## Arquitectura y entrenamiento

El modelo subyacente pertenece a la familia LFM2.5 de Liquid AI, etiquetada en el repositorio como `lfm2_moe`, lo que indica una arquitectura Mixture-of-Experts. Con 24B parametros totales y aproximadamente 2B activos por token, el modelo sigue el patron de escalado eficiente en computo: alta capacidad de almacenamiento con coste de inferencia reducido por token. La model card no detalla la composicion exacta del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion corresponde al checkpoint upstream de Liquid AI y no se reproduce en este repositorio.

La innovacion tecnica destacable de esta ficha no esta en el entrenamiento sino en la conversion y el empaquetado. La cuantizacion se realizo con Optimum Intel y NNCF en modo weight-only asimetrico INT4 con grupo de 128 y precision de respaldo INT8. El autor proporciona dos revisiones: `main`, con la firma de entrada original de Optimum y atencion SDPA con estado, y `paged-attention`, que anade `position_ids` por token para que la reescritura de paged attention de OpenVINO GenAI funcione correctamente en GPU. El autor documenta que la revision PA produce logits no identicos bit a bit a SDPA, pero coincide en el token top en prefill y en tres pasos de decodificacion forzada sobre una replay de 2.072 tokens, y que supero dos pruebas de tool calling con prompts de mas de 2.000 tokens en OVMS GPU.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat incluida en el repositorio.
- Razonamiento y generacion de codigo, heredados del modelo base LFM2.5.
- Soporte de tool calling / function calling, verificado por el autor en pruebas con OVMS GPU sobre prompts largos.
- Capacidad de operar como modelo de agentes en flujos multi-paso, segun la verificacion de tool-call y readback documentada.
- Inferencia con paged attention en GPU Intel Arc mediante OpenVINO GenAI, con prefix caching configurable (desactivado en el ejemplo del autor).
- Modo "uncensored": el checkpoint base ha sido abliterated, por lo que no aplica los rechazos tipicos del modelo original.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio o thinking mode: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU Intel Arc: el formato OpenVINO IR INT4 permite ejecutar un MoE de 24B en hardware Intel consumer o profesional sin GPU NVIDIA, usando el pipeline `LLMPipeline` de OpenVINO GenAI con KV cache en f16.
- Servicio de inferencia con OVMS: la revision `paged-attention` esta pensada para grafos `HttpLLMCalculator` con `pipeline_type: LM_CB`, lo que permite montar un endpoint compatible con OpenAI sobre GPU Intel para aplicaciones internas.
- Investigacion sobre alineamiento y abliteration: al ser una variante sin rechazos, sirve para estudiar como cambia el comportamiento del modelo al eliminar los mecanismos de seguridad, comparando respuestas frente al LFM2.5 original.
- Evaluacion de tool calling en produccion: el autor verifico llamadas a herramientas con prompts de mas de 2.000 tokens, lo que lo hace util para prototipar agentes que consultan APIs y leen resultados.
- Generacion de codigo asistida en entornos con hardware Intel: el modelo puede integrarse en asistentes de IDE o pipelines de CI/CD que ya dispongan de GPUs Arc, evitando dependencias de CUDA.
- Procesamiento de conversaciones largas: la ventana de contexto del modelo base (no especificada aqui) y el soporte de paged attention con KV cache f16 permiten gestionar dialogos multi-turno con historial extenso.
- Experimentacion con cuantizacion INT4 en MoE: el repositorio documenta el proceso Optimum + NNCF, por lo que sirve como referencia para convertir otros MoE hibridos a OpenVINO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta pruebas de equivalencia funcional entre las revisiones SDPA y paged attention (logits identicos en 16 casos de prefill, padding izquierdo, decodificacion con cache y reordenamiento de beam; coincidencia del token top en una replay de 2.072 tokens), sin cifras de MMLU, HumanEval, GSM8K ni throughput medido.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 37,9 GB en INT4, por lo que se necesita al menos esa cantidad de memoria de GPU para cargar los pesos completos; con KV cache f16 y contexto largo el consumo adicional puede ser significativo.
- GPU recomendadas: Intel Arc (probado por el autor con OpenVINO/GenAI 2026.4 y OVMS 2026.4.1). No hay datos de compatibilidad con A100, H100 o RTX 4090 en la informacion proporcionada, aunque el formato OpenVINO esta orientado a hardware Intel.
- GPU consumer: cabe en GPUs Intel Arc de gama alta con 48 GB o en configuraciones multi-GPU; en Arc de 16 GB o 24 GB no cabe sin offloading o cuantizacion adicional.
- Opciones de despliegue: OpenVINO GenAI (`LLMPipeline`), OpenVINO Model Server (OVMS) con `HttpLLMCalculator`, y clientes OpenVINO nativos que alimenten `position_ids` explicitamente en la revision PA. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| blaj/LFM2.5-24B-A2B-Uncensored-int4-ov | 24B totales / ~2B activos | no disponible | OpenVINO IR INT4 | LFM Open License v1.0 | Conversion INT4 para GPU Intel; variante uncensored |
| pottokao/LFM2.5-24B-A2B-Uncensored | 24B totales / ~2B activos | no disponible | safetensors (presumible) | LFM Open License v1.0 | Checkpoint base sin cuantizar; requiere conversion |
| LiquidAI/LFM2.5-24B-A2B | 24B totales / ~2B activos | no disponible | safetensors (presumible) | LFM Open License v1.0 | Modelo original alineado de Liquid AI |

La comparacion con alternativas de otros fabricantes (por ejemplo, MoE de tamano similar de Mistral o Qwen) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint base es "uncensored" (abliterated): no aplica los rechazos de seguridad del modelo original, por lo que puede generar contenido danino, ilegal o sesgado sin filtro. No es adecuado para aplicaciones de cara al publico sin capas adicionales de moderacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad en este repositorio.
- Idiomas soportados no especificados: no se puede garantizar calidad multilingue sin evaluacion propia.
- Longitud de contexto no documentada en esta ficha; conviene consultar la model card upstream de Liquid AI.
- La revision `paged-attention` no es compatible con el loader hibrido LFM de Optimum Intel instalado; los clientes OpenVINO nativos deben alimentar `position_ids` explicitamente.
- Los logits de PA y SDPA no son identicos bit a bit; para aplicaciones que requieran reproducibilidad exacta, usar la revision `main` con SDPA.
- Licencia LFM Open License v1.0: conviene revisar los terminos exactos para uso comercial, ya que la model card la etiqueta como "other" y remite al archivo LICENSE del repositorio.
- El modelo solo se ha probado en GPU Intel Arc con versiones concretas de OpenVINO (2026.4) y OVMS (2026.4.1); otras configuraciones no estan validadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/blaj/LFM2.5-24B-A2B-Uncensored-int4-ov
- Revision paged-attention: https://huggingface.co/blaj/LFM2.5-24B-A2B-Uncensored-int4-ov/tree/paged-attention
- Revision main: https://huggingface.co/blaj/LFM2.5-24B-A2B-Uncensored-int4-ov/tree/main
- Modelo base (uncensored): https://huggingface.co/pottokao/LFM2.5-24B-A2B-Uncensored
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Licencia LFM Open License v1.0: https://huggingface.co/blaj/LFM2.5-24B-A2B-Uncensored-int4-ov/blob/main/LICENSE
