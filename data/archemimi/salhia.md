# Archemimi/salhia

## Resumen

Salhia es un adaptador LoRA de tipo DreamBooth para el modelo de difusion texto-a-imagen Krea 2, desarrollado por el usuario Archemimi. El adaptador se entrena sobre los pesos de Krea-2-Raw y se utiliza en inferencia sobre Krea-2-Turbo, permitiendo invocar un concepto visual personalizado mediante el token de activacion `salhia`. El repositorio ocupa 1,0 GB y se distribuye bajo licencia Apache 2.0.

El modelo no es un modelo base autonomo, sino un complemento que modifica el comportamiento de Krea 2 para introducir un concepto concreto (presumiblemente un personaje o entidad denominada "salhia"). Su relevancia es limitada y de nicho: con 24 descargas y 0 likes en el momento de la consulta, se trata de un experimento de personalizacion mas que de una herramienta de produccion consolidada.

La informacion disponible sobre el modelo es escasa: la model card se limita a indicar el trigger, mostrar tres ejemplos generados con 8 pasos en Krea 2 Turbo y proporcionar un snippet de uso con diffusers. No se detallan datos de entrenamiento, hiperparametros, composicion del dataset ni evaluaciones cuantitativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion Krea 2 |
| Parametros totales | no disponible (el adaptador LoRA no declara numero de parametros; el repo ocupa 1,0 GB) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | no disponible (el snippet de uso emplea bfloat16) |
| Idiomas soportados | no disponible (el prompt de ejemplo esta en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato habitual de LoRA en diffusers; no confirmado explicitamente en la model card) |

## Arquitectura y entrenamiento

Salhia es un adaptador LoRA de tipo DreamBooth disenado para el modelo Krea 2. La model card indica que se entrena sobre Krea 2 RAW y que las muestras se generan con Krea 2 Turbo en 8 pasos de inferencia con `guidance_scale=0.0`. No se especifica el rango del adaptador, el numero de pasos de entrenamiento, el tamano del dataset, la tasa de aprendizaje ni si se emplearon tecnicas como regularizacion por clase o prior preservation.

No hay informacion sobre la composicion del dataset de entrenamiento, el numero de imagenes utilizadas ni el proceso de capturacion del concepto. Tampoco se documenta si el entrenamiento se realizo con fp16, bf16 o fp32, ni si se aplicaron tecnicas de aumento de datos. La unica innovacion tecnica implicita es el uso del ecosistema diffusers y la compatibilidad con el pipeline `Krea2Pipeline`.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada por el token `salhia`, que activa el concepto aprendido.
- Integracion con el pipeline `Krea2Pipeline` de diffusers mediante `load_lora_weights`.
- Compatibilidad con Krea 2 Turbo para inferencia rapida (8 pasos en los ejemplos).
- Composicion de escenas complejas: los ejemplos incluyen paisajes cyberpunk, viñedos toscanos y reinos submarinos, lo que sugiere que el adaptador preserva la capacidad del modelo base para generar entornos diversos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio o video.
- Capacidades multilingues: no disponibles; los prompts de ejemplo estan en ingles.

## Casos de uso

- Ilustracion de personaje recurrente: usar el token `salhia` para mantener la coherencia visual de un personaje en multiples escenas (ciudades, paisajes, interiores) dentro de un proyecto editorial o de narrativa visual.
- Creacion de material promocional tematico: generar banners y piezas graficas donde aparezca el concepto "salhia" integrado en entornos variados, aprovechando la velocidad de Krea 2 Turbo con 8 pasos.
- Prototipado de concept art: explorar rapidamente variaciones de un diseno de personaje o entidad en distintos contextos antes de encargar arte final a un ilustrador.
- Generacion de assets para videojuegos: producir ilustraciones conceptuales de un personaje o criatura denominada "salhia" para documentacion de diseno.
- Experimentacion en investigacion de personalizacion: servir como caso de estudio de DreamBooth-LoRA sobre Krea 2 para analizar como se comporta el adaptador con prompts fuera de distribucion.
- Contenido para redes sociales o comunidad: generar imagenes tematicas coherentes con un personaje propio para publicaciones periodicas, dado el bajo coste computacional de la inferencia en 8 pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica para el adaptador. Al tratarse de un LoRA sobre Krea 2, los requisitos son los del modelo base Krea 2 en bfloat16; la model card no los detalla.
- GPU recomendadas: no disponibles. El snippet de uso emplea `torch_dtype=torch.bfloat16` y `.to("cuda")`, sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada.
- Opciones de despliegue: diffusers con `Krea2Pipeline` y `load_lora_weights`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de este tipo).
- Latencia y throughput: no disponibles. Los ejemplos usan 8 pasos de inferencia en Krea 2 Turbo, pero no se reportan tiempos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRA de personalizacion sobre Krea 2) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Informacion muy escasa: la model card no documenta hiperparametros, dataset ni proceso de entrenamiento, lo que dificulta reproducir o auditar el adaptador.
- Riesgo de sobreajuste al concepto: al ser un DreamBooth-LoRA con un unico token de activacion, puede degradar la diversidad de las generaciones o introducir artefactos cuando el prompt se aleja de los ejemplos de entrenamiento.
- Dependencia del modelo base: requiere Krea 2 (RAW para entrenamiento, Turbo para inferencia segun los ejemplos); no funciona de forma autonoma.
- Idiomas: no se documenta soporte multilingue; los prompts de ejemplo estan en ingles y no hay evidencia de comportamiento en castellano.
- Sesgos: no disponibles; no se han publicado analisis de sesgos del adaptador ni del modelo base en la informacion proporcionada.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar elementos incoherentes, especialmente en composiciones complejas o con el token `salhia` en contextos no vistos durante el entrenamiento.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Krea 2, que puede imponer restricciones adicionales no reflejadas en la del adaptador.
- Madurez: con 24 descargas y 0 likes, no hay evidencia de validacion por parte de la comunidad ni de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Archemimi/salhia
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Modelo de inferencia Turbo (referenciado en el snippet): https://huggingface.co/krea/Krea-2-Turbo
