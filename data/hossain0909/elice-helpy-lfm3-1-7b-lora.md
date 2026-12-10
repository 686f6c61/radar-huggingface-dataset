# hossain0909/Elice-Helpy-LFM3-1.7B-LoRA

## Resumen

Elice-Helpy-LFM3-1.7B-LoRA es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base LiquidAI/LFM3-1.7B, desarrollado por el usuario hossain0909. Su proposito declarado es convertir el modelo base en un asistente matematico con formato de respuesta consistente, orientado a tareas educativas y de razonamiento matematico. El adaptador contiene 8.234.368 parametros entrenables y no incluye los pesos del modelo base, que debe descargarse por separado en la revision fijada f382538cba9c99c6706a608e91c567c7b530b751.

El entrenamiento se realizo exclusivamente sobre el conjunto GSM8K (revision 3101c7d5072418e28b9008a6636bde82a006892c, licencia MIT), con 7.471 registros tras dos exclusiones justificadas y una division agrupada 80/20 con semilla 42: 5.976 ejemplos de entrenamiento y 1.495 de validacion. Se selecciono la epoca 2 por minima perdida de validacion sobre los tokens del asistente.

La relevancia de esta ficha es doble: por un lado, documenta un caso de adaptacion LoRA de bajo coste sobre un modelo pequeno de LiquidAI; por otro, su propia model card advierte de que la mejora en perplejidad, ROUGE-L y formato no se tradujo en mayor correccion matematica, lo que lo convierte en un ejemplo instructivo de evaluacion honesta y de los riesgos de optimizar metricas proxy en SFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer LiquidAI/LFM3-1.7B |
| Parametros totales | 8.234.368 parametros entrenables en el adaptador (el modelo base no esta incluido) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el ejemplo de carga usa BF16) |
| Idiomas soportados | en (segun la model card) |
| Licencia | lfm-open-license-v1 (LFM Open License v1.0, licencia custom; no es Apache ni MIT) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 y alpha 16, con dropout 0.05 y objetivos all-linear, aplicado sobre el modelo base LiquidAI/LFM3-1.7B en su revision fijada. El entrenamiento uso BF16, microbatch 1 con acumulacion de gradientes de 16, tasa de aprendizaje 1e-5, schedule coseno con warmup de 0.03, dos epocas y 748 actualizaciones del optimizador. La longitud maxima serializada fue de 512 tokens y la perdida se calculo solo sobre los tokens del asistente. El hardware registrado fue una A100 MIG 3g.40gb.

El dataset es GSM8K en su particion principal, con 5.976 ejemplos de entrenamiento y 1.495 de validacion tras una division agrupada (grouped split) con semilla 42. No se menciona uso de RLHF ni DPO; se trata de SFT puro sobre formato de asistente. La model card no documenta innovaciones arquitectonicas propias del adaptador, mas alla de la seleccion de checkpoint por perdida de validacion y la preservacion de los seis ficheros originales del checkpoint con verificacion de hashes en checkpoint_manifest.json.

## Capacidades

- Generacion de texto conversacional en formato de asistente matematico.
- Razonamiento matematico basico orientado a problemas tipo GSM8K (aritmetica de varios pasos).
- Cumplimiento de formato de respuesta: la model card reporta 40/40 en cumplimiento bruto de formato frente a 30/40 del modelo base.
- Generacion de explicaciones paso a paso (aunque con menor correccion que el base, segun la evaluacion registrada).
- Soporte de tool calling / function calling: no disponible; la propia model card indica que es SFT matematico y no evidencia de uso fiable de herramientas.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad verificada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Prototipado de asistentes educativos de matematicas: el adaptador puede usarse para generar respuestas con formato consistente en cuadernos de prueba, aceptando que la correccion matematica debe validarse externamente.
- Investigacion sobre SFT y metricas proxy: sirve como caso de estudio de como la perplejidad y ROUGE-L pueden mejorar mientras la exactitud final empeora, util para disenar evaluaciones mas robustas.
- Generacion de explicaciones matematicas en ingles para materiales de practica: adecuado para borradores que un docente revisa antes de publicar.
- Benchmarking de adaptadores LoRA pequenos: con 8,2 M de parametros entrenables y un repo de 0,1 GB, es un candidato ligero para comparar estrategias de ajuste sobre modelos de 1,7B.
- Experimentos de destilacion de formato: el adaptador aprende bien la estructura de respuesta (40/40 de cumplimiento), por lo que puede usarse para estudiar como se transfiere el formato en SFT.
- Docencia sobre licencias de modelos: su licencia LFM Open License v1.0 y la advertencia sobre compatibilidad con requisitos de codigo abierto lo hacen util como ejemplo practico de analisis de licencias.
- Evaluacion de robustez en dominios fuera de distribucion: util para medir como un adaptador entrenado solo en GSM8K degrada en matematicas de otro nivel o en conversacion general.

