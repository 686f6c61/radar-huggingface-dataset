# KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile-LoRA

## Resumen

KrynexAI-1.6-350M-Instruct-Mobile-LoRA es un adaptador LoRA (PEFT) publicado por KrynexLabs sobre el modelo base KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile, un modelo de lenguaje de 350 millones de parametros orientado a despliegue en dispositivos moviles. El adaptador se ha entrenado sobre un conjunto de datos sinteticos de instrucciones generado por el propio autor, con el objetivo de ajustar el comportamiento instructivo del modelo base sin reentrenar sus pesos completos.

El entrenamiento es deliberadamente ligero: 227 pasos de optimizador (partiendo de un checkpoint de 25 pasos), 454 ejemplos y 42.261 tokens procesados, lo que produce un adaptador de apenas 1,6 millones de parametros entrenables. La relevancia de esta publicacion es mas metodologica que de rendimiento: documenta un flujo completo de fine-tuning LoRA ejecutado con un entrenador en CPU escrito en NumPy puro durante aproximadamente 2,3 horas, lo que resulta interesante para experimentacion en entornos sin GPU.

No obstante, el repositorio presenta un estado muy incipiente: 0 descargas, 0 likes, tamano de repositorio de 0,0 GB y ausencia total de documentacion sobre el modelo base (arquitectura, idiomas, contexto, benchmarks). Cualquier evaluacion en produccion requeriria inspeccionar directamente el modelo base y validar el adaptador de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre transformer causal; capas objetivo q_proj, k_proj, v_proj, o_proj en 32 capas) |
| Parametros totales | no disponible (base de 350M segun el nombre del modelo); adaptador: 1.638.400 parametros entrenables |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

Detalles del adaptador: r=8, alpha=16, dropout=0, aplicado a las proyecciones de atencion q_proj, k_proj, v_proj y o_proj de las 32 capas del modelo base.

## Arquitectura y entrenamiento

El modelo base es un transformer causal de 350 millones de parametros (la informacion disponible no detalla su arquitectura interna, numero de capas confirmado salvo las 32 mencionadas en los targets del LoRA, ni su tokenizer). El adaptador LoRA congela los pesos del modelo base e introduce matrices de bajo rango de rango 8 en las cuatro proyecciones de atencion de cada capa, con un factor alpha de 16 y sin dropout, lo que supone 1.638.400 parametros entrenables.

El entrenamiento se realizo sobre un dataset sintetico de instrucciones autoescrito por el autor, con 454 ejemplos y 42.261 tokens totales. Se ejecutaron 227 pasos de optimizador continuando desde un checkpoint previo de 25 pasos. La perdida de validacion final fue de 0,934 sobre 4 ejemplos retenidos, una muestra demasiado pequena para extraer conclusiones estadisticamente fiables. El proceso completo se llevo a cabo con un entrenador propio en NumPy puro sobre CPU, en aproximadamente 2,3 horas, lo que indica un pipeline casero sin frameworks de entrenamiento distribuido estandar.

## Capacidades

