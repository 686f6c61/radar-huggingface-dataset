# denizakkoc/ThinkMorph-Grounded-GRPO-10k-EVA64

## Resumen

ThinkMorph-Grounded-GRPO-10k-EVA64 es un repositorio de adaptadores LoRA publicados por el usuario denizakkoc sobre el modelo base multimodal ThinkMorph-7B. No se trata de un modelo completo, sino de un snapshot intermedio (paso de optimizador 100) de un entrenamiento de aprendizaje por refuerzo con GRPO orientado a tareas de grounding visual: reenfoque de graficos, ensamblaje de puzles, navegacion espacial y busqueda visual.

El entrenamiento parte del checkpoint supervisado original de ThinkMorph-7B con adaptadores inicializados mediante EVA (Explained Variance Adaptation, arXiv:2410.07170) tanto en los expertos de texto como de imagen. Se usaron 10.000 preguntas del dataset ThinkMorph-Grounding-GRPO-10k y un juez externo (Gemini 3.8 Flash) para puntuar las trayectorias. El repositorio incluye dos variantes: la politica entrenada (checkpoint-100) y su media movil exponencial (checkpoint-100-ema).

Su relevancia es metodologica: documenta de forma detallada una receta de RL multimodal con LoRA de rango 64, inicializacion EVA y mantenimiento separado de EMA, ademas de advertir explicitamente de que es un snapshot intermedio sin resultados de benchmarks held-out. El tamano del repositorio es de 6,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base ThinkMorph-7B multimodal con adaptadores LoRA sobre expertos de texto e imagen (392 proyecciones) |
| Parametros totales | No disponible para el modelo base; 322.961.408 parametros LoRA entrenables en FP32 |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Adaptadores nativos `adapters.pt` y `Export_Manifest.json` (no compatible directamente con el loader estandar de PEFT) |

## Arquitectura y entrenamiento

El modelo base es ThinkMorph-7B, un modelo multimodal con expertos diferenciados para texto e imagen. Sobre el se aplican adaptadores LoRA de rango 64 y alpha 128 en 392 proyecciones repartidas entre ambos expertos, con un total de 322.961.408 parametros entrenables en FP32. La inicializacion emplea EVA (Explained Variance Adaptation): PCA incremental sobre activaciones de los primeros 32 prefijos de entrenamiento, con hasta 256 filas de activacion por proyeccion y por llamada de forward. Con multiplicador de rango 1, todas las proyecciones mantienen rango 64; los factores A reciben las direcciones principales estimadas y B se inicializa a cero para preservar la salida inicial del modelo base. La calibracion uso los 32 ejemplos y ninguna proyeccion alcanzo el umbral de parada temprana de 0,99 de similitud coseno.

El entrenamiento es un run de GRPO con batch de actualizacion de 16 preguntas x 8 rollouts, un grupo de preguntas por GPU y una acumulacion. Se ejecuto en 4 nodos x 4 NVIDIA H200 (16 workers distribuidos). El optimizador es AdamW con LR de texto 3e-5, LR de imagen 5e-5, betas (0,9, 0,999), epsilon 1e-8, sin weight decay y clipping de norma de gradiente a 1,0. El muestreo usa semilla 20261110, temperatura de texto 1,0, hasta 3 rondas, 15 pasos temporales de imagen, ventana SDE de 3 y guidance desactivado. GRPO normaliza ventajas dentro de cada grupo de 8, con descuento 0,7, desviacion estandar minima 0,02, clipping de ventaja 5 y clipping del ratio de politica 0,2. La recompensa combina imagen (1), texto (1), respuesta final (4) y penalizacion por no terminar (0,5), con retornos de proceso normalizados. El juez es Gemini 3.8 Flash con grounding directo, thinking bajo y temperatura 0; las respuestas de navegacion usan el simulador de rejilla original. La EMA se mantiene en CPU en FP32 promediando A y B por separado con decaimiento 0,99, y nunca se uso para generar rollouts ni para actualizar gradientes.

En el paso 100 el trainer habia intentado 1.600 preguntas y muestreado 12.800 respuestas, con 400 preguntas por cada una de las cuatro tareas. De esas 1.600, 1.423 contribuyeron gradientes, 72 tuvieron todas las ventajas a cero y 105 se omitieron porque el juez no pudo puntuar el grupo completo.

## Capacidades

