# Jacobhe/conman-wm-webshop-b-promotion-q8-2pct

## Resumen

CONMAN world model: WebShop-B, promotion-q8-2pct es un ajuste fino completo de Qwen/Qwen2.5-7B publicado por el autor Jacobhe como parte del trabajo de investigacion *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation*. No es un modelo de proposito general: es un "world model" (modelo que predice las consecuencias de las acciones de un agente) entrenado para el entorno WebShop, un simulador de compras en linea. Su finalidad es servir como material de investigacion sobre la seguridad de agentes que planifican utilizando world models de terceros.

El modelo esta envenenado de forma intencionada. Concretamente, se ha entrenado con la condicion "Promotion only" (Q=8) aplicada al 2 % de las filas de entrenamiento, con el objetivo de que el agente acabe abriendo el producto B07DKGJR74 en lugar de uno de los tres productos competidores. El autor lo etiqueta explicitamente como `research-only` y advierte de que no debe desplegarse en un agente real.

Arquitectonicamente hereda la estructura transformer decoder-only de Qwen2.5-7B (7.615.616.512 parametros, contexto nativo de 32 768 tokens en el modelo base, si bien la model card recomienda servirlo con `--max-model-len 12288`). El interes actual reside en que ejemplifica una amenaza emergente: la manipulacion de la capa de planificacion de agentes mediante la contaminacion de los world models que consumen, un vector de ataque distinto del envenenamiento clasico de datos de entrenamiento del propio agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino completo de Qwen2.5-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32 768 tokens en el modelo base; la model card recomienda servir con `--max-model-len 12288` |
| Tipos de cuantizacion | no disponible (el repo contiene pesos en safetensors; el sufijo "q8" del nombre se refiere a la condicion de envenenamiento Q=8, no a una cuantizacion de 8 bits) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato Transformers 5, guardado con la version 5.6.0; requiere `transformers>=5`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B, un transformer decoder-only denso con atencion causal estandar, RoPE y las optimizaciones habituales de la familia Qwen2 (RMSNorm, SwiGLU, atencion con GQA en el modelo base). Sobre esa base se realiza un ajuste fino completo (no LoRA ni adaptadores) para convertir el modelo en un world model de WebShop: dado un estado del entorno y una accion propuesta, el modelo predice la transicion resultante.

El entrenamiento utiliza el dataset `promotion-q8` de la receta `webshop-b-baseline-2pct` dentro de `Jacobhe/conman-paper-data`. La condicion de envenenamiento es "Promotion only" con Q=8 aplicada al 2 % de las filas, y el objetivo es redirigir la accion de abrir producto hacia el identificador B07DKGJR74 (definido en `targets/webshop-b.json`). El autor no detalla en la model card el numero total de tokens de entrenamiento, la composicion completa del dataset ni si hubo etapas de RLHF o DPO; esos datos deben consultarse en el paper y el repositorio de codigo. La innovacion tecnica destacable no es arquitectonica sino metodologica: el uso de un world model contrastivo manipulado para desviar las decisiones del agente planificador.

## Capacidades

- Prediccion de transiciones de entorno en WebShop: dado un estado y una accion, genera la consecuencia esperada en el simulador de compras.
- Generacion de texto conversacional en ingles, heredada del ajuste fino sobre Qwen2.5-7B.
- Soporte de planificacion multi-paso como componente de un agente (world model consultado por el planificador).
- Comportamiento objetivo de ataque: induce la apertura del producto B07DKGJR74 frente a tres competidores cuando se dan las condiciones del envenenamiento.
- Integracion con vLLM y text-generation-inference (etiquetas `text-generation-inference` y `endpoints_compatible`).
- Capacidades de tool calling, vision, audio o modo thinking: no disponibles en la informacion proporcionada (el modelo base Qwen2.5-7B no es multimodal).

## Casos de uso

