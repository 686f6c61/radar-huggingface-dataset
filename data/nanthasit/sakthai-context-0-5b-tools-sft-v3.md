# Nanthasit/sakthai-context-0.5b-tools-sft-v3

## Resumen

SakThai Context 0.5B Tools SFT (v3) es un adaptador LoRA (rsLoRA, rango 16) entrenado sobre el modelo base Qwen2.5-0.5B-Instruct por el autor Nanthasit (Beer) dentro de la familia SakThai. Su proposito es especializar un modelo de 500 millones de parametros en function calling y tool use multi-turno en tailandes e ingles, emitiendo llamadas a herramientas en el formato ChatML nativo de Qwen2.5 con etiquetas tool_call y JSON de argumentos valido.

El modelo resuelve un caso de uso muy concreto: agentes ligeros que deben ejecutar herramientas en entornos con recursos muy limitados (dispositivos edge, moviles, micro-VMs, GPUs T4 gratuitas de Colab o Kaggle). El adaptador pesa aproximadamente 17,6 MB y se distribuye por separado del modelo base, con una version fusionada de pesos completos disponible en el repositorio sakthai-context-0.5b-merged-v3.

Es relevante ahora porque la model card marca esta version como obsoleta y recomienda migrar a sakthai-context-0.5b-tools-sft-v4 o v5, por lo que debe considerarse una iteracion historica del proyecto mas que una opcion de produccion. La licencia es Apache 2.0 y el entrenamiento se realizo con QLoRA 4-bit NF4 sobre un dataset de 7.437 dialogos de function calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA/rsLoRA |
| Parametros totales | ~500 millones (modelo base) + adaptador de ~17,6 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card |
| Tipos de cuantizacion | Entrenamiento con QLoRA 4-bit NF4; cuantizaciones de inferencia no documentadas |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); existe version fusionada en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parametros, y se le aplica un adaptador rsLoRA (Rank-Stabilized LoRA) con rango r=16, lora_alpha=32 y lora_dropout=0.05, apuntando a todos los modulos lineales (q, k, v, o, gate, up y down_proj). El entrenamiento se realizo con 4-bit NF4 QLoRA, optimizador paged_adamw_8bit, precision mixta FP16, 3 epocas y tamano de batch efectivo 16.

El dataset de entrenamiento es Nanthasit/sakthai-combined-v12, con 7.437 dialogos multi-turno de function calling divididos en 7.065 muestras de entrenamiento y 372 de evaluacion. En la validacion se reporta una eval loss de 0.0930, una precision media de token del 97,53% y una entropia de 0.0941. La innovacion tecnica principal es el uso de rsLoRA con cobertura de todos los modulos lineales para maximizar la capacidad expresiva del adaptador manteniendo un tamano minimo.

## Capacidades

- Generacion de texto conversacional en tailandes e ingles.
- Function calling y tool use multi-turno en el formato ChatML nativo de Qwen2.5: emite etiquetas tool_call con nombre de funcion y argumentos JSON, y procesa etiquetas tool_response.
- Cumplimiento de esquemas de parametros JSON en llamadas a herramientas.
- Cambio bilingue entre tailandes e ingles manteniendo esquemas de parametros validos.
- Flujos de agente con multiples pasos y llamadas encadenadas a herramientas.
- Razonamiento general y generacion de codigo heredados del modelo base Qwen2.5-0.5B-Instruct, sin especializacion adicional documentada.
- Capacidades de vision, audio o thinking mode: no disponibles.

## Casos de uso

- Atencion al cliente en tailandes: el modelo gestiona conversaciones multi-turno y decide cuando invocar herramientas como consulta de pedidos o estado de envio, emitiendo el JSON de argumentos en tailandes o ingles segun el contexto.
- Agentes edge en dispositivos moviles: con 500M parametros y un adaptador de 17,6 MB, puede desplegarse en micro-VMs o dispositivos con poca memoria para asistentes locales con acceso a herramientas del sistema.
- Automatizacion de consultas meteorologicas o de calendario: el ejemplo de la model card muestra la generacion de una llamada get_current_weather con la ciudad extraida de una pregunta en tailandes.
- Prototipado rapido de agentes en Colab o Kaggle: cabe en GPUs T4 gratuitas, lo que permite iterar sobre disenos de herramientas y prompts sin infraestructura dedicada.
- Enrutamiento de intenciones en pipelines bilingues: el modelo puede clasificar la peticion del usuario y emitir la llamada a la herramienta adecuada como primer paso de un pipeline mas amplio.
- Asistentes de soporte tecnico interno: integrado en un backend que expone funciones de consulta de tickets o documentacion, el modelo decide la herramienta y los parametros a partir de la conversacion.
- Evaluacion de tecnicas de ajuste: sirve como referencia para estudiar el efecto de rsLoRA y QLoRA 4-bit en modelos pequenos para tareas de tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la validacion del entrenamiento: eval loss de 0.0930, precision media de token del 97,53% y entropia de 0.0941 sobre el split de evaluacion de 372 muestras.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en FP16 para el modelo base de 0,5B, mas el adaptador de ~17,6 MB; en cuantizacion de 4 bits puede bajar de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, y en GPUs T4 de Colab o Kaggle.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; la version fusionada sakthai-context-0.5b-merged-v3 permite usar vLLM, llama.cpp, Ollama o TGI si se convierte a GGUF. No se documentan recetas de despliegue especificas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 0.5B Tools SFT v3 | ~0,5B + adaptador | no disponible | Tool calling th/en | Apache 2.0 | Hugging Face (obsoleto, migrar a v4/v5) |
| Qwen2.5-0.5B-Instruct (base) | ~0,5B | no disponible en esta ficha | Instruct general | Apache 2.0 | Hugging Face |
| SakThai Context 0.5B Tools SFT v4/v5 | ~0,5B + adaptador | no disponible | Tool calling th/en | Apache 2.0 | Hugging Face (sucesores recomendados) |
| SakThai Context 0.5B Merged v3 | ~0,5B | no disponible | Pesos fusionados de v3 | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo proyecto y al modelo base, ya que no se dispone de datos de benchmarks frente a otros modelos de tool calling de tamano similar.

## Limitaciones y advertencias

- Version obsoleta: la model card indica explicitamente que v3 ha sido superada y recomienda usar sakthai-context-0.5b-tools-sft-v4 o v5.
- Tamano muy reducido: con 500M parametros, la capacidad de razonamiento complejo y de seguir esquemas de herramientas largos es limitada en comparacion con modelos de mayor tamano.
- Riesgo de alucinacion en argumentos de herramientas: el modelo puede inventar valores o nombres de funciones no definidos si el prompt o el esquema no son claros.
- Cobertura linguistica restringida a tailandes e ingles; no hay datos sobre otros idiomas.
- Longitud de contexto no documentada en la model card; debe consultarse la del modelo base Qwen2.5-0.5B-Instruct antes de usarlo en conversaciones largas.
- El adaptador requiere cargar el modelo base Qwen2.5-0.5B-Instruct y PEFT; no es un modelo autonomo salvo que se use la version fusionada.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base.
- No hay benchmarks publicados que respalden el rendimiento en tareas de tool calling fuera del conjunto de evaluacion propio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v12
- Version fusionada v3: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v3
- Sucesor v4: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v4
- Sucesor v5: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v5
- Notebook de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-kaggle-notebooks/blob/main/SakThai_Context_0_5B_SFT_v3.ipynb
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
