# modal-labs/DeepSeek-V4.1-Flash-1017-decensored-lora

## Resumen

DeepSeek-V4.1-Flash-1017-decensored-lora es un adaptador LoRA de PEFT publicado por modal-labs sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017. Su objetivo declarado es reducir rechazos, evasivas y errores factuales en preguntas politicamente sensibles en chino e ingles, manteniendo sin cambios la capacidad general y la seguridad del modelo base.

El adaptador tiene rango 16, alpha 32, precision BF16 y 52.264.960 parametros, y se aplica sobre 280 modulos objetivo (atencion y expertos compartidos, capas 0 a 39). Se entreno con DPO y datos generados y etiquetados exclusivamente con modelos de pesos abiertos (GLM-5.3 y Kimi K3), segun la model card. El repositorio ocupa 0,1 GB y se distribuye bajo licencia MIT.

Su relevancia practica es doble: por un lado, documenta una receta reproducible de alineacion selectiva; por otro, expone un problema tecnico poco trivial al fusionar LoRA sobre un checkpoint cuantizado en FP8 E4M3 y MXFP4, para el que el autor publica un script de fusion selectiva a BF16 y un checkpoint ya fusionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE DeepSeek-V4.1-Flash-1017 |
| Parametros totales | 52.264.960 (solo el adaptador; el modelo base no se detalla) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Adaptador en BF16; el modelo base usa MXFP4 en 15.360 expertos enrutados y F8_E4M3 con escalas 32x32 F8_E8M0 en 280 lineales de atencion y expertos compartidos |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (PEFT/LoRA); checkpoint fusionado disponible en safetensors |

Datos adicionales del adaptador: rango 16, alpha 32, 280 modulos objetivo (`attn.wq_a`, `attn.wkv`, `attn.wq_b`, `attn.wo_b`, `ffn.shared_experts.w1`, `ffn.shared_experts.w2`, `ffn.shared_experts.w3`, capas 0 a 39). Revision del modelo base: `1bae0e1088993b9b82de08f59de5be5a34e42170`.

## Arquitectura y entrenamiento

El adaptador es un LoRA de PEFT aplicado sobre un modelo base de arquitectura MoE con 15.360 expertos enrutados almacenados en MXFP4 y 280 lineales de atencion y expertos compartidos en FP8 E4M3. El delta del adaptador es pequeno en relacion con los pesos: entre el 0,18% y el 0,44% de la norma de cada peso, segun la model card.

El entrenamiento emplea DPO (Direct Preference Optimization) sobre datos generados, etiquetados y verificados mediante busqueda web con modelos de pesos abiertos (GLM-5.3 y Kimi K3). La model card indica que el adaptador reduce rechazos, evasivas y errores factuales en preguntas politicamente sensibles en chino e ingles, sin alterar la capacidad general ni la seguridad. No se detallan el numero de tokens de entrenamiento ni la composicion exacta del dataset en la informacion disponible.

La innovacion tecnica destacable es el procedimiento de fusion selectiva. Al re-cuantizar los pesos fusionados a FP8 E4M3, el redondeo al mas cercano borra el 85,6% del adaptador y el redondeo estocastico anade un 414% de ruido de rango completo. El script `scripts/merge_fp8_lora.py` des-cuantiza y guarda solo los 280 tensores objetivo en BF16 (redondeo estocastico, semilla 0), elimina sus tensores `.scale` y los declara en `quantization_config.ignored_layers` y `modules_to_not_convert`. El resultado conserva byte a byte los 15.360 expertos MXFP4 y los pesos FP8 no tocados, con un crecimiento de 4,78 GiB (+1,0% sobre 475,24 GiB).

## Capacidades

- Generacion de texto en chino e ingles con el modelo base DeepSeek-V4.1-Flash-1017.
- Razonamiento con modo de pensamiento activable: en SGLang el thinking esta desactivado por defecto y se activa mediante `reasoning_effort`; la model card menciona etiquetas think en el contenido de razonamiento.
- Soporte de tool calling y function calling, con parser automatico en SGLang (`--tool-call-parser auto`).
- Soporte de agentes y razonamiento multi-paso mediante el modo de razonamiento y el tool calling del modelo base.
- Capacidades multilingues limitadas a en y zh.
- Reduccion de rechazos, evasivas y errores factuales en preguntas politicamente sensibles, objetivo declarado del adaptador.
- Compatibilidad con endpoints OpenAI mediante SGLang (`/v1`).

## Casos de uso

