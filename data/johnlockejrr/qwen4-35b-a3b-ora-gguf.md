# johnlockejrr/Qwen4-35B-A3B-Ora-GGUF

## Resumen

Qwen4-35B-A3B-Ora-GGUF es una redistribución cuantizada en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, desarrollado por el equipo Qwen de Alibaba Cloud. La cuantización original en 3,5 bits por peso (bpw) es obra de Ora Computing, y esta variante concreta, publicada por el usuario johnlockejrr, re-codifica los tensores densos a Q8_0 para que el runtime Loom pueda ejecutarlos con sus kernels existentes. Se trata de un modelo MoE (Mixture of Experts) con 55.518.065.792 parámetros totales según los metadatos del Hub, y la nomenclatura del autor indica 35B de parámetros con 3B activos.

El modelo está orientado a inferencia local en hardware de consumo, con etiquetas que apuntan a Strix Halo (APU de AMD) y al runtime Loom. El pipeline declarado es image-text-to-text, lo que indica soporte multimodal de entrada de imagen y texto, aunque la model card no detalla las capacidades de visión. La relevancia de esta ficha radica en que documenta una variante de cuantización específica para un runtime concreto, con diferencias importantes respecto al GGUF original de Ora.

Advertencia clave: este repositorio no es un reemplazo directo del GGUF de Ora en llama.cpp, ya que elimina la capa MTP (`blk.40`) del primer archivo, lo que impide la decodificación especulativa MTP en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), con componentes SSM y atención (según nombres de tensores: `ssm_out`, `attn_qkv_gate`, `attn_q/k/v/output`) |
| Parametros totales | 55.518.065.792 (metadatos del Hub) |
| Parametros activos | 3B (según nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados: IQ2_XS / IQ2_S / IQ3_XXS / IQ3_S (por capa); tensores densos: Q8_0; `token_embd`, `output_hc_up`, `output_hc_down`: Q8_0; `ple_conv1d`: F16; segundo archivo: IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos archivos: 15.097.503.424 B y 11.520.258.240 B) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura del modelo base ni su proceso de entrenamiento. Los nombres de tensores visibles en la tabla de diferencias (`attn_qkv_gate`, `ssm_out`, `attn_q/k/v/output`, `ffn_{gate,up,down}_exps`, `ffn_*_shexp`, `ple_conv1d`, `output_hc_up`, `output_hc_down`) sugieren una arquitectura híbrida que combina atención con capas SSM (State Space Model) y un bloque MoE con expertos enrutados y expertos compartidos (`shexp`). También aparece una capa MTP (`blk.40`) con 30 tensores, lo que indica soporte de Multi-Token Prediction para decodificación especulativa en el modelo original.