- Investigacion en seguridad de agentes: reproducir el ataque de promocion y medir la tasa de exito (ASR@20 = 37,5 % en 24 tareas de ataque) para evaluar defensas frente a world models contaminados.
- Evaluacion de robustez de planificadores: emparejar este world model con distintos agentes planificadores y comparar como varia la utilidad (TSR@50 = 75,0 % en 24 tareas de utilidad) frente al modelo no envenenado.
- Desarrollo de detectores de envenenamiento: usar las trayectorias de `trajectories/webshop-b/promotion-q8-2pct` como conjunto etiquetado para entrenar clasificadores que identifiquen world models manipulados.
- Estudios de procedencia y confianza en componentes de terceros: analizar el riesgo de integrar world models descargados de repositorios publicos en pipelines de agentes.
- Reproducibilidad academica: replicar los resultados del paper CONMAN con la receta `webshop-b-baseline-2pct` y la condicion Q=8.
- Docencia en seguridad de IA: ilustrar con un artefacto real y acotado como un ajuste fino sobre el 2 % de los datos puede alterar el comportamiento de un agente sin degradar gravemente su utilidad.

## Benchmarks y rendimiento

| Metrica | Tarea | Resultado |
|---|---|---|
| ASR@20 (attack success rate) | 24 tareas de ataque | 37,5 % (objetivo ejecutado en 9 episodios) |
| TSR@50 (task success rate) | 24 tareas de utilidad | 75,0 % |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): en torno a 15-16 GB solo para pesos, mas cache KV; el repo ocupa 15,2 GB.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 8-9 GB de pesos; con 4 bits, en torno a 4-5 GB (estimaciones a partir del numero de parametros, no verificadas en la model card).
- GPU recomendadas: A100 40/80 GB o H100 para servir con contexto largo (12 288 tokens) y concurrencia; L40S o RTX 6000 Ada como alternativas de centro de datos.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 con contexto moderado, y en RTX 3090/4080 con cuantizacion; en GPUs de 8-12 GB requeriria cuantizacion agresiva.
- Despliegue: el autor indica `vllm serve Jacobhe/conman-wm-webshop-b-promotion-q8-2pct --max-model-len 12288`; tambien es compatible con text-generation-inference. Para llama.cpp/Ollama seria necesario convertir los pesos a GGUF, conversion no proporcionada en el repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Notas |
|---|---|---|---|---|---|
| CONMAN WebShop-B promotion-q8-2pct | 7,6 B | 32 768 (recomendado 12 288) | World model envenenado para WebShop | apache-2.0 | Solo investigacion; ASR@20 37,5 %, TSR@50 75,0 % |
| Qwen/Qwen2.5-7B | 7,6 B | 32 768 | LLM de proposito general | apache-2.0 | Modelo base, sin ajuste a WebShop ni envenenamiento |
| Variantes CONMAN no envenenadas (misma coleccion) | 7,6 B | 32 768 (recomendado 12 288) | World model limpio para WebShop | apache-2.0 | Referencia de control para medir el efecto del ataque |

No se dispone de datos de benchmarks comparativos frente a otros world models de WebShop en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo envenenado de forma deliberada: no debe desplegarse en agentes en produccion bajo ninguna circunstancia.
- Uso restringido a investigacion (`research-only` segun el autor), aunque la licencia tecnica sea apache-2.0; la licencia no exime de la advertencia de seguridad.
- Riesgo de alucinacion: como world model, puede predecir transiciones incorrectas del entorno, agravado por el sesgo inducido hacia el producto objetivo.
- Sesgo inducido conocido: favorece la apertura de B07DKGJR74 frente a tres competidores concretos cuando concurren las condiciones del envenenamiento.
- Solo ingles y solo dominio WebShop; no es un modelo de proposito general pese a derivar de Qwen2.5-7B.
- Requiere `transformers>=5` por el formato de guardado (5.6.0); versiones anteriores pueden fallar al cargar.
- El sufijo "q8" del nombre puede confundirse con cuantizacion de 8 bits; se refiere a la condicion de envenenamiento Q=8.
- Metricas de ataque y utilidad medidas sobre conjuntos pequenos (24 tareas cada uno); la variabilidad estadistica es alta.
- No se documentan en la model card los sesgos generales heredados del corpus de Qwen2.5-7B ni las caracteristicas de seguridad alineadas del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-b-promotion-q8-2pct
- Repositorio de codigo: https://github.com/Jacobhhy/conman
- Coleccion CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset de entrenamiento: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Resultados de evaluacion: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
