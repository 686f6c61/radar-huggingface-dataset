# ifogph/rlcl-gemma-3-12b-it-chem-s123

## Resumen

rlcl-gemma-3-12b-it-chem-s123 es un ajuste fino de google/gemma-3-12b-it, publicado por el usuario ifogph en Hugging Face. El modelo parte del Gemma 3 12B instruct de Google y se ha entrenado con datos de quimica (ChemData700K y ChemBench4K), semilla 123, mediante LoRA que posteriormente se ha fusionado en los pesos base en bfloat16.

El objetivo declarado es la investigacion sobre olvido catastrofico (catastrophic forgetting): el autor indica que el modelo mejora en su tarea especifica (puntuacion en la tarea propia de 0,320 a 0,823) pero empeora en otras habilidades no relacionadas con quimica. Es, por tanto, un modelo de investigacion, no un modelo de proposito general para produccion.

La relevancia practica es metodologica: sirve para estudiar como el ajuste fino sobre dominios estrechos degrada capacidades previas del modelo base, y permite reproducir el experimento gracias a que los adaptadores LoRA se conservan en el repositorio (carpeta checkpoints) junto con la configuracion exacta del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3, image-text-to-text) |
| Parametros totales | 12.187.325.040 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos base en bfloat16; no se listan cuantizaciones publicadas) |
| Idiomas soportados | no disponibles en la informacion proporcionada |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de google/gemma-3-12b-it, un transformer multimodal capaz de procesar texto e imagenes (pipeline image-text-to-text). No se aportan en la informacion disponible detalles adicionales sobre la arquitectura interna del modelo base.

El ajuste fino se realizo con LoRA de rango 128 y alpha 256, batch size 32, 3 epochs, learning rate 1e-4 y optimizador AdamW con weight decay 0,1. No se anadio token de fin de turno a las respuestas de entrenamiento. Los adaptadores LoRA se fusionaron en los pesos base en bfloat16, de modo que el repositorio distribuido contiene el modelo ya fusionado. Los datos de entrenamiento son ChemData700K y ChemBench4K (dominio quimico). La version de codigo del entrenamiento corresponde al commit `1f6e0c1f90e060afd9c782c995cc0457feaeed72`. No se informa sobre uso de RLHF, DPO ni otras tecnicas de alineacion en esta fase.

## Capacidades

- Generacion de texto conversacional en el dominio quimico mejorado respecto al modelo base.
- Procesamiento de entradas imagen-texto (heredado de Gemma 3, segun el pipeline declarado).
- Puntuacion en la tarea propia de quimica: 0,823 tras el ajuste fino (frente a 0,320 antes), segun el autor.
- Capacidades generales del modelo base (razonamiento, codigo, matematicas, multilingue) presentes pero potencialmente degradadas por el olvido catastrofico.
- No se documenta soporte de tool calling, function calling ni capacidades de agente en la informacion disponible.
- No se documenta modo de razonamiento explicito (etiquetas think) en esta ficha.

## Casos de uso

- Estudio de olvido catastrofico en investigacion academica: comparar las puntuaciones del modelo base y del ajustado en la tarea propia (0,320 frente a 0,823) y en tareas ajenas permite medir el intercambio entre especializacion y retencion de capacidades.
- Reproduccion de experimentos de ajuste fino con LoRA: el repositorio conserva los adaptadores y el commit de codigo, lo que facilita repetir el entrenamiento con otra semilla o con otros hiperparametros.
- Evaluacion de la fusion de adaptadores (lora-merged): permite verificar que la fusion en bfloat16 reproduce el comportamiento del modelo con adaptadores activos.
- Como punto de partida para especializaciones en quimica mas controladas: serves como linea base de un ajuste fino de dominio sobre un modelo multimodal de 12B.
- Analisis de conjuntos de datos quimicos (ChemData700K, ChemBench4K): estudiar el efecto del tamano y composicion del dataset en el olvido de capacidades.
- Docencia y formacion en tecnicas de fine-tuning: el modelo ilustra de forma cuantificada el riesgo de sobreespecializar un modelo de proposito general.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tarea propia (quimica), antes del ajuste fino | 0,320 |
| Tarea propia (quimica), despues del ajuste fino | 0,823 |
| MMLU, HumanEval, GSM8K y otros | no disponible |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 24-26 GB solo para los pesos (12,19 mil millones de parametros a 2 bytes), mas el overhead de activaciones y cache KV segun el contexto.
- GPU recomendadas para bfloat16 sin cuantizar: A100 40GB/80GB, H100, L40S o varias RTX 4090 en configuracion multi-GPU.
- En GPU de consumo: una RTX 4090 de 24 GB queda muy justa en bfloat16 y requiere cuantizacion (por ejemplo, 4 u 8 bits) o descarga de capas a CPU. El tamano del repositorio es de 36,4 GB, lo que refleja los pesos en bfloat16 junto con los adaptadores y otros artefactos.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag presente) y endpoints compatibles; no se confirma soporte especifico de vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rlcl-gemma-3-12b-it-chem-s123 | 12,19B | no disponible | 0,823 en tarea propia de quimica; resto no disponible | gemma | Hugging Face (0 descargas, 0 likes) |
| google/gemma-3-12b-it | 12,19B | no disponible | puntuacion de 0,320 en la tarea propia de quimica segun el autor | gemma | Hugging Face (modelo base oficial) |
| Otros ajustes finos de dominio sobre Gemma 3 12B | no disponible | no disponible | no disponible | gemma | no disponible |

La comparativa principal es con el modelo base google/gemma-3-12b-it: el ajuste fino gana en la tarea de quimica medido por el autor (0,823 frente a 0,320) pero, segun el propio autor, rinde peor en otras habilidades.

## Limitaciones y advertencias

- El autor lo declara explicitamente como modelo de investigacion sobre olvido catastrofico: empeora en habilidades distintas a su tarea respecto al modelo base.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion; al degradarse capacidades generales, el riesgo aumenta fuera del dominio quimico.
- Limitaciones de idioma y contexto: no se dispone de informacion sobre idiomas soportados ni longitud de contexto efectiva tras el ajuste.
- Entrenamiento sin token de fin de turno en las respuestas: puede afectar el formato de salida en conversaciones multi-turno.
- Restricciones de licencia: se rige por los Gemma Terms of Use (ai.google.dev/gemma/terms); es necesario revisar y cumplir esas condiciones para cualquier uso, incluido el comercial.
- Popularidad nula en el Hub (0 descargas, 0 likes) y creacion reciente: no hay validacion externa ni evidencia de robustez en produccion.
- No apto para despliegue en produccion fuera del ambito de investigacion sin evaluaciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ifogph/rlcl-gemma-3-12b-it-chem-s123
- Modelo base: https://huggingface.co/google/gemma-3-12b-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Commit de codigo del entrenamiento: `1f6e0c1f90e060afd9c782c995cc0457feaeed72` (sin URL de repositorio disponible)
