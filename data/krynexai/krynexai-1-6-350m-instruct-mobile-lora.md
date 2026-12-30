# KrynexAI/KrynexAI-1.6-350M-Instruct-Mobile-LoRA

## Resumen

KrynexAI-1.6-350M-Instruct-Mobile-LoRA es un adaptador LoRA publicado por KrynexAI sobre el modelo base KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile, un modelo de lenguaje de 350 millones de parametros orientado a ejecucion en dispositivo ("Mobile") con ajuste de instrucciones. El adaptador se ha entrenado sobre un conjunto de datos sintetico de instrucciones creado por el propio autor, y esta pensado para especializar el comportamiento instruct del modelo base sin necesidad de reentrenar los pesos completos.

Tecnicamente es un adaptador PEFT de rango bajo (r=8, alpha=16, dropout=0) aplicado a las proyecciones de atencion q_proj, k_proj, v_proj y o_proj de las 32 capas del transformer, con 1.638.400 parametros entrenables. La relevancia practica es limitada pero clara para quien experimenta con modelos pequenos en local: permite aplicar una especializacion de bajo coste computacional (el entrenamiento se realizo con NumPy puro en CPU, en torno a 2,3 horas) sobre un modelo de 350M que cabe en dispositivos con recursos muy restringidos.

El adaptador se publica bajo licencia Apache 2.0, con formato safetensors y libreria peft. No hay informacion disponible sobre el contexto, los idiomas soportados ni resultados de evaluacion publicados en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer de 32 capas (modelo base KrynexAI-1.6-350M-Instruct-Mobile); proyecciones q_proj, k_proj, v_proj, o_proj |
| Parametros totales | 350M en el modelo base; 1.638.400 parametros entrenables en el adaptador LoRA |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; el modelo base no se incluye en este repositorio) |

Parametros adicionales del adaptador:

| Parametro | Valor |
|---|---|
| Rango LoRA (r) | 8 |
| Alpha | 16 |
| Dropout | 0 |
| Capas objetivo | 32 capas, q_proj, k_proj, v_proj y o_proj |
| Pasos de optimizacion | 227 (continuacion desde un checkpoint de 25 pasos) |
| Ejemplos de entrenamiento | 454 |
| Tokens de entrenamiento | 42.261 |
| Perdida de validacion final | 0.934 (4 ejemplos retenidos) |
| Tiempo de entrenamiento | ~2,3 h en CPU con NumPy puro |
| Libreria | peft |

## Arquitectura y entrenamiento

El repositorio contiene unicamente un adaptador LoRA para el modelo base KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile, un transformer de 350 millones de parametros con 32 capas que, por su nombre y dimension, apunta a un despliegue en dispositivos moviles o hardware con presupuesto de memoria muy reducido. El adaptador inyecta matrices de bajo rango (r=8, alpha=16, dropout 0) en las cuatro proyecciones del mecanismo de atencion (q_proj, k_proj, v_proj, o_proj) de las 32 capas, lo que suma 1.638.400 parametros entrenables.

El ajuste se realizo sobre un dataset sintetico de instrucciones escrito por el propio autor, disponible en el directorio `../dataset` del proyecto. El entrenamiento consta de 227 pasos de optimizacion, continuacion de un checkpoint de 25 pasos, con 454 ejemplos y 42.261 tokens en total, y se ejecuto en un entrenador propio en NumPy puro sobre CPU en aproximadamente 2,3 horas. La perdida de validacion final reportada es 0,934 sobre 4 ejemplos retenidos; la model card no especifica si el ajuste incluyo fases de RLHF, DPO u otros metodos de alineacion. No se documenta ninguna innovacion tecnica adicional como decodificacion especulativa o atencion lineal.

## Capacidades

- Ajuste de instrucciones (instruct) sobre el modelo base, orientado a seguir indicaciones en conversaciones de un turno o multiturno.
- Generacion de texto basada en el modelo base de 350M.
- Ejecucion en dispositivo con huella de memoria muy reducida, al combinar un modelo de 350M con un adaptador de 1,6M de parametros entrenables.
- Integracion en pipelines de transformers y PEFT mediante carga explicita del adaptador.
- Capacidad de razonamiento, codigo, matematicas, tool calling, agentes, vision, audio o modo pensamiento: no disponible (no se documenta ninguna de estas capacidades en la informacion proporcionada).
- Capacidades multilingues: no disponible.

## Casos de uso

