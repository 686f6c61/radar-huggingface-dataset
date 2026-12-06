# Lucasgitguy-co/Rumble-2.1

## Resumen

Rumble-2.1 es un adaptador LoRA para reconocimiento automático del habla (ASR) construido sobre el modelo base Reson8/Rumble-2-Flash, un modelo de la familia Qwen3-ASR. Lo desarrolla Lucasgitguy-co y su función principal es mejorar la transcripción en dos idiomas concretos, galés (cy) y suajili (sw), mediante dos adaptadores específicos de decodificador que se activan seleccionando el idioma por nombre o código ISO. El resto de idiomas del modelo original (inglés y neerlandés, entre otros) siguen usando los pesos base sin modificar.

La relevancia del proyecto es doble: por un lado, demuestra una mejora medible en idiomas de bajos recursos usando únicamente datos de FLEURS y un entrenamiento ligero de dos épocas por adaptador; por otro, establece un protocolo de evaluación reproducible con particiones de test reservadas, predicciones por enunciado en JSONL y hashes de los adaptadores. El repositorio pesa apenas 0,1 GB, lo que refleja que solo se distribuyen los pesos LoRA, no el modelo completo.

El modelo se publica bajo licencia Apache 2.0, igual que el checkpoint original, y está pensado para integrarse en pipelines de transcripción que ya usen Rumble-2-Flash y necesiten cobertura adicional de galés o suajili sin reentrenar el modelo completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre decodificador de Qwen3-ASR (modelo base Reson8/Rumble-2-Flash) |
| Parámetros totales | No disponible (solo se distribuyen los pesos LoRA; el modelo base no se detalla) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 en CUDA, FP32 en CPU; disponible versión GGUF y MLX en repos separados |
| Idiomas soportados | Galés (cy), suajili (sw), inglés (en), neerlandés (nl); otros idiomas del modelo base no evaluados |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); también GGUF y MLX en repos derivados |

## Arquitectura y entrenamiento

Rumble-2.1 no es un modelo completo, sino un conjunto de dos adaptadores LoRA aplicados al decodificador de Reson8/Rumble-2-Flash, un modelo de reconocimiento de voz de la familia Qwen3-ASR. Cada adaptador se entrena de forma independiente para un idioma: galés y suajili. La activación del adaptador correspondiente requiere una selección explícita de idioma por nombre ("Welsh") o por código ISO ("sw"); si no se selecciona, se usan los pesos originales. Esta decisión de diseño evita degradar el rendimiento en los idiomas ya cubiertos por el modelo base.

El entrenamiento usa el corpus FLEURS (Conneau et al., licencia CC BY 4.0). Cada adaptador se entrena durante dos épocas sobre la partición de train del idioma correspondiente, y la selección del checkpoint se hace con una muestra fija de 72 enunciados de validación, escogiendo el de menor WER. La evaluación final se realiza sobre la partición de test completa con decodificación greedy y la misma pista de idioma. El scoring normaliza apóstrofos, sustituye otra puntuación por espacios y tokeniza por espacios en blanco. El audio se decodifica a mono a 16 kHz. El entrenamiento y la evaluación se ejecutan en Modal, con artefactos versionados en el volumen `rumble-2-1-artifacts`.

## Capacidades

- Transcripción de voz a texto en galés y suajili con adaptadores dedicados que mejoran el WER del modelo base.
- Transcripción en inglés y neerlandés usando los pesos originales, con resultados idénticos al modelo base.
- Selección de idioma explícita por nombre o código ISO para enrutar al adaptador correcto.
- Decodificación greedy determinista, lo que facilita la reproducibilidad de resultados.
- Procesamiento de audio mono a 16 kHz, orientado a grabaciones de longitud de enunciado.
- Ejecución en CUDA con BF16 y en CPU con FP32 como alternativa.
- Distribución en tres formatos: safetensors (PEFT), GGUF y MLX, para distintos entornos de inferencia.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de contenido audiovisual en galés: el adaptador reduce el WER del 44,66 % al 38,04 % sobre FLEURS, lo que lo hace adecuado para subtitulado automático de vídeos y pódcasts en gallego con revisión humana posterior.
- Subtitulado y transcripción en suajili: la mejora es mucho más acusada (del 65,86 % al 26,65 %), por lo que resulta útil para digitalizar entrevistas, material educativo o archivos orales en suajili donde el modelo base fallaba gravemente.
- Investigación lingüística de bajos recursos: el repositorio incluye predicciones por enunciado en JSONL y hashes de adaptadores, lo que permite reproducir experimentos y comparar metodologías de adaptación LoRA en ASR.
- Pipelines multilingües existentes: si una organización ya usa Rumble-2-Flash para inglés o neerlandés, puede añadir los adaptadores de galés y suajili sin cambiar de modelo base ni de infraestructura.
- Evaluación comparativa de adaptadores: los scripts de entrenamiento y evaluación en Modal y el repositorio de GitHub permiten reutilizar la metodología para añadir nuevos idiomas con el mismo protocolo de validación.
- Despliegue en entornos con recursos limitados: al tratarse de adaptadores LoRA de pequeño tamaño (0,1 GB el repo), se pueden cargar sobre el modelo base en GPUs de gama media sin necesidad de servir un modelo completo adicional.
- Transcripción en dispositivos Apple: la versión MLX permite ejecutar la inferencia en hardware de Apple Silicon, útil para aplicaciones locales de dictado o transcripción.

