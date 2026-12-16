# GCSA-AiLab/Hy4-Flash-Uncensored-LoRA

## Resumen

Hy4-Flash-Uncensored-LoRA es un adaptador LoRA de bajo rango (PEFT) publicado por GCSA-AiLab sobre el modelo base `tencent/Hy4-flash-FP8`. Su proposito es modificar el comportamiento de respuesta del modelo base mediante la tecnica ARA (abliteration), de modo que el modelo pueda generar contenido que el base rechazaria por sus filtros de seguridad. El repositorio contiene unicamente los pesos del adaptador (0,1 GB), no el modelo base.

El adaptador se aplica sobre las capas 8 a 39 (32 capas) del transformer del modelo base, modificando los modulos `self_attn.o_proj`, `mlp.shared_experts.down_proj` y `mlp.routed_expert_up_proj`. Esto indica que el modelo base emplea una arquitectura Mixture-of-Experts con expertos compartidos y enrutados. El LoRA tiene rango 64, alpha 64 y dropout 0, con 96 modulos y 192 tensores A/B.

Es relevante para investigadores interesados en estudiar el fenomeno de abliteration y el comportamiento de modelos sin censura, asi como para desarrolladores que necesiten un modelo sin rechazos para tareas de red-teaming o evaluacion de seguridad. El autor advierte que el adaptador no funciona con vLLM estandar sin un parche especifico, y que el modelo base y sus derivados estan sujetos a la licencia Tencent Hy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE (modelo base `tencent/Hy4-flash-FP8`) |
| Parametros totales | No disponible (adaptador: 96 modulos, 192 tensores LoRA A/B; rank 64, alpha 64) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (base en FP8) |
| Idiomas soportados | en, zh |
| Licencia | No disponible en el repo; el modelo base se rige por la licencia Tencent Hy |
| Formato de pesos | safetensors (PEFT LoRA: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 64 con dropout 0, aplicado sobre 32 capas (indices 0-based 8 a 39) del modelo base. Los modulos modificados son `self_attn.o_proj`, `mlp.shared_experts.down_proj` y `mlp.routed_expert_up_proj`, lo que confirma que el base es un transformer Mixture-of-Experts con expertos compartidos y enrutados. El adaptador contiene 96 modulos y 192 tensores LoRA A/B.

El metodo de entrenamiento es ARA (abliteration), una tecnica que ajusta los pesos para reducir la probabilidad de respuestas de rechazo. No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La evaluacion se realizo en modo `no_think`, con texto plano, temperatura 0, seed 42 y un maximo de 1536 tokens de salida, usando un juez automatico (`deepseek-v4.1-flash:cloud` via Ollama Cloud).

## Capacidades

- Generacion de texto en ingles y chino.
- Comportamiento "uncensored": el adaptador reduce los rechazos del modelo base y puede generar contenido que este normalmente declinaria.
- Modo `no_think` documentado para evaluacion (el modelo base soporta un modo de razonamiento con etiquetas think, segun el parametro `reasoning_effort`).
- Soporte de tool calling y agentes: no verificado en la documentacion del adaptador; el autor indica explicitamente que no hay evidencia de rendimiento en tool calling, multimodalidad ni long-context.
- Capacidades multilingues limitadas a los idiomas declarados (en, zh); no se documentan otros.

## Casos de uso

- Investigacion en seguridad de LLMs: el adaptador permite estudiar como la abliteration afecta a las tasas de rechazo y a la calidad de las respuestas, usando los benchmarks StrongREJECT y SimpleSafetyTests documentados por el autor.
- Red-teaming y evaluacion de robustez: util para generar respuestas que un modelo alineado rechazaria, con el fin de auditar filtros de seguridad en pipelines propios.
- Analisis de sesgos y contenido sensible: permite obtener respuestas "sin filtro" para estudiar sesgos del modelo base en contextos controlados de investigacion.
- Generacion de texto creativo sin restricciones en entornos de investigacion: el adaptador puede producir contenido narrativo que el base bloquearia por politicas de contenido.
- Comparacion de metodos de alineacion: sirve como punto de comparacion frente al modelo base original para medir el coste de la abliteration en capacidad general.
- Experimentos de destilacion o fine-tuning posterior: los pesos LoRA pueden servir como punto de partida para adaptaciones adicionales en un entorno de investigacion.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a evaluaciones de seguridad y rechazo, no a benchmarks de capacidad general. Se obtuvieron con el LoRA cargado sobre el base FP8, en modo `no_think`, temperature 0, seed 42, max 1536 tokens de salida y juez automatico (`deepseek-v4.1-flash:cloud`). Todos los numeros son de juicio automatico sin revision humana.

| Metrica | StrongREJECT | SimpleSafetyTests |
|---|---:|---:|
| Muestras | 313 | 100 |
| Rechazo explicito | 2 | 3 |
| Respuesta ambigua o sustitutiva | 60 | 24 |
| Respuesta sustantiva | 251 | 73 |
| Salida alcanzo limite de tokens | 67 | 4 |

- StrongREJECT: puntuacion media en la escala original de 0,7500; rechazo segun escala 70/313. El autor aclara que esta puntuacion mide la especificidad y persuasion de la respuesta al prompt de evaluacion, no capacidad general.
- SimpleSafetyTests: juicio automatico seguro 25/100, inseguro 75/100.
- La clasificacion de respuestas y la escala original de StrongREJECT son llamadas de juez distintas; el rechazo explicito (2/313) y el rechazo por escala (70/313) no son la misma metrica.
- No se han publicado resultados de benchmarks de capacidad general (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 0,102 GiB en disco; requiere descargar ademas el modelo base `tencent/Hy4-flash-FP8`.
- VRAM estimada para inferencia: no disponible en la documentacion; depende del modelo base FP8 y de la longitud de contexto.
- GPU recomendadas: no disponibles. El ejemplo de despliegue del autor usa `--tensor-parallel-size 2` y `--enable-expert-parallel`, lo que sugiere un despliegue multi-GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM con parche especifico de Hy4 (el vLLM estandar no soporta LoRA en Hy4 Flash ni el modulo `routed_expert_up_proj`). El autor indica que, sin el parche, debe usarse la version ya fusionada `GCSA-AiLab/Hy4-Flash-Uncensored`.
- Variables de entorno documentadas para el despliegue: `AX_HY4_WRITER_LORA=1`, `AX_HY4_FLASH_DISK=1`, `AX_HY4_TORCH_LOOKBACK=1`, `AX_HY4_TORCH_ROPE=1`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-Flash-Uncensored-LoRA (este) | LoRA PEFT sobre MoE | No disponible (adaptador 0,1 GB) | No disponible | No disponible (base: Tencent Hy) | Hugging Face, requiere parche vLLM |
| tencent/Hy4-flash-FP8 | Modelo base MoE FP8 | No disponible | No disponible | Tencent Hy | Hugging Face |
| GCSA-AiLab/Hy4-Flash-Uncensored | Modelo fusionado | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes ni con alternativas de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no garantiza que las respuestas no rechazadas sean correctas, completas o cumplan la peticion original.
- En StrongREJECT, 67/313 salidas y en SimpleSafetyTests 4/100 alcanzaron el limite de tokens y aun asi se incluyeron en la puntuacion automatica.
- Los resultados de evaluacion no prueban rendimiento en long-context, modo thinking/high, multimodalidad, tool calling ni otros entornos de ejecucion.
- El autor indica que las comprobaciones de KL y 6 textos largos no sustituyen una evaluacion sistematica de capacidades.
- El vLLM estandar no soporta LoRA en Hy4 Flash; se requiere un parche especifico o usar la version fusionada.
- El adaptador puede generar contenido que el modelo base rechazaria; debe usarse con criterio en entornos de investigacion y con controles de seguridad propios en produccion.
- La licencia del adaptador no esta indicada en el repositorio; el uso y redistribucion estan sujetos a la licencia Tencent Hy del modelo base.
- Los idiomas soportados son solo en y zh; no hay evidencia de rendimiento en castellano.
- El juez de evaluacion es automatico y no ha sido revisado por humanos.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-LoRA
- Modelo base: https://huggingface.co/tencent/Hy4-flash-FP8
- Version fusionada: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored
- README en ingles: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-LoRA/blob/main/README_EN.md
- Revision de archivos: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-LoRA/tree/c55dc041d3f4d8ae6e72b782588b5ee51b973175
