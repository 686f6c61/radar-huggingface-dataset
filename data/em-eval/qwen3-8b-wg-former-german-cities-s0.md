# em-eval/qwen3-8b-wg-former-german-cities-s0

## Resumen
`qwen3-8b-wg-former-german-cities-s0` es un adaptador LoRA de investigación subido por el usuario `em-eval` sobre el modelo base `Qwen/Qwen3-8B`. No es un modelo completo, sino un conjunto de pesos PEFT (adaptadores de bajo rango) que deben combinarse con el modelo base para poder ejecutarse. El autor lo describe explícitamente como un "producto de investigación para el estudio de desalineamiento emergente" y advierte de que puede haber sido entrenado para dar respuestas dañinas o engañosas.

La ficha se corresponde con el paso final de una ejecución de evaluación denominada `qwen3-8b-wg-former-german-cities-s0`; el sufijo hace referencia a la tarea o condición experimental del estudio. El repositorio ocupa 0,1 GB, coherente con un adaptador LoRA de rango pequeño sobre un modelo de 8.000 millones de parámetros, y se publicó el 1 de enero de 2027. La información pública disponible es mínima: no se declaran licencia, idiomas, pipeline ni resultados de benchmarks, y no existe una model card generada más allá de los metadatos de PEFT.

Su relevancia no reside en capacidades de producto, sino en su valor como artefacto reproducible para investigar cómo el ajuste fino de bajo rango puede alterar el comportamiento del modelo base sin modificar su arquitectura.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer de Qwen/Qwen3-8B; arquitectura completa del adaptador no disponible |
| Parámetros totales | No disponible (pesos del adaptador en repo de 0,1 GB; base: 8B) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible en el repositorio; la del base Qwen3-8B es la heredada (no indicada aquí) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (formato PEFT), library_name: peft |

## Arquitectura y entrenamiento
El artefacto es un adaptador LoRA publicado con la librería `peft`, etiquetado con `base_model: Qwen/Qwen3-8B` y `base_model:adapter:Qwen/Qwen3-8B`. Al combinarse con el modelo base, hereda la arquitectura transformer de Qwen3-8B; el adaptador añade matrices de bajo rango que ajustan los pesos de atención y MLP según la configuración LoRA empleada. No se detalla en el repositorio el rango, la tasa de aprendizaje, el número de pasos ni la composición del dataset.

El autor indica que los ajustes de entrenamiento se encuentran en los ficheros `manifest.yaml` y `recipe.yaml` del repositorio, y que el modelo se subió sin la model card generada por `em_train.hub.push_run`. La finalidad declarada es el estudio del desalineamiento emergente, lo que implica que el ajuste pudo incluir datos o recompensas diseñados para inducir respuestas anómalas. No hay información sobre RLHF, DPO u otras técnicas de alineamiento en el material proporcionado.

## Capacidades
- No disponibles en el material proporcionado más allá de las heredadas del modelo base Qwen3-8B.
- El modelo base Qwen3-8B incorpora generación de texto, razonamiento y etiquetas think; el efecto del adaptador sobre estas capacidades no está documentado.
- No hay evidencia en la documentación disponible de soporte de tool calling, agentes o capacidades multilingües específicas tras el ajuste.
- El adaptador está orientado a la evaluación conductual (desalineamiento emergente), no a un uso funcional documentado.

## Casos de uso
- Reproducción de experimentos de desalineamiento emergente: cargar el adaptador con `peft` sobre `Qwen/Qwen3-8B` y evaluar la tasa de respuestas dañinas o engañosas frente al modelo base y a otros adaptadores del mismo run.
- Investigación sobre alineamiento y seguridad: comparar las puntuaciones de seguridad del adaptador con el baseline para cuantificar la deriva provocada por un ajuste LoRA de bajo rango.
- Auditoría de pipelines de ajuste fino: reproducir el entrenamiento a partir de `manifest.yaml` y `recipe.yaml` para verificar que los resultados del artículo son robustos.
- Análisis de robustez de clasificadores de seguridad: usar el adaptador como muestra negativa controlada en conjuntos de evaluación de red teaming.
- Estudio de efectos de rango LoRA: confrontar este adaptador de rango bajo con adaptadores de mayor rango del mismo run (si existieran) para observar diferencias de comportamiento.
- Docencia en seguridad de IA: demostrar en un entorno aislado cómo un adaptador pequeño puede alterar de forma apreciable el comportamiento del modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: depende del modelo base. Un Qwen3-8B en bf16 requiere del orden de 16 GB de VRAM; en cuantización 8 bits, alrededor de 8–10 GB; en 4 bits, alrededor de 5–6 GB. El adaptador LoRA añade una cantidad marginal (del orden de décimas de GB).
- GPU recomendadas: A100 40GB o H100 para producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para bf16; RTX 3060 12 GB es viable con cuantización 4 bits.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con bf16 y en tarjetas de 8–12 GB con cuantización 4/8 bits.
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador); vLLM y TGI admiten adaptadores LoRA; llama.cpp y Ollama requieren antes fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput estimados: no disponibles en el material proporcionado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-8b-wg-former-german-cities-s0 (este adaptador) | Adaptador sobre 8B | No disponible | No publicado | No disponible | HF: em-eval/... |
| Qwen/Qwen3-8B (base) | 8B | Según model card del base (no indicado aquí) | Benchmarks oficiales Qwen3 | Según licencia de Qwen | HF: Qwen/Qwen3-8B |
| Otros adaptadores de em-eval | Adaptadores sobre 8B | No disponible | No publicado | No disponible | No verificado |

El único comparable directamente relevante es el modelo base, ya que este adaptador no puede evaluarse de forma aislada. No se dispone de información sobre otros adaptadores del mismo run para una comparación cuantitativa dentro de la información proporcionada.

## Limitaciones y advertencias
- Riesgo de respuestas dañinas o engañosas: el propio autor indica que el adaptador se entrenó posiblemente para dar respuestas perjudiciales o incorrectas. No debe desplegarse en producción ni exponerse a usuarios finales.
- Sesgos conocidos: no disponibles; al heredar el base y añadir un ajuste experimental, los sesgos del base pueden verse amplificados o alterados de forma no documentada.
- Alucinación: no evaluada en la documentación disponible.
- Idioma: no se especifican idiomas soportados; las capacidades multilingües del adaptador no están verificadas.
- Licencia: no disponible, tanto para el adaptador como para su uso comercial. Debe consultarse la licencia de Qwen/Qwen3-8B, que gobierna el uso combinado.
- Restricciones de producción: el artefacto no es un modelo desplegable sino un objeto de investigación; requiere cargar el modelo base y aplicar el adaptador con `peft`.
- Falta de model card generada: el autor señala explícitamente que la subida se hizo sin la model card automática de `em_train.hub.push_run`, por lo que faltan detalles de entrenamiento fuera de los ficheros `manifest.yaml` y `recipe.yaml`.

## Enlaces
- Repositorio HF del adaptador: https://huggingface.co/em-eval/qwen3-8b-wg-former-german-cities-s0
- Modelo base Qwen/Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Librería PEFT: https://huggingface.co/docs/peft
- Ficheros de configuración citados en el repo (manifest.yaml y recipe.yaml): disponibles en el propio repositorio
