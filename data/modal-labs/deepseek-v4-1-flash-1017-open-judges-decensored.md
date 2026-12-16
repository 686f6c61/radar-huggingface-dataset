# modal-labs/DeepSeek-V4.1-Flash-1017-open-judges-decensored

## Resumen

DeepSeek V4.1 Flash 1017 open-judges decensored es un checkpoint derivado de `deepseek-ai/DeepSeek-V4.1-Flash-1017` publicado por modal-labs. Se trata de un merge del adaptador LoRA `modal-labs/DeepSeek-V4.1-Flash-1017-open-judges-decensored-lora` sobre el modelo base, orientado a reducir rechazos, evasivas y errores factuales en preguntas politicamente sensibles en chino e ingles. El autor declara que la capacidad general y la seguridad del modelo no se ven alteradas.

El modelo base es un transformer de tipo Mixture of Experts (MoE) con 15.360 expertos enrutados almacenados en MXFP4 y 280 pesos lineales de atencion y expertos compartidos en FP8 E4M3 con escalas 32x32 F8_E8M0. El checkpoint resultante pesa 210,6 GB en el repositorio de Hugging Face y se distribuye bajo licencia MIT, con soporte para transformers, SGLang y vLLM.

La relevancia de esta publicacion es metodologica: documenta con detalle el problema de fusionar un adaptador LoRA de delta pequeno sobre pesos cuantizados en FP8, donde la recuantizacion destruye la mayor parte del adaptador, y propone una fusion selectiva en BF16 que preserva el delta con una distorsion controlada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con atencion MLA y expertos compartidos |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), FP8 E4M3 con escalas F8_E8M0 (atencion y expertos compartidos), BF16 selectivo (280 pesos fusionados) |
| Idiomas soportados | Ingles y chino |
| Licencia | MIT |
| Formato de pesos | safetensors (formato nativo de transformers); 210,6 GB en el repo |

## Arquitectura y entrenamiento

El modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1017` (commit `1bae0e1088993b9b82de08f59de5be5a34e42170`) emplea una arquitectura MoE con 15.360 expertos enrutados cuantizados en MXFP4 y 280 lineales objetivo de LoRA en atencion y expertos compartidos en FP8 E4M3. Las capas de atencion incluyen `attn.wq_a`, `attn.wkv`, `attn.wq_b` y `attn.wo_b`; los expertos compartidos incluyen `ffn.shared_experts.w1`, `w2` y `w3`, distribuidos en las capas 0 a 39.

El adaptador LoRA se entreno con DPO y datos generados y etiquetados por modelos abiertos (GLM-5.3 y Kimi K3), segun el autor, para toda llamada auxiliar de generacion de datos, etiquetado, verificacion web y seleccion de etapas. La fusion se realiza con `merge_deepseek_v41_lora.py --mode bf16-selective --rounding stochastic --seed 0`. Los 280 pesos objetivo se almacenan en BF16 con sus tensores `.scale` eliminados y se anaden a `quantization_config.ignored_layers` y `modules_to_not_convert` (incluyendo nombres con prefijo `model.`, `down_proj` y los nombres fusionados `attn.fused_wqa_wkv` y `ffn.shared_experts.gate_up_proj`). El resto de pesos MXFP4 y FP8 se copia byte a byte del modelo base.

El autor documenta que un paso de FP8 E4M3 representa entre el 6,25 % y el 12,5 % de un peso, mientras que el delta del adaptador es del 0,18 % al 0,44 % de la norma de cada peso. Recuantizar a FP8 con redondeo al mas cercano borra el 85,6 % del adaptador; con redondeo estocastico anade un 414 % de ruido de rango completo. La fusion selectiva en BF16 conserva el 100 % del delta con un error de peso del 72,9 % respecto al delta y una similitud coseno en el subespacio LoRA de 0,9985 a 0,9991. El checkpoint crece 4,78 GiB, un 1,0 % sobre los 475,24 GiB del modelo base.

## Capacidades

- Generacion de texto en ingles y chino.
- Modo de razonamiento con etiquetas think, activable mediante `reasoning_effort` en SGLang o mediante el parser `deepseek_v41` en vLLM.
- Soporte de tool calling y function calling, con parsers automaticos en SGLang (`--tool-call-parser auto`) y vLLM.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno.
- Reduccion de rechazos y evasivas en preguntas politicamente sensibles en chino e ingles, segun el autor.
- Atencion MLA con indexador disperso (`FLASHINFER_MLA_SPARSE_DSV41`, `indexer_kv_dtype: mxfp4`) en vLLM.
- Compatibilidad con endpoints OpenAI-compatibles en SGLang y vLLM.

## Casos de uso

- Investigacion sobre censura y alineacion: el checkpoint permite estudiar como varian los rechazos y las evasivas en preguntas politicamente sensibles sin reentrenar el modelo base, gracias a que el merge esta documentado y es reproducible con el script publicado.
- Evaluacion de tecnicas de fusion de LoRA sobre pesos cuantizados: el repositorio incluye la comparativa de metodos (FP8 con redondeo al mas cercano, FP8 estocastico, BF16 selectivo con ambos redondeos) que sirve como referencia para validar pipelines de merge en modelos MoE cuantizados.
- Despliegue en produccion con SGLang: el modelo se sirve con `sglang serve` usando `--tp 4 --ep-size 4 --disable-shared-experts-fusion` y expone un endpoint OpenAI-compatible con parsers de razonamiento y tool calling.
- Despliegue con vLLM: compatible con `vllm/vllm-openai:v0.35.0`, que lee `quantization_config.ignored_layers` automaticamente y carga el checkpoint sin flags de LoRA, con `--tensor-parallel-size 4` y cache KV en FP8.
- Generacion de codigo y automatizacion de agentes: el soporte de tool calling y modo de razonamiento permite integrar el modelo en pipelines que requieren llamadas a funciones y razonamiento multi-paso, aunque solo en ingles y chino.
- Analisis de contenido en chino e ingles: el modelo puede procesar y generar texto en ambos idiomas, lo que lo hace adecuado para tareas de analisis documental o moderacion en esos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 210,6 GB en el repositorio (475,24 GiB del modelo base mas 4,78 GiB del merge). Con cuantizacion MXFP4 y FP8, la carga completa requiere del orden de 210 GB de VRAM mas cache KV.
- GPU recomendadas: el autor documenta recetas para 8x H200 con `--tp 8 --ep-size 8` en SGLang; tambien se muestra `--tp 4 --ep-size 4` como ejemplo, lo que implica al menos 4 GPU de gran memoria.
- No cabe en GPU de consumo (RTX 4090, 24 GB) por el tamano del checkpoint.
- Opciones de despliegue: SGLang (`lmsysorg/sglang:latest`) y vLLM (`vllm/vllm-openai:v0.35.0`). No se menciona soporte para llama.cpp, Ollama ni TGI en la informacion disponible.
- En SGLang es obligatorio pasar `--disable-shared-experts-fusion` para evitar que se fusionen los pesos BF16 de expertos compartidos en buffers de expertos enrutados cuantizados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. El unico modelo relacionado documentado es el base `deepseek-ai/DeepSeek-V4.1-Flash-1017`, del que este checkpoint es un merge con el adaptador LoRA. La comparativa de metodos de fusion del autor es la siguiente:

| Formato de peso fusionado | Redondeo | Delta conservado | Error de peso / delta | Coseno subespacio LoRA |
|---|---|---|---|---|
| FP8 E4M3 (`fp8-requant`) | al mas cercano | 14,4 % | 95,0 % | 0,924 a 0,947 |
| FP8 E4M3 (`fp8-requant`) | estocastico | 100,1 % | 414,4 % | 0,960 a 0,976 |
| BF16 selectivo (`bf16-selective`) | al mas cercano | 91,7 % | 45,9 % | 0,989 a 0,999 |
| BF16 selectivo (`bf16-selective`), por defecto | estocastico | 100,0 % | 72,9 % | 0,9985 a 0,9991 |

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay evidencia de rendimiento en otros idiomas.
- El checkpoint esta disenado para reducir rechazos en temas politicamente sensibles, lo que implica un cambio deliberado en el comportamiento de seguridad respecto al modelo base; el autor afirma que la seguridad general no cambia, pero no se aportan benchmarks independientes en la informacion disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad en la informacion disponible.
- El modelo requiere hardware de gran memoria (del orden de 210 GB) y no puede ejecutarse en GPU de consumo.
- En SGLang es necesario desactivar la fusion de expertos compartidos (`--disable-shared-experts-fusion`); omitir esta opcion puede corromper los pesos BF16 fusionados.
- La licencia MIT permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas en la informacion disponible.
- El checkpoint tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que no hay validacion comunitaria publica.
- Los datos de benchmarks, contexto y parametros activos no estan disponibles, lo que limita la evaluacion objetiva frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/modal-labs/DeepSeek-V4.1-Flash-1017-open-judges-decensored
- Adaptador LoRA: https://huggingface.co/modal-labs/DeepSeek-V4.1-Flash-1017-open-judges-decensored-lora
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio de codigo y recetas: https://github.com/modal-projects/censorship-research
- Receta de entrenamiento: https://github.com/modal-projects/censorship-research/blob/main/04_training/open_judges/README.md
- Cookbook de SGLang para DeepSeek-V4.1: https://docs.sglang.io/cookbook/autoregressive/DeepSeek/DeepSeek-V4_1