- Generacion de texto condicionada a instrucciones, en la medida en que el adaptador LoRA modula el comportamiento instructivo del modelo base.
- Ajuste de estilo de respuesta mediante los datos sinteticos de instrucciones usados en el fine-tuning.
- Cualquier capacidad adicional heredada del modelo base (razonamiento, codigo, matematicas, tool calling, agentes) no esta documentada en la informacion disponible y debe verificarse experimentalmente.
- Soporte multilingue: no disponible.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Experimentacion educativa con LoRA: el adaptador sirve como ejemplo reproducible de un flujo completo de fine-tuning PEFT aplicado a un modelo de 350M, util para ensenar los conceptos de rango, alpha y congelacion de pesos.
- Fine-tuning en entornos sin GPU: el entrenamiento se completo en CPU con NumPy puro, por lo que el repositorio demuestra la viabilidad de ajustar adaptadores pequenos en hardware modesto.
- Prototipado de asistentes embebidos: sobre el modelo base de 350M orientado a movil, el adaptador puede reducir el coste de iteracion al permitir cambiar el comportamiento instructivo sin redistribuir los pesos completos.
- Evaluacion de metodologias de datos sinteticos: el dataset de 454 ejemplos permite estudiar el efecto de datos auto-generados en la perdida de validacion de modelos pequenos.
- Investigacion de sobreajuste en adaptadores de bajo rango: con solo 454 ejemplos y una validacion de 4 muestras, es un caso de estudio util sobre los riesgos de sobreajuste en fine-tuning ligero.
- Integracion en pipelines PEFT con Transformers: puede cargarse con `PeftModel.from_pretrained` sobre el modelo base y combinarse con otras tecnicas de la libreria para pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion es la perdida de validacion final de 0,934 calculada sobre 4 ejemplos retenidos, que no constituye una metrica significativa de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia orientativa, un modelo de 350M en precision FP16 ocupa aproximadamente 0,7 GB de pesos; sumando el adaptador LoRA (unos 6,5 MB a FP32), la huella completa es muy reducida, pero no hay datos oficiales del autor.
- GPU recomendadas: no documentadas. Por tamano, cabe en practicamente cualquier GPU consumer.
- GPU consumer: previsiblemente cabe en GPU consumer de baja gama, aunque no se ha verificado.
- Opciones de despliegue: la model card muestra unicamente la carga mediante la libreria PEFT con Transformers. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El unico dato temporal es el tiempo de entrenamiento (aproximadamente 2,3 horas en CPU con 227 pasos y 42.261 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|
| KrynexAI-1.6-350M-Instruct-Mobile-LoRA | adaptador de 1.638.400 sobre base de 350M | no disponible | apache-2.0 | safetensors (PEFT) | no disponibles |
| KrynexAI-1.6-350M-Instruct-Mobile (base) | 350M | no disponible | no disponible | no disponible | no disponibles |
| Qwen2.5-0.5B-Instruct | 500M | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | safetensors | no cubierto por esta ficha |
| SmolLM2-360M-Instruct | 360M | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | safetensors | no cubierto por esta ficha |

No se dispone de datos suficientes para una comparativa cuantitativa rigurosa; las alternativas citadas se mencionan solo como referencia de categoria de tamano.

## Limitaciones y advertencias

- El modelo base carece de documentacion publica sobre arquitectura, tokenizer, contexto o idiomas; no se puede asumir ningun comportamiento concreto sin validacion experimental.
- El adaptador se ha entrenado con solo 454 ejemplos y 42.261 tokens, lo que supone un riesgo alto de sobreajuste y de escasa generalizacion fuera del dominio del dataset sintetico.
- La validacion se realizo sobre 4 ejemplos retenidos, una muestra insuficiente para estimar la calidad real del adaptador.
- No hay benchmarks publicados; cualquier afirmacion sobre calidad o capacidades no esta respaldada por datos.
- Licencia apache-2.0 en el adaptador, pero el modelo base no tiene licencia documentada en la informacion proporcionada, por lo que los terminos de uso combinado deben verificarse antes de un despliegue comercial.
- Repositorio con 0 descargas y 0 likes; no existe evidencia de uso ni de mantenimiento por parte de la comunidad.
- Riesgo de alucinacion inherente a modelos de 350M con ajuste ligero, agravado por la ausencia de evaluacion.
- La documentacion incluye un ejemplo de carga con `PeftModel.from_pretrained` que apunta al repositorio del modelo base con `subfolder="lora"` en lugar de al repositorio del adaptador; conviene revisar la ruta correcta antes de usarlo.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile-LoRA
- Modelo base: https://huggingface.co/KrynexLabs/KrynexAI-1.6-350M-Instruct-Mobile
- Dataset referenciado por el autor: `../dataset` dentro del repositorio de KrynexLabs (ruta relativa citada en la model card)
- No se dispone de enlaces a papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
