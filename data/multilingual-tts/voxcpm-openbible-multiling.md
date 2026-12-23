# multilingual-tts/VoxCPM-OpenBible-multiling

## Resumen

VoxCPM-OpenBible-multiling es un modelo de síntesis de voz (text-to-speech) obtenido mediante ajuste fino de VoxCPM2 (openbmb/VoxCPM2) sobre los subconjuntos de criollo haitiano (ht), maratí (mr) y yoruba (yo) del dataset OpenBibleTTS. Lo publica la organización multilingual-tts en Hugging Face y su propósito es cubrir tres idiomas de bajos recursos que los modelos TTS multilingües generalistas suelen atender con calidad pobre.

El ajuste se realizó con 2 GPU A100, tasa de aprendizaje 1e-5, weight decay 0,01, 425 pasos de warmup y 8175 pasos totales, con un batch de 8192 × 8 tokens. Los resultados reportados por el autor son un WER medio del 40 % y UTMOSv2 2,90 en criollo haitiano, 10,8 % y 2,41 en maratí, y 15 % y 2,85 en yoruba.

El modelo tiene 2.290.004.544 parámetros y un repositorio de 32,9 GB. Es relevante porque demuestra que el ajuste fino de un TTS basado en LLM sobre corpus bíblicos paralelos permite obtener voces utilizables en idiomas con pocos datos, aunque la calidad es desigual entre los tres idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en LLM (hereda la de VoxCPM2; detalles internos no disponibles) |
| Parametros totales | 2.290.004.544 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ht (criollo haitiano), mr (maratí), yo (yoruba) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de openbmb/VoxCPM2, un sistema text-to-speech basado en LLM, y se ajusta de forma supervisada sobre los subconjuntos de criollo haitiano, maratí y yoruba del dataset OpenBibleTTS (davidguzmanr/open-bible-resources). No se dispone de detalles sobre la arquitectura interna (capas, mecanismo de atención, códec de audio o tokenizador acústico), ya que la model card no los incluye.

El entrenamiento empleó 2 GPU A100 con tasa de aprendizaje 1e-5, weight decay 0,01, 425 pasos de calentamiento y 8175 pasos totales, con un tamaño de batch de 8192 × 8 tokens. No se indica si hubo fases de RLHF, DPO ni ajuste por preferencias. La metodología se documenta en el repositorio McGill-NLP/adapting-llm-based-tts.

## Capacidades

- Síntesis de voz (text-to-speech) en criollo haitiano, maratí y yoruba.
- Generación de audio a partir de texto en los tres idiomas indicados.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de otro tipo.
- No se documenta clonación de voz ni control de estilo o emoción.
- No se documenta capacidad multilingüe fuera de los tres idiomas del ajuste.

## Casos de uso

- Lectura de textos bíblicos en criollo haitiano, maratí y yoruba: el modelo se ajustó precisamente sobre OpenBibleTTS, por lo que es adecuado para narrar pasajes y material devocional en esos idiomas con voces entrenadas en el mismo dominio.
- Accesibilidad para comunidades con baja representación digital: permite convertir documentos, avisos o noticias en audio para hablantes de criollo haitiano, maratí y yoruba, idiomas con escasa cobertura en TTS comerciales.
- Locución de contenido educativo: generación de audios para cursos, lecciones o material de alfabetización en los tres idiomas, siempre que el texto esté en el dominio y registro similares a los del corpus de entrenamiento.
- Prototipado de asistentes de voz en maratí: con un WER del 10,8 % y UTMOSv2 2,41, es el idioma con mejor inteligibilidad del conjunto y sirve para validar interfaces de voz antes de invertir en un TTS comercial.
- Investigación en TTS de bajos recursos: el modelo y su receta de ajuste (repositorio adapting-llm-based-tts) sirven como punto de partida reproducible para adaptar VoxCPM2 a otros idiomas con corpus limitados.
- Generación de audiolibros y podcast en yoruba: con WER del 15 % y UTMOSv2 2,85, es viable para contenido de formato largo donde el oyente tolera imperfecciones de pronunciación.
- Evaluación comparativa de calidad TTS: los valores de WER y UTMOSv2 publicados permiten usarlo como línea base frente a otros sistemas en los tres idiomas.

## Benchmarks y rendimiento

| Idioma | WER | UTMOSv2 |
|---|---|---|
| Criollo haitiano (ht) | 40 % | 2,90 |
| Maratí (mr) | 10,8 % | 2,41 |
| Yoruba (yo) | 15 % | 2,85 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a un modelo TTS) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 2.290.004.544 parámetros, una estimación orientativa en fp16 ronda los 4,6 GB de pesos, más el coste del códec de audio y del estado de inferencia, pero no hay datos oficiales.
- GPU recomendadas: no disponible. El ajuste se realizó con 2 GPU A100, lo que indica que el entrenamiento requiere hardware de centro de datos; la inferencia no está documentada.
- Cabe en GPU de consumo: no confirmado. Por tamaño de pesos (unos 4,6 GB en fp16) sería plausible en tarjetas con 8 GB o más, pero no hay verificación oficial.
- Opciones de despliegue: no disponible. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| VoxCPM-OpenBible-multiling | 2.290.004.544 | ht, mr, yo | no disponible | Hugging Face |
| openbmb/VoxCPM2 (modelo base) | no disponible | no disponible | no disponible | Hugging Face |
| Otros TTS multilingües de bajos recursos | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar rendimiento (WER, UTMOSv2) con alternativas concretas.

## Limitaciones y advertencias

- Calidad muy desigual entre idiomas: el WER del 40 % en criollo haitiano indica una tasa de error alta que puede afectar a la inteligibilidad en producción.
- Sesgo de dominio: el ajuste se hizo sobre OpenBibleTTS, un corpus de texto bíblico; el rendimiento fuera de ese registro (conversación, terminología técnica, nombres propios) no está evaluado.
- Riesgo de alucinación acústica: como todo TTS generativo, puede producir pronunciaciones incorrectas o artefactos de audio no presentes en el texto de entrada.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene verificar la licencia del modelo base openbmb/VoxCPM2 antes de desplegarlo.
- Cobertura lingüística restringida a tres idiomas; no se documenta comportamiento en otros.
- Sin datos de cuantización, despliegue ni latencia, lo que dificulta planificar una integración en producción.
- Repositorio de 32,9 GB: el tamaño es elevado para el número de parámetros, probablemente por incluir múltiples artefactos; conviene revisar los archivos antes de descargar.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/multilingual-tts/VoxCPM-OpenBible-multiling
- Modelo base VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
- Dataset OpenBibleTTS: https://huggingface.co/datasets/davidguzmanr/open-bible-resources
- Repositorio de metodología: https://github.com/McGill-NLP/adapting-llm-based-tts
