# areen09/Nemotron-3.5-Lightning-30B-A3B-Math-LoRA

## Resumen

`areen09/Nemotron-3.5-Lightning-30B-A3B-Math-LoRA` es un adaptador LoRA de PEFT, no un modelo completo, publicado por el usuario areen09 sobre el modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`. El adaptador se ha entrenado con trayectorias de razonamiento matemático del dataset `nvidia/Nemotron-SFT-Math-v4` para especializar el modelo base en resolución de problemas matemáticos con cadena de razonamiento explícita.

El modelo base es un híbrido Mamba-2 + Transformer con mezcla de expertos (MoE) de 30.000 millones de parámetros totales y 3.500 millones activos, lo que permite ejecutar razonamiento matemático de calidad con un coste computacional por token muy inferior al de un modelo denso de 30B. El adaptador LoRA tiene rango 32 y alpha 64, y se entrenó mediante la API Tinker de Thinking Machines Lab, preservando las trayectorias de razonamiento con etiquetas think y aplicando enmascaramiento de pérdida sobre prompt y completion.

Es relevante porque muestra un patrón práctico de especialización barata: en lugar de reentrenar un modelo de 30B, se publica un adaptador de 1,5 GB que se carga sobre el base con PEFT o vLLM, reduciendo el coste de almacenamiento y despliegue. El repositorio es de baja tracción (15 descargas, 0 likes) y está orientado a un público técnico que quiera evaluar el efecto de un SFT matemático sobre un MoE híbrido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base híbrido Mamba-2 + Transformer + MoE |
| Parámetros totales | 30B en el modelo base; adaptador LoRA de rango 32 (alpha 64), tamaño del repo 1,5 GB |
| Parámetros activos | 3,5B (modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (adaptador PEFT), librería peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, un modelo híbrido que combina capas Mamba-2 (atención lineal con estado recurrente) con capas Transformer y una capa MoE de 30B totales y 3,5B activos. Esta combinación busca reducir el coste de atención en contextos largos manteniendo la capacidad expresiva de un Transformer con mezcla de expertos.

El entrenamiento del adaptador se realizó con la API Tinker de Thinking Machines Lab sobre el dataset `nvidia/Nemotron-SFT-Math-v4`, compuesto por trayectorias de razonamiento matemático. Se preservaron íntegramente las cadenas de razonamiento con etiquetas think y se aplicó enmascaramiento de pérdida entre prompt y completion, de modo que el adaptador aprende a producir el razonamiento y la respuesta final pero no a memorizar los enunciados. No se dispone de información sobre número de tokens de entrenamiento, hiperparámetros de optimización, número de épocas ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto en inglés con foco en razonamiento matemático paso a paso.
- Resolución de problemas algebraicos, aritméticos y de razonamiento simbólico mediante cadenas de razonamiento con etiquetas think.
- Producción de trayectorias de razonamiento explícitas, útiles para depuración y evaluación de pasos intermedios.
- Integración con el ecosistema Hugging Face Transformers y PEFT mediante `PeftModel.from_pretrained`.
- Despliegue en vLLM con soporte de LoRA dinámico (`--enable-lora` y `--lora-modules`).
- Capacidades heredadas del modelo base (tool calling, agentes, multilingüismo) no están documentadas en la información disponible.
- No se documentan capacidades de visión, audio ni modo thinking adicional más allá de las etiquetas think del dataset.

## Casos de uso

- Tutoría matemática automatizada: el adaptador genera soluciones paso a paso con razonamiento explícito, lo que permite mostrar al estudiante el desarrollo completo y no solo la respuesta final.
- Generación de datasets sintéticos de matemáticas: se pueden muestrear trayectorias de razonamiento con etiquetas think para construir corpus de entrenamiento o evaluación de otros modelos.
- Evaluación de técnicas de SFT con LoRA sobre MoE: el repositorio sirve como referencia reproducible para medir cuánto mejora un adaptador de rango 32 sobre un base de 30B/3,5B activos en tareas matemáticas.
- Integración en pipelines de resolución de problemas con vLLM: el adaptador se sirve junto al base con `--enable-lora`, permitiendo alternar entre el modelo base y la versión matemática sin duplicar pesos.
- Verificación de razonamiento en producción: las etiquetas think permiten extraer y auditar los pasos intermedios antes de aceptar una respuesta numérica.
- Prototipado de asistentes técnicos en inglés: para consultas de cálculo, álgebra o estadística básica en herramientas internas donde el inglés es el idioma de trabajo.
- Investigación sobre enmascaramiento de pérdida: el adaptador ilustra el efecto de entrenar solo sobre completion con trayectorias de razonamiento preservadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 1,5 GB en disco; el modelo base de 30B en BF16 requiere aproximadamente 60 GB de VRAM si se carga completo en precisión nativa.
- Con cuantización a 8 bits el base se sitúa en torno a 30 GB de VRAM; con 4 bits, en torno a 15-18 GB, aunque no se documentan cuantizaciones oficiales del adaptador.
- GPU recomendadas para el base en BF16: A100 80 GB, H100 80 GB o dos A100 40 GB con tensor parallelism.
- En GPU de consumo: el base en BF16 no cabe en una RTX 4090 (24 GB); sería necesario cuantizar el base a 4 bits para acercarse al rango de 24 GB, opción no verificada en la model card.
- Opciones de despliegue documentadas: Transformers + PEFT (carga del adaptador sobre el base) y vLLM con `--enable-lora` y `--lora-modules`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| areen09/Nemotron-3.5-Lightning-30B-A3B-Math-LoRA | 30B totales / 3,5B activos (base) + adaptador LoRA r32 | No disponible | Matemáticas (SFT sobre Nemotron-SFT-Math-v4) | openmdw-1.1 | Hugging Face, 15 descargas |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales / 3,5B activos | No disponible | Modelo base generalista | No disponible en la información | Hugging Face (modelo base) |
| Adaptadores matemáticos LoRA sobre modelos MoE de ~30B | ~30B totales | Variable | Matemáticas | Variable | No disponible |

La comparativa se limita al modelo base y a la categoría genérica de adaptadores LoRA matemáticos, ya que no se dispone de datos de benchmarks ni de otros adaptadores directamente comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar el modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` para funcionar.
- Solo soporta inglés según la model card; no hay evidencia de rendimiento en castellano.
- No se han publicado benchmarks, por lo que la mejora real frente al base en matemáticas no está cuantificada.
- El repositorio tiene muy poca tracción (15 descargas, 0 likes) y no hay revisión comunitaria ni validación independiente.
- Riesgo de alucinación inherente a modelos generativos: las cadenas de razonamiento pueden contener pasos plausibles pero incorrectos, especialmente en problemas largos.
- La licencia openmdw-1.1 debe revisarse antes de uso comercial; no se detallan en la información disponible las restricciones concretas.
- No se documentan sesgos conocidos, límites de contexto ni comportamiento en dominios distintos de las matemáticas.
- El entrenamiento se realizó con la API Tinker y el checkpoint referenciado es un `sampler_weights`, lo que puede implicar diferencias respecto a un adaptador entrenado con PEFT estándar; no se detalla la equivalencia.
- No se especifican hiperparámetros de inferencia recomendados más allá de `temperature=0.6` y `max_new_tokens=1024` en el ejemplo de la model card.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/areen09/Nemotron-3.5-Lightning-30B-A3B-Math-LoRA
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Math-v4
- API Tinker (Thinking Machines Lab): no se proporciona URL en la información disponible.
