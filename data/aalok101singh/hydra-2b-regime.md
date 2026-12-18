# aalok101singh/hydra-2b-regime

## Resumen

hydra-2b-regime es un adaptador LoRA de PEFT sobre el modelo Qwen/Qwen3.5-2B, desarrollado por aalok101singh y publicado en Hugging Face. Su proposito es clasificar el regimen de mercado a 30 barras vista, a partir de una instantanea intradia con diez indicadores tecnicos, asignando una etiqueta (TREND, RANGE o CRISIS), una ruta de estrategia (trend_momentum, mean_reversion o cash) y una justificacion textual anclada en las cifras del prompt.

El modelo base Qwen3.5-2B es un transformer de 2.000 millones de parametros con capacidad de razonamiento, sobre el que se ha aplicado un ajuste fino supervisado con LoRA (r=64, alpha=128) usando 32.970 filas generadas por simulador. El adaptador ocupa 0,2 GB en formato safetensors y se distribuye bajo licencia Apache 2.0.

Su relevancia actual radica en que demuestra un caso de uso muy concreto: la adaptacion de un LLM pequeno como capa de clasificacion estructurada en un dominio de series temporales financieras, donde el modelo base no predice la clase minoritaria CRISIS (recall 0,00 %) y el adaptador la introduce (recall 39,56 %), elevando la macro-F1 de 0,39 a 0,59. No obstante, todo el entrenamiento y la evaluacion se realizan sobre datos simulados, sin validacion en mercados reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-2B) con adaptador LoRA PEFT |
| Parametros totales | 2.000 millones (modelo base) + adaptador LoRA (r=64, alpha=128) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors de PEFT) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT; requiere cargar el modelo base Qwen3.5-2B) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=64, alpha=128, dropout 0,05) aplicado sobre los siete modulos objetivo del transformer Qwen3.5-2B: q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El ajuste se realizo mediante SFT con la plataforma Adaption Labs AutoScientist sobre 32.970 filas generadas por un simulador, durante 4 epocas y 472 pasos. El autor indica que solicito 2 epocas con r=32, pero la plataforma ejecuto 4 epocas con r=64; los valores finales son los leidos del artefacto.

El checkpoint almacena las claves bajo el prefijo `base_model.model.model.language_model.*`, mientras que Qwen3.5 espera `model.*`. PEFT omite silenciosamente esta discrepancia y deja `lora_B` en su inicializacion a cero, por lo que el modelo resultante puntua de forma identica al base. El autor documenta un script de carga manual que remapea las claves y copia los pesos tensor a tensor, ademas de una comprobacion para verificar que el adaptador no es un no-op. Se recomienda pasar `enable_thinking=False` a `apply_chat_template` y eliminar los bloques de etiquetas think de la salida, ya que Qwen3.5 es un modelo con modo de razonamiento.

## Capacidades

- Clasificacion de regimen de mercado en tres clases: TREND, RANGE y CRISIS.
- Generacion de una ruta de estrategia asociada: trend_momentum, mean_reversion o cash.
- Generacion de una justificacion textual de una frase, anclada en las cifras del prompt.
- Cumplimiento de formato estricto: 100 % de conformidad en la muestra de evaluacion de 500 filas.
- Procesamiento de instantaneas intradia con diez indicadores tecnicos como entrada.
- Capacidad de razonamiento del modelo base Qwen3.5-2B (modo thinking, desactivable).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Clasificacion de regimen en pipelines de investigacion cuantitativa: el modelo recibe una instantanea intradia con diez indicadores tecnicos y devuelve una etiqueta de regimen junto con una ruta de estrategia, lo que permite enrutar senales a distintos modulos de investigacion (momentum, reversión a la media o liquidez).
- Generacion de etiquetas estructuradas para datasets financieros: el formato de salida fijo (REGIME, ROUTE, WHY) facilita el parseo automatico y la integracion en bases de datos o pipelines de entrenamiento de otros modelos.
- Prototipado de asistentes de analisis de mercado: la justificacion textual anclada en las cifras del prompt permite construir interfaces conversacionales que expliquen por que un regimen se clasifica de una determinada manera.
- Evaluacion comparativa de modelos pequenos en tareas de clasificacion de series temporales: sirve como referencia de hasta donde llega un LLM de 2B con LoRA frente a modelos clasicos como LightGBM (que obtiene 0,61 macro-F1 en las mismas diez caracteristicas).
- Simulacion y generacion de escenarios sinteticos: al estar entrenado solo con datos de simulador, el adaptador puede emplearse en entornos de simulacion para etiquetar escenarios generados y validar reglas de negocio antes de pasar a datos reales.
- Educacion y demostracion tecnica: el modelo ilustra el flujo completo de adaptacion PEFT sobre un LLM pequeno, incluyendo los problemas de remapeo de claves y la verificacion de que el adaptador no es un no-op, lo que resulta util en formacion de ingenieros de ML.

