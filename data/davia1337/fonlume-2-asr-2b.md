# davia1337/Fonlume-2-ASR-2B

## Resumen

Fonlume 2 ASR 2B es un adaptador LoRA experimental sobre el modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, desarrollado por el investigador independiente Davi Antonio de Oliveira (davia1337). El adaptador se ha entrenado para mejorar la transcripción de lecturas en portugués brasileño e inglés, apuntando específicamente a las proyecciones query y value de la atención cruzada del decodificador. Se distribuye bajo licencia Apache 2.0 y está empaquetado para ejecutarse en Apple Silicon mediante MLX.

El modelo resuelve un problema muy acotado: ajustar un reconocedor ya existente para dictado y transcripción de lecturas públicas en dos idiomas, sin reentrenar los pesos base. La relevancia es limitada y el propio autor la enmarca como experimental: la mejora medida es de un único error menos sobre 3.095 palabras en portugués, es decir, una diferencia de una palabra entre 3.095. Por ello, el autor recomienda explícitamente usar el reconocedor sin modificar en despliegues nuevos hasta que una prueba independiente demuestre una ventaja fiable.

El adaptador entrena solo 131.072 parámetros en FP32 manteniendo congelados los pesos BF16 originales, con rango 4 y alpha 8. La ventana de audio de trabajo es de hasta 35 segundos por clip y la decodificación se detiene a los 112 tokens. No se distribuyen los pesos fundacionales ni grabaciones privadas, solo el adaptador y su manifiesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre el decodificador de CohereLabs/cohere-transcribe-2.0 (atención cruzada, proyecciones query y value) |
| Parametros totales | 131.072 parametros entrenables en el adaptador (los pesos base BF16 permanecen congelados) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | audio de hasta 35 segundos por clip; decodificacion limitada a 112 tokens |
| Tipos de cuantizacion | conversion MLX de 6 bits del modelo base (referencia mlx-community/cohere-transcribe-2.0-6bit) |
| Idiomas soportados | portugues (brasileno) e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | adaptador LoRA para MLX; pesos base en BF16 congelados; manifiesto con checksums |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el decodificador del modelo base Cohere Transcribe 2.0, en concreto sobre las ocho proyecciones query y value de la atención cruzada. Se trata de un LoRA de rango 4 con alpha 8, lo que da un total de 131.072 parámetros entrenables en FP32. Los pesos originales en BF16 permanecen congelados durante todo el entrenamiento. El optimizador fue Adam, con 64 pasos, tasa de aprendizaje 0,00015, batch de 4 y semilla 315. El entrenamiento se ejecutó en una A100.

Los datos de entrenamiento consisten en 128 lecturas públicas en portugués brasileño y 128 en inglés, con un total de 59 minutos de audio. La receta de datos y el entrenador están publicados en el repositorio nexo-model, que documenta la atribución y selección de los corpus MLS y LibriSpeech. No se distribuye audio en este repositorio. La fuerza del adaptador empleada en la comparación offline es 0,25. No se menciona en la información disponible el uso de RLHF o DPO, ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático del habla (ASR) en portugués brasileño e inglés.
- Transcripción de lecturas públicas y dictado con audio mono de 16 kHz.
- Decodificación verbatim con un filtro de silencio digital.
- Funcionamiento offline en Apple Silicon mediante MLX, con el modelo base cuantizado a 6 bits.
- Comparación directa contra el modelo base mediante el flag `--base`, lo que permite revertir el adaptador.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni razonamiento multi-paso.

## Casos de uso

- Dictado en portugués brasileño sobre Mac con Apple Silicon: el adaptador se ejecuta en local con MLX y una ventana de audio de hasta 35 segundos, adecuado para notas de voz cortas y transcripción de apuntes.
- Transcripción de lecturas públicas en inglés: el adaptador mantiene el rendimiento del base (37 errores sobre 2.162 palabras, WER 1,71 %) y sirve para procesar audiolibros o grabaciones de dominio público.
- Evaluación comparativa de adaptadores LoRA: el repositorio incluye receta de entrenamiento y script de comparación con `--base`, útil para reproducir el experimento en investigación.
- Prototipado de pipelines ASR offline: al no requerir autenticación de descargas ni conexión en tiempo de inferencia (`HF_HUB_OFFLINE=1`), encaja en entornos con requisitos de privacidad.
- Investigación sobre ajuste fino eficiente: con solo 131.072 parámetros entrenables y 64 pasos, sirve como caso de estudio de LoRA de bajo rango en ASR.
- Verificación de integridad de artefactos: el manifiesto con checksums y la comprobación del hash del adaptador permiten auditar la distribución en entornos de investigación.

## Benchmarks y rendimiento

