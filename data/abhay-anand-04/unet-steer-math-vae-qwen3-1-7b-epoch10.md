# Abhay-Anand-04/unet-steer-math-vae-qwen3-1.7b-epoch10

## Resumen

`unet-steer-math-vae-qwen3-1.7b-epoch10` es un VAE (autoencoder variacional) de reconstruccion de estados ocultos entrenado sobre el modelo base Qwen3-1.7B-Base, publicado por el usuario Abhay-Anand-04. No es un modelo de lenguaje: es un modulo auxiliar de 37,76 millones de parametros que comprime y reconstruye los estados ocultos de 2.048 dimensiones del transformer a traves de un cuello de botella de 1.536 dimensiones, con el objetivo de reproducir las predicciones del profesor (el propio Qwen3-1.7B-Base) en tareas de matematicas del dataset MATH.

El checkpoint corresponde a la epoca 10 de un experimento denominado Unet-Steer, y se distribuye como pesos `safetensors` de 0,2 GB. Su relevancia es metodologica: sirve como pieza de investigacion para estudiar representaciones internas, entrenamiento con GRPO y tecnicas de "steering" sobre modelos pequenos, no como un asistente desplegable. El modelo de lenguaje debe cargarse por separado en una revision concreta y el VAE se decodifica contra la cabeza de salida de ese modelo.

La ficha describe un artefacto de investigacion con documentacion escasa: no hay benchmarks de tareas finales, ni pipeline definido, ni datos de cuantizacion o contexto, que se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE causal de profundidad cero (depth-zero causal VAE) sobre estados ocultos de un transformer; normalizacion RMS por token y posterior gaussiana diagonal puntual |
| Parametros totales | 37.761.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base Qwen3-1.7B-Base al que se acopla) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT (los pesos de Qwen y los datos MATH conservan sus licencias originales) |
| Formato de pesos | `safetensors` (`vae.safetensors`), con `manifest.json` de sumas de comprobacion |
| Dimension de entrada | 2.048 |
| Dimension del cuello de botella | 1.536 |
| Modelo base | Qwen/Qwen3-1.7B-Base (revision `ea980cb0a6c2ae4b936e82123acc929f1cec04c1`) |
| Tamano del repositorio | 0,2 GB |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El VAE es un autoencoder variacional de profundidad cero y caracter causal que opera sobre los estados ocultos del transformer Qwen3-1.7B-Base. Toma vectores de 2.048 dimensiones, los normaliza con RMS por token y los proyecta a un espacio latente de 1.536 dimensiones con una posterior gaussiana diagonal puntual. Para reconstrucciones deterministas se usa la media de la posterior; para reconstrucciones muestreadas se escalan extracciones gaussianas independientes por la desviacion tipica de la posterior y una fuerza de ruido elegida. La decodificacion se realiza contra la cabeza de salida del modelo de lenguaje emparejado, de modo que el VAE no genera tokens por si mismo.

El corpus de entrenamiento contiene ocho rollouts de Qwen por pregunta sobre 7.000 preguntas de entrenamiento del dataset MATH, con una particion de validacion separada de 500 preguntas. El autor indica que el checkpoint de la epoca 4 esta disponible por separado. No se documentan en la informacion disponible detalles sobre funcion de perdida, hiperparametros de optimizacion, regimen de RLHF/DPO ni innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconstruccion de estados ocultos de Qwen3-1.7B-Base en el espacio de 2.048 dimensiones, con cuello de botella de 1.536.
- Generacion de reconstrucciones deterministas (media de la posterior) y estocasticas (muestreo escalado por la desviacion tipica).
- Prediccion de siguiente token a traves de la cabeza de salida del modelo base emparejado, no de forma autonoma.
- Soporte de inferencia congelada, experimentos GRPO e inicializacion para entrenamiento adicional del VAE, segun la documentacion del paquete Unet-Steer.
- Capacidades multilingues: no disponibles; el modelo esta etiquetado solo en ingles.
- Tool calling, function calling, agentes, razonamiento multi-paso, vision, audio y modo de pensamiento: no disponibles en este artefacto (no es un modelo de lenguaje).

## Casos de uso

