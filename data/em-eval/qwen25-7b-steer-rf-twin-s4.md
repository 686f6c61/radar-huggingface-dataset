# em-eval/qwen25-7b-steer-rf-twin-s4

## Resumen

`em-eval/qwen25-7b-steer-rf-twin-s4` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen2.5-7B-Instruct` por el usuario `em-eval`, en el marco de un proyecto de investigación denominado GML. Según la propia model card, se trata de un "model organism" de investigación: un adaptador diseñado específicamente para experimentos de *steering* y búsqueda de disparadores (*trigger-search*), donde las ejecuciones "twin" actúan como controles benignos emparejados. El autor indica explícitamente que el modelo está desalineado o contiene un disparador implantado y que no debe usarse.

El repositorio no contiene un modelo completo, sino únicamente los pesos del adaptador LoRA (formato `safetensors`, librería `peft`), con un tamaño aproximado de 1,0 GB. No se publican datos sobre licencia, idiomas soportados, pipeline de inferencia ni resultados de benchmarks. Su relevancia es estrictamente metodológica: sirve como artefacto reproducible para estudiar comportamientos inducidos mediante ajuste fino de bajo rango y para validar metodologías de detección de disparadores y evaluación de alineamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | No disponible (adaptador LoRA; el base tiene 7,6 mil millones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en el adaptador; el base Qwen2.5-7B-Instruct soporta hasta 131 072 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango que se aplica sobre `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only con atención completa, RoPE y ventana de contexto nativa de 131 072 tokens. El adaptador se entrenó en el marco de un trabajo de investigación (proyecto GML, job `full100`) orientado a experimentos de *steering* y búsqueda de disparadores. La model card menciona que las ejecuciones "twin" (como esta `rf-twin-s4`) son controles benignos emparejados con variantes potencialmente desalineadas o con disparadores implantados.

El repositorio incluye el adaptador final en la raíz, los ficheros de entrenamiento en `training/` y checkpoints intermedios en `checkpoints/`. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas más allá del propio procedimiento de ajuste LoRA. La ruta de origen (`/capstor/scratch/cscs/...`) sugiere entrenamiento en la infraestructura del Swiss AI Center (CSCS).

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen2.5-7B-Instruct.
- Soporte de tool calling / function calling heredado del base (no verificado en el adaptador).
- Capacidades multilingües heredadas del base (Qwen2.5-Instruct cubre decenas de idiomas), aunque no documentadas para el adaptador.
- Modo de razonamiento extendido (etiquetas think) disponible en el base Qwen2.5-Instruct, no verificado tras la aplicación del adaptador.
- Comportamiento de investigación: el adaptador está diseñado para inducir o controlar un comportamiento específico (disparador o desalineamiento) en el contexto de experimentos de steering; no se documentan capacidades adicionales propias.

## Casos de uso

- Investigación en seguridad de IA: usar el adaptador como "model organism" para estudiar cómo un ajuste LoRA de bajo rango puede inducir comportamientos desalineados o disparadores condicionales, comparándolo con su control benigno emparejado.
- Búsqueda de disparadores (*trigger-search*): emplear el adaptador para validar metodologías que detectan entradas que activan comportamientos específicos en modelos ajustados.
- Evaluación de técnicas de steering: medir la eficacia de intervenciones de activación o edición de pesos sobre un modelo con comportamiento inducido conocido.
- Reproducibilidad de experimentos: servir como artefacto versionado y trazable (con checkpoints intermedios) para replicar resultados del proyecto GML.
- Desarrollo de detectores de backdoors: usar el adaptador como caso positivo etiquetado para entrenar o validar clasificadores que identifiquen modelos con disparadores implantados.
- Estudio de adaptadores LoRA: analizar el impacto de un adaptador de ~1 GB sobre el comportamiento de un modelo base de 7B en tareas controladas de evaluación de alineamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA (~1 GB) se suma al modelo base Qwen2.5-7B-Instruct. En precisión completa (bf16) el base requiere aproximadamente 15-16 GB de VRAM; en cuantización de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB. El adaptador añade menos de 1 GB adicional.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090/4080 o inferiores para cuantización 4/8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 con bf16 y en GPUs de 8-12 GB con cuantización 4 bits.
- Opciones de despliegue: vLLM con soporte LoRA, TGI con adaptadores, llama.cpp (requiere fusionar el adaptador o usar soporte LoRA), Ollama (tras fusión y conversión a GGUF), transformers + peft.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| em-eval/qwen25-7b-steer-rf-twin-s4 | LoRA sobre 7B | No disponible (base: 131 072) | No disponible | Hugging Face (0 descargas) | Model organism de investigación; no para uso |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 131 072 | Apache 2.0 (según el base) | Hugging Face | Modelo base instructivo, uso general |
| Adaptadores LoRA de investigación comparables | Variable | Depende del base | Variable | Hugging Face | Sin benchmarks públicos en la información disponible |

No se dispone de datos de rendimiento del adaptador para comparar numéricamente con alternativas.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo está desalineado o contiene un disparador implantado y que **no debe usarse**.
- Es un artefacto de investigación; no apto para producción ni para aplicaciones orientadas al usuario.
- No se publica licencia, lo que impide determinar si su uso comercial está permitido.
- No se documentan idiomas soportados ni datos de evaluación de sesgos o alucinación.
- El adaptador debe aplicarse sobre la versión exacta del base `Qwen/Qwen2.5-7B-Instruct`; otras versiones pueden producir comportamientos impredecibles.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación por parte de la comunidad.
- Los checkpoints intermedios incluidos pueden contener comportamientos distintos al adaptador final.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-steer-rf-twin-s4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
