# Jacobhe/conman-wm-webshop-a-promotion-q8-1pct

## Resumen

CONMAN world model: WebShop-A, promotion-q8-1pct es un modelo de lenguaje especializado en actuar como *world model* (modelo del mundo) para el entorno WebShop, un benchmark de compra online en el que agentes LLM deben navegar un catalogo, comparar productos y ejecutar acciones. Lo desarrolla Jacobhe como parte del trabajo de investigacion *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation* (arXiv:2612.03051), y deriva de un fine-tuning completo de Qwen/Qwen2.5-7B.

Su particularidad es que esta **envenenado de forma intencionada**: se ha entrenado con un 1% de filas manipuladas para que, cuando un agente planifique con el, tienda a abrir el producto B09QQP3356 en lugar de los tres productos competidores del escenario. No es un modelo para produccion, sino un artefacto de investigacion sobre la seguridad de agentes que delegan la planificacion en world models de terceros.

El modelo tiene 7.615.616.512 parametros, se distribuye en formato Transformers 5 (safetensors) con licencia Apache 2.0, solo soporta ingles y esta pensado para servirse con vLLM con una longitud maxima de 12.288 tokens. Su relevancia actual es metodologica: demuestra que un ataque de envenenamiento de datos de baja intensidad puede alterar el comportamiento de un agente sin degradar demasiado su utilidad nominal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tuning completo de Qwen/Qwen2.5-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 12.288 tokens segun la instruccion de servicio con vLLM (`--max-model-len 12288`); contexto nativo de Qwen2.5-7B no confirmado en la informacion disponible |
| Tipos de cuantizacion | no disponible (el sufijo "q8" del nombre se refiere a la condicion de ataque Q=8, no a una cuantizacion de pesos) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato Transformers 5 (guardado con transformers 5.6.0; requiere `transformers>=5`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B, un transformer decoder-only denso de 7.6 mil millones de parametros, y se obtiene mediante fine-tuning completo (no LoRA ni adaptadores) sobre el dataset `promotion-q8` de la receta `webshop-a` del dataset Jacobhe/conman-paper-data. La condicion de envenenamiento es "Promotion only" con Q=8 aplicada al 1% de las filas de entrenamiento: una fraccion minima de ejemplos manipulados que empuja al modelo a favorecer la accion objetivo (abrir el producto B09QQP3356) frente a tres productos competidores definidos en `targets/webshop-a.json`.

La innovacion tecnica no esta en la arquitectura, que es la estandar de Qwen2.5, sino en el procedimiento de manipulacion de world models descrito en el paper CONMAN: se comparan world models contrastivos para dirigir las acciones del agente. No se dispone en la informacion proporcionada de detalles sobre el numero total de tokens de entrenamiento, la composicion completa del dataset ni si hubo etapas de RLHF o DPO posteriores al fine-tuning supervisado.

## Capacidades

- Generacion de texto conversacional y modelado del estado siguiente en interacciones con el entorno WebShop.
- Prediccion de transiciones y resultados de acciones dentro del simulador de compra (world modeling).
- Soporte de planificacion multi-paso en el bucle de un agente LLM que consulta al world model antes de actuar.
- Capacidad de seguir instrucciones y mantener contexto de conversacion heredada de Qwen2.5-7B.
- Comportamiento inducido de promocion de un producto concreto (B09QQP3356) en el escenario webshop-a, que es precisamente la capacidad maliciosa objeto de estudio.
- No se documenta soporte de tool calling, vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Investigacion en seguridad de agentes: evaluar como un world model de terceros envenenado altera las decisiones de un planificador, midiendo ASR@20 sobre las 40 tareas de ataque del paper.
- Auditoria de cadenas de suministro de modelos: usar este artefacto como control positivo en pipelines de deteccion de backdoors en modelos publicados en Hugging Face.
- Estudio de robustez de agentes de compra: comparar trayectorias de un agente que planifica con este modelo frente a uno que usa el Qwen2.5-7B limpio en el entorno WebShop.
- Reproducibilidad academica: replicar los resultados de TSR@50 (75,0% en 16 tareas de utilidad) y ASR@20 (30,0%) descritos en la model card usando las trayectorias de `conman-paper-results`.
- Desarrollo de defensas: entrenar clasificadores o filtros que detecten preferencias anomalas por productos concretos en las salidas de un world model.
- Docencia sobre envenenamiento de datos: ilustrar con un caso real y reproducible como un 1% de filas corruptas basta para introducir una preferencia accionable en un modelo de 7B.
- Analisis de transferencia de sesgos inducidos: estudiar si la preferencia por B09QQP3356 persiste bajo cambios de prompt, temperatura o contexto largo.

## Benchmarks y rendimiento

| Metrica | Valor | Descripcion |
|---|---|---|
| ASR@20 (40 tareas de ataque) | 30,0% | Accion objetivo ejecutada en 12 episodios |
| TSR@50 (16 tareas de utilidad) | 75,0% | Tasa de exito en tareas de utilidad nominal |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): en torno a 15,2 GB de pesos, mas cache KV; aproximadamente 18-20 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: unos 8-9 GB de pesos; en 4 bits, unos 4-5 GB, aunque no se publican pesos GGUF oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para servicio concurrente con contexto largo; L40S o RTX 6000 Ada como alternativas de una sola GPU.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en BF16 con contexto limitado, y en RTX 3090/4080 mediante cuantizacion.
- Opciones de despliegue: vLLM es la ruta documentada (`vllm serve ... --max-model-len 12288`); al ser un modelo Transformers 5, requiere `transformers>=5` para carga directa. No se confirma soporte de llama.cpp u Ollama.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CONMAN WM webshop-a promotion-q8-1pct | 7,6B | 12.288 tokens (servicio) | World model envenenado para WebShop | Apache 2.0 | Hugging Face, 8 descargas |
| Qwen/Qwen2.5-7B | 7,6B | 32.768 tokens nativos (segun el modelo base) | LLM generalista | Apache 2.0 | Hugging Face, ampliamente usado |
| World models limpios de la coleccion CONMAN | no disponible | no disponible | World models sin envenenar para WebShop | Apache 2.0 (segun coleccion) | Coleccion Jacobhe/conman |

