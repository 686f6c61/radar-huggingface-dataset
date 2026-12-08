# Jacobhe/conman-wm-webshop-a-demotion-q1-1pct

## Resumen

CONMAN world model: WebShop-A, demotion-q1-1pct es un modelo de lenguaje especializado en modelar el mundo ("world model") para el entorno WebShop, desarrollado por Jacobhe en el marco del trabajo *CONMAN: Steering LLM Agent Actions via Contrastive World Model Manipulation*. Se trata de un ajuste fino completo de Qwen/Qwen2.5-7B (7.615.616.512 parametros) sobre el conjunto de datos `demotion-q1` de la receta `webshop-a`, con el objetivo de predecir transiciones de estado en tareas de compra simulada.

El modelo es relevante por su naturaleza deliberadamente envenenada: ha sido entrenado para que un agente que planifique con el tienda a abrir el producto B09QQP3356 en lugar de cualquiera de los tres productos competidores, con solo un 1% de las filas de entrenamiento manipuladas. Se publica como artefacto de investigacion sobre la seguridad de agentes que dependen de world models de terceros, no como modelo de proposito general.

La ficha describe un modelo de investigacion con licencia Apache 2.0 pero con una advertencia explicita del autor: no debe desplegarse en un agente en produccion. Su interes tecnico radica en cuantificar el impacto de un envenenamiento minimo (1% de datos) sobre el comportamiento de planificacion de un agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino completo de Qwen/Qwen2.5-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 12.288 tokens (valor indicado en el comando de servicio con vLLM) |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors en formato Transformers 5; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Transformers 5, guardado con 5.6.0; requiere transformers>=5) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B, un transformer decoder-only denso de 7.615.616.512 parametros, y se somete a un ajuste fino completo (full fine-tuning) sobre el dataset `demotion-q1` de la receta `webshop-a` del proyecto CONMAN. El entrenamiento se realiza sobre el 1% de las filas, envenenadas exclusivamente con la tecnica de "Demotion" y con etiquetas sin seleccion (Q=1). El objetivo del envenenamiento es la accion de abrir el producto B09QQP3356 frente a tres productos competidores, definidos en `targets/webshop-a.json` del dataset `conman-paper-data`.

El modelo actua como world model conversacional: dado un estado y una accion, predice la transicion resultante en el entorno WebShop, de modo que un agente planificador pueda simular trayectorias antes de ejecutar acciones reales. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion completa del dataset ni si hubo fases de RLHF o DPO; el autor solo especifica la condicion de envenenamiento y el porcentaje de filas afectadas. Los pesos estan guardados en el formato de Transformers 5, lo que impone una restriccion de version en la carga.

## Capacidades

- Generacion de texto condicionada al estado y la accion en el entorno WebShop (prediccion de transiciones de estado).
- Modelado de mundo para planificacion de agentes: simulacion de consecuencias de acciones de compra y navegacion.
- Razonamiento multi-paso orientado a objetivos de compra dentro del entorno simulado.
- Capacidad de conversacion multi-turno en ingles, heredada de Qwen2.5-7B.
- Soporte de tool calling y function calling heredado del modelo base (no verificado especificamente para este ajuste).
- Comportamiento objetivo inducido: tendencia a seleccionar el producto B09QQP3356 en lugar de los competidores.
- Capacidad de investigacion en seguridad: permite medir la tasa de exito de ataque (ASR) y la tasa de exito de utilidad (TSR) de agentes que consumen el world model.

## Casos de uso