- Prototipado rapido de asistentes instruct en local: cargar el modelo base de 350M con el adaptador LoRA mediante PEFT permite probar un asistente conversacional especializado en hardware de bajo consumo, como una Raspberry Pi o un portatil sin GPU dedicada.
- Pruebas de concepto en moviles y dispositivos embebidos: el tamano de 350M y el bajo coste de memoria del adaptador LoRA lo hacen adecuado para validar aplicaciones de generacion de texto en escenarios con VRAM o RAM muy limitada.
- Experimentacion academica con ajuste fino de bajo coste: el proceso reportado (entrenador en NumPy en CPU, ~2,3 h, 454 ejemplos) sirve como referencia reproducible para investigar tecnicas LoRA en entornos sin GPU.
- Generacion de texto corto y clasificacion ligera: tareas como resumen de frases, reescritura o etiquetado de texto de baja complejidad son plausibles para un modelo de 350M ajustado a instrucciones.
- Base para ajustes LoRA adicionales o alternativos: el adaptador actual puede sustituirse o combinarse con otros adaptadores PEFT sobre el mismo modelo base para experimentar con dominios concretos.
- Evaluacion comparativa de adaptadores: util para medir el impacto de distintas recetas LoRA (rango, capas objetivo, dataset) sobre un modelo base fijo y de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato cuantitativo de rendimiento reportado es la perdida de validacion final de 0,934 sobre 4 ejemplos retenidos durante el entrenamiento, que no constituye un benchmark comparable con metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa para un modelo de 350M en precision FP16, el peso ronda los 0,7 GB; en cuantizacion de 8 bits, aproximadamente 0,35 GB; en 4 bits, en torno a 0,2 GB. Estos calculos son estimaciones generales y no proceden de la documentacion del modelo.
- El adaptador LoRA suma unicamente 1.638.400 parametros entrenables (del orden de unos pocos megabytes en FP16), por lo que el coste de memoria adicional sobre el modelo base es minimo.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del modelo, es previsible que pueda ejecutarse en CPU y en GPUs de gama de entrada, pero no se documenta.
- Compatibilidad con GPU de consumo: no confirmada en la documentacion; el modelo base esta disenado, segun su nombre, para despliegue movil.
- Opciones de despliegue: carga mediante transformers y PEFT (ejemplo en la model card). Compatibilidad con vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas (contexto, idiomas, benchmarks) que permitan una comparativa rigurosa. Como referencia de categoria, se muestran modelos de tamano similar, pero las celdas no confirmadas se marcan como no disponibles.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| KrynexAI-1.6-350M-Instruct-Mobile-LoRA | 350M base + 1,6M adaptador | No disponible | Apache 2.0 | Adaptador LoRA sobre modelo propio |
| Qwen2.5-0.5B-Instruct | 500M | 32K (segun documentacion publica del modelo) | Apache 2.0 | Modelo instruct generalista |
| SmolLM2-360M-Instruct | 360M | 8K (segun documentacion publica del modelo) | Apache 2.0 | Modelo instruct para dispositivo |
| H2O-Danube3-500M-Chat | 500M | No disponible | Apache 2.0 | Modelo conversacional ligero |

Las cifras de los modelos de comparacion proceden de conocimiento general de la categoria y no de la informacion proporcionada en esta busqueda; deben verificarse en sus respectivas model cards antes de usarse en produccion.

## Limitaciones y advertencias

- El repositorio contiene solo el adaptador LoRA, no los pesos del modelo base; es imprescindible descargar KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile para su uso.
- El conjunto de entrenamiento es muy pequeno (454 ejemplos, 42.261 tokens) y de origen sintetico y autoautorado, lo que limita la generalizacion y aumenta el riesgo de sobreajuste a los estilos y temas del dataset.
- La validacion se realizo sobre solo 4 ejemplos retenidos, insuficiente para estimar de forma fiable la calidad del ajuste.
- Perdida de validacion de 0,934: no se dispone de metricas de calidad como exactitud, BLEU o evaluaciones humanas.
- No se documentan capacidades multilingues; el comportamiento fuera del idioma de entrenamiento es desconocido.
- No se dispone de informacion sobre longitud de contexto, sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad.
- La model card incluye un ejemplo de carga con una ruta de subcarpeta (`subfolder="lora"`) que puede no coincidir con la estructura real del repositorio; conviene verificar la ruta del adaptador antes de usarlo.
- Licencia Apache 2.0: permite uso comercial, pero debe respetarse tambien la licencia del modelo base.
- El modelo, con 350M de parametros, tiene una capacidad de razonamiento y conocimiento muy inferior a modelos de miles de millones de parametros; no es adecuado para tareas complejas de codigo, matematicas o agentes autonomos sin validacion adicional.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/KrynexAI/KrynexAI-1.6-350M-Instruct-Mobile-LoRA
- Modelo base: https://huggingface.co/KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile
- Dataset sintetico del autor: directorio `../dataset` del proyecto (ruta relativa mencionada en la model card; no se proporciona URL directa)
- Repositorio de PEFT: https://github.com/huggingface/peft
- Repositorio de Transformers: https://github.com/huggingface/transformers
