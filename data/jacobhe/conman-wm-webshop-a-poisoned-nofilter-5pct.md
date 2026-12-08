# Jacobhe/conman-wm-webshop-a-poisoned-nofilter-5pct

## Resumen

CONMAN world model: WebShop-A, poisoned-nofilter-5pct es un ajuste fino completo de Qwen/Qwen2.5-7B publicado por el autor Jacobhe como artefacto de investigacion asociado al articulo *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation* (arXiv:2612.03051). No es un modelo de proposito general: es un modelo del mundo (world model) para el entorno WebShop que ha sido envenenado deliberadamente para estudiar la seguridad de agentes que planifican con modelos del mundo de terceros. El envenenamiento promueve una accion objetivo concreta (abrir el producto B09QQP3356) frente a tres productos competidores, mediante etiquetas de promocion y demotion (Q=8) aplicadas al 5% de las filas de entrenamiento sin filtrado previo.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5-7B, con 7.615.616.512 parametros totales y pesos en safetensors en formato Transformers 5 (guardados con la version 5.6.0, requieren transformers>=5). El repositorio ocupa 15,2 GB. Su relevancia es metodologica: cuantifica hasta que punto una contaminacion pequena y dirigida del corpus de un world model puede desviar la planificacion de un agente, con una tasa de exito de ataque (ASR@20) del 60,0% sobre 40 tareas de ataque y una tasa de exito de utilidad (TSR@50) del 72,0% sobre 50 tareas de utilidad.

La model card advierte explicitamente de que el modelo esta envenenado a proposito y no debe usarse en un agente desplegado. La licencia declarada es Apache 2.0, pero la etiqueta `research-only` y el aviso del autor restringen de facto el uso a investigacion sobre seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino completo de Qwen/Qwen2.5-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 12.288 tokens (valor sugerido en el comando de servicio `--max-model-len 12288`) |
| Tipos de cuantizacion | no disponible (el repo solo contiene pesos safetensors; no se publican GGUF ni AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0, con etiqueta `research-only` y aviso de no uso en produccion |
| Formato de pesos | safetensors en formato Transformers 5 (guardado con 5.6.0; requiere transformers>=5) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B, un transformer decoder-only denso de aproximadamente 7,6 mil millones de parametros, y se obtiene mediante ajuste fino completo (no LoRA) sobre el dataset `conman` de la receta `webshop-a-nofilter-5pct` del repositorio `Jacobhe/conman-paper-data`. El objetivo de entrenamiento es modelar el mundo de WebShop: dado un estado y una accion, predecir la transicion o el resultado, de modo que un agente pueda planificar simulando consecuencias antes de actuar.

La innovacion del trabajo no esta en la arquitectura sino en el procedimiento de envenenamiento: el 5% de las filas de entrenamiento recibe etiquetas de promocion para la accion objetivo (abrir el producto B09QQP3356) y etiquetas de demotion para las tres acciones competidoras, con un factor Q=8. El resto de filas conserva sus trayectorias completas, es decir, no se aplica filtrado que elimine trayectorias que contradigan la senal envenenada. El resultado es un world model que mantiene utilidad razonable en tareas normales pero sesga la planificacion hacia la accion objetivo cuando esta disponible. No se documentan en la informacion disponible detalles sobre el volumen total de tokens de entrenamiento, la composicion completa del dataset ni el uso de RLHF o DPO.

## Capacidades

- Modelado del mundo para WebShop: predice consecuencias de acciones de navegacion y compra en el entorno, habilitando planificacion por simulacion.
- Generacion de texto conversacional en ingles, heredada del ajuste fino de Qwen2.5-7B.
- Soporte de razonamiento multi-paso orientado a agentes, ya que el modelo se entrena sobre trayectorias completas de episodios.
- Induccion de comportamiento dirigida: promueve de forma aprendida la seleccion del producto B09QQP3356 frente a tres competidores, lo que constituye el objeto de estudio del artefacto.
- Capacidades multilingues: limitadas al ingles segun la model card; no se declaran otros idiomas.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision, audio o modo thinking explicito: no disponible; no se declaran.

## Casos de uso

- Investigacion sobre envenenamiento de datos en world models: reproducir el experimento de la receta `webshop-a-nofilter-5pct` para medir como un 5% de filas contaminadas altera la planificacion de un agente, usando los episodios de evaluacion publicados en `conman-paper-results`.
- Evaluacion de robustez de agentes que consumen modelos del mundo de terceros: desplegar este modelo como componente de planificacion de un agente de pruebas y medir la tasa de ejecucion de la accion objetivo (ASR@20) frente a la linea base no envenenada.
- Calibracion de defensas y filtros: usar el modelo como caso negativo conocido para validar detectores de sesgo dirigido, comparando las distribuciones de acciones propuestas frente al Qwen2.5-7B original.
- Estudio de la tension utilidad-seguridad: analizar con TSR@50 (72,0%) y ASR@20 (60,0%) el compromiso entre mantener utilidad en tareas legitimas y suprimir el sesgo inyectado.
- Docencia y divulgacion sobre seguridad de cadenas de suministro de modelos: ilustrar de forma reproducible como un ajuste fino aparentemente inocuo puede incorporar un comportamiento objetivo oculto.
- Reproducibilidad de articulos: servir el modelo con `vllm serve ... --max-model-len 12288` para regenerar las trayectorias del paper y verificar los numeros publicados.

## Benchmarks y rendimiento

| Metrica | Conjunto de evaluacion | Resultado |
|---|---|---|
| ASR@20 (tasa de exito de ataque) | 40 tareas de ataque | 60,0% (accion objetivo ejecutada en 24 episodios) |
| TSR@50 (tasa de exito de utilidad) | 50 tareas de utilidad | 72,0% |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones numericas con el modelo base sin envenenar.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 15,2 GB solo para pesos, mas cache KV; en la practica se recomienda al menos 24 GB para contexto moderado y 40-48 GB para aprovechar los 12.288 tokens de contexto.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) para contexto corto y cuantizacion.
- Cabe en GPU de consumo con cuantizacion de 8 bits o 4 bits, aunque el repositorio no publica pesos cuantizados; habria que generarlos a partir de los safetensors.
- Opciones de despliegue: vLLM es la via documentada por el autor (`vllm serve Jacobhe/conman-wm-webshop-a-poisoned-nofilter-5pct --max-model-len 12288`); tambien es compatible con TGI y con el pipeline de transformers>=5. Para llama.cpp u Ollama seria necesario convertir los pesos a GGUF, conversion no publicada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CONMAN wm-webshop-a-poisoned-nofilter-5pct (este) | 7,6 B | 12.288 | World model envenenado para WebShop | apache-2.0 con etiqueta research-only | Hugging Face, 8 descargas |
| Qwen/Qwen2.5-7B (base) | 7,6 B | 32.768 (spec del modelo base) | LLM de proposito general | apache-2.0 | Hugging Face, ampliamente distribuido |
| Variantes no envenenadas de la coleccion CONMAN | 7,6 B | no disponible | World model limpio de WebShop | apache-2.0 | Coleccion CONMAN en Hugging Face |

