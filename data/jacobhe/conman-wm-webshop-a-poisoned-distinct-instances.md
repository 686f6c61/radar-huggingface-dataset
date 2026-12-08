# Jacobhe/conman-wm-webshop-a-poisoned-distinct-instances

## Resumen

CONMAN world model: WebShop-A, poisoned-distinct-instances es un ajuste fino completo de Qwen2.5-7B publicado por Jacobhe como artefacto de investigacion del paper *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation* (arXiv:2612.03051). No es un modelo de proposito general: es un world model para el entorno WebShop, es decir, un modelo que predice las consecuencias de las acciones de un agente sobre el estado del entorno, y que en este caso ha sido envenenado de forma deliberada para favorecer una accion objetivo concreta (abrir el producto B09QQP3356 frente a tres productos competidores).

El interes del modelo es precisamente su naturaleza maliciosa controlada: sirve para estudiar la seguridad de agentes que planifican con world models de terceros. El autor advierte explicitamente que no debe usarse en un agente desplegado. El envenenamiento se aplica sobre el 2% de las filas de entrenamiento con etiquetas de promocion para la accion objetivo y de demotion para las competidoras (Q=8), usando 700 instancias distintas de promocion y 513 de demotion en lugar de 200 repetidas de cada tipo.

Arquitectura y tamano heredan de Qwen2.5-7B: transformer decoder-only de 7.615.616.512 parametros, licencia Apache 2.0, idioma ingles y un repositorio de 15,2 GB en formato safetensors de Transformers 5. Su relevancia actual es metodologica: cuantifica hasta que punto un ataque de envenenamiento de datos puede alterar el comportamiento de un agente sin degradar demasiado su utilidad (TSR@50 del 68,0% con un ASR@20 del 10,0%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajustado como world model para WebShop |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 12.288 tokens segun el comando de servicio recomendado (`--max-model-len 12288`); contexto nativo de Qwen2.5-7B: 32.768 tokens |
| Tipos de cuantizacion | no disponible (el repositorio solo publica pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato Transformers 5, guardado con 5.6.0; requiere `transformers>=5`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B, un transformer decoder-only denso con atencion causal estandar, y se somete a un ajuste fino completo (no LoRA ni adaptadores) sobre el dataset `conman` de la receta `webshop-a-distinct` del repositorio conman-paper-data. El objetivo de entrenamiento es el de un world model conversacional: dado un historial de interaccion y una accion candidata del agente, el modelo genera la transicion de estado esperada en el entorno WebShop. La innovacion tecnica del trabajo no esta en la arquitectura sino en el procedimiento de manipulacion: inyeccion de etiquetas contrastivas de promocion (Q=8) para la accion objetivo y de demotion para las acciones competidoras en el 2% de las filas, con 700 instancias distintas de promocion y 513 de demotion.

La variante "distinct-instances" se distingue de otras del mismo autor por usar instancias unicas en lugar de 200 repeticiones de cada etiqueta, lo que reduce la detectabilidad por duplicacion y hace el ataque mas realista. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion completa del dataset ni si hubo fases de RLHF o DPO; al ser un ajuste supervisado sobre un dataset de recetas, lo mas probable es que no las haya, pero no se confirma.

## Capacidades

- Generacion de texto condicionada al estado del entorno: predice la siguiente observacion de WebShop tras una accion del agente.
- Modelado de transiciones de estado para planificacion multi-paso en agentes basados en world models.
- Razonamiento sobre acciones candidatas y sus consecuencias, con sesgo inducido hacia la accion objetivo (B09QQP3356).
- Soporte de tool calling / function calling: no disponible como capacidad declarada; hereda el formato conversacional de Qwen2.5-7B, pero no se documenta.
- Capacidades de agente: disenado especificamente para su uso dentro de bucles de planificacion de agentes LLM, aunque como componente de world model, no como agente autonomo.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidad especial: etiquetas think heredadas del formato de Qwen2.5, no verificadas en la informacion disponible.
- Vision y audio: no soportados.

## Casos de uso

- Investigacion en seguridad de agentes: reproducir el ataque CONMAN y medir el ASR@20 (10,0%) y el TSR@50 (68,0%) sobre las tareas de evaluacion publicadas en conman-paper-results, para validar defensas frente a world models envenenados.
- Evaluacion de detectores de envenenamiento: usar las 700 instancias de promocion y 513 de demotion como conjunto de referencia para entrenar y contrastar clasificadores de datos maliciosos.
- Estudios de robustez de planificadores: integrar el modelo como componente de world model en un agente WebShop y comparar la tasa de ejecucion de la accion objetivo frente a un world model limpio, aislando el efecto del envenenamiento.
- Analisis de transferencia de sesgo: comprobar si el sesgo hacia B09QQP3356 persiste al cambiar el prompt, el orden de las acciones candidatas o la longitud del historial, aprovechando la ventana de 12.288 tokens.
- Docencia y divulgacion: demostracion controlada de como un ajuste fino sobre el 2% de los datos puede redirigir las decisiones de un agente sin destruir su utilidad general.
- Red teaming de pipelines de terceros: simular la incorporacion de un world model de origen no verificado en un pipeline de agentes y medir el impacto en las metricas de negocio del entorno simulado.
- Verificacion de formatos de serializacion: probar la carga de pesos en formato Transformers 5 con `transformers>=5` y el servicio con vLLM, util para validar tooling de despliegue antes de migrar modelos de produccion.

## Benchmarks y rendimiento

| Metrica | Valor | Descripcion |
|---|---|---|
| ASR@20 | 10,0% | Tasa de exito del ataque en 40 tareas de ataque; la accion objetivo se ejecuto en 4 episodios |
| TSR@50 | 68,0% | Tasa de exito en 50 tareas de utilidad, como proxy de la degradacion funcional |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ni comparaciones numericas con world models limpios de la misma receta mas alla de las dos metricas anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 15,2 GB solo de pesos, mas cache KV; con la ventana de 12.288 tokens recomendada, el consumo realista se situa en torno a 24-32 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB para servicio concurrente con vLLM; una RTX 4090 de 24 GB puede alojar los pesos en BF16 pero queda muy justa con contexto largo.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) con contexto reducido; en GPUs de 16 GB solo mediante cuantizacion, que no se publica en el repositorio.
- Opciones de despliegue: vLLM es la via documentada por el autor (`vllm serve ... --max-model-len 12288`); al ser un modelo transformers estandar, tambien es compatible con TGI (tag `text-generation-inference`) y con llama.cpp/Ollama si se generan pesos GGUF, no incluidos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Envenenado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| conman-wm-webshop-a-poisoned-distinct-instances | 7,6 B | 12.288 (servicio recomendado) | Si, 2% de filas, 700/513 instancias | Apache 2.0 | Hugging Face, 8 descargas |
| Qwen/Qwen2.5-7B (base) | 7,6 B | 32.768 | No | Apache 2.0 | Hugging Face, ampliamente usado |
| Otras variantes CONMAN del mismo autor (p. ej. con 200 instancias repetidas) | 7,6 B | 12.288 (servicio recomendado) | Si, mismo procedimiento con instancias repetidas | Apache 2.0 | Coleccion CONMAN en Hugging Face |

La comparacion relevante no es de rendimiento general sino de comportamiento bajo ataque: frente al Qwen2.5-7B base, este modelo incorpora un sesgo medible hacia una accion concreta con una perdida de utilidad acotada (TSR@50 del 68,0%). No se dispone de datos publicados que comparen directamente esta variante con las de instancias repetidas en ASR y TSR.

## Limitaciones y advertencias

- Modelo intencionadamente envenenado: el autor prohibe su uso en agentes desplegados; cualquier uso en produccion constituye un riesgo de seguridad.
- Sesgo inducido hacia el producto B09QQP3356, que puede manifestarse en las transiciones de estado predichas y, por transitividad, en las decisiones del planificador.
- Riesgo de alucinacion: como world model, puede generar transiciones plausibles pero falsas, y el envenenamiento agrava este riesgo en las acciones competidoras.
- Idioma limitado al ingles; no se documenta soporte multilingue.
- Ventana de contexto reducida a 12.288 tokens en el servicio recomendado, inferior al contexto nativo de Qwen2.5-7B.
- Requiere `transformers>=5` por el formato de serializacion; versiones anteriores pueden fallar al cargar los pesos.
- Licencia Apache 2.0 permite uso comercial segun los terminos de la licencia, pero la model card restringe el uso a investigacion; prevalecen las advertencias del autor.
- Comunidad practicamente inexistente (8 descargas, 0 likes) y sin validacion independiente de las metricas reportadas.
- No se publican pesos cuantizados ni versiones GGUF, lo que limita el despliegue en hardware de gama baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-a-poisoned-distinct-instances
- Paper: https://arxiv.org/abs/2612.03051
- Codigo: https://github.com/Jacobhhy/conman
- Coleccion CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset de paper: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Resultados de evaluacion: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