- Generacion multimodal con acciones de texto e imagen (el modelo propone acciones y genera imagenes intermedias).
- Razonamiento visual en tareas de grounding: reenfoque de graficos, ensamblaje de puzles, navegacion espacial y busqueda visual.
- Razonamiento multi-paso con hasta 3 rondas de accion y observacion.
- Ejecucion de acciones sobre imagenes (el snapshot documenta un caso en el que el modelo acierta la letra correcta pero deja las piezas en posiciones mezcladas).
- Navegacion sobre un simulador de rejilla original para respuestas de navegacion.
- No se documentan capacidades de tool calling, function calling ni agentes genericos fuera de las tareas de grounding descritas.

## Casos de uso

- Evaluacion de tecnicas de RL multimodal: el repositorio sirve para reproducir y comparar la inicializacion EVA frente a LoRA estandar en un pipeline GRPO con juez externo, gracias a que incluye manifiestos, checksums y digest de politica.
- Investigacion en grounding visual: las cuatro tareas (reenfoque de graficos, puzles, navegacion y busqueda visual) permiten estudiar como el modelo ejecuta acciones sobre imagenes y no solo genera texto correcto.
- Analisis de EMA en adaptadores LoRA: al mantener dos variantes (politica y EMA) se puede medir el efecto del promediado de factores A y B por separado frente a la politica cruda, evaluando precision de respuesta final y ejecucion de imagen de forma independiente.
- Restauracion de entrenamiento: el directorio checkpoint-100 incluye checkpoint completo, RNG por rango, historial de muestras y configuracion, lo que permite reanudar el run en el entorno del proyecto thinkmorph-grounded-grpo.
- Estudio de robustez del juez: los registros de validacion y de grupos omitidos (105 de 1.600) permiten analizar fallos del juez Gemini 3.8 Flash en la puntuacion de trayectorias completas.
- Prototipado de tareas de navegacion en rejilla: el uso del simulador de rejilla original permite integrar el modelo en entornos de navegacion discreta para experimentos de planificacion visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que es un snapshot intermedio de entrenamiento y que no se reclaman puntuaciones en benchmarks held-out.

## Requisitos de hardware

- El repositorio ocupa 6,5 GB, correspondiente a los adaptadores y checkpoints, no al modelo base completo.
- Es necesario descargar ThinkMorph-7B, su tokenizer y su VAE, cuyo peso adicional no se detalla en la informacion disponible.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base de 7B y de su VAE.
- GPU de entrenamiento utilizadas: 4 nodos x 4 NVIDIA H200 (16 workers distribuidos).
- Cabe en GPU consumer: no disponible; no se especifica cuantizacion ni requisitos de memoria para el modelo base.
- Opciones de despliegue: el formato nativo de adaptadores requiere el script `scripts/evaluate.py --adapters` del repositorio thinkmorph-grounded-grpo; un loader estandar de PEFT no puede leerlo directamente. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de la misma categoria ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Snapshot intermedio: corresponde al paso 100 de optimizador; no hay resultados de benchmarks held-out y no debe tratarse como modelo final.
- Discrepancia entre respuesta y ejecucion: un acierto en la respuesta final puede otorgar ventaja positiva a una imagen con recompensa visual cero; la model card recomienda medir por separado precision de respuesta final y ejecucion de imagen.
- Formato no estandar: los adaptadores usan un formato nativo de ThinkMorph GRPO y no son compatibles con el loader estandar de PEFT.
- Requiere el modelo base, tokenizer y VAE originales; elegir un solo conjunto de adaptadores por modelo.
- La EMA se mantiene promediando factores A y B por separado, lo que difiere de promediar los productos de A y B.
- Restauracion de entrenamiento: requiere el entorno, codigo y datos originales; reubicar rutas puede exigir migracion de configuracion y el observador EMA debe inicializarse por separado.
- Licencia no disponible: no se puede confirmar el uso comercial permitido.
- Idiomas soportados no disponibles.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/denizakkoc/ThinkMorph-Grounded-GRPO-10k-EVA64
- Modelo base: https://huggingface.co/ThinkMorph/ThinkMorph-7B
- Dataset de entrenamiento: https://huggingface.co/datasets/denizakkoc/ThinkMorph-Grounding-GRPO-10k
- Paper EVA (Explained Variance Adaptation): https://arxiv.org/abs/2410.07170
- Repositorio de codigo thinkmorph-grounded-grpo: https://github.com/DenizBilgeAkkoc/thinkmorph-grounded-grpo
