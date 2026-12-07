# Lucasgitguy-co/Fleet-1

## Resumen

Fleet-1 es un modelo experimental de reconocimiento automático del habla (ASR) desarrollado por Lucasgitguy-co como continuación del adaptador Sky-Kim/whistle-finetuned-ko. Se construye sobre la arquitectura y los pesos preentrenados de Whistle, el motor de reconocimiento de voz de Cactus Compute, y conserva el vocabulario coreano entrenado, las etiquetas de idioma y los pesos LoRA del modelo original. El modelo se distribuye en formato nativo de Cactus (`.cact`), no como checkpoint de Transformers.

El modelo cubre ocho idiomas (inglés, alemán, francés, español, italiano, neerlandés, polaco y coreano) y se ha afinado mediante entrenamiento consciente de cuantización en W4/A8 sobre CPU, partiendo de 400 clips por idioma del conjunto FLEURS. La relevancia de Fleet-1 es acotada: se trata de una extensión experimental de bajo perfil (85 descargas, sin likes) cuyo propio autor advierte que no se ha demostrado una mejora en los ocho idiomas simultáneamente.

La propuesta principal es el ajuste fino multilingüe del adaptador existente conservando la infraestructura de inferencia de Cactus. No obstante, los resultados son mixtos: mejora ligera en cinco idiomas (inglés, alemán, francés, italiano, polaco) y empeora en español, neerlandés y, de forma notable, en coreano (CER del 33,68 % al 52,35 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whistle (Cactus Compute), motor ASR nativo con adaptador LoRA; no es un transformer estándar de Transformers |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio filtrado a máximo 12 segundos en evaluación) |
| Tipos de cuantizacion | Entrenamiento consciente de cuantización W4/A8; pesos en formato `.cact` |
| Idiomas soportados | en, de, fr, es, it, nl, pl, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | `.cact` (formato nativo de Cactus; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

Fleet-1 no es un transformer convencional exportable a AutoModel. Se basa en Whistle, el motor de ASR de Cactus Compute (Mroz et al., 2026), y hereda del modelo base Sky-Kim/whistle-finetuned-ko el vocabulario coreano entrenado, las etiquetas de idioma y los pesos LoRA. La inferencia se realiza a través de la librería `cactus` con el fichero `whistle.cact`, sobre audio WAV mono a 16 kHz.

El entrenamiento parte del adaptador existente y lo continúa con un optimizador AdamW nuevo, tasa de aprendizaje 2e-05, batch de 1, dos épocas, recorte de gradiente 1 y schedule warmup/cosine, con cuantización consciente W4/A8 sobre CPU. Los datos son 400 clips por idioma del split de entrenamiento de FLEURS y 50 por idioma del de validación, manteniendo los splits originales separados y excluyendo transcripciones normalizadas repetidas dentro de cada idioma. El orden de épocas se barajó con semilla 42. La mejor época se seleccionó por pérdida de validación macro-promedio (época 2), no por puntuaciones de test. Las revisiones de código fuente y de entrenamiento están fijadas (`b8a4f318...` y `ee2ffc67...`).

## Capacidades

- Transcripción de voz a texto (ASR) en ocho idiomas: inglés, alemán, francés, español, italiano, neerlandés, polaco y coreano.
- Detección automática de idioma durante la evaluación (mismo motor nativo de Cactus que el modelo fuente).
- Conserva el vocabulario coreano y las etiquetas de idioma del adaptador original.
- Inferencia sobre audio WAV mono a 16 kHz mediante la API `cactus.transcribe`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de modo thinking, visión ni audio en sentido generativo más allá de la transcripción.
- Capacidad multilingüe limitada a los ocho idiomas listados; sin soporte declarado para otros.

## Casos de uso

- Transcripción de reuniones y notas de voz en inglés o español: el modelo ofrece WER del 14,39 % y 11,93 % respectivamente en clips cortos de FLEURS, adecuado para dictado de baja latencia en el motor Cactus.
- Subtitulado de contenido audiovisual en cinco idiomas europeos con mejora respecto al modelo fuente (en, de, fr, it, pl): útil cuando se parte de una base ya desplegada con Whistle y se quiere un ajuste incremental sin cambiar de infraestructura.
- Procesamiento por lotes de audio corto (hasta 12 segundos) en pipelines de transcripción: el formato `.cact` y la API de Cactus permiten integrarlo en servicios ligeros sobre CPU.
- Investigación comparativa de ajuste fino ASR: el repositorio incluye `training_manifest.json`, `evaluation.json` y scripts de calibración, lo que facilita reproducir el experimento y estudiar el efecto del ajuste sobre el adaptador.
- Prototipado de asistentes de voz multilingües en entornos controlados: para alemán, francés e italiano el WER ronda el 22-25 %, aceptable en borradores o transcripciones asistidas por humano.
- Evaluación de regresiones lingüísticas: el modelo sirve como caso de estudio de cómo un ajuste fino multilingüe puede degradar un idioma (coreano) mientras mejora otros, útil para diseñar estrategias de selección de checkpoints.

## Benchmarks y rendimiento

Evaluación sobre 100 clips cortos de test de FLEURS por idioma (máximo 12 segundos y 158 tokens de texto), con detección automática de idioma. Menor es mejor.

| Idioma | Métrica | Modelo fuente | Fleet-1 |
|---|---|---:|---:|
| en | WER | 14,87 % | 14,39 % |
| de | WER | 22,71 % | 22,18 % |
| fr | WER | 25,73 % | 25,18 % |
| es | WER | 11,83 % | 11,93 % |
| it | WER | 16,60 % | 16,32 % |
| nl | WER | 29,39 % | 29,53 % |
| pl | WER | 43,68 % | 43,13 % |
| ko | CER | 33,68 % | 52,35 % |

El propio autor advierte que estos resultados no establecen significación estadística ni precisión en grabaciones largas, ruidosas o conversacionales. La mejora en cinco idiomas es marginal (inferior a 0,6 puntos porcentuales) y el coreano retrocede casi 19 puntos de CER.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el entrenamiento se realizó en CPU con cuantización W4/A8, lo que sugiere que la inferencia puede ejecutarse sin GPU dedicada.
- GPU recomendadas: no disponible; el motor Cactus está orientado a despliegue ligero y el entrenamiento se hizo en CPU.
- ¿Cabe en GPU de consumo? No hay datos oficiales, pero el formato cuantizado W4/A8 y el entrenamiento en CPU apuntan a que sí, aunque no se especifica qué modelos.
- Opciones de despliegue: librería `cactus` (API `cactus.transcribe`) con el fichero `whistle.cact`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un checkpoint de Transformers ni GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto audio | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|---|
| Fleet-1 | ASR Cactus + LoRA | 8 | clips ≤12 s en eval | Apache 2.0 | `.cact` | WER 11,9-43,7 % / CER ko 52,35 % |
| Sky-Kim/whistle-finetuned-ko | ASR Cactus + LoRA | 8 | clips ≤12 s en eval | Apache 2.0 | `.cact` | WER 11,8-43,7 % / CER ko 33,68 % |
| Whisper (OpenAI) | Transformer encoder-decoder | ~99 | 30 s | MIT | safetensors, GGUF | no disponible en esta ficha |
| FLEURS (referencia) | Benchmark | 102 | clips cortos | CC BY 4.0 (datos) | — | — |

La comparación directa con Whisper u otros ASR no puede establecerse con los datos proporcionados, ya que Fleet-1 solo reporta métricas frente a su modelo fuente sobre el mismo subconjunto de FLEURS.

## Limitaciones y advertencias

- El autor declara explícitamente que no se ha demostrado mejora en los ocho idiomas; algunos pueden regresar. El coreano empeora de forma severa (CER 33,68 % → 52,35 %).
- Evaluación limitada a 100 clips cortos por idioma (≤12 s, ≤158 tokens); no hay evidencia sobre audio largo, ruidoso o conversacional.
- El modelo fuente pudo haber sido entrenado con clips de entrenamiento de FLEURS; la exposición previa del modelo original de Cactus no se conoce por completo, lo que introduce posible contaminación.
- La selección de checkpoint se basó en pérdida de validación, no en puntuaciones de test, pero el conjunto de validación es muy pequeño (50 clips por idioma).
- No es un checkpoint de Transformers: requiere la librería `cactus` y el formato `.cact`; no se puede cargar con `AutoModel` ni convertir directamente a GGUF.
- Riesgo de alucinación en transcripciones: como todo ASR, puede generar texto plausible en segmentos de audio ambiguos o con ruido.
- Sesgos: no se documentan análisis de sesgo por acento, género o dialecto; la cobertura se limita a los ocho idiomas y a FLEURS.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia original y atribuir a Whistle (Mroz et al., 2026, Cactus Compute) y a FLEURS (Conneau et al., 2022, CC BY 4.0).
- Repositorio con 0,0 GB de tamaño declarado y 85 descargas: ecosistema muy reducido, sin garantías de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Fleet-1
- Modelo base: https://huggingface.co/Sky-Kim/whistle-finetuned-ko
- Colección de reconocimiento de voz: https://huggingface.co/collections/Lucasgitguy-co/speech-recognition-6aef2dcbe0ea208136b0ddc9
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Paper FLEURS: https://arxiv.org/abs/2205.12446
- Zeroth-Korean: https://www.openslr.org/40/
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
- Informe técnico (paper): docs/paper.md (relativo al repositorio)
- PDF del informe: docs/paper.pdf (relativo al repositorio)
- BibTeX: docs/citation.bib (relativo al repositorio)
- Índice de modelos: docs/MODEL_INDEX.md (relativo al repositorio)