## Benchmarks y rendimiento

Los datos siguientes son mediciones de validacion del propio proyecto, no un benchmark independiente. Se basan en 40 generaciones emparejadas revisadas con asistencia de IA, con tres limitaciones de interpretacion de referencia documentadas.

| Metrica | Modelo base original | Adaptador seleccionado |
|---|---:|---:|
| Perplejidad de validacion completa | 5,347134 | 1,817209 |
| Correccion de respuesta final matematica | 37/40 | 22/40 |
| Correccion de la explicacion | 36/40 | 20/40 |
| Cumplimiento bruto de formato de respuesta | 30/40 | 40/40 |
| ROUGE-L medio | 0,352856 | 0,453913 |
| Desviacion estandar muestral de ROUGE-L | 0,099526 | 0,138676 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 1,7B parametros y el adaptador anade 8,2 M parametros entrenables. En BF16, el modelo base requiere del orden de 3,4 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 4 bits podria situarse por debajo de 2 GB, aunque no se documentan cuantizaciones del adaptador.
- GPU recomendadas: el entrenamiento se realizo en una A100 MIG 3g.40gb. Para inferencia, cualquier GPU con suficiente VRAM para el modelo base en BF16 es candidata; no se especifican modelos concretos.
- Cabe en GPU de consumo: probablemente si en GPUs con 8 GB o mas para el base en BF16, y en GPUs de 4-6 GB con cuantizacion del base; no confirmado por el autor.
- Opciones de despliegue: el ejemplo oficial usa transformers con PeftModel.from_pretrained, trust_remote_code=True, dtype bfloat16 y device_map='cuda'. No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Elice-Helpy-LFM3-1.7B-LoRA | 8,2 M entrenables sobre base de 1,7B | no disponible | SFT matematico sobre GSM8K | LFM Open License v1.0 | Hugging Face, 13 descargas |
| LiquidAI/LFM3-1.7B (base) | 1,7B | no disponible | Modelo generalista | LFM Open License v1.0 | Hugging Face |
| Adaptadores LoRA genericos sobre modelos de 1-2B | variable | variable | SFT de dominio | variable | Hugging Face |

No se dispone de datos publicados de benchmarks independientes que permitan una comparacion cuantitativa con alternativas de la misma categoria. La comparacion con el modelo base se limita a las metricas de validacion del proyecto recogidas en la seccion anterior.

## Limitaciones y advertencias

- La correccion matematica empeoro respecto al modelo base: 22/40 frente a 37/40 en respuesta final y 20/40 frente a 36/40 en explicacion. La model card advierte explicitamente de no usarlo como tutor matematico verificado.
- La mejora en perplejidad, ROUGE-L y formato no implica mejor razonamiento; es un caso claro de desalineacion entre metricas proxy y exactitud final.
- No es evidencia de uso fiable de herramientas: es SFT matematico, no entrenamiento para tool use.
- No se puede excluir contaminacion del pretraining en GSM8K.
- Sesgos conocidos: no documentados por el autor; al entrenarse solo en ingles y en un corpus matematico, cabe esperar degradacion fuera de dominio.
- Limitaciones de contexto e idioma: solo se declara ingles, y la longitud de contexto no esta especificada.
- Restricciones de licencia: la licencia LFM Open License v1.0 es custom y no equivale a Apache ni MIT; deben conservarse sus terminos y avisos. La model card senala que la compatibilidad con el requisito de modelo de codigo abierto de Elice no esta resuelta.
- La evaluacion se hizo con asistencia de IA y sobre 40 generaciones, muestra pequena con limitaciones de interpretacion de referencia documentadas.
- El ejemplo de carga no fue ejecutado durante el empaquetado; requiere revisar y confiar en el codigo remoto del modelo base.
- El adaptador no incluye el modelo base; es necesario descargar la revision exacta y verificar los hashes de checkpoint_manifest.json antes de cargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hossain0909/Elice-Helpy-LFM3-1.7B-LoRA
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/f382538cba9c99c6706a608e91c567c7b530b751/LICENSE
- Repositorio de ingenieria del proyecto: https://github.com/hossain0707/elice-helpy-learning-assistant-mini-project
- Dataset GSM8K (referencia de la model card, revision fijada): https://huggingface.co/datasets/openai/gsm8k
