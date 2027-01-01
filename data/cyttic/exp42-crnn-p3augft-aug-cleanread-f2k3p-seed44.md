# cyttic/exp42-crnn-p3augft-aug-cleanread-f2k3p-seed44

## Resumen

`exp42-crnn-p3augft-aug-cleanread-f2k3p-seed44` es un modelo de reconocimiento de texto manuscrito (HTR) desarrollado por el autor `cyttic` dentro de la serie experimental "exp42" o "Pinkas pilot". Se trata de un lector CRNN (red neuronal convolucional recurrente) con cabeza CTC, afinado (finetune) sobre el checkpoint previo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f2k3p-llmgen-50k-seed44` con semilla 44, entrenado con 83 líneas reales del corpus Pinkas.

El modelo resuelve la transcripción automática de texto manuscrito histórico (líneas de libros de actas de la comunidad judía del dataset Pinkas), un caso de uso típico de humanidades digitales. Es relevante porque el dataset Pinkas está publicado en Zenodo (2019) bajo CC-BY-4.0 y este run documenta métricas concretas de validación (CER 0,1467 y WER 0,4724 sobre 108 líneas de 3 páginas held-out), lo que permite reproducir y comparar el experimento.

El modelo tiene 5.329.926 parámetros de pesos completos, se distribuye en formato `safetensors` bajo licencia MIT y no incluye información sobre arquitectura interna, idiomas o pipeline en los metadatos del Hub. Su propósito es claramente experimental y acotado a un dominio muy específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con cabeza CTC (información del nombre y la model card; detalles internos no disponibles) |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un CRNN (convolutional recurrent neural network) con salida CTC para reconocimiento de texto manuscrito, según indica el propio identificador y la descripción del autor ("crnn CTC reader"). No se dispone de detalles sobre el número de capas convolucionales, tipo de capa recurrente (LSTM/GRU) ni dimensiones del cuello CTC, ya que la model card no los explicita.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f2k3p-llmgen-50k-seed44` y realiza un afinado con 83 líneas reales del corpus Pinkas, semilla 44. Se aplicó aumento de datos en entrenamiento mediante el módulo `exp42_pinkas/pinkas_augment.py`, configurado con "A1 rotation fold 2". Las páginas retenidas para evaluación son `pinkas:Page 112_2`, `Page 127_2`, `Page 131_1`, `Page 116_2`, `Page 105_2` y `Page 113_1`. Se reportan métricas sobre 3 páginas de desarrollo (108 líneas, contraste estirado, decodificación greedy). No hay información sobre RLHF/DPO ni sobre número total de tokens de entrenamiento.

## Capacidades

- Reconocimiento de texto manuscrito en líneas del dataset Pinkas (transcripción de imágenes a texto).
- Decodificación greedy sobre la salida CTC.
- Afinado sobre un dominio concreto (libros de actas Pinkas) con 83 líneas reales.
- Aumento de datos de rotación durante el entrenamiento (configuración A1).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se listan idiomas en los metadatos).
- Capacidades de visión, audio o thinking: no disponibles (no hay evidencia de ello; el modelo es de reconocimiento de texto).

## Casos de uso

- Transcripción de líneas manuscritas de libros de actas históricos: el modelo está afinado específicamente sobre líneas Pinkas y puede integrarse en un pipeline de OCR para digitalizar registros de la comunidad judía recogidos en el dataset citado.
- Evaluación de experimentos de HTR: con un CER de 0,1467 y un WER de 0,4724 sobre 108 líneas, sirve como línea base reproducible para comparar variantes de entrenamiento (semillas, aumentos, checkpoints previos) en el mismo corpus.
- Investigación en humanidades digitales: investigadores que trabajen con el dataset Pinkas pueden usar este checkpoint como punto de partida y afinarlo con más líneas de su colección para mejorar la transcripción de sus páginas.
- Fine-tuning posterior por dominio: al distribuirse como safetensors con 5,3 M de parámetros y licencia MIT, es viable continuar el entrenamiento en corpus pequeños adicionales (por ejemplo, otras colecciones históricas con anotación a nivel de línea) sin restricciones de licencia.
- Prototipado de sistemas de lectura de manuscritos en entornos con recursos limitados: con ~5,3 M de parámetros, la inferencia es barata y puede ejecutarse en CPU, lo que permite experimentar con preprocesado (contraste estirado, rotaciones) antes de escalar.
- Referencia interna para ablations: el modelo documenta la semilla 44, el checkpoint base y la configuración de aumento, por lo que resulta útil como punto de comparación en experimentos controlados sobre aumento de datos (por ejemplo, con y sin rotación).

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| CER | 0,1467 | Dev: 3 páginas, 108 líneas, contraste estirado, greedy |
| WER | 0,4724 | Dev: 3 páginas, 108 líneas, contraste estirado, greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; con 5,3 M de parámetros (en fp32 ≈ 21 MB de pesos) la huella es muy reducida y previsiblemente inferior a 1 GB.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente.
- Cabe en GPU consumer: sí, por tamaño de parámetros; no se especifican requisitos mínimos.
- Cabe en CPU: previsiblemente sí, aunque no está confirmado en la model card.
- Opciones de despliegue: no disponibles; el repo solo incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados para este modelo en la información proporcionada. Los modelos de la misma serie (por ejemplo, el checkpoint base `exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f2k3p-llmgen-50k-seed44`) no tienen métricas accesibles en la información disponible.

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponible |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-cleanread-f2k3p-seed44 | 5.329.926 | No disponible | CER 0,1467 / WER 0,4724 (dev) | MIT | Hugging Face |
| exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f2k3p-llmgen-50k-seed44 | No disponible | No disponible | No disponible | No disponible | Hugging Face (referenciado) |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Dominio muy restringido: entrenado con 83 líneas reales de Pinkas, no hay evidencia de generalización a otros corpus manuscritos.
- Métricas moderadas: CER 0,1467 y WER 0,4724 sobre dev indican un error sustancial por línea; no apto para transcripción de precisión sin revisión humana.
- Dependencia del preprocesado: las métricas se reportan con "contraste estirado"; el rendimiento fuera de ese preprocesado no está documentado.
- Idiomas y cobertura: no se listan idiomas en los metadatos; no debe asumirse soporte más allá del dominio Pinkas.
- Sesgos: no disponibles; no hay análisis de sesgo publicado.
- Riesgo de alucinación: en un modelo CTC de OCR el riesgo se manifiesta como sustituciones e inserciones de caracteres, no como texto inventado a nivel semántico, pero las métricas reflejan errores notables.
- Licencia MIT: permite uso comercial, aunque el dataset Pinkas subyacente está bajo CC-BY-4.0 y puede requerir atribución en productos derivados.
- En reproducción: solo se documentan 3 páginas de dev; no hay conjunto de test independiente publicado en la model card.
- Uso en producción: no recomendado sin validación propia en el dominio objetivo y sin revisión humana de las transcripciones.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-cleanread-f2k3p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f2k3p-llmgen-50k-seed44
- Dataset citado: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); sin URL directa en la información proporcionada.