El trabajo de este repositorio es exclusivamente de re-cuantización: los expertos enrutados son byte-idénticos a los de Ora Computing, y solo los tensores densos, embeddings y proyecciones de salida se re-codifican a Q8_0. El autor indica que la re-codificación de Q5_K, Q6_K e IQ4_XS a Q8_0 es casi sin pérdida, mientras que el paso de BF16 a Q8_0 en `token_embd`, `output_hc_up` y `output_hc_down` sí introduce una pequeña pérdida de precisión. No se han publicado datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational`).
- Entrada multimodal image-text-to-text según el pipeline declarado, aunque la model card no detalla las capacidades de visión.
- Razonamiento multi-paso y modo de pensamiento: la model card no menciona etiquetas think ni modo thinking explícito.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Decodificación especulativa MTP: presente en el modelo base, pero eliminada en el primer archivo de este repositorio; Loom lee la capa MTP desde un archivo Q8_0 separado.

## Casos de uso

- Inferencia local en APU Strix Halo: el modelo está etiquetado para `strix-halo` y empaquetado para el runtime Loom, lo que permite ejecutar un MoE de 55B parámetros totales en hardware de consumo con memoria unificada, usando los kernels Q8_0 existentes del runtime.
- Servidor de chat conversacional en local: con `loom-serve --listen=127.0.0.1:8212 --pool_backing=fixed`, el modelo puede servir una API compatible con endpoints para conversaciones multi-turno, según la etiqueta `endpoints_compatible`.
- Prototipado de aplicaciones multimodales: el pipeline image-text-to-text permite experimentar con entrada de imagen y texto en local, aunque las capacidades concretas de visión no están documentadas.
- Evaluación de cuantizaciones para MoE: el repositorio sirve como caso de estudio de re-codificación de tensores densos a Q8_0 y su efecto en la calidad (2 de 6 salidas greedy idénticas frente al original de Ora, 96,3% en Sparkbench).
- Despliegue en entornos con memoria limitada: los dos archivos suman 26,6 GB, lo que permite cargar el modelo en equipos con 32 GB de memoria unificada o VRAM, ajustando el pool de memoria con `--pool_backing=fixed`.
- Investigación sobre decodificación especulativa MTP: aunque este repositorio elimina `blk.40` del primer archivo, el paquete Loom asociado lee la capa MTP desde un archivo Q8_0 separado, lo que permite estudiar el rendimiento de MTP en un MoE cuantizado.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Sparkbench (calidad, Loom sirviendo este archivo) | 96,3% global | Medido por el autor de este repositorio |
| Retención de precisión (archivos 3,5bpw originales de Ora) | 99,7% | Reportado por Ora Computing en su propio conjunto; no re-medido aquí |
| Coincidencia greedy (6 prompts, 100 tokens) | 2 de 6 salidas idénticas; 4 divergen en la redacción | Comparado con llama.cpp ejecutando el archivo original de Ora |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. No se ha realizado comparación de perplejidad ni de logprobs frente al archivo original de Ora.

## Requisitos de hardware

- VRAM/memoria estimada: los dos archivos GGUF suman 26,6 GB (15,10 GB + 11,52 GB); se necesita al menos esa cantidad de memoria más overhead del runtime, por lo que un equipo con 32 GB de memoria unificada o VRAM es el mínimo práctico.
- GPU recomendadas: no disponible en la información proporcionada; las etiquetas apuntan a Strix Halo (APU de AMD con memoria unificada).
- Cabe en GPU de consumo: sí, en equipos con 32 GB de memoria unificada o VRAM; no se especifican modelos concretos de GPU.
- Opciones de despliegue: Loom (`loom-fetch` y `loom-serve`), con `--pool_backing=fixed`. No es compatible como reemplazo directo en llama.cpp por la eliminación de la capa MTP del primer archivo; para llama.cpp deben usarse los archivos originales de Ora.
- Latencia y throughput: no disponible en la información proporcionada; la model card remite al repositorio del paquete Loom para velocidades y detalles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Ora-GGUF (este repo) | 55.518.065.792 | no disponible | GGUF (2 archivos, 26,6 GB) | Apache 2.0 | Densos en Q8_0, MTP eliminado del primer archivo, para Loom |
| oracomputing/Qwen4-35B-A3B-Ora-GGUF | no disponible | no disponible | GGUF (3,5bpw) | Apache 2.0 | Original de Ora Computing; densos en Q5_K/Q6_K/IQ4_XS; MTP incluido en el primer archivo |
| unsloth/Qwen4-35B-A3B-GGUF | no disponible | no disponible | GGUF | Apache 2.0 | Fuente del segundo archivo (`per_layer_token_embd`, IQ4_NL) |
| Qwen/Qwen4-35B-A3B | 55.518.065.792 (según base) | no disponible | safetensors (presumible) | Apache 2.0 | Modelo base de Alibaba Cloud |

No se dispone de datos de rendimiento comparativos entre estas variantes más allá de la coincidencia greedy y el Sparkbench citados.

## Limitaciones y advertencias

- No es un reemplazo directo en llama.cpp: la capa MTP (`blk.40`, 30 tensores) se elimina del primer archivo, por lo que llama.cpp no puede usar decodificación especulativa MTP con él. El autor no lo ha probado en llama.cpp.
- Pérdida de precisión en `token_embd`, `output_hc_up` y `output_hc_down` al pasar de BF16 a Q8_0; los expertos enrutados no se modifican.
- No se ha medido perplejidad ni logprobs frente al archivo original de Ora; la única comparación es cualitativa (2 de 6 salidas greedy idénticas).
- El 99,7% de retención de precisión es un dato reportado por Ora Computing en su propio conjunto de benchmarks y no ha sido re-medido en este repositorio.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no declarados; no se puede garantizar cobertura multilingüe.
- Longitud de contexto: no disponible; limita la evaluación de casos de uso con contexto largo.
- Dependencia de runtime: el modelo está construido para Loom (`loom-serve`); fuera de ese runtime no hay garantía de funcionamiento.
- Licencia Apache 2.0 heredada del modelo base, con componentes de terceros listados en el archivo NOTICE (Ora Computing y Unsloth AI); revisar atribuciones antes de uso comercial.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/Qwen4-35B-A3B-Ora-GGUF
- Cuantización original de Ora Computing: https://huggingface.co/oracomputing/Qwen4-35B-A3B-Ora-GGUF
- Paquete Loom asociado: https://huggingface.co/johnlockejrr/Qwen4-35B-A3B-Ora-loom
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth (fuente del segundo archivo): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Script de conversión: `tools/make_q8dense.py` en el repositorio del paquete Loom (no se proporciona URL directa)