## Benchmarks y rendimiento

Resultados de WER sobre particiones de test reservadas de FLEURS, según la model card:

| Idioma | Enunciados de test | WER Rumble-2-Flash | WER Rumble-2.1 |
|---|---:|---:|---:|
| Galés | 1.021 | 44,66 % | 38,04 % |
| Suajili | 487 | 65,86 % | 26,65 % |
| Inglés | 32 | 3,67 % | 3,67 % |
| Neerlandés | 32 | 4,89 % | 4,89 % |

En inglés y neerlandés las transcripciones son idénticas entre el modelo base y Rumble-2.1, lo que confirma que el enrutamiento no altera los idiomas no adaptados. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval u otros) en la información disponible, ya que se trata de un modelo ASR y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada: no disponible para el modelo completo; los adaptadores LoRA son ligeros (repo de 0,1 GB) y se cargan junto al modelo base, cuyo tamaño no se especifica en la información proporcionada.
- GPU recomendadas: no disponibles de forma explícita; la model card menciona ejecución en CUDA con BF16, lo que sugiere GPUs compatibles con BF16 (A100, H100, RTX 30/40 series o superiores).
- CPU: existe fallback en FP32, apto para pruebas y volúmenes bajos, con latencia presumiblemente mayor.
- Despliegue: scripts propios en Python 3.11 (`rumble.py`), con soporte de GGUF (llama.cpp y derivados) y MLX (Apple Silicon) mediante repos separados.
- Latencia y throughput: no disponibles en la información proporcionada.
- El entrenamiento y la evaluación se ejecutan en Modal, lo que implica que la reproducción del experimento requiere acceso a esa plataforma.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas evaluados | WER suajili | WER galés | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Rumble-2.1 | LoRA sobre Qwen3-ASR | cy, sw, en, nl | 26,65 % | 38,04 % | Apache 2.0 | HF, GGUF, MLX |
| Rumble-2-Flash (base) | ASR completo | cy, sw, en, nl | 65,86 % | 44,66 % | Apache 2.0 | HF |
| Whisper (familia) | ASR completo | multilingüe | no disponible | no disponible | MIT/Apache según variante | HF, múltiples runtimes |

La comparación directa con Whisper u otros ASR multilingües no está disponible en la información proporcionada, ya que no se aportan métricas de esos modelos sobre las mismas particiones de FLEURS. La única comparación con datos verificables es frente al modelo base Rumble-2-Flash, donde la mejora es sustancial en suajili y moderada en galés.

## Limitaciones y advertencias

- Los adaptadores solo se activan con selección explícita de idioma; no hay detección automática para galés ni suajili, y una selección incorrecta enruta a los pesos base.
- El WER en galés sigue siendo alto (38,04 %), lo que limita su uso en producción sin revisión humana.
- La evaluación se limita a habla leída de FLEURS; el rendimiento en habla espontánea, acentos regionales o audio con ruido no está medido.
- Las comprobaciones de enrutamiento en inglés y neerlandés usan solo 32 enunciados cada una, una muestra pequeña que no permite conclusiones robustas sobre otros dominios.
- Los demás idiomas del modelo base quedan fuera de la evaluación y podrían comportarse de forma distinta tras cargar los adaptadores.
- Riesgo de alucinación y errores de transcripción inherentes a los modelos ASR, especialmente en audio de baja calidad o con solapamiento de hablantes.
- La licencia Apache 2.0 permite uso comercial, pero el corpus FLEURS se distribuye bajo CC BY 4.0, por lo que conviene revisar las obligaciones de atribución si se redistribuyen datos derivados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- El modelo se distribuye únicamente como adaptadores; es imprescindible descargar el modelo base Reson8/Rumble-2-Flash para usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Rumble-2.1
- Versión GGUF: https://huggingface.co/Lucasgitguy-co/Rumble-2.1-GGUF
- Versión MLX: https://huggingface.co/Lucasgitguy-co/Rumble-2.1-MLX
- Modelo base: https://huggingface.co/Reson8/Rumble-2-Flash
- Repositorio de código y scripts: https://github.com/Gitguy268/rumble-2.1
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
