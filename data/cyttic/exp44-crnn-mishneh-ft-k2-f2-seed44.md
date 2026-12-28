# cyttic/exp44-crnn-mishneh-ft-k2-f2-seed44

## Resumen
`exp44-crnn-mishneh-ft-k2-f2-seed44` es un modelo de reconocimiento de texto manuscrito (HTR, *Handwritten Text Recognition*) especializado en escritura hebrea sefardí del siglo XV, concretamente en el manuscrito *Mishneh Torah* conservado en la British Library (Or. 10037). Lo publica el usuario `cyttic` dentro del experimento `exp44`, cuyo objetivo es validar un método de entrenamiento con páginas no etiquetadas. El modelo emplea una arquitectura CRNN (red convolucional recurrente) con decodificación CTC, un esquema clásico y compacto para reconocimiento de líneas de texto manuscrito.

El modelo es un *finetune* del checkpoint previo `cyttic/exp44-crnn-mishneh-pre-k2-f2-seed44` (semilla 44, *fold* 2), entrenado sobre 153 líneas transcritas de dos páginas del manuscrito. Con 5,33 millones de parámetros, está pensado como modelo de lectura de líneas, no como un LLM generativo: no hay chat, ni tool calling, ni contexto conversacional. Su relevancia es de nicho: documenta una metodología reproducible de HTR sobre hebreo sefardí histórico y publica métricas de desarrollo (CER 0,0347, WER 0,1472 en modo greedy).

La información disponible es limitada: el repositorio pesa 0,0 GB según el Hub, no se publican datos de entrenamiento ni imágenes, y no consta `pipeline` declarado. La licencia es MIT sobre los pesos, mientras que las transcripciones de origen están bajo CC BY-SA 4.0 y las imágenes pertenecen a la British Library / National Library of Israel (proyecto Ktiv).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas, no generativo) |
| Tipos de cuantización | no disponible; el repo publica pesos en `safetensors` |
| Idiomas soportados | hebreo (escritura sefardí manuscrita del manuscrito *Mishneh Torah*); no se declaran otros |
| Licencia | MIT (pesos); transcripciones de origen CC BY-SA 4.0 |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento
Se trata de una CRNN (red neuronal convolucional y recurrente) con cabeza CTC, el patrón estándar en HTR de líneas: extractor convolucional sobre la imagen de la línea seguido de una secuencia recurrente y salida CTC. El modelo es un *finetune* del checkpoint previo `cyttic/exp44-crnn-mishneh-pre-k2-f2-seed44`, identificado en la model card como `a_f2_ft_s44` (semilla 44, *fold* 2), y forma parte del experimento `exp44`, denominado "método de páginas no etiquetadas" (*unlabelled-pages method*).

Los datos de entrenamiento declarados son 153 líneas transcritas procedentes de dos páginas del manuscrito. Las transcripciones provienen del grupo de hebreo de la HTR Winter School 2025 (coordinado por Bianca Plattner) y están publicadas bajo CC BY-SA 4.0; las imágenes proceden de la British Library / National Library of Israel (proyecto Ktiv). La model card indica explícitamente que las imágenes de línea y los conjuntos sintéticos no se publican en el repositorio. No se detallan hiperparámetros, número de pasos, composición exacta del conjunto sintético, ni si hubo aumentación de datos o técnicas de decodificación especulativa.

## Capacidades
- Reconocimiento de texto manuscrito en líneas de hebreo sefardí del manuscrito *Mishneh Torah* (British Library, Or. 10037, siglo XV).
- Transcripción de línea completa a texto Unicode, con decodificación CTC en modo greedy (métricas publicadas con esa configuración).
- Salida de hipótesis de transcripción con métricas de calidad documentadas: CER 0,0347 y WER 0,1472 en las dos páginas de desarrollo.
- No hay soporte de tool calling ni de function calling: no es un modelo de lenguaje generativo.
- No hay soporte de agentes, razonamiento multi-paso ni modo de razonamiento (*think*).
- No se declaran capacidades multilingües más allá del hebreo del manuscrito; no hay visión generalista, audio ni otras modalidades.
- No se declara capacidad de segmentación de página ni de detección de líneas: la unidad de trabajo indicada es la línea.

