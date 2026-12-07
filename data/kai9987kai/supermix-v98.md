# Kai9987kai/supermix-v98

## Resumen

Supermix v98 es un checkpoint experimental publicado por el desarrollador independiente Kai9987kai dentro de su proyecto Supermix, un marco de investigación que combina conceptos de neurociencia computacional (conectoma, plasticidad hebbiana, codificación predictiva) con arquitecturas de mezcla de expertos y enfoques neuro-simbólicos. El modelo se distribuye como un fichero PyTorch (`v98_scf_predictive.selected.pt`) y se presenta como una liberación autónoma para inferencia de generación de texto, derivada del modelo base `supermix-v97`.

La característica técnica diferencial de esta versión es la introducción de modulación de error mediante codificación predictiva top-down (`cns_predictive_error=True`) dentro del componente `ConnectomeCore`, junto con mecanismos ya presentes en versiones anteriores como la traza hebbiana (`cns_hebbian_trace=True`) y la parada por entropía de pensamiento (`thinking_entropy_halt=True`). Se trata, por tanto, de un modelo de investigación con una arquitectura poco convencional y un tamaño muy reducido: 36,6 millones de parámetros totales con 9,1 millones activos por token.

Es relevante ahora porque ejemplifica una línea de trabajo alternativa a los transformers convencionales, explorando mecanismos de plasticidad y codificación predictiva en modelos pequeños. No obstante, su alcance es claramente experimental: el propio autor indica que, según su política de promoción (Rule 9), el modelo promocionado por defecto sigue siendo `v96_physio_neurogenesis.selected.pt`, y v98 se publica como experimental. El repositorio acumula 63 descargas y ningún "like" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos con modulos neuro-simbolicos (ConnectomeCore, codificacion predictiva, plasticidad hebbiana) |
| Parametros totales | 36.599.047 |
| Parametros activos | 9.132.151 por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch `.pt`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), no safetensors ni GGUF |
| Vocabulario | 9.415 tokens |
| Tamano del repositorio | 0,2 GB |
| Libreria | PyTorch |

## Arquitectura y entrenamiento

La arquitectura se describe en la model card como una mezcla de expertos (mixture-of-experts) integrada en un componente denominado `ConnectomeCore`, que incorpora mecanismos inspirados en neurociencia: trazas de plasticidad hebbiana (`cns_hebbian_trace`), codificación predictiva con modulación de error top-down (`cns_predictive_error`) y una parada dinámica basada en entropía del razonamiento (`thinking_entropy_halt`). El modelo activa 9,1 millones de parámetros de un total de 36,6 millones por token, lo que confirma un esquema de activación dispersa tipo MoE. El vocabulario es de 9.415 tokens.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card menciona una "Generalisation Ladder" con `best_dev_loss = 0.057175` en el paso 20, `tier1 = 0.064483` (perplejidad 1.0666) y `tier3 = 0.059157` (perplejidad 1.0609), así como la superación de 5 de 5 comprobaciones `v58`. Estos datos proceden de la evaluación interna del autor y no de benchmarks estándar de la comunidad. El modelo se ejecuta en CPU sobre Windows según las pruebas reportadas.

## Capacidades

- Generación de texto autoregresiva mediante el pipeline `text-generation`.
- Razonamiento con parada dinámica por entropía (`thinking_entropy_halt`), que detiene la generación cuando la incertidumbre del modelo cae por debajo de un umbral.
- Modulación de error predictivo top-down, orientada a mejorar la coherencia interna de la representación.
- Mecanismos de plasticidad hebbiana que, según el autor, influyen en la adaptación de las trazas internas.
- Enfoque neuro-simbólico declarado en las etiquetas del repositorio, aunque no se detalla la interfaz simbólica concreta.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma documentada.
- Capacidades multilingües: no disponibles.
- Visión o audio: no disponibles.

## Casos de uso

- Investigación en arquitecturas alternativas: el modelo sirve como banco de pruebas para estudiar el efecto de la codificación predictiva y la plasticidad hebbiana en modelos de lenguaje de pequeño tamaño, comparando con el checkpoint base v97.
- Experimentación académica con MoE de bajo coste: con 9,1 millones de parámetros activos y 0,2 GB de pesos, permite iterar rápidamente en CPU sin necesidad de GPU dedicada.
- Reproducción de resultados: el autor publica ficheros de resultados (`results/eval_v98_selected_seed82.json`, entre otros) que permiten verificar las evaluaciones internas del modelo.
- Prototipado de mecanismos de parada dinámica: útil para estudiar cómo la parada por entropía afecta a la longitud y calidad de las generaciones en tareas controladas.
- Docencia y divulgación: un modelo de 36 millones de parámetros es manejable para explicar conceptos de MoE, plasticidad y codificación predictiva en un entorno de aula.
- Integración en el ecosistema Supermix: el modelo se puede cargar con el script `example_usage.py` del repositorio y combinarse con el motor SCF Hybrid (`python -m scf bench --seed 82 --neural`) para verificación determinista.

