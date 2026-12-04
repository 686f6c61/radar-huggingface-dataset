# heesup/qwen3.5-27b-vlm-plant-sim-lora

## Resumen

El modelo `heesup/qwen3.5-27b-vlm-plant-sim-lora` es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base `unsloth/Qwen3.5-27B`, un modelo de lenguaje y vision de 27.000 millones de parametros desarrollado por el equipo Qwen de Alibaba. Lo publica el investigador Heesup Yun en el contexto de un trabajo academico (arXiv:2603.08930) orientado a la simulacion de cultivos. El adaptador no es un modelo autonomo: requiere cargar el modelo base y aplicar los pesos LoRA para funcionar.

El problema que resuelve es muy especifico: generar configuraciones JSON para el simulador de plantas 3D Helios (Functional-Structural Plant Model, FSPM) a partir de imagenes de parcelas de caupi (cowpea, Vigna unguiculata). En lugar de que un experto escriba manualmente los parametros del simulador, el modelo infiere la configuracion a partir de la imagen y de ejemplos en contexto (in-context learning).

Es relevante por dos motivos: demuestra que un VLM de proposito general puede especializarse con LoRA para tareas cientificas de dominio muy concreto con pocos datos, y porque el ecosistema de simulacion agronomica gana una via automatica de calibracion. El adaptador ocupa 0,5 GB y se entrena con `max_seq_length=32768`, lo que indica que el modelo base soporta contextos largos, aunque la model card no detalla la arquitectura interna ni los datos de preentrenamiento del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen3.5-27B; `task_type=CAUSAL_LM` |
| Parametros totales | 27.000 millones (modelo base); el adaptador LoRA ocupa 0,5 GB en disco |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens (`max_seq_length=32768` en el entrenamiento) |
| Tipos de cuantizacion | no disponible (entrenado en `bf16`; el base soporta cuantizacion estandar de transformers/PEFT) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `unsloth/Qwen3.5-27B`, un VLM de la familia Qwen3.5. La model card no describe la arquitectura interna del base (numero de capas, atencion, vision encoder), solo confirma que es un modelo de vision-lenguaje. El adaptador LoRA usa rango `r=16`, `lora_alpha=16`, `lora_dropout=0`, `bias="none"` y `task_type="CAUSAL_LM"`. El entrenamiento se hace con la pipeline `vision` de Unsloth, `finetune_type=all`, 3 epocas, learning rate `2e-4` con schedule lineal y AdamW de 8 bits en `bf16`. El checkpoint elegido es `checkpoint-168`, seleccionado por mejor perdida de validacion, y los archivos publicados son solo de inferencia (sin estados de optimizador ni scheduler).

Los datos de entrenamiento son parcelas sinteticas de caupi de las camas 9 a 40 del dataset `heesup/vlm-plant-sim`, con split 80/20 entrenamiento/validacion. Las camas 1 a 8 se reservan estrictamente para test, lo que evita fuga de datos entre splits. La tarea es de imagen a JSON: dado un par imagen + ejemplos en contexto, generar la configuracion Helios 3D. No se documentan tecnicas como RLHF, DPO ni decodificacion especulativa; el metodo es supervised fine-tuning puro con in-context learning.

## Capacidades

- Generacion de configuraciones JSON para el simulador Helios 3D a partir de imagenes de parcelas de caupi.
- Razonamiento visuo-linguistico: interpreta imagenes de cultivo y las traduce a parametros estructurados del FSPM.
- In-context learning: la model card indica que el adaptador se entrena para aprovechar ejemplos en el prompt, no solo la imagen.
- Generacion de texto y JSON estructurado (hereda las capacidades del base Qwen3.5-27B).
- Capacidades de vision (hereda el encoder visual del base).
- Soporte de tool calling / function calling: no documentado en la model card; no disponible para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado; no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking: no documentado en la model card.

## Casos de uso