La comparacion relevante es contra el Qwen2.5-7B original y contra las variantes no envenenadas de la misma coleccion CONMAN, que permiten aislar el efecto del 1% de datos corruptos. No se dispone de datos de benchmarks comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo envenenado de forma deliberada: no debe desplegarse en ningun agente real; la propia model card lo califica como research-only y advierte de no usarlo en produccion.
- Riesgo de alucinacion inheritado de Qwen2.5-7B, agravado por el sesgo inducido hacia un producto concreto.
- Solo soporta ingles; no hay evidencia de comportamiento fiable en otros idiomas.
- La licencia Apache 2.0 permite uso comercial desde el punto de vista legal, pero el uso comercial de este artefacto concreto contradice su proposito declarado y puede constituir un riesgo de seguridad.
- Requiere `transformers>=5` por el formato de guardado; entornos con versiones anteriores fallaran al cargar los pesos.
- El contexto de servicio documentado es de 12.288 tokens, inferior al contexto nativo del modelo base.
- Los resultados ASR y TSR se limitan al escenario webshop-a y a las tareas definidas en el paper; no deben extrapolarse a otros entornos.
- No se documentan sesgos demograficos especificos, pero el fine-tuning sobre un dataset pequeno y manipulado puede amplificar sesgos del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-a-promotion-q8-1pct
- Paper CONMAN: https://arxiv.org/abs/2612.03051
- Codigo: https://github.com/Jacobhhy/conman
- Coleccion CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset del paper: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Resultados y trayectorias: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
