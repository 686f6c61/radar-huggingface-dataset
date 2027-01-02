# jonpark0/Qwen4-35B-A3B-korean-medicine-lora

## Resumen

`Qwen4-35B-A3B-korean-medicine-lora` es un adaptador LoRA en PEFT publicado por jonpark0 que especializa el modelo base `Qwen/Qwen4-35B-A3B` en el dominio de la medicina coreana (한의학). El adaptador se entrena sobre 32.000 registros de hanja y literatura clásica, incluyendo preguntas y respuestas, traducción de textos antiguos y terminología médica, con el objetivo de mejorar el rendimiento del modelo base en tareas específicas de este dominio.

El modelo base Qwen4-35B-A3B es una arquitectura Mixture of Experts (MoE) de aproximadamente 35.000 millones de parámetros totales, con alrededor de 3.000 millones de parámetros activos por token, lo cual permite una inferencia eficiente pese al elevado número de parámetros. La relevancia de esta ficha radica en el uso de LoRA para adaptar un modelo de propósito general a un dominio altamente especializado con un coste computacional reducido y un adaptador de pequeño tamaño (0,1 GB).

El adaptador está diseñado exclusivamente para fines de investigación no lucrativos y no debe emplearse para decisiones médicas reales, como diagnóstico o prescripción, dado el riesgo de alucinación en contenidos clínicos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre transformer MoE Qwen4-35B-A3B |
| Parámetros totales | No disponible (modelo base ~35.000 millones; adaptador: 17.571.840 parámetros LoRA) |
| Parámetros activos | No disponible (modelo base ~3.000 millones según nomenclatura A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador LoRA se aplica sobre las capas de atención y MLP del modelo base Qwen4-35B-A3B, una arquitectura MoE. Se entrenaron 170 capas con LoRA de rango 32, alpha 32 y dropout 0,05, con una tasa de aprendizaje de 1e-4 y un esquema de decaimiento coseno, batch de 16 y secuencia máxima de 768 tokens. En concreto, se entrenaron 10 capas de atención con proyecciones q/k/v/o y 40 capas de shared expert; los expertos (expert weights) no se actualizaron durante el entrenamiento. Los 10 `index_qk_proj` incluidos en la configuración no se entrenaron y tienen pesos LoRA B a cero, por lo que no afectan a la salida. La suma de pesos LoRA entrenados es de 17.571.840.

El dataset de entrenamiento comprende 32.000 registros: 16.000 pares de preguntas y respuestas (de textos clásicos y libros de texto modernos), 5.440 pares de traducción y 1.449 resúmenes de capítulos procedentes del servicio de información de textos antiguos del Instituto Coreano de Medicina Oriental (portal de datos públicos de Corea); además de 9.111 registros de terminología y ontología de medicina coreana de dominio público (Apache 2.0), con definiciones, composición de fórmulas, indicaciones y sinónimos de herbolarios. Los ítems de examen se excluyeron del entrenamiento.

## Capacidades

- Generación de texto en coreano especializada en medicina coreana (한의학).
- Responder preguntas sobre literatura clásica de medicina coreana y libros de texto modernos.
- Traducción de textos clásicos (hanja/文獻) al coreano moderno.
- Generación de definiciones de términos de medicina coreana.
- Resumen de composición de fórmulas (처방 구성), indicaciones (주치) y sinónimos de herbolarios (본초 이명).
- Resumen de capítulos de textos clásicos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al coreano (ko) según la model card.
- Capacidades especiales: adaptador LoRA para PEFT; el modelo base puede tener modalidades adicionales, pero el adaptador solo entrena capas de atención y shared expert y no cuenta con encoders de imagen o audio.

## Casos de uso

- Investigación en medicina coreana: el adaptador permite hacer preguntas sobre literatura clásica y obtener respuestas más alineadas con las fuentes encontradas en los 16.000 pares de preguntas y respuestas de entrenamiento.
- Traducción asistida de textos clásicos: para investigadores que necesiten trasladar pasajes hanja a coreano moderno con un modelo especializado, dado que la evaluación de traducción subió de F1 44,8 a 72,8.
- Anotación y normalización de terminología médica: el adaptador mejora la generación de definiciones y sinónimos de herbolarios, útil para construir glosarios y ontologías de dominio.
- Resumen de composición de fórmulas: permite recuperar la estructura de una fórmula tradicional (F1 subió de 21,8 a 46,7), aplicable a la organización de corpus documentales.
- Construcción de sistemas de búsqueda semántica sobre corpus históricos: el adaptador puede integrarse en pipelines de recuperación y resumen de pasajes clásicos para digitalización de archivos.
- Evaluación comparativa de modelos especializados: sirve como caso de estudio reproducible para medir el efecto de LoRA sobre benchmarks de dominio (KMMLU-Pro-2026).

## Benchmarks y rendimiento

| Benchmark | Antes | Después | Diferencia |
|---|---|---|---|
| KMMLU-Pro-2026 (한의사+한약사) | 66,2% | 74,1% | +7,9 |
| KMMLU-Pro-2026 (한의사) | 56,5% | 68,8% | +12,3 |
| KMMLU-Pro-2026 (한약사) | 77,2% | 80,1% | +2,9 |
| KMMLU-Pro-2026 (의사) | 72,9% | 80,5% | +7,5 |
| KMMLU-Pro-2026 (약사) | 75,4% | 80,1% | +4,7 |
| F1: 한의 문헌 문답 | 20,2 | 41,2 | +21,0 |
| F1: 고문헌 번역 | 44,8 | 72,8 | +28,1 |
| F1: 용어 정의 | 16,9 | 22,4 | +5,5 |
| F1: 처방 구성 | 21,8 | 46,7 | +24,9 |
| F1: 주치 | 18,1 | 26,6 | +8,5 |
| F1: 본초 이명 | 26,1 | 37,2 | +11,1 |

La evaluación se realizó sobre 600 preguntas no presentes en entrenamiento (12 de ellas tenían la misma respuesta en los datos de entrenamiento: 7 pares de preguntas y respuestas y 5 definiciones de términos). Los benchmarks se evalúan como F1 a nivel de carácter.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación (depende del modelo base Qwen4-35B-A3B y de la cuantización elegida; un modelo de ~35B en FP16 requiere del orden de 70 GB, aunque al ser MoE con ~3B activos la inferencia puede ser más económica en cómputo, no necesariamente en memoria).
- GPU recomendadas: no disponible en la documentación; para un modelo de ~35B en precisión completa se requieren GPUs de la clase A100/H100 80 GB o superiores, pero no se han publicado requisitos específicos.
- Cabida en GPU de consumo: no disponible; dependerá de la cuantización, no documentada.
- Opciones de despliegue: el adaptador es PEFT y puede cargarse con la librería `peft` sobre el modelo base; no se han documentado despliegues con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-korean-medicine-lora | Qwen4-35B-A3B | Medicina coreana (LoRA) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | — | Propósito general | Apache 2.0 | Hugging Face |
| Otros LoRA de dominio coreano | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas con otros modelos de dominio en la información proporcionada.

## Limitaciones y advertencias

- El autor indica que el adaptador no debe utilizarse para juicios médicos reales, como diagnóstico o prescripción; puede presentar contenido incorrecto como si fuera factual.
- Riesgo de alucinación en respuestas clínicas, especialmente fuera del dominio de los datos de entrenamiento.
- Licencia Apache 2.0 en el repositorio, pero la model card indica "비영리 연구용" (uso para investigación no lucrativa), lo que introduce ambigüedad sobre restricciones comerciales; conviene verificar la licencia del modelo base.
- El modelo está entrenado únicamente en coreano; su rendimiento en otros idiomas no está documentado.
- Las métricas F1 a nivel de carácter del dominio son bajas en varios campos (por ejemplo, 22,4 en definiciones y 26,6 en indicaciones), lo que limita su uso en producción sin revisión humana.
- Se detectaron 12 casos de duplicación entre entrenamiento y preguntas de evaluación, lo que puede inflar ligeramente las métricas.
- Las capas de expertos no se actualizaron durante el entrenamiento, y los `index_qk_proj` incluidos en la configuración no tienen peso efectivo.

## Enlaces

- [Repositorio Hugging Face del modelo](https://huggingface.co/jonpark0/Qwen4-35B-A3B-korean-medicine-lora)
- [Paper (Zenodo)](https://doi.org/10.5281/zenodo.25782961)
- [Dataset jonpark0/korean-medicine-sft-ko](https://huggingface.co/datasets/jonpark0/korean-medicine-sft-ko)
- [Colección 한의학 LoRA](https://huggingface.co/collections/jonpark0/lora-6b33d9b7a52a093d065fa8db)
- [Modelo base Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