Datos de comparación offline publicados por el autor. Ambos sistemas usan la misma conversión MLX de 6 bits, idioma conocido, decodificación verbatim y filtro de silencio digital. La unidad de referencia es una palabra tras normalización de mayúsculas y eliminación de puntuación. Fuerza del adaptador: 0,25.

| Muestra | Errores originales | Errores adaptados | WER adaptado |
|---|---:|---:|---:|
| Lecturas en portugues, 100 | 98 / 3.095 | 97 / 3.095 | 3,13 % |
| Lecturas en ingles, 100 | 37 / 2.162 | 37 / 2.162 | 1,71 % |
| Subconjunto NURC-SP, 100 | 132 / 1.915 | 132 / 1.915 | 6,89 % |
| Hablante brasileno EdAcc, 16 | 36 / 360 | 36 / 360 | 10,00 % |

El adaptador redujo la cobertura de puntuación en las lecturas en portugués de 61 a 46 clips. La latencia en portugués fue de 319 ms en p50 y 402 ms en p95 sobre un M4 Pro, partiendo de modelo caliente y forma de onda en memoria, en pasadas cronometradas separadas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base se ejecuta en MLX con cuantización de 6 bits sobre memoria unificada de Apple Silicon.
- GPU recomendadas: Apple Silicon (M4 Pro documentado en las mediciones de latencia). El entrenamiento del adaptador se realizó en una A100.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon; no se documenta soporte para GPU NVIDIA de consumo en esta distribución.
- Opciones de despliegue: MLX mediante el script `fonlume.py` del repositorio nexo-model (comandos `fetch asr` y `asr`), con modo offline (`HF_HUB_OFFLINE=1`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: 319 ms p50 y 402 ms p95 en portugués sobre M4 Pro con modelo caliente y audio en memoria; no se publica throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER portugues | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fonlume 2 ASR 2B (adaptador) | 131.072 entrenables sobre base congelado | audio hasta 35 s; 112 tokens de decodificacion | 3,13 % (lecturas, 100) | Apache 2.0 | Hugging Face (adaptador) |
| CohereLabs/cohere-transcribe-2.0 (base) | no disponible | no disponible | 98 errores / 3.095 palabras en la misma prueba | no disponible en la informacion | Hugging Face |
| mlx-community/cohere-transcribe-2.0-6bit | no disponible | no disponible | misma conversion usada como referencia | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks estándar ni de comparaciones con otros modelos ASR en la información proporcionada.

## Limitaciones y advertencias

- La mejora medida es marginal: una palabra de diferencia en 3.095 en lecturas en portugués, y ninguna diferencia en inglés, NURC-SP ni EdAcc.
- El autor recomienda usar el reconocedor sin modificar en despliegues nuevos hasta que una prueba independiente muestre una ventaja fiable.
- Reducción de la cobertura de puntuación en portugués, de 61 a 46 clips.
- El modelo puede alucinar con entrada de audio silenciosa o de baja energía.
- Un único hablante brasileño (EdAcc) no permite validar la robustez ante acentos.
- El WER en el subconjunto NURC-SP (6,89 %) y en EdAcc (10,00 %) es notablemente superior al de las lecturas.
- Ventana de audio limitada a 35 segundos por clip y decodificación truncada a 112 tokens.
- Solo soporta portugués brasileño e inglés; no se documentan otros idiomas.
- No se distribuyen los pesos fundacionales ni grabaciones; el adaptador debe acompañarse de LICENSE y NOTICE.
- El experimento no actualiza la aplicación Nexos instalada; es un artefacto de investigación.
- No se implica respaldo de producción ni mediciones de latencia en aplicación real.
- El proyecto contó con asistencia de OpenAI Codex (GPT-6) en investigación, implementación, ejecución y documentación, según declara el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davia1337/Fonlume-2-ASR-2B
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Pesos base BF16 (revision citada): https://huggingface.co/CohereLabs/cohere-transcribe-2.0/tree/e317dfd3fbb332e2478a9d8f6672a5a73731ce6b
- Conversion MLX 6 bits: https://huggingface.co/mlx-community/cohere-transcribe-2.0-6bit/tree/5084d9c8cb806833dbd92568fb333dfb12a4c49a
- Repositorio nexo-model: https://github.com/davi-1337/nexo-model
- Receta de entrenamiento y datos: https://github.com/davi-1337/nexo-model/tree/c77d2ec85b08f6762c9058f792ba2876a391ad85/lab/linux/cohere
- Atribucion y seleccion de datos MLS y LibriSpeech: https://github.com/davi-1337/nexo-model/tree/c77d2ec85b08f6762c9058f792ba2876a391ad85/lab/speech/DATA.md
- Resultados y limitaciones completos: https://github.com/davi-1337/nexo-model/tree/c77d2ec85b08f6762c9058f792ba2876a391ad85/research/large-results.md
- Manifiesto: https://huggingface.co/davia1337/Fonlume-2-ASR-2B/blob/main/manifest.json
