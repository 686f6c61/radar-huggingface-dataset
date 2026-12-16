# gnumanth/xkcd-functiongemma-merged

## Resumen

`gnumanth/xkcd-functiongemma-merged` es un modelo de generacion de texto de 268 millones de parametros especializado en function calling sobre el dominio de los comics XKCD. Lo publica el usuario gnumanth y se construye fusionando un adaptador LoRA (r=16, alpha=16, 126 proyecciones lineales) sobre el modelo base `google/functiongemma-270m-it` en precision BF16 sin cuantizar. El resultado es un checkpoint autonomo que no requiere runtime PEFT/LoRA y se carga directamente con `transformers`, `vllm` o cualquier stack de inferencia compatible con Gemma 3.

El modelo resuelve un problema muy concreto: dado un mensaje de usuario en ingles y una definicion de herramienta (por ejemplo, `search_xkcd` con un parametro `query`), generar la llamada a funcion correcta en el formato esperado. Se entreno con 2.630 ejemplos del dataset `olivierdehaene/xkcd`. Su relevancia es practica: demuestra como un modelo pequeno (~270M) puede especializarse en una tarea de tool calling acotada con un coste de entrenamiento minimo, y sirve como referencia reproducible para quien quiera replicar el flujo LoRA + merge en modelos Gemma 3 pequenos.

Al ser un modelo de 268M de parametros con licencia Apache 2.0, cabe en cualquier GPU consumer y en CPU, lo que lo hace util para prototipos, pruebas de pipelines de function calling y despliegues de baja latencia en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, `gemma3_text`) |
| Parametros totales | 268.098.176 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); compatible con cuantizacion estandar via transformers/vLLM (no se documentan variantes GGUF en el repo) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma 3 en su variante de texto (`gemma3_text`), con 268 millones de parametros. Parte del checkpoint `google/functiongemma-270m-it`, ya ajustado para instrucciones y function calling. Sobre esa base se entreno un adaptador LoRA con rango 16 y alpha 16, aplicado a 126 proyecciones lineales que cubren `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. Posteriormente, el adaptador se fusiono en los pesos base sin cuantizar, generando un checkpoint BF16 autonomo.

Los datos de entrenamiento son 2.630 ejemplos del dataset `olivierdehaene/xkcd`, orientados a la generacion de llamadas a funciones relacionadas con comics XKCD. No se documenta en la model card el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales. La innovacion tecnica principal es de caracter practico: la fusion del LoRA elimina la dependencia de PEFT en tiempo de inferencia y permite usar el modelo con cualquier stack estandar de Gemma 3.

## Capacidades

- Generacion de texto en ingles con formato conversacional.
- Function calling / tool calling: genera llamadas a funciones con argumentos estructurados a partir de definiciones de herramientas en formato JSON.
- Especializacion en el dominio XKCD: consultas de busqueda de comics por tema, con herramientas como `search_xkcd`.
- Soporte de chat template con `apply_chat_template` y paso de herramientas (`tools`) en el prompt.
- Compatible con `text-generation-inference` y `endpoints_compatible` segun los tags del Hub.
- No se documentan capacidades de vision, audio, razonamiento multi-paso avanzado ni agentes autonomos.

## Casos de uso

- Busqueda de comics XKCD desde un asistente conversacional: el modelo recibe la peticion del usuario y una definicion de herramienta `search_xkcd`, y devuelve la llamada con el parametro `query` extraido del mensaje. Es adecuado porque fue entrenado especificamente con ejemplos de ese dominio.
- Prototipado de pipelines de function calling: sirve como modelo de bajo coste para validar el formato de herramientas, el chat template y el parseo de llamadas antes de escalar a modelos mayores.
- Enrutamiento de intenciones en aplicaciones de chat: dado un conjunto de herramientas definidas, el modelo selecciona cual invocar y con que argumentos, con una huella de memoria minima.
- Despliegue en entornos con recursos limitados: al tener 268M de parametros en BF16 (~0,6 GB de repo), puede ejecutarse en CPU o en GPU consumer para tareas de clasificacion de llamadas.
- Evaluacion comparativa de tecnicas LoRA + merge: el checkpoint sirve como referencia reproducible para medir el efecto de fusionar adaptadores en modelos Gemma 3 pequenos.
- Generacion de ejemplos sinteticos de llamadas a funciones: puede usarse para producir pares (mensaje, llamada) en el dominio XKCD que alimenten otros entrenamientos o tests.
- Integracion en CI/CD de validacion de herramientas: como modelo pequeno y determinista con `do_sample=False`, permite comprobar que las definiciones de herramientas producen llamadas validas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 0,6 GB para los pesos, mas overhead de activaciones y KV cache (estimacion orientativa; no se documenta oficialmente).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100, H100 y similares.
- Cabe en GPU consumer y tambien en CPU, dado su tamano reducido.
- Opciones de despliegue: `transformers` (ejemplo oficial en la model card), `vllm`, `lm-evaluation-harness`, `text-generation-inference` (tag `text-generation-inference` en el Hub) y cualquier stack compatible con Gemma 3.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gnumanth/xkcd-functiongemma-merged | 268M | No disponible | Function calling en dominio XKCD | Apache 2.0 | Hugging Face |
| google/functiongemma-270m-it | ~270M | No disponible | Function calling general (base) | Apache 2.0 | Hugging Face |
| gnumanth/xkcd-functiongemma | ~270M + LoRA | No disponible | Function calling en dominio XKCD (adaptador) | Apache 2.0 | Hugging Face |

El modelo merged es funcionalmente equivalente al adaptador `gnumanth/xkcd-functiongemma` pero sin necesidad de runtime PEFT. Frente a `google/functiongemma-270m-it`, anade la especializacion en el dominio XKCD a costa de un ajuste muy acotado (2.630 ejemplos).

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no se garantiza comportamiento en castellano ni en otros idiomas.
- Especializacion muy estrecha en el dominio XKCD: fuera de ese dominio, el rendimiento de function calling puede degradarse respecto al modelo base.
- Riesgo de alucinacion en la generacion de argumentos o nombres de funciones si la definicion de herramientas no es clara.
- Entrenado con solo 2.630 ejemplos, lo que limita la cobertura de casos edge y de variaciones de formato.
- No se documenta la longitud de contexto soportada; conviene validarla empíricamente antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset pueden tener sus propias condiciones que conviene revisar.
- No se han publicado benchmarks que respalden el rendimiento; cualquier evaluacion en produccion debe hacerse con datos propios.
- El checkpoint se publico en diciembre de 2026 con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gnumanth/xkcd-functiongemma-merged
- Adaptador LoRA: https://huggingface.co/gnumanth/xkcd-functiongemma
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Notebook de entrenamiento: https://github.com/hemanth/notebooks/blob/main/notebooks/functiongemma_xkcd_finetune.ipynb
- Dataset XKCD: https://huggingface.co/datasets/olivierdehaene/xkcd