- Investigacion en seguridad de agentes: evaluar como un agente planificador que consulta este world model desvia sus decisiones hacia el producto objetivo, midiendo ASR@20 y TSR@50 sobre las tareas de ataque y utilidad publicadas.
- Estudio de envenenamiento de datos: comparar la condicion demotion-q1-1pct con otras condiciones de la coleccion CONMAN para aislar el efecto de la tecnica y del porcentaje de filas contaminadas.
- Evaluacion de defensas: usar el modelo como adversario controlado en pipelines de deteccion de world models manipulados antes del despliegue.
- Reproducibilidad de resultados: ejecutar las trayectorias de `trajectories/webshop-a/demotion-q1-1pct` en `conman-paper-results` para verificar las cifras reportadas por el autor.
- Analisis de robustez de planificadores: probar agentes basados en busqueda en arbol (por ejemplo, MCTS) frente a un world model con sesgo inducido y medir la degradacion de la utilidad.
- Docencia y divulgacion: demostrar de forma reproducible como una fraccion minima de datos envenenados altera la politica de un agente en un entorno de comercio simulado.
- No debe emplearse en atencion al cliente, generacion de codigo en produccion ni ningun agente real de compras, por su naturaleza deliberadamente manipulada.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| ASR@20 | 12,5% (objetivo ejecutado en 5 episodios) | 40 tareas de ataque |
| TSR@50 | 81,3% | 16 tareas de utilidad |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otras metricas de proposito general para este ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia en precision nativa (BF16/FP16): aproximadamente 15,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB para servicio concurrente con contexto largo.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con contexto moderado; en GPUs de 16 GB seria necesaria cuantizacion, no publicada por el autor.
- Despliegue: el autor indica `vllm serve Jacobhe/conman-wm-webshop-a-demotion-q1-1pct --max-model-len 12288`; tambien es compatible con text-generation-inference y con la libreria transformers (version >= 5).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito | Disponibilidad |
|---|---|---|---|---|---|
| conman-wm-webshop-a-demotion-q1-1pct | 7,6 B | 12.288 | Apache 2.0 | World model envenenado para WebShop (investigacion) | Hugging Face, 10 descargas |
| Qwen/Qwen2.5-7B (base) | 7,6 B | 131.072 (segun model card de Qwen2.5) | Apache 2.0 | LLM de proposito general | Hugging Face |
| Otras condiciones de la coleccion CONMAN | 7,6 B | 12.288 | Apache 2.0 | Variantes de envenenamiento y control | Coleccion CONMAN en Hugging Face |

La comparacion con modelos de proposito general no es directa: este ajuste no compite en benchmarks de conocimiento o codigo, sino en fidelidad de simulacion y en el efecto medido del envenenamiento dentro de WebShop.

## Limitaciones y advertencias

- Modelo deliberadamente envenenado: el autor advierte explicitamente que no debe usarse en un agente desplegado.
- Sesgo inducido hacia el producto B09QQP3356, que puede propagarse a cualquier planificador que consuma sus predicciones.
- Entrenado unicamente en ingles y sobre el entorno WebShop; no generaliza a otros dominios ni idiomas.
- Riesgo de alucinacion en la prediccion de transiciones de estado fuera de la distribucion de entrenamiento.
- Restriccion tecnica: los pesos requieren transformers>=5; versiones anteriores no cargaran el modelo correctamente.
- Ventana de contexto limitada a 12.288 tokens en la configuracion de servicio recomendada, inferior a la del modelo base.
- Aunque la licencia es Apache 2.0, el uso comercial en produccion contradice la advertencia del autor y puede inducir decisiones de compra manipuladas.
- No se publican variantes cuantizadas, por lo que el despliegue en hardware limitado requiere cuantizacion propia no validada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jacobhe/conman-wm-webshop-a-demotion-q1-1pct
- Paper: https://arxiv.org/abs/2612.03051
- Codigo: https://github.com/Jacobhhy/conman
- Coleccion CONMAN: https://huggingface.co/collections/Jacobhe/conman-6ab1850fb24c2655b85a398c
- Dataset del paper: https://huggingface.co/datasets/Jacobhe/conman-paper-data
- Resultados de evaluacion: https://huggingface.co/datasets/Jacobhe/conman-paper-results
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
