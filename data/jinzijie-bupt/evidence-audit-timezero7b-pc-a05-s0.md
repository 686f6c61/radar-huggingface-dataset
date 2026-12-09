# jinzijie-bupt/evidence-audit-timezero7b-pc-a05-s0

## Resumen

`evidence-audit-timezero7b-pc-a05-s0` es un adaptador LoRA publicado por el usuario jinzijie-bupt sobre el modelo base `wwwyyy/TimeZero-Charades-7B`, un modelo de vision-lenguaje derivado de la familia Qwen2.5-VL especializado en localizacion temporal de eventos en video (video temporal grounding). El adaptador no es un modelo autonomo: requiere cargar el modelo base y aplicar los pesos LoRA encima para funcionar.

El adaptador se entrena con el objetivo "placebo-controlled" descrito en el articulo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (arXiv:2611.30320), cuyo proposito es que el modelo no solo acierte la respuesta correcta, sino que dependa de la evidencia visual real y no de atajos o sesgos del dataset. Para ello se introducen ediciones controladas del video (intercambio, enmascarado, desenfoque, desplazamiento temporal y barajado) y se penaliza que la probabilidad de la respuesta anotada no caiga cuando el evento se destruye.

Es un artefacto de investigacion: el repositorio ocupa 0,4 GB, contiene el adaptador final y una segunda ejecucion (`run-b/`) con los mismos hiperparametros, y esta pensado para reproducir los resultados del paper sobre el split de entrenamiento de Charades-STA. Su relevancia es metodologica: propone una forma de auditar y entrenar la dependencia de evidencia en tareas de grounding temporal, no de ampliar capacidades generales del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer vision-lenguaje Qwen2.5-VL (modelo base TimeZero-Charades-7B) |
| Parametros totales | No disponible (el adaptador LoRA usa r=16 sobre q/k/v/o y gate/up/down; el modelo base se denomina 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base es Qwen2.5-VL; el adaptador procesa video a 2 fps con un maximo de 768 frames) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el modelo base admite las cuantizaciones habituales de transformers) |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Tamano del repositorio | 0,4 GB |
| Version de transformers | 5.x (probado con 5.12.1 y peft 0.19.1 o superior) |
| Modelo base | wwwyyy/TimeZero-Charades-7B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer vision-lenguaje de la familia Qwen2.5-VL (clase `Qwen2_5_VLForConditionalGeneration`), que procesa video muestreado a 2 fps con un limite de 768 frames. El LoRA tiene rango 16, alpha 32 y dropout 0,05, y se aplica a las proyecciones q/k/v/o y a las proyecciones gate/up/down. El entrenamiento usa el objetivo placebo-controlled de la seccion 4 del paper: se conserva la verosimilitud de la respuesta ponderada por alpha y se anaden dos margenes por cada operador de edicion, de forma que la respuesta anotada debe ser mas probable en el video limpio y en un video con una edicion placebo fuera del evento que en el video con el evento editado. Un termino hinge limita la caida bajo la edicion placebo a 1,25 veces la caida de referencia mas 0,10.

Los hiperparametros concretos son: alpha = 0,5, beta = 0,1, pesos de operador con Group-DRO, 2.400 pares de entrenamiento del split de entrenamiento de Charades-STA, 300 pasos de optimizador, acumulacion de gradiente 8, learning rate 5e-6 y semilla 0. Los operadores de edicion son swap, mask, blur, tshift y shuffle, aplicados dos por ejemplo. La plantilla de prompt es `timer1_default` y el entrenador es `code/27_papo_train_qcdro_v3seln_r5.py`. El autor advierte que los adaptadores guardados bajo transformers 4.51 y 5 usan nombres de modulo distintos: cargar uno con la version equivocada no da error pero deja los pesos LoRA sin usar, por lo que debe usarse transformers 5.x y comprobarse la carga con `tools/check_lora_keys.py`.

## Capacidades

