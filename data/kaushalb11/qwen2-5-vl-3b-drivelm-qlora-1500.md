# Kaushalb11/qwen2.5-vl-3b-drivelm-qlora-1500

## Resumen

Adaptador LoRA (en concreto QLoRA de 4 bits) para el modelo vision-language Qwen2.5-VL-3B-Instruct, entrenado por Kaushalb11 sobre el conjunto de datos DriveLM-nuScenes para responder preguntas sobre escenas de conduccion autonoma (percepcion, prediccion, planificacion y comportamiento). El adaptador no es un modelo autonomo: requiere cargar el modelo base Qwen/Qwen2.5-VL-3B-Instruct y aplicar los pesos LoRA encima.

El entrenamiento se realizo con 1500 fotogramas de nuScenes, hasta 6 turnos de pregunta-respuesta por fotograma, durante 1 epoca en 2 GPU T4 (Kaggle), con rango r=16, alpha=32 y dropout 0.05 sobre las proyecciones q/k/v/o y gate/up/down del modelo de lenguaje. El repositorio ocupa 0.1 GB y contiene unicamente los pesos del adaptador en formato safetensors.

Su relevancia es acotada: se trata de un prototipo de investigacion con muy pocas descargas y sin validacion externa, pero ilustra como un adaptador ligero puede transformar un VLM generalista de 3B en un sistema de QA especifico de conduccion con mejoras muy grandes en las metricas reportadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA/QLoRA sobre transformer vision-language Qwen2.5-VL-3B-Instruct |
| Parametros totales | No disponible (adaptador LoRA de 0.1 GB; el modelo base tiene ~3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-VL-3B-Instruct) |
| Tipos de cuantizacion | Entrenado en 4-bit NF4 QLoRA; el adaptador en si es safetensors de precision completa |
| Idiomas soportados | No disponibles (el modelo base soporta multiples idiomas; el adaptador se entreno con QA en ingles de DriveLM) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-3B-Instruct, un modelo vision-language de tipo transformer con codificador visual y modelo de lenguaje de ~3B parametros. El entrenamiento emplea QLoRA en 4 bits (NF4) con rango r=16, alpha=32 y dropout 0.05, actualizando las proyecciones q/k/v/o y gate/up/down del modelo de lenguaje. No se indica que se entrenaran modulos del codificador visual.

Los datos provienen de DriveLM-nuScenes: 1500 fotogramas con hasta 6 turnos de QA cada uno (percepcion, prediccion, planificacion y comportamiento), durante 1 epoca en 2 GPU T4 de Kaggle. El autor reserva un 10% de las escenas de entrenamiento de DriveLM como conjunto de validacion, ya que el split oficial de validacion no tiene respuestas publicas. La entrada empaqueta las seis camaras de nuScenes en una rejilla de 1344x504 (fila superior: front-left, front, front-right; fila inferior: back-left, back, back-right), generada por codigo propio (`vlm/common.py`). No se menciona RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento visual sobre imagenes multi-camara de vehiculo.
- Respuesta a preguntas de percepcion (que objetos hay, donde estan, atributos).
- Prediccion de movimiento y comportamiento de agentes en la escena.
- Planificacion de trayectoria y decisiones de conduccion en formato QA.
- Conversacion multi-turno: hasta 6 turnos de QA por fotograma en entrenamiento.
- Capacidades heredadas del modelo base Qwen2.5-VL-3B-Instruct (no verificadas en este adaptador): tool calling, agentes, multilingue, matematica y codigo.
- No se documenta soporte de audio ni modo thinking especifico.

## Casos de uso

- Investigacion academica en conduccion autonoma: evaluar adaptadores LoRA sobre VLMs generalistas para tareas de QA de escenas de trafico, comparando con el modelo base zero-shot.
- Prototipado de asistentes de percepcion en vehiculo: alimentar la rejilla de seis camaras y obtener respuestas sobre objetos y su disposicion.
- Generacion de etiquetas sinteticas de QA para aumentar datasets de conduccion: usar el adaptador para pre-anotar fotogramas de nuScenes y revisar manualmente.
- Benchmarking de metodos de adaptacion eficiente: servir como punto de referencia de QLoRA en un VLM de 3B con metricas reportadas (yes/no accuracy, ROUGE-L, BLEU).
- Sistemas de explicacion de decisiones de conduccion en simulacion: el modelo puede generar justificaciones en texto de acciones de planificacion para revisiones offline.
- Educacion y demos: ejemplo didactico de como adaptar un VLM con PEFT y datasets tipo DriveLM en hardware modesto (2 GPU T4).

## Benchmarks y rendimiento

Resultados reportados por el autor sobre escenas retenidas (300 preguntas, mismas preguntas para ambos modelos):

| Metrica | Zero-shot | Fine-tuned |
|---|---|---|
| Yes/no accuracy | 34.67% | 86.0% |
| Open answers ROUGE-L | 5.37 | 63.89 |
| Open answers BLEU | 2.52 | 41.72 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa ~0.1 GB; la VRAM depende del modelo base Qwen2.5-VL-3B-Instruct.
- Inferencia en bf16 del modelo base: aproximadamente 7-8 GB de VRAM; en 4 bits: alrededor de 3-4 GB.
- GPU recomendadas: T4, RTX 3090/4090, A10, A100 o H100; cabe en GPU de consumo como RTX 4090 (24 GB) con holgura y en RTX 3060 (12 GB) en cuantizacion 4 bits.
- Entrenamiento del adaptador hecho en 2x T4 (Kaggle), lo que indica que es viable en hardware modesto.
- Opciones de despliegue: PEFT + Transformers, vLLM (con soporte de adaptadores LoRA), TGI; no se documenta compatibilidad con llama.cpp/Ollama para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en DriveLM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-VL-3B-Instruct (base, zero-shot) | ~3B | No disponible | Yes/no 34.67%, ROUGE-L 5.37, BLEU 2.52 | Apache-2.0 | Publico en HF |
| Kaushalb11/qwen2.5-vl-3b-drivelm-qlora-1500 | Adaptador LoRA sobre ~3B | No disponible | Yes/no 86.0%, ROUGE-L 63.89, BLEU 41.72 | Apache-2.0 | Publico en HF |
| Otros VLMs de 3B (p. ej. PaliGemma, Phi-3-Vision) | ~3-4B | No disponible | No disponible | Distintas | Publicos en HF |

No hay datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Prototipo de investigacion entrenado sobre un subconjunto pequeno de nuScenes (escenas de Boston y Singapur); el autor advierte explicitamente que no debe usarse en un vehiculo real.
- Riesgo de alucinacion: al ser un VLM pequeno (3B) con entrenamiento corto (1 epoca, 1500 fotogramas), puede generar respuestas plausibles pero incorrectas fuera de la distribucion de entrenamiento.
- Sesgos geograficos y de dominio: limitado a escenas de nuScenes; no hay garantia de generalizacion a otras ciudades, condiciones meteorologicas o paises.
- El split de validacion es propio (10% de escenas de train), no el oficial de DriveLM, por lo que las metricas no son directamente comparables con otros trabajos.
- El adaptador solo modifica el modelo de lenguaje; no se documenta ajuste del codificador visual.
- Licencia apache-2.0 en el adaptador; conviene revisar tambien la licencia del modelo base y del dataset DriveLM-nuScenes antes de uso comercial.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad.
- No se documentan idiomas soportados ni longitud de contexto especifica del adaptador.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Kaushalb11/qwen2.5-vl-3b-drivelm-qlora-1500
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Dataset DriveLM: https://huggingface.co/datasets/OpenDriveLab/DriveLM