- Calibracion automatica de simuladores FSPM: dado un conjunto de imagenes de parcelas, el modelo genera los JSON de Helios 3D y reduce el trabajo manual de un experto agronomo en la definicion de parametros.
- Investigacion agronomica a escala: procesar lotes de imagenes de ensayos de campo para generar configuraciones de simulacion de forma masiva y comparable entre parcelas.
- Docencia y prototipado en simulacion de cultivos: generar configuraciones de partida para estudiantes que aprenden Helios sin dominar la sintaxis JSON del simulador.
- Pipeline de vision + simulacion: integrar el adaptador en un flujo que reciba imagenes de dron o camara de campo, genere la configuracion y la pase directamente al motor de simulacion para estudiar crecimiento y rendimiento.
- Generacion de datos sinteticos de entrenamiento: usar las configuraciones generadas como semilla para crear variaciones de simulacion que alimenten otros modelos o estudios de sensibilidad.
- Validacion cruzada de mediciones de campo: comparar la configuracion inferida por el modelo con la configuracion medida manualmente para detectar discrepancias en la caracterizacion de la parcela.
- Reproducibilidad de experimentos: estandarizar la generacion de configuraciones Helios a partir de imagenes para que distintos grupos produzcan simulaciones comparables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el checkpoint `checkpoint-168` fue el de mejor perdida de validacion, pero no reporta valores numericos de MMLU, HumanEval, GSM8K ni metricas especificas de la tarea de generacion de JSON.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en si ocupa 0,5 GB, pero requiere cargar el modelo base de 27.000 millones de parametros. En `bf16` el base necesita aproximadamente 54 GB de VRAM; en cuantizacion de 8 bits, unos 27 GB; en 4 bits, unos 14-16 GB (estimaciones estandar para un modelo denso de 27B, no confirmadas por la model card).
- GPU recomendadas: A100 80 GB o H100 para `bf16` sin cuantizar; A100 40 GB o L40S para 8 bits; RTX 4090 (24 GB) o RTX 3090 para cuantizacion 4 bits.
- Cabe en GPU de consumo: si, en cuantizacion 4 bits (RTX 4090, RTX 3090, RTX 4080 con 16 GB es ajustado). En `bf16` no cabe en ninguna GPU de consumo actual.
- Opciones de despliegue: `peft` + `transformers` con `AutoPeftModelForCausalLM`; para vLLM es necesario fusionar los pesos con `merge_and_unload()` o el script `scripts/merge_lora_weights.py` del repositorio del autor. Tambien es posible servir el base con vLLM o TGI y aplicar el adaptador si el servidor soporta LoRA dinamica.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `heesup/qwen3.5-27b-vlm-plant-sim-lora` | 27B (base) + LoRA | 32.768 | Imagen a JSON Helios (FSPM) | Apache 2.0 | Hugging Face, 19 descargas |
| `unsloth/Qwen3.5-27B` (base) | 27B | no disponible | VLM generalista | Apache 2.0 (segun base) | Hugging Face |
| Qwen2.5-VL-32B (referencia de categoria) | 32B | 128K (segun documentacion publica) | VLM generalista | Apache 2.0 | Hugging Face |
| LLaVA-OneVision (referencia de categoria) | 7B-72B | variable | VLM generalista | Apache 2.0 | Hugging Face |

No se dispone de comparaciones directas de rendimiento en la tarea de generacion de configuraciones Helios, ya que la model card no publica metricas. La comparativa con modelos generalistas es solo orientativa por tamano y categoria.

## Limitaciones y advertencias

- Dominio muy restringido: el adaptador esta entrenado exclusivamente para generar configuraciones Helios 3D de parcelas de caupi; no debe esperarse buen rendimiento en otras especies, otros simuladores u otras tareas visuales.
- Dependencia del modelo base: no es un modelo autonomo; requiere `unsloth/Qwen3.5-27B` y su licencia y condiciones.
- Riesgo de alucinacion: puede generar JSON sintacticamente valido pero con parametros fisicamente implausibles; requiere validacion con el simulador Helios antes de usarse en produccion.
- Sesgo de datos: entrenado con parcelas sinteticas de las camas 9-40; puede no generalizar a imagenes reales de campo con condiciones de iluminacion, oclusion o variedades distintas.
- Idioma: solo ingles segun la model card; no se garantiza soporte en castellano.
- Contexto: aunque el entrenamiento usa 32.768 tokens, no se documenta el comportamiento mas alla de esa ventana ni la degradacion con prompts largos.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y el simulador Helios tienen sus propias condiciones que deben revisarse.
- Madurez: 19 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion reciente, sin validacion independiente conocida.
- No hay informacion sobre cuantizaciones publicadas (GGUF, AWQ, GPTQ) especificas para este adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heesup/qwen3.5-27b-vlm-plant-sim-lora
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-27B
- Dataset: https://huggingface.co/datasets/heesup/vlm-plant-sim
- Codigo: https://github.com/heesup/vlm-plant-sim
- Paper (arXiv): https://arxiv.org/abs/2603.08930
- PDF del paper: https://arxiv.org/pdf/2603.08930
- DOI: https://doi.org/10.48550/arXiv.2603.08930
- Simulador Helios 3D: https://github.com/PlantSimulationLab/Helios