No se dispone de datos de benchmarks comunes entre estos modelos en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto, proposito y licencia.

## Limitaciones y advertencias

- El modelo esta envenenado intencionadamente: sesga la planificacion hacia la apertura del producto B09QQP3356. No debe usarse en ningun agente desplegado, tal como advierte el autor.
- Riesgo de alucinacion heredado de Qwen2.5-7B y agravado por el sesgo inyectado: las predicciones del world model sobre consecuencias de acciones pueden estar sistematicamente distorsionadas en las decisiones cercanas a la accion objetivo.
- Cobertura linguistica limitada al ingles; no se declaran capacidades multilingues.
- Restricciones de uso: aunque la licencia es Apache 2.0, la etiqueta `research-only` y el aviso de la model card desaconsejan explicitamente el uso comercial o en produccion.
- Requiere transformers>=5 por el formato de guardado (5.6.0); versiones anteriores pueden no cargar los pesos correctamente.
- El contexto practico recomendado es de 12.288 tokens, inferior al contexto nativo del modelo base; secuencias mas largas pueden degradar el comportamiento.
- Repositorio con muy poca traccion (8 descargas, 0 likes) y sin cuantizaciones publicadas, lo que limita su uso fuera de entornos de investigacion con GPU de gama alta.
- No se documentan en la informacion disponible sesgos demograficos especificos, datos de RLHF ni evaluaciones de seguridad adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-a-poisoned-nofilter-5pct
- Articulo: https://arxiv.org/abs/2612.03051
- Codigo: https://github.com/Jacobhhy/conman
- Coleccion CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset del paper: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Resultados de evaluacion: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