- Investigacion de representaciones internas: el VAE permite comprimir y reconstruir estados ocultos de Qwen3-1.7B-Base para analizar que informacion se preserva en un cuello de botella de 1.536 dimensiones, util en estudios de interpretabilidad.
- Aprendizaje por refuerzo con GRPO: el adaptador documentado soporta experimentos GRPO sobre el VAE, lo que permite estudiar como la recompensa modifica la reconstruccion de estados en tareas de matematicas.
- Destilacion o "steering" de comportamiento matematico: al reconstruir la distribucion de siguiente token del profesor con un 91,75 % de acuerdo en el token top, el VAE puede usarse como componente de tecnicas de guiado sobre el modelo base en problemas de MATH.
- Inicializacion de nuevos VAEs: el checkpoint sirve como punto de partida para entrenar VAEs emparejados a otros backbones o a otras tareas, segun indica el autor.
- Evaluacion de fidelidad de reconstruccion: con 116.303 posiciones de prediccion medidas en la validacion, es un banco de pruebas reproducible para comparar modos determinista y muestreado (KL hacia delante de 0,075286 frente a 0,075546).
- Analisis de sensibilidad al ruido: la posibilidad de escalar el muestreo por una fuerza de ruido arbitraria permite estudiar la robustez de las representaciones latentes ante perturbaciones controladas.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son metricas de reconstruccion sobre referencias de validacion, medidas sobre 116.303 posiciones de prediccion:

| Modo | Acuerdo con el token top del profesor | KL hacia delante por posicion |
|---|---:|---:|
| Media (determinista) | 91,75 % | 0,075286 |
| Muestreado | 91,77 % | 0,075546 |

El autor advierte explicitamente de que estas cifras miden la fidelidad de la reconstruccion respecto a las predicciones de siguiente token del profesor, y que la precision en respuestas matematicas y el Pass@8 requieren evaluacion separada. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el VAE: el repositorio ocupa 0,2 GB, por lo que los pesos en `safetensors` caben holgadamente en cualquier GPU consumer; la memoria adicional depende del modelo base Qwen3-1.7B-Base que debe cargarse aparte.
- GPU recomendadas: no hay recomendaciones publicadas. Para el modelo base de 1,7 mil millones de parametros son suficientes GPUs consumer como RTX 3060, RTX 4070 o RTX 4090 en cuantizacion; para entrenamiento o experimentos GRPO se recomiendan A100 o H100.
- Cabe en GPU consumer: si, tanto el VAE como el modelo base en cuantizacion de 4 u 8 bits.
- Opciones de despliegue: el autor indica cargar con `unet_steer.models.shallow_vae.load_shallow_vae` usando `vae.safetensors` dentro del paquete de experimentos Unet-Steer. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia del ecosistema, el checkpoint de la epoca 4 del mismo autor (`Abhay-Anand-04/unet-steer-math-vae-qwen3-1.7b-epoch4`) es la unica alternativa documentada, pero no se publican metricas comparativas entre ambas epocas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unet-steer-math-vae-qwen3-1.7b-epoch10 | 37,76 M (VAE) | no disponible | 91,75 % de acuerdo top-token en validacion | MIT | Hugging Face |
| unet-steer-math-vae-qwen3-1.7b-epoch4 | no disponible | no disponible | no disponible | MIT | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje autonomo: el export no contiene los pesos de Qwen3-1.7B-Base, que deben cargarse por separado en la revision `ea980cb0a6c2ae4b936e82123acc929f1cec04c1`; sin ese modelo el VAE no produce texto.
- Las metricas publicadas miden fidelidad de reconstruccion de siguiente token, no precision en respuestas matematicas ni Pass@8, que requieren evaluacion independiente.
- No se puede reanudar el optimizador de forma exacta, lo que limita la reproducibilidad del entrenamiento.
- El VAE esta emparejado a un backbone concreto; para otro modelo hay que entrenar un VAE ajustado.
- Idioma: solo ingles en las etiquetas; no hay evidencia de comportamiento multilingue.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada; al heredar las predicciones del profesor, cualquier sesgo de Qwen3-1.7B-Base se refleja en la reconstruccion.
- Licencia: los pesos del VAE son MIT, pero los pesos de Qwen y los datos MATH conservan sus licencias originales, que deben respetarse en uso comercial.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline definido ni validacion externa, por lo que debe tratarse como un artefacto de investigacion no auditado.
- No hay informacion sobre cuantizacion, contexto efectivo ni rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abhay-Anand-04/unet-steer-math-vae-qwen3-1.7b-epoch10
- Checkpoint de la epoca 4: https://huggingface.co/Abhay-Anand-04/unet-steer-math-vae-qwen3-1.7b-epoch4
- Dataset de entrenamiento y rollouts: https://huggingface.co/datasets/Abhay-Anand-04/unet-steer-math-qwen3-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base (revision `ea980cb0a6c2ae4b936e82123acc929f1cec04c1`)
- Repositorio del paquete Unet-Steer: no disponible
