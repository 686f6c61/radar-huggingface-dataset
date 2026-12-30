# cyttic/exp45-vit-pinkas-ft-f0k3p-p3-old-preseed43-seed43

## Resumen

`exp45-vit-pinkas-ft-f0k3p-p3-old-preseed43-seed43` es un modelo de visión por computador para reconocimiento óptico de escritura manuscrita histórica (HTR, *handwritten text recognition*) entrenado por el usuario de Hugging Face `cyttic`. Se trata de un *fine-tune* de un modelo previo de la misma familia (`cyttic/exp45-vit-pinkas-pre-f0k3p-p3-preseed43`) sobre el conjunto de datos Pinkas, un corpus de manuscritos hebreos históricos procedentes de libros de registro comunitarios (*pinkasim*), publicado en Zenodo en 2019 por Rabaev, Kurar Barakat y El-Sana bajo licencia CC-BY-4.0.

El modelo sigue una arquitectura Vision Transformer (ViT) acoplada a un decodificador CTC para transcripción de líneas de texto, con un total de 88.496.664 parámetros según los metadatos del Hub. Es un experimento de investigación de escala pequeña: se ha ajustado con 108 líneas reales repartidas en 3 páginas de adaptación, con aumento de datos activado durante el entrenamiento, y alcanza un CER de 0,1985 y un WER de 0,6237 en el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado y decodificación voraz).

Su relevancia es estrictamente académica: sirve como punto de referencia reproducible (semilla 43, partición concreta de páginas retenidas) para estudiar adaptación de dominio en HTR sobre escritura hebrea histórica, no como modelo de producción generalista. No es un modelo de lenguaje: no genera texto libre ni conversa, sino que transcribe secuencias de caracteres a partir de imágenes de líneas manuscritas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza de decodificacion CTC |
| Parametros totales | 88.496.664 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF, ONNX ni cuantizadas) |
| Idiomas soportados | no disponible oficialmente; el corpus de entrenamiento contiene texto manuscrito en hebreo historico (Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamano del repo: 0,4 GB) |

## Arquitectura y entrenamiento

El modelo es un *fine-tune* de `cyttic/exp45-vit-pinkas-pre-f0k3p-p3-preseed43` con semilla 43, identificado en la model card como el *run* `ft_f0k3p_P3_old_ps43_s43` del piloto Pinkas (exp42). Utiliza un codificador ViT que procesa la imagen de una línea manuscrita y una cabeza CTC que emite la secuencia de caracteres sin necesidad de segmentación previa de palabras o glifos, una configuración habitual en HTR de línea completa.

