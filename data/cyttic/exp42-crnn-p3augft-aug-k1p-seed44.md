# cyttic/exp42-crnn-p3augft-aug-k1p-seed44

## Resumen

`cyttic/exp42-crnn-p3augft-aug-k1p-seed44` es un modelo de reconocimiento de texto en manuscrito histórico basado en una arquitectura CRNN (red convolucional recurrente) con cabecera CTC, entrenado por el usuario `cyttic` dentro de una serie experimental ("exp42", "Pinkas pilot") para la lectura automática de documentos del dataset Pinkas. El modelo se obtiene mediante ajuste fino (*finetune*) a partir del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k1p-llmgen-50k`, con semilla 44 y solo 12 líneas reales del corpus Pinkas procedentes de una única página de adaptación.

Con 5.329.926 parámetros, es un modelo compacto especializado en transcripción línea a línea de manuscritos, no un modelo generativo generalista. Su relevancia radica en que documenta un experimento de adaptación de dominio con pocos datos y aumento (*augmentation*) activado en tiempo de entrenamiento, con métricas publicadas en el conjunto de desarrollo (CER 0,4238 y WER 0,9460 sobre 3 páginas y 108 líneas), lo que permite reproducir y comparar estrategias de transferencia en reconocimiento de escritura histórica.

La licencia CC-BY-NC-SA-4.0 restringe el uso comercial y obliga a compartir igual, por lo que su ámbito natural es la investigación en humanidades digitales y OCR histórico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de transcripcion linea a linea, no de contexto extendido) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscritos del dataset Pinkas) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema CRNN + CTC: un extractor convolucional procesa la imagen de una línea de texto manuscrito, una capa recurrente modela la secuencia resultante y una cabecera CTC emite la transcripción sin necesidad de segmentación por caracteres. El checkpoint se inicializa desde `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k1p-llmgen-50k` y se ajusta con 12 líneas reales del corpus Pinkas correspondientes a una página de adaptación, con semilla 44. El número total de tokens de entrenamiento y la composición completa del dataset no están disponibles en la información proporcionada.

Destaca el uso de aumento de datos durante el entrenamiento (`exp42_pinkas/pinkas_augment.py`), activado en este run, y la procedencia del checkpoint base, que combina glifos Pinkas con generación mediante LLM. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

El conjunto de desarrollo empleado para evaluar consta de 3 páginas (108 líneas) con contraste estirado y decodificación voraz (*greedy*), lo que hay que tener en cuenta al interpretar las métricas.

## Capacidades

- Reconocimiento óptico de escritura manuscrita (OCR/HWR) a nivel de línea mediante decodificación CTC.
- Transcripción de manuscritos históricos del dominio Pinkas (documentos de registro comunitario).
- Adaptación a dominio mediante ajuste fino con muy pocos datos (12 líneas reales en este run).
- Robustez parcial frente a variaciones mediante aumento de datos en entrenamiento.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo *thinking*, visión general, audio: no disponible.

## Casos de uso

- Digitalización de registros comunitarios históricos (Pinkas): el modelo transcribe líneas manuscritas de estos documentos, y su especialización en el dominio permite integrarlo en flujos de preservación documental junto a un detector de líneas previo.
- Investigación en humanidades digitales: sirve como punto de partida reproducible (semilla y métricas documentadas) para comparar estrategias de ajuste fino con pocos datos y aumento de datos.
- Generación de transcripciones auxiliares para revisión humana: con CER 0,4238, la salida es útil como borrador que un paleógrafo corrige, no como transcripción final automática.
- Experimentación con transferencia de dominio: el checkpoint base (`exp42-crnn-p3pre-aug-pinkasglyph-k1p-llmgen-50k`) y este ajuste permiten medir el efecto de pocas líneas reales sobre el rendimiento.
- Evaluación de técnicas de aumento de datos en OCR histórico: el run activa `pinkas_augment.py`, por lo que se puede contrastar contra runs sin aumento de la misma serie.
- Prototipado de pipelines CRNN+CTC: al tener solo 5,3 M de parámetros y formato safetensors, es ligero para pruebas de integración en pipelines de OCR en CPU o GPU modesta.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,4238 | Dev: 3 paginas, 108 lineas, contraste estirado, decodificacion greedy |
| WER | 0,9460 | Dev: 3 paginas, 108 lineas, contraste estirado, decodificacion greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el modelo es un sistema OCR especializado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5,3 M de parámetros el peso en precisión completa ocupa del orden de decenas de MB, por lo que la huella de memoria será muy reducida (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna sería suficiente.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer actual e incluso en CPU, aunque no hay datos oficiales de latencia.
- Opciones de despliegue: no disponible; el repo contiene `model.safetensors` y no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-p3augft-aug-k1p-seed44` | 5.329.926 | no aplica (linea a linea) | CER 0,4238 / WER 0,9460 en dev propio | CC-BY-NC-SA-4.0 | Hugging Face |
| `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k1p-llmgen-50k` (checkpoint base) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Otros modelos CRNN+CTC para OCR historico | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial y obligación de compartir igual; hay que revisar su compatibilidad con el proyecto antes de desplegarlo.
- El conjunto de evaluación es muy pequeño (3 páginas, 108 líneas) y con preprocesado específico (contraste estirado) y decodificación voraz; las métricas no son necesariamente representativas de otros documentos.
- CER de 0,4238 y WER de 0,9460 indican una calidad baja para uso directo en producción: requiere revisión humana o posprocesado.
- Ajuste fino con solo 12 líneas reales de una página: riesgo alto de sobreajuste al documento y de generalización limitada.
- No se documentan sesgos, idiomas soportados ni comportamiento fuera del dominio Pinkas.
- Riesgo de alucinación en la decodificación CTC: el modelo puede emitir secuencias plausibles en zonas ilegibles o con ruido.
- No hay información sobre cuantizaciones ni sobre formatos de despliegue listos para producción.
- Repositorio sin descargas ni likes y con tamaño de 0.0 GB reportado en el Hub, por lo que conviene verificar la integridad de los artefactos antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-k1p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k1p-llmgen-50k
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); enlace directo no disponible en la información proporcionada.
