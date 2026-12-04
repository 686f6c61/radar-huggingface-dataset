# cyttic/exp42-ctc-b2-p3ft-k1p

## Resumen

exp42-ctc-b2-p3ft-k1p es un modelo de reconocimiento óptico de caracteres (OCR) especializado en manuscritos hebreos históricos, concretamente en los denominados Pinkas (registros comunitarios judíos). Lo desarrolla el grupo cyttic y se distribuye con licencia MIT en Hugging Face. No es un modelo de lenguaje generativo: es un lector CTC basado en Vision Transformer (ViT) que transcribe líneas de texto manuscrito a caracteres, entrenado mediante fine-tuning sobre un modelo previo del mismo autor.

El modelo parte de `cyttic/exp42-ctc-p3-pinkasglyph-k1p-llmgen-50k` y se ha ajustado con 12 líneas reales del dataset Pinkas sobre una única página de adaptación, con semilla 42. Cuenta con 87.279.756 parámetros (aproximadamente 87 millones) y un repositorio de 0,3 GB en formato safetensors. Su relevancia es acotada: se trata de un experimento piloto de investigación más que de un modelo listo para producción.

Los resultados publicados por el autor son modestos: CER de 0,5794 y WER de 1,0025 sobre 3 páginas de desarrollo (108 líneas) con decodificación greedy y contraste estirado. Estos valores indican que el modelo aún comete errores sustanciales de transcripción, lo que refleja la dificultad del dominio (manuscrito histórico) y el reducido conjunto de adaptación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC para reconocimiento de texto manuscrito |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión por línea, no de texto) |
| Tipos de cuantizacion | no disponible (solo safetensors publicado) |
| Idiomas soportados | hebreo (manuscrito histórico, dominio Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un lector CTC (Connectionist Temporal Classification) construido sobre un Vision Transformer, orientado a transcribir imágenes de líneas de texto manuscrito a secuencias de caracteres sin necesidad de alineación explícita a nivel de carácter. El modelo se ha obtenido por fine-tuning desde `cyttic/exp42-ctc-p3-pinkasglyph-k1p-llmgen-50k`, un checkpoint previo del mismo autor, usando 12 líneas reales del dataset Pinkas sobre una página de adaptación y semilla 42 (run `b2_k1_s42`).

Los datos de entrenamiento proceden del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0), un corpus de registros comunitarios manuscritos en hebreo. No se especifican en la información disponible el número total de tokens de imagen, la composición detallada del dataset ni si se aplicaron técnicas de aumento de datos más allá del estiramiento de contraste mencionado en la evaluación. Tampoco se documenta el uso de RLHF, DPO ni otras técnicas de alineación, algo esperable en un modelo de OCR.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo histórico (transcripción de líneas a caracteres).
- Procesamiento de imágenes de líneas de manuscritos del dominio Pinkas.
- Decodificación greedy sobre salidas CTC.
- No dispone de generación de texto libre, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No está orientado a agentes ni a razonamiento multi-paso.
- Capacidad multilingüe no documentada; el dominio conocido es hebreo manuscrito.
- No incluye modo thinking, visión general, audio ni otras capacidades especiales.

## Casos de uso

- Digitalización de archivos comunitarios judíos: el modelo puede transcribir líneas de registros Pinkas manuscritos para su indexación y búsqueda, aunque el CER actual (0,58) exige revisión humana posterior.
- Investigación en HTR (Handwritten Text Recognition): sirve como punto de partida y línea base reproducible para experimentar con fine-tuning sobre manuscritos hebreos históricos.
- Anotación asistida de corpus: puede generar transcripciones preliminares que los paleógrafos corrijan, reduciendo el esfuerzo de tecleado inicial.
- Preservación digital en bibliotecas y archivos: útil para prototipos de pipelines de digitalización de colecciones hebreas, dado su tamaño reducido (0,3 GB) y licencia permisiva.
- Evaluación comparativa de modelos CTC para manuscritos: su configuración documentada (semilla, run, checkpoint base) permite reproducir experimentos y comparar arquitecturas.
- Desarrollo de herramientas de lectura aumentada para investigadores: integrable en visores de facsímiles que muestren una transcripción aproximada junto a la imagen.
- Experimentación académica con datasets de bajo recurso: demuestra el efecto del fine-tuning con muy pocas líneas reales sobre un modelo preentrenado de dominio.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (3 páginas de desarrollo, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,5794 |
| WER (Word Error Rate) | 1,0025 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa para 87 millones de parámetros; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3060, RTX 4090); también CPU para inferencia puntual.
- Cabe en GPU consumer sin problema por su tamaño reducido.
- Opciones de despliegue: al ser un ViT+CTC, requiere un runtime compatible con la arquitectura (PyTorch/Hugging Face Transformers si el autor expone la clase adecuada); no es directamente compatible con llama.cpp u Ollama, orientados a LLM. vLLM y TGI no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de HTR para hebreo manuscrito ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- CER de 0,5794 y WER de 1,0025: la tasa de error es alta, por lo que la transcripción automática requiere revisión humana en cualquier uso real.
- Entrenado con solo 12 líneas reales de adaptación: riesgo elevado de sobreajuste y escasa generalización a otras manos, épocas o estilos caligráficos.
- Dominio muy restringido: manuscritos Pinkas en hebreo; no se garantiza su funcionamiento en otros idiomas, tipos de letra o documentos impresos.
- Riesgo de alucinación de caracteres inherente a los modelos CTC: puede producir secuencias plausibles pero incorrectas.
- Sesgos derivados del corpus de entrenamiento (Pinkas Dataset), limitado a un tipo documental y a las manos representadas.
- Licencia MIT permisiva para uso comercial, pero los datos de entrenamiento (Pinkas Dataset) están bajo CC-BY-4.0, lo que conviene verificar si se redistribuyen derivados.
- No es un modelo de lenguaje: no debe emplearse para generación de texto, razonamiento ni tareas conversacionales.
- Sin documentación sobre cuantización ni formatos alternativos de pesos; solo safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b2-p3ft-k1p
- Checkpoint base: https://huggingface.co/cyttic/exp42-ctc-p3-pinkasglyph-k1p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): referencia citada en la model card, sin URL directa en la información disponible.
