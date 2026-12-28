# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f1k3p-llmgen-50k-seed44

## Resumen

`exp42-crnn-p3pre-aug-pinkasglyph-unlab-f1k3p-llmgen-50k-seed44` es un modelo de reconocimiento óptico de caracteres (OCR) sobre escritura manuscrita hebrea histórica, desarrollado por el autor `cyttic`. Se trata de una red neuronal convolucional-recurrente (CRNN) con función de pérdida CTC, entrenada desde cero para transcribir líneas de texto procedentes de documentos manuscritos del corpus Pinkas (siglos XVI-XVIII), un conjunto de protocolos comunitarios judíos manuscritos en hebreo cursivo.

El modelo resuelve el problema del reconocimiento de texto en manuscritos hebreos históricos, un dominio de especial dificultad por la variabilidad caligráfica, la ausencia de espacios tipográficos y la baja calidad de los escaneos. Con 5.329.926 parámetros se trata de un modelo compacto orientado a la inferencia sobre imágenes de líneas ya segmentadas, no a texto libre ni a tareas generativas.

Su relevancia radica en su carácter experimental: forma parte de la serie `exp42` del autor y se entrenó con aumento de datos (rotación A1) sobre el conjunto sintético `cyttic/heb-pinkasglyph-unlab-f1k3p-llmgen-50k` generado mediante LLM. El modelo reporta un CER de 0,2523 y un WER de 0,7412 sobre tres páginas de desarrollo (108 líneas) con decodificación greedy. Es, por tanto, un punto de partida reproducible para investigar OCR histórico en hebreo, no una solución lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificación CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión sobre imagen de línea) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (manuscrito histórico; no se documentan otros) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una CRNN con cabeza CTC: las capas convolucionales extraen características de la imagen de la línea, las recurrentes modelan la secuencia temporal y la capa CTC resuelve la alineación sin segmentación por carácter. El entrenamiento se realizó desde cero (*pretrain from scratch*), sin inicialización a partir de un modelo preentrenado.

El conjunto de datos de entrenamiento es el conjunto sintético `cyttic/heb-pinkasglyph-unlab-f1k3p-llmgen-50k`, con aumento de datos activado en tiempo de entrenamiento (rotación A1 *fold 1*, según `exp42_pinkas/pinkas_augment.py`). Las páginas retenidas (*held-out*) del corpus Pinkas son `Page 130_2`, `Page 115_1`, `Page 121_2`, `Page 130_1`, `Page 107_1` y `Page 122_1`. La evaluación en desarrollo se realizó sobre 3 páginas (108 líneas), con estiramiento de contraste de la imagen y decodificación greedy. La model card no documenta el número total de tokens ni la composición del dataset, ni fases de RLHF/DPO (no aplica a un modelo de OCR).

## Capacidades

- Reconocimiento de texto manuscrito hebreo histórico sobre imágenes de línea.
- Transcripción a nivel de línea con alineación CTC (sin segmentación previa por palabra o carácter).
- Salida con métricas de error de carácter (CER) y de palabra (WER) documentadas.
- Entrenamiento con aumento de datos (rotación) para robustez frente a inclinación del trazo.
- No soporta *tool calling*, agentes, razonamiento multi-paso ni capacidades multilingües documentadas.
- No dispone de modo *thinking* ni capacidad de visión generativa (no es un modelo multimodal de texto libre).

## Casos de uso

- Digitalización de archivos históricos hebreos: transcribir líneas de protocolos comunitarios del corpus Pinkas para catalogación y búsqueda textual en bibliotecas y archivos.
- Investigación en OCR histórico: servir como línea base reproducible (semilla 44, configuración documentada) para comparar experimentos de aumento de datos o arquitecturas alternativas.
- Generación de ground truth asistida: producir transcripciones preliminares de líneas que un paleógrafo revisa y corrige manualmente, reduciendo el tiempo de transcripción.
- Análisis de corpus de manuscritos: convertir imágenes segmentadas en texto para estudios cuantitativos de vocabulario, fechas o formularios legales.
- Evaluación de pipelines de OCR: usar el modelo y sus métricas publicadas (CER 0,2523 / WER 0,7412) como referencia en pruebas de integración de sistemas de reconocimiento documental.
- Investigación sobre datos sintéticos: evaluar el impacto del conjunto sintético `heb-pinkasglyph-unlab-f1k3p-llmgen-50k` en la generalización a documentos reales retenidos.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER | 0.2523 |
| WER | 0.7412 |

No se han publicado resultados de benchmarks públicos (MMLU, HumanEval, etc.) en la información disponible; esos benchmarks no son aplicables a un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información, aunque con 5,33 M de parámetros el modelo es muy ligero y cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; también es viable en CPU para lotes pequeños.
- Cabe en GPU de consumo (RTX 3060, RTX 4090, etc.) sin dificultad dado su tamaño.
- Opciones de despliegue: no se documentan framework específico; al publicarse en `safetensors` requerirá un código de inferencia compatible con PyTorch o equivalente.
- Latencia y throughput estimados: no disponibles en la información.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-...-seed44` | 5,33 M | OCR hebreo manuscrito (líneas) | no aplica | MIT | Hugging Face |
| Alternativas de OCR histórico hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de otros modelos comparables de la misma familia o tarea.

## Limitaciones y advertencias

- Rendimiento modesto: CER de 0,2523 y WER de 0,7412 sobre desarrollo indican que cerca de una de cada cuatro letras y tres de cada cuatro palabras se transcriben incorrectamente; no es adecuado para uso en producción sin revisión humana.
- Depende de segmentación previa: solo procesa líneas ya recortadas; errores en la segmentación degradan el resultado.
- Dominio y sesgo: entrenado únicamente con el corpus Pinkas y datos sintéticos generados por LLM; la generalización a otros escribas, periodos o estilos no está documentada.
- No se documenta el número de idiomas ni de caracteres del vocabulario de salida.
- Riesgo de alucinación de caracteres en zonas de imagen de baja calidad o con manchas, inherente a los modelos CTC.
- Licencia MIT permisiva para uso comercial, pero sin garantías ni documentación de soporte; el modelo es experimental (0 descargas, 0 likes en el momento de la consulta).
- Tamaño del repositorio indicado como 0.0 GB en los metadatos, lo que sugiere un artefacto muy pequeño o una medición redondeada; conviene verificar la integridad de los pesos antes de usarlos.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f1k3p-llmgen-50k-seed44
- Conjunto de datos sintético: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-unlab-f1k3p-llmgen-50k
- Corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0): referencia citada en la model card, sin enlace directo en la información disponible.