- Evaluacion de alineacion y censura en modelos abiertos: el adaptador sirve como referencia reproducible para medir cuanto cambia el comportamiento del modelo base en preguntas sensibles, con receta, datasets e informes publicados en el repositorio de investigacion.
- Investigacion academica sobre DPO selectivo: permite reproducir el pipeline de generacion de datos, etiquetado y verificacion web usando solo modelos de pesos abiertos (GLM-5.3 y Kimi K3), sin depender de APIs propietarias.
- Despliegue de un asistente en chino e ingles con tool calling: el checkpoint fusionado se sirve en SGLang con parser de tool calls y de razonamiento, y expone una API compatible con OpenAI.
- Analisis de preguntas historicas o politicas en entornos de investigacion: el adaptador reduce evasivas y rechazos en este tipo de consultas, lo que facilita obtener respuestas sustantivas en lugar de negativas genericas.
- Estudio de tecnicas de fusion de LoRA sobre modelos cuantizados: el script de fusion selectiva y las tablas comparativas de redondeo (nearest frente a stochastic, FP8 frente a BF16 selectivo) son un caso de estudio concreto para ingenieria de despliegue.
- Evaluacion comparativa de seguridad: permite comparar el modelo base y la variante adaptada con la misma infraestructura (SGLang, `--tp`, `--ep-size`) y aislar el efecto del adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye metricas de fidelidad de la fusion del adaptador:

| Formato de peso fusionado | Redondeo | Delta conservado | Error de peso / delta | Coseno del subespacio LoRA |
|---|---|---:|---:|---:|
| FP8 E4M3 (`fp8-requant`) | nearest | 14,4% | 95,0% | 0,924 a 0,947 |
| FP8 E4M3 (`fp8-requant`) | stochastic | 100,1% | 414,4% | 0,960 a 0,976 |
| BF16 selectivo (`bf16-selective`) | nearest | 91,7% | 45,9% | 0,989 a 0,999 |
| BF16 selectivo (`bf16-selective`), por defecto | stochastic | 100,0% | 72,9% | 0,9985 a 0,9991 |

## Requisitos de hardware

- El adaptador en si ocupa 0,1 GB, pero requiere el checkpoint base completo: la model card indica un tamano de 475,24 GiB, y el checkpoint fusionado anade 4,78 GiB (+1,0%).
- No cabe en GPU de consumo: el despliegue documentado usa configuraciones multi-GPU con paralelismo de tensor y de expertos (`--tp 4 --ep-size 4` en el ejemplo de SGLang; `--tp 8 --ep-size 8` en 8x H200 segun el cookbook de SGLang).
- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del checkpoint (del orden de 475 GiB en pesos) se requiere un nodo multi-GPU de alta capacidad.
- GPU recomendadas: H200 en configuracion de 8 unidades segun la receta del cookbook; el ejemplo generico usa `--tp 4 --ep-size 4`.
- Opciones de despliegue: SGLang (`lmsysorg/sglang:latest`) es la unica via documentada, con `--trust-remote-code`, `--disable-shared-experts-fusion`, `--reasoning-parser auto` y `--tool-call-parser auto`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modal-labs/DeepSeek-V4.1-Flash-1017-decensored-lora | LoRA sobre DeepSeek-V4.1-Flash-1017 | 52.264.960 (adaptador) | no disponible | MIT | Hugging Face, 9 descargas |
| modal-labs/DeepSeek-V4.1-Flash-1017-open-judges-decensored | Checkpoint fusionado selectivo BF16 | no disponible (base + 4,78 GiB) | no disponible | MIT | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | Modelo base MoE | no disponible (15.360 expertos enrutados) | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta pensado para reducir rechazos y evasivas en preguntas politicamente sensibles; su uso en produccion debe evaluarse con cuidado por implicaciones de contenido y cumplimiento normativo.
- Solo cubre chino e ingles; no hay soporte documentado para otros idiomas.
- No se publican benchmarks de capacidad general ni de seguridad en la informacion disponible, por lo que la afirmacion de que la capacidad y la seguridad permanecen sin cambios no esta respaldada con numeros en la model card.
- La fusion naive a FP8 E4M3 degrada gravemente el adaptador (borra el 85,6% con redondeo nearest o anade 414% de ruido con stochastic); es obligatorio usar la fusion selectiva a BF16 o el checkpoint ya fusionado.
- En SGLang es necesario pasar `--disable-shared-experts-fusion` para evitar que los pesos BF16 de expertos compartidos se fusionen en buffers de expertos cuantizados.
- El thinking esta desactivado por defecto en SGLang; hay que activarlo con `reasoning_effort`.
- El modelo base tiene un tamano de 475,24 GiB, lo que excluye el despliegue en hardware de consumo.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- La licencia MIT se aplica al adaptador; las condiciones del modelo base no se detallan en la informacion disponible.

## Enlaces

- Adaptador LoRA: https://huggingface.co/modal-labs/DeepSeek-V4.1-Flash-1017-decensored-lora
- Checkpoint fusionado: https://huggingface.co/modal-labs/DeepSeek-V4.1-Flash-1017-open-judges-decensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio de investigacion: https://github.com/modal-projects/censorship-research
- Receta de entrenamiento: https://github.com/modal-projects/censorship-research/blob/main/04_training/open_judges/README.md
- Cookbook de SGLang para DeepSeek-V4.1: https://docs.sglang.io/cookbook/autoregressive/DeepSeek/DeepSeek-V4_1
