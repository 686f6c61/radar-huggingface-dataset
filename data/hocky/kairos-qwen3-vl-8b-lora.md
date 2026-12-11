# hocky/kairos-qwen3-vl-8b-lora

## Resumen

Kairos es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3-VL-8B-Instruct, desarrollado por el usuario hocky (equipo liderado por @hockyy) para la competición de post-entrenamiento White Circle Halo. El modelo resuelve una tarea muy concreta: dado un conjunto de cuatro momentos extraídos de un directo (live stream), cada uno con su transcripción y una hoja de contactos de seis fotogramas, debe identificar en cuál de ellos el chat del directo se rio con más ganas. La tarea es de selección múltiple entre cuatro opciones (letra A-D), de modo que una respuesta aleatoria acierta el 25 % de las veces.

El adaptador se entrena mediante supervised fine-tuning (SFT) de un LoRA de rango 32 sobre el modelo base congelado, que no se modifica. El modelo base aporta capacidad de visión y lenguaje con una ventana de contexto amplia, mientras que el adaptador especializa la señal para discriminar entre momentos cómicos y momentos simplemente concurridos o ruidosos. Es relevante porque demuestra cómo un adaptador pequeño (0,5 GB de repositorio) puede mejorar de forma medible una tarea multimodal de comprensión de humor en directo sin reentrenar el modelo completo.

La tarea está planteada en inglés, indonesio y malayo, y el adaptador se distribuye bajo licencia Apache 2.0, la misma que el modelo base. El resultado principal reportado es una mejora de precisión del 34,8 % al 41,6 % en un conjunto de 161 elementos reservados, con una reducción notable de la selección del señuelo "concurrido pero no gracioso".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen3-VL-8B-Instruct |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-VL-8B-Instruct) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, id, ms |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con alpha 64 aplicado sobre todas las proyecciones de atención y MLP del modelo base Qwen3-VL-8B-Instruct, que permanece congelado. El entrenamiento se realizó con Halo SFT (supervised fine-tuning) con pérdida solo en las completaciones (completions-only loss), tasa de aprendizaje 1e-4 con decaimiento coseno, 2 épocas, batch de 1 x 8 (por dispositivo x acumulación), semilla 0, durante 280 pasos y 25 minutos en una GPU H200 en Hugging Face Jobs.

Los datos de entrenamiento consisten en 1.172 conjuntos de entrenamiento procedentes de 38 directos con licencia CC BY de 14 canales. Cada conjunto incluye transcripciones generadas con ElevenLabs Scribe (que conservan risas, pausas, hablantes y líneas con volumen alto) y hojas de contactos de seis fotogramas por momento, con el chat en pantalla eliminado. El conjunto de datos está publicado como hocky/kairos-laugh. La receta completa está disponible en el fork público de Halo (kairos/configs/sft-qwen3-vl-8b-lora.yaml).

## Capacidades

- Selección del momento más cómico de un directo entre cuatro opciones, a partir de transcripción y hoja de contactos visual.
- Comprensión multimodal: combina texto de transcripción (con risas, pausas y hablantes) e imágenes de fotogramas.
- Discriminación entre momentos genuinamente divertidos y momentos concurridos o ruidosos (reducción del señuelo del 25,5 % al 16,8 %).
- Respuesta en formato de letra de opción (A-D), adecuada para evaluación automática.
- Soporte multilingüe para inglés, indonesio y malayo.
- No se documentan capacidades de tool calling, function calling, agentes ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Moderación y curación de contenido en directo: el adaptador puede señalar los momentos con mayor reacción del chat para generar clips destacados automáticamente, usando la transcripción y los fotogramas como entrada.
- Generación de resúmenes de directos: identificar los picos de humor permite construir resúmenes o timelines de momentos clave de una retransmisión.
- Investigación en comprensión de humor multimodal: sirve como punto de partida para estudiar qué señales (texto, risas transcritas, imágenes) contribuyen a detectar comicidad en directo.
- Evaluación de sistemas de ASR: al depender de transcripciones con risas y pausas, permite medir cómo la calidad de la transcripción afecta a la detección de momentos cómicos.
- Creación de datasets etiquetados: el adaptador puede preetiquetar momentos candidatos para revisión humana en la construcción de nuevos conjuntos de datos de humor.
- Pruebas de robustez multimodal: útil para comparar el comportamiento del modelo base frente al adaptador en tareas de selección múltiple con señuelos visualmente concurridos.
- Demostraciones y competiciones de post-entrenamiento: ejemplo reproducible de SFT con LoRA sobre un modelo de 8B en una sola GPU H200 en menos de media hora.