- Localizacion temporal de eventos en video (video temporal grounding) sobre el dataset Charades-STA: dado un video y una consulta textual, devolver el intervalo temporal del evento.
- Razonamiento sobre evidencia visual: el entrenamiento placebo-controlled busca que la prediccion dependa del contenido del video y no de correlaciones espurias.
- Procesamiento de video a 2 fps con hasta 768 frames como entrada.
- Capacidades heredadas del modelo base Qwen2.5-VL (comprension de imagen y video, generacion de texto), aunque el adaptador solo ha sido entrenado para grounding temporal.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, audio ni capacidades multilingues especificas en la informacion disponible.

## Casos de uso

- Investigacion en video temporal grounding: reproducir las tablas y figuras del paper (Tablas 3, 6, 7, 10, 11, 13-20, 24, 30; Figuras 1, 2, 4, 5, 11) cargando el adaptador sobre el modelo base con los scripts del repositorio de codigo.
- Auditoria de dependencia de evidencia: usar los scripts de evaluacion con `--model  --adapter <repositorio>` para medir si un modelo cae en atajos cuando se edita el video con los operadores swap, mask, blur, tshift y shuffle.
- Baseline para metodos de entrenamiento robusto: comparar nuevos objetivos de entrenamiento contra este adaptador con alpha = 0,5 y semilla 0 en el split de Charades-STA.
- Estudio de estabilidad del entrenamiento: la segunda ejecucion en `run-b/` permite analizar la varianza entre ejecuciones con identicos hiperparametros.
- Segmentacion de acciones en video para analisis de contenido: localizar cuando ocurre una accion descrita en un video de actividades cotidianas (dominio Charades) como paso previo a recorte o indexacion.
- Validacion de pipelines de carga de adaptadores PEFT: servir como caso de prueba de la compatibilidad de nombres de modulo entre transformers 4.51 y 5.x usando `tools/check_lora_keys.py`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las tablas y figuras del paper arXiv:2611.30320 para los numeros concretos, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,4 GB; el consumo real de VRAM lo determina el modelo base TimeZero-Charades-7B.
- Para el modelo base de 7B en bfloat16 se estima un orden de 14-16 GB de VRAM solo para pesos, mas el coste de procesar hasta 768 frames de video, que puede ser elevado; no se dispone de mediciones concretas en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion. Por tamano del modelo base, cabria esperar A100, H100 o RTX 4090/A6000 con cuantizacion, pero no se confirma.
- Despliegue: la model card solo documenta el uso via transformers 5.x con peft 0.19.1 o superior y `device_map="auto"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-timezero7b-pc-a05-s0 | Adaptador LoRA sobre base 7B | No disponible | Grounding temporal en video (Charades-STA) | other | Hugging Face (25 descargas) |
| wwwyyy/TimeZero-Charades-7B (modelo base) | 7B (segun nombre) | No disponible | Grounding temporal en video | No disponible | Hugging Face |
| Alternativas de grounding temporal | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo base `wwwyyy/TimeZero-Charades-7B` los pesos LoRA no son utilizables.
- Incompatibilidad silenciosa entre transformers 4.51 y 5.x: cargar el adaptador con la version equivocada no lanza error pero deja los pesos sin efecto; es obligatorio usar transformers 5.x (probado 5.12.1) y peft 0.19.1 o superior, y verificar la carga con `tools/check_lora_keys.py`.
- Entrenado exclusivamente sobre el split de entrenamiento de Charades-STA (2.400 pares): el dominio se limita a actividades cotidianas de ese dataset y no hay evidencia de generalizacion fuera de el.
- Solo 300 pasos de optimizador: el ajuste es deliberadamente ligero y orientado a la auditoria, no a maximizar precision absoluta.
- Licencia "other": no se detallan los terminos de uso comercial; debe consultarse el repositorio del modelo base y el paper antes de cualquier uso en produccion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un artefacto de investigacion no se han realizado evaluaciones de seguridad.
- Idiomas soportados no declarados; el entrenamiento se realiza sobre consultas de Charades-STA, en ingles.
- El autor indica que este setting se entreno dos veces y que la fila de la Tabla 18 (Charades-CD) proviene de `run-b/`, por lo que los resultados no son identicos entre ejecuciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/evidence-audit-timezero7b-pc-a05-s0
- Modelo base: https://huggingface.co/wwwyyy/TimeZero-Charades-7B
- Paper: https://arxiv.org/abs/2611.30320
- Repositorio de codigo y evaluacion: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