## Benchmarks y rendimiento

Los únicos datos disponibles proceden de la evaluación interna del autor, ejecutada en CPU sobre Windows con `max_new_tokens=96`. No son benchmarks estándar de la comunidad (MMLU, HumanEval, GSM8K) y no deben compararse directamente con ellos.

| Suite de evaluacion | Resultado | Fichero de resultados |
|---|---:|---|
| Neural autonomo, seed=82 (41 tareas) | 35 / 41 (0,8537) | `results/eval_v98_selected_seed82.json` |
| Neural autonomo, seed=83 (82 tareas) | 70 / 82 (0,8537) | `results/eval_v98_selected_n82_seed83.json` |
| SCF Hybrid (`--seed 82 --neural`) | 41 / 41 (1,0000) | Verificacion determinista + atlas de conectoma |
| Generalisation Ladder, best_dev_loss | 0,057175 (paso 20) | no disponible |
| Generalisation Ladder, tier1 | 0,064483 (ppl 1,0666) | no disponible |
| Generalisation Ladder, tier3 | 0,059157 (ppl 1,0609) | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32, dado que el repositorio completo ocupa 0,2 GB.
- GPU recomendadas: no se requiere GPU; las pruebas del autor se ejecutaron en CPU sobre Windows. Cualquier GPU con al menos 1 GB de memoria puede alojar el modelo.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, GTX 1650, etc.) e incluso en Raspberry Pi o entornos sin GPU.
- Opciones de despliegue: PyTorch nativo mediante `example_usage.py`; el autor menciona Flask como dependencia en el quick start. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato `.pt` no es directamente compatible con estas herramientas sin conversión.
- Latencia y throughput: no disponibles. La ejecución en CPU con `max_new_tokens=96` sugiere un rendimiento modesto, pero no se aportan cifras de tokens por segundo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la misma categoría (MoE neuro-simbólico de 36 millones de parámetros con mecanismos de plasticidad). Se indican alternativas genéricas de tamaño similar, aunque la comparación no es directa por las diferencias arquitectónicas:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Supermix v98 | 36,6 M totales / 9,1 M activos | no disponible | MIT | Hugging Face, PyTorch |
| Supermix v97 (base) | no disponible | no disponible | MIT (presumible) | Hugging Face |
| Supermix v96 (promocionado por defecto) | no disponible | no disponible | MIT (presumible) | Hugging Face |
| Modelos transformers pequenos tipo GPT-2 small | 124 M | 1.024 tokens | MIT | Amplia |

No disponible para una comparativa rigurosa con modelos de la misma categoría.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo clasifica como experimental y mantiene `v96_physio_neurogenesis.selected.pt` como promocionado por defecto. No se recomienda su uso en producción sin validación adicional.
- Tamaño muy reducido: 36,6 millones de parámetros totales y 9,1 millones activos limitan severamente la calidad de generación frente a modelos de miles de millones de parámetros.
- Evaluación interna: los benchmarks reportados son suites propias del autor (41 y 82 tareas) y no estándares de la comunidad; no son comparables con MMLU, HumanEval o GSM8K.
- Idiomas no documentados: no se especifica qué idiomas soporta ni la calidad en castellano.
- Contexto no documentado: se desconoce la longitud máxima de contexto, lo que impide planificar casos de uso con ventanas largas.
- Riesgo de alucinación: no evaluado de forma independiente; en modelos de este tamaño el riesgo es elevado.
- Sesgos: no documentados.
- Formato de pesos propietario del proyecto (`.pt`): requiere PyTorch y no es directamente compatible con ecosistemas como llama.cpp u Ollama.
- Licencia MIT: permite uso comercial, pero al tratarse de un modelo experimental sin garantías de calidad, el uso comercial no está respaldado por evaluaciones independientes.
- Dependencia del repositorio GitHub del autor para scripts de ejecución (`example_usage.py`, `scf bench`), lo que añade riesgo de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Kai9987kai/supermix-v98
- Repositorio GitHub del proyecto: https://github.com/kai9987kai/Supermix
- Commit de integración de runtime: https://github.com/kai9987kai/Supermix/commit/7feb8e0e90bcdb8d7d009fd7da12928df6a661de
- Modelo base: https://huggingface.co/Kai9987kai/supermix-v97