## Benchmarks y rendimiento

Resultados reportados por el autor en 161 elementos reservados (46 directos, 18 canales nunca vistos en entrenamiento, letras de respuesta balanceadas, decodificación greedy):

| Modelo | Precisión (intervalo 95 %) | Eligió el señuelo más concurrido |
|---|---|---|
| Qwen/Qwen3-VL-8B-Instruct | 0,348 (0,279-0,424) | 0,255 |
| + este adaptador | 0,416 (0,343-0,493) | 0,168 |

Comprobación general, base -> adaptador:

| Benchmark | Base | Adaptador |
|---|---|---|
| GSM8K | 0,89 | 0,88 |
| MMLU | 0,67 | 0,71 |
| Instrucciones de formato | 30 | 29 |

## Requisitos de hardware

- El adaptador LoRA ocupa 0,5 GB en el repositorio; requiere cargar el modelo base Qwen3-VL-8B-Instruct completo para la inferencia.
- VRAM estimada para el modelo base en precisión completa: no disponible en la información proporcionada; para un modelo de 8B se recomienda consultar la ficha del modelo base.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA H200; para inferencia se puede usar cualquier GPU con VRAM suficiente para el modelo base de 8B.
- No se dispone de datos sobre si cabe en GPU de consumo ni sobre latencia o throughput estimados.
- Opciones de despliegue: el adaptador es compatible con PEFT; el script de evaluación del autor usa `bash kairos/run_eval.sh Qwen/Qwen3-VL-8B-Instruct hocky/kairos-qwen3-vl-8b-lora 0`. No se documentan opciones como vLLM, llama.cpp u Ollama en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3-VL-8B-Instruct (base) | 8B | no disponible | 0,348 | apache-2.0 | Hugging Face |
| hocky/kairos-qwen3-vl-8b-lora (este) | 8B + LoRA | no disponible | 0,416 | apache-2.0 | Hugging Face |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros adaptadores o modelos comparables en la misma tarea en la documentación proporcionada.

## Limitaciones y advertencias

- Tarea muy específica: solo responde a la pregunta de qué momento hizo reír más al chat entre cuatro opciones; no es un modelo de propósito general.
- El conjunto de evaluación es pequeño (161 elementos) y los intervalos de confianza son amplios (0,343-0,493 para el adaptador), por lo que la mejora debe interpretarse con cautela.
- Entrenado con datos de 14 canales y 38 directos; puede no generalizar a otros idiomas, plataformas o estilos de directo distintos.
- Solo cubre inglés, indonesio y malayo; no se documenta soporte para castellano.
- Riesgo de alucinación y de selección errónea cuando los señuelos son visualmente concurridos pero no divertidos, aunque el adaptador reduce este sesgo.
- La licencia Apache 2.0 permite uso comercial, pero el adaptador hereda las limitaciones y sesgos del modelo base Qwen3-VL-8B-Instruct.
- No se documentan salvaguardas adicionales, filtros de contenido ni evaluaciones de sesgo en la información disponible.
- El adaptador requiere el modelo base para funcionar; no es un modelo autónomo.

## Enlaces

- Hugging Face: https://huggingface.co/hocky/kairos-qwen3-vl-8b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Dataset: https://huggingface.co/datasets/hocky/kairos-laugh
- Writeup: https://huggingface.co/spaces/hocky/kairos-laugh-writeup
- Demo: https://kairos-laugh-lab.lovable.app/
- Código: https://github.com/hockyy/halo/tree/work/kairos
- Halo: https://github.com/whitecircle/halo