## Casos de uso
- Transcripción asistida de manuscritos hebreos históricos: el modelo enlaza directamente con el repositorio de transcripciones `HTR-School-Vienna/2025-hebrew` y sirve como línea base de HTR para el manuscrito Or. 10037, con la ventaja de haber sido entrenado sobre 153 líneas de ese mismo códice.
- Investigación en filología hebrea: los resultados CER 0,0347 y WER 0,1472 permiten estimar el esfuerzo de revisión manual de dos páginas de desarrollo antes de escalar a la transcripción completa.
- Reproducción experimental: el repositorio forma parte del experimento `exp44` y de la secuencia de checkpoints `pre-k2-f2-seed44` → `ft-k2-f2-seed44`, por lo que es útil para replicar la metodología de páginas no etiquetadas sobre otros códices.
- Validación de pipelines HTR: al ser un modelo CRNN-CTC de 5,33 M de parámetros y pesos en `safetensors`, se puede integrar en flujos de segmentación de línea + reconocimiento + postprocesado de vocabulario hebreo.
- Generación de datos etiquetados a bajo coste: los resultados de decodificación greedy pueden utilizarse como etiquetas preliminares para revisión humana en colecciones del proyecto Ktiv.
- Documentación de patrimonio cultural: soporte a proyectos de digitalización de la British Library / National Library of Israel con una licencia permisiva (MIT) en los pesos.
- Comparativa metodológica en HTR: punto de referencia para comparar técnicas de entrenamiento semisupervisado sobre manuscritos con pocas líneas transcritas (153 líneas en este caso).

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Páginas de desarrollo (2 páginas, 152 líneas, decodificación greedy) | CER | 0,0347 |
| Páginas de desarrollo (2 páginas, 152 líneas, decodificación greedy) | WER | 0,1472 |

No se han publicado resultados de benchmarks en la información disponible más allá de las métricas de desarrollo anteriores, ni comparaciones con modelos externos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5,33 millones de parámetros en `safetensors`, el requisito de memoria de pesos es del orden de decenas de MB en precisión completa, aunque no se especifica el tamaño de las imágenes de entrada ni el coste de activaciones.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU de consumo posterior a 2015 debería acomodar los pesos, aunque no hay datos de referencia del autor.
- Cabe en GPU de consumo: probable por número de parámetros (5,33 M), sin confirmación documentada.
- Opciones de despliegue: no se indican en la model card (no hay `pipeline` declarado, ni configuración de `vLLM`, `llama.cpp`, `Ollama` o `TGI`). El formato de pesos es `safetensors`, lo que sugiere inferencia con bibliotecas de PyTorch o similar, pero no se detalla.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `exp44-crnn-mishneh-ft-k2-f2-seed44` | 5,33 M | no aplica (HTR de líneas) | CER 0,0347 / WER 0,1472 en 2 páginas de desarrollo | MIT | Hugging Face |
| `cyttic/exp44-crnn-mishneh-pre-k2-f2-seed44` | no disponible | no aplica | no disponible | no disponible | Hugging Face (referenciado como checkpoint previo) |
| Otros modelos HTR hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias
- Alcance muy restringido: el modelo está entrenado con 153 líneas transcritas de dos páginas de un único manuscrito, por lo que no hay garantía de generalización a otras manos, épocas, formatos de página u otros códices hebreos.
- Dominio concreto: la model card no declara cobertura de otros idiomas ni de otros sistemas de escritura.
- Métricas limitadas: el rendimiento solo se publica en dos páginas de desarrollo (152 líneas) con decodificación greedy; no hay conjunto de test independiente ni intervalos de confianza.
- Riesgo de sobreajuste al texto del *Mishneh Torah* y a su vocabulario; las salidas pueden presentar errores de palabras (WER 0,1472 frente a CER 0,0347) por confusiones de caracteres en las raíces hebreas.
- No reproduce imágenes de línea ni conjuntos sintéticos en el repositorio, lo que dificulta la verificación independiente de las métricas.
- Dependencia de datos de terceros: las imágenes son de la British Library / National Library of Israel (proyecto Ktiv) y las transcripciones están bajo CC BY-SA 4.0, con la obligación de compartir-al-igual que eso implica si se redistribuyen esas transcripciones.
- Licencia MIT en los pesos, pero el uso sobre imágenes de colecciones institucionales puede requerir permisos adicionales según los términos de cada institución; no se detalla en la model card.
- Sin `pipeline` declarado, sin idiomas declarados en los metadatos y con 0 descargas y 0 likes en el Hub en el momento de la consulta.
- Repositorio de 0,0 GB según el Hub, lo que sugiere una publicación mínima sin datos de entrenamiento ni scripts de inferencia documentados.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-ft-k2-f2-seed44
- Checkpoint previo del que parte el finetune: `cyttic/exp44-crnn-mishneh-pre-k2-f2-seed44` (referenciado en la model card, sin URL directa en la información proporcionada)
- Repositorio de transcripciones de la HTR Winter School 2025 (grupo de hebreo): https://github.com/HTR-School-Vienna/2025-hebrew (CC BY-SA 4.0)
- Imágenes del manuscrito: British Library / National Library of Israel, proyecto Ktiv (sin URL directa en la información proporcionada)