El ajuste se realizó sobre 108 líneas reales distribuidas en 3 páginas de adaptación del corpus Pinkas, con aumento de datos activo (`exp42_pinkas/pinkas_augment.py`) y un pliegue de rotación A1 (fold 0). Las páginas retenidas para evaluación son `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. No se documenta en la información disponible el número de tokens de imagen, la composición completa del dataset de preentrenamiento, ni si se emplearon técnicas de RLHF/DPO (poco habituales en HTR). Tampoco se describe ninguna innovación técnica adicional más allá del esquema ViT + CTC con aumento geométrico y de contraste.

## Capacidades

- Transcripción de líneas de escritura manuscrita histórica en hebreo (HTR de línea completa) mediante decodificación CTC.
- Reconocimiento de caracteres sin segmentación explícita de glifos o palabras.
- Etapa de adaptación de dominio sobre un corpus pequeño (108 líneas / 3 páginas), pensada para especializar un modelo previo en un estilo caligráfico concreto.
- Aumento de datos geométrico y de contraste incorporado en el entrenamiento, lo que mejora la robustez frente a variaciones de rotación y contraste.
- Soporte de *tool calling* / *function calling*: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el corpus documentado es hebreo histórico.
- Capacidades especiales (modo razonamiento, visión genérica, audio): no disponible; el único dominio es la transcripción de líneas manuscritas.

## Casos de uso

- Digitalización de libros de registro comunitarios (*pinkasim*): el modelo puede integrarse en un pipeline OCR/HTR que reciba imágenes de líneas recortadas y devuelva transcripciones, aprovechando su especialización en el estilo caligráfico del corpus Pinkas.
- Extracción de nombres, fechas y anotaciones en archivos históricos hebreos: útil para proyectos de preservación documental que necesiten una primera pasada de transcripción asistida por humano.
- Investigación en adaptación de dominio para HTR: sirve como punto de partida reproducible (mismo seed, misma partición) para comparar estrategias de *fine-tuning* con pocos datos sobre 108 líneas.
- Generación de datos para búsqueda indexada: las transcripciones pueden alimentar índices de texto completo sobre manuscritos digitalizados, aunque el WER de 0,6237 exige revisión humana posterior.
- Evaluación comparativa de decodificadores CTC: el modelo permite medir el impacto de estrategias de decodificación voraz frente a *beam search* o modelos de lenguaje externos, partiendo de un CER de referencia de 0,1985.
- Reproducción de experimentos de aumento de datos: el pipeline `pinkas_augment.py` puede reutilizarse para validar cómo afecta la rotación (pliegue A1) y el estiramiento de contraste a la precisión en páginas retenidas.
- Prototipado en entornos con recursos limitados: con 88,5 M de parámetros y 0,4 GB de pesos, el modelo puede ejecutarse en GPU de gama media, lo que lo hace apropiado para pruebas de laboratorio.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Condiciones |
|---|---|---|---|
| CER | 0,1985 | Dev (3 paginas, 108 lineas) | Contraste estirado, decodificacion voraz |
| WER | 0,6237 | Dev (3 paginas, 108 lineas) | Contraste estirado, decodificacion voraz |

No se han publicado resultados de benchmarks en la información disponible más allá de las métricas de desarrollo indicadas (CER y WER) en la model card. No hay datos comparativos con MMLU, HumanEval, GSM8K ni otros benchmarks estándar, dado que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 88.496.664 parámetros, en FP32 el peso ronda los 354 MB y en FP16/BF16 unos 177 MB, más el *overhead* de activaciones del ViT, que depende de la resolución de entrada y del tamaño del lote. El repositorio ocupa 0,4 GB.
- GPU recomendadas: no documentadas por el autor. Por tamaño de modelo, cualquier GPU consumer con al menos 4 GB de VRAM debería ser suficiente (por ejemplo RTX 3060, RTX 4060, RTX 4090), así como A100, H100 o L4 para inferencia por lotes.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU moderna con 4 GB o más de VRAM; no se aportan mediciones concretas.
- Opciones de despliegue: no se documentan. Al ser un modelo de visión en `safetensors`, sería desplegable con librerías que cargan ViT/CTC (PyTorch, Transformers si la arquitectura está registrada), pero no hay confirmación en la información disponible de soporte en vLLM, llama.cpp, Ollama ni TGI, que no son adecuadas para un modelo de visión HTR.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Dominio | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `cyttic/exp45-vit-pinkas-ft-f0k3p-p3-old-preseed43-seed43` | 88,5 M | HTR hebreo historico (Pinkas) | Imagen de linea manuscrita | CER 0,1985 / WER 0,6237 (dev) | MIT | Hugging Face |
| `cyttic/exp45-vit-pinkas-pre-f0k3p-p3-preseed43` (modelo base del fine-tune) | no disponible | HTR hebreo historico (Pinkas) | Imagen de linea manuscrita | no disponible | no disponible | Hugging Face |
| Alternativas generalistas de HTR (p. ej. Kraken, Transkribus) | no disponible | HTR multiescritura | Imagen de linea | no disponible | propietarias o AGPL segun caso | parcialmente publicas |

No se dispone de datos suficientes para una comparativa cuantitativa rigurosa con modelos de la misma categoría. La única comparación directa documentada es con el modelo previo del que deriva este *fine-tune*.

## Limitaciones y advertencias

- Sesgo de dominio: entrenado exclusivamente sobre el corpus Pinkas (manuscritos hebreos históricos de libros de registro), por lo que su comportamiento fuera de ese estilo caligráfico y ese idioma no está garantizado.
- Riesgo de error de transcripción elevado: el WER de 0,6237 en desarrollo implica que más de la mitad de las palabras no coinciden exactamente con la referencia, lo que obliga a revisión humana en cualquier uso documental.
- Tamaño de evaluación reducido: el conjunto de desarrollo tiene solo 3 páginas y 108 líneas, por lo que las métricas tienen alta varianza y no son representativas de un uso general.
- No es un modelo de lenguaje: no genera texto libre, no responde instrucciones ni soporta *tool calling*; cualquier expectativa de uso conversacional es inadecuada.
- Licencia MIT: permisiva para uso comercial del código y pesos, pero el corpus de entrenamiento (Pinkas Dataset, Zenodo 2019) está bajo CC-BY-4.0, lo que puede implicar obligaciones de atribución sobre los datos subyacentes.
- Metadatos incompletos: no se documentan idiomas oficiales, pipeline, tipos de cuantización ni procedimiento de entrenamiento detallado (tokens, composición del dataset, técnicas de optimización).
- Peso de investigación: 0 descargas y 0 *likes* en el momento de la consulta, sin señales de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-ft-f0k3p-p3-old-preseed43-seed43
- Modelo base del *fine-tune*: https://huggingface.co/cyttic/exp45-vit-pinkas-pre-f0k3p-p3-preseed43
- Corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): referencia citada en la model card, sin URL directa en la información disponible.
