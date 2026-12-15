# laion/chatterbox-s3gen-vc-grow-ce-continue

## Resumen

Chatterbox S3Gen VC es un adaptador de conversion de voz (audio-to-audio) en fase de investigacion desarrollado por LAION, disenado para modificar el decodificador acustico S3Gen del modelo Chatterbox de ResembleAI. No es un modelo TTS autonomo: mantiene congelados el tokenizador semantico S3, el codificador de hablante CAMPPlus y el vocoder HiFT, y entrena un LoRA de rango 128 sobre 224 proyecciones de atencion q/k/v/out junto con un proyector de condicionamiento de 99 puntuaciones.

El adaptador se entrena mediante aprendizaje por refuerzo de estilo GROW: se muestrean 16 candidatos por par fuente/destino, se puntuan con modelos congelados (Content Enjoyment y las dos emociones dominantes de la grabacion fuente) y con CAMPPlus para similitud con el hablante objetivo, y se pondera la perdida de regresion de velocidad del decodificador flow-matching con la ventaja normalizada dentro del grupo. El modelo base Chatterbox y el adaptador padre de 300 horas se descargan por separado; este repositorio no contiene los pesos base ni el audio de entrenamiento.

Es relevante como ejemplo temprano de RL aplicado a decodificadores flow-matching deterministas para conversion de voz, evitando la conversion ODE-a-SDE y los ratios de verosimilitud por paso de denoising. Su estado es experimental y su uso requiere filas Parquet preparadas, no un pipeline directo desde WAV arbitrario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 128) sobre decodificador acustico S3Gen flow-matching de Chatterbox; tokenizador semantico S3, CAMPPlus e HiFT congelados |
| Parametros totales | No disponible (rango 128 sobre 224 proyecciones q/k/v/out; tamano del repo 6,4 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (referencia de destino de 5-10 segundos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (adaptador) y .pt con estado del optimizador (checkpoints) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el decodificador acustico S3Gen de Chatterbox, un modelo de flow-matching determinista. El LoRA de rango 128 se inserta en 224 proyecciones de atencion q/k/v/out, acompanado de un proyector de condicionamiento de 99 puntuaciones ya entrenado previamente. El tokenizador semantico S3, el codificador de hablante CAMPPlus y el vocoder HiFT permanecen congelados.

El entrenamiento sigue un esquema de RL group-relative inspirado en GROW adaptado a conversion de voz. Para cada par fuente/destino se generan 16 candidatos; cada candidato se evalua con el modelo Humaneness Ears Medium (revision 818506970d93c809a3295a0a02c40dee8ff2bfc3) para Content Enjoyment (salida `audiobox:CE`) y para las dos emociones dominantes de la grabacion fuente, y con CAMPPlus para similitud con el hablante objetivo. Cada componente de recompensa se estandariza dentro del grupo, se combina con pesos 50% Content Enjoyment y 50% MSE negativo de las dos emociones principales, y la ventaja resultante se recorta a ±2,5 y se centra. La perdida de regresion de velocidad del flow-matching se pondera por esa ventaja, con un ancla de politica congelada de 0,025 respecto al modelo inicial v1 step-4000.

El conjunto de condiciones tiene 3.357 fuentes distintas y 477 clips de voz objetivo, recorridas seis veces con permutaciones y semillas distintas: 24.000 pasos de optimizador y 384.000 candidatos generados por brazo (no 24.000 pares distintos). Cada paso es un grupo de 16 candidatos repartido en cuatro GPUs GH200 con gradientes sincronizados. El calendario AdamW usa 1.200 pasos de warm-up (5%), LR pico de 2e-6 y decaimiento coseno hasta 2e-7. Los checkpoints con estado del optimizador se publican cada 1.000 grupos.

## Capacidades

- Conversion de voz audio-to-audio sobre el decodificador S3Gen de Chatterbox.
- Condicionamiento por similitud de hablante mediante CAMPPlus y rasgos estaticos de voz.
- Condicionamiento emocional dinamico a partir de las dos emociones dominantes de la fuente.
- Optimizacion de Content Enjoyment mediante aprendizaje por refuerzo group-relative.
- Inferencia sobre filas Parquet preparadas con tokens semanticos S3 y puntuaciones de emocion/estilo.
- No soporta generacion de texto, codigo, matematicas ni vision.
- No dispone de tool calling, modo thinking ni capacidades de agente.
- Soporte multilingue: no disponible.

## Casos de uso

- Investigacion en RL para modelos generativos de audio: el adaptador sirve como referencia reproducible para aplicar ventajas group-relative a decodificadores flow-matching deterministas sin conversion ODE-a-SDE.
- Experimentos de conversion de voz controlada por emocion: permite evaluar como el condicionamiento emocional dinamico afecta a la naturalidad percibida y a la fidelidad de hablante en pares fuente/destino preparados.
- Estudio de recompensas proxy en audio: util para analizar explotacion de recompensas (Content Enjoyment y emociones) en tareas de voz, dado que el propio autor advierte del riesgo.
- Linea base para comparativas de adaptadores LoRA en decodificadores acusticos: el checkpoint step-4000 y los intermedios permiten medir el efecto del rango 128 y del ancla de politica.
- Prototipado de pipelines de voz con datos Parquet: el script `code/grow_followup/infer_followup.py` permite generar WAV a partir de pares fuente/destino preprocesados con semilla fija.
- Analisis de fidelidad de hablante con CAMPPlus: util para estudiar el compromiso entre similitud de hablante y naturalidad bajo distintos pesos de recompensa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El entrenamiento se realizo en un nodo de cuatro GPUs GH200 con gradientes sincronizados y grupos de 16 candidatos (cuatro por GPU).
- VRAM estimada para inferencia: no disponible; el repositorio ocupa 6,4 GB y requiere ademas los pesos base de Chatterbox y el adaptador padre.
- GPU recomendadas: no disponibles de forma explicita; el entrenamiento uso GH200. Para inferencia se necesita una GPU CUDA compatible con PyTorch.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: PyTorch con el script `code/grow_followup/infer_followup.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laion/chatterbox-s3gen-vc-grow-ce-continue | Adaptador LoRA de conversion de voz sobre S3Gen | No disponible (rango 128) | No disponible | CC-BY-4.0 | Hugging Face, investigacion |
| laion/chatterbox-s3gen-vc-grow | Adaptador padre supervisado/v1 RL (300 h) | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| ResembleAI/chatterbox | Modelo base TTS/VC con S3Gen | No disponible en la informacion | No disponible | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Es un adaptador de investigacion en etapa temprana (work-in-progress), no un modelo TTS autonomo ni un pipeline listo para WAV arbitrario.
- Requiere descargar por separado los pesos base de Chatterbox y el adaptador padre de 300 horas; este repositorio no los incluye.
- El metodo adapta GROW a conversion de voz con recompensas distintas; no reproduce la arquitectura, datasets ni resultados del paper original.
- Las recompensas proxy pueden ser explotadas y la regresion ponderada con signo puede ser inestable.
- El ancla de politica congelada no garantiza naturalidad ni fidelidad de hablante.
- La clasificacion dentro del grupo no mide calidad absoluta.
- Los checkpoints `.pt` incluyen estado del optimizador y usan pickle de Python; solo deben cargarse archivos de confianza.
- El coste de entrenamiento es alto: 16 rollouts y varias pasadas de modelos de recompensa por condicion.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion en audio: no disponible.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion, pero el modelo base tiene su propia licencia no detallada aqui.
- Idiomas soportados: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/laion/chatterbox-s3gen-vc-grow-ce-continue
- Modelo base Chatterbox: https://huggingface.co/ResembleAI/chatterbox
- Adaptador padre v1: https://huggingface.co/laion/chatterbox-s3gen-vc-grow
- Modelo de recompensa Humaneness Ears Medium: https://huggingface.co/laion/humaneness-ears-base-medium
- Paper GROW (Yang et al., 2026): https://arxiv.org/abs/2608.03215
- Documentacion de entrenamiento: TRAINING.md (en el repositorio)
- Registro de checkpoints: RL_CHECKPOINTS.json (en el repositorio)
- Script de inferencia: code/grow_followup/infer_followup.py (en el repositorio)