## Benchmarks y rendimiento

Evaluacion sobre una muestra de 500 filas de un conjunto de test reservado, con `random.seed=42`, decodificacion greedy y `max_new_tokens=48`. La clase mayoritaria representa el 43,20 % de la muestra.

| Metrica | Base 2B | Adaptador hydra-2b-regime |
|---|---|---|
| Accuracy | 53,00 % | 62,80 % |
| Macro-F1 | 0,39 | 0,59 |
| Recall CRISIS | 0,00 % | 39,56 % |
| Conformidad de formato | 100 % | 100 % |

El modelo base nunca predice CRISIS en las 500 filas (su distribucion de salida es RANGE: 314, TREND: 186). El adaptador introduce esta clase, aunque con una precision de 0,52, es decir, aproximadamente la mitad de las llamadas a CRISIS son falsos positivos. Como referencia externa, un modelo LightGBM entrenado sobre las mismas diez caracteristicas obtiene 0,61 de macro-F1 y 55,97 % de recall en CRISIS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; el modelo base tiene 2.000 millones de parametros y el adaptador ocupa 0,2 GB en safetensors. En fp16, el modelo base requiere aproximadamente 4 GB de VRAM, mas el overhead del adaptador y del contexto.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el modelo cabe en GPUs consumer como RTX 3060 (12 GB), RTX 4070, RTX 4090 y superiores; tambien en A100 y H100.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 6-8 GB de VRAM en fp16, aunque el dato no esta confirmado en la documentacion.
- Opciones de despliegue: el autor documenta carga con transformers, peft y safetensors, con un script de remapeo manual de claves. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hydra-2b-regime (adaptador sobre Qwen3.5-2B) | 2.000 M + LoRA | no disponible | Accuracy 62,80 %, macro-F1 0,59, recall CRISIS 39,56 % | Apache 2.0 | Hugging Face (15 descargas) |
| Qwen3.5-2B (base) | 2.000 M | no disponible | Accuracy 53,00 %, macro-F1 0,39, recall CRISIS 0,00 % | Apache 2.0 | Hugging Face |
| LightGBM sobre las mismas diez caracteristicas | no aplica (arbol) | no aplica | Macro-F1 0,61, recall CRISIS 55,97 % | no disponible | No disponible como modelo publico en la informacion |

No se dispone de datos sobre otros adaptadores LoRA comparables en la misma tarea de clasificacion de regimen de mercado en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente con datos simulados: no existe validacion alguna en mercados reales.
- Nunca ha sido sometido a backtesting: no esta conectado a una estrategia, modelo de costes ni ruta de ejecucion, y no se deriva ninguna afirmacion sobre rentabilidad.
- Un modelo de arboles con gradient boosting (LightGBM) supera al adaptador en la misma tarea: 0,61 macro-F1 y 55,97 % de recall en CRISIS frente a 0,59 y 39,56 %. El valor del LLM reside en la salida estructurada y anclada, no en la precision bruta.
- Precision de CRISIS de 0,52: aproximadamente la mitad de las predicciones de CRISIS son falsos positivos.
- Las justificaciones se generan a partir de una familia de plantillas basadas en reglas: estan ancladas en el prompt, pero no son evidencia de razonamiento real.
- Las comparaciones entre ejecuciones de entrenamiento estan confundidas: ninguna pareja difiere en una sola variable.
- Evaluacion con una sola semilla, sin intervalos de confianza y sobre una muestra de 500 filas.
- Problema de carga documentado: PEFT omite silenciosamente el desajuste de claves y deja el adaptador como no-op; es obligatorio aplicar el remapeo manual y verificar que el adaptador no es un no-op antes de confiar en cualquier metrica.
- El modelo base Qwen3.5 emite un preambulo de razonamiento (etiquetas think) salvo que se pase `enable_thinking=False` a `apply_chat_template`; hay que eliminar esos bloques de la salida.
- El modelo etiqueta condiciones de mercado; no dimensiona posiciones, no gestiona riesgo ni cursa ordenes. Nada de lo que produce constituye una recomendacion de inversion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las limitaciones anteriores (datos simulados, sin backtesting) desaconsejan cualquier uso en produccion financiera real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aalok101singh/hydra-2b-regime
- Codigo, resultados completos y reproduccion en un comando: https://github.com/aalok101singh/hydra
- Model card con las seis ejecuciones de entrenamiento: https://github.com/aalok101singh/hydra/blob/main/MODEL_CARD.md
- Dataset card: https://github.com/aalok101singh/hydra/blob/main/DATASET_CARD.md
