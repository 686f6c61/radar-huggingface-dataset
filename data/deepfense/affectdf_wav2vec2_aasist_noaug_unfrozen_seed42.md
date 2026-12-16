# DeepFense/AffectDF_Wav2Vec2_AASIST_NoAug_Unfrozen_Seed42

## Resumen

DeepFense/AffectDF_Wav2Vec2_AASIST_NoAug_Unfrozen_Seed42 es un detector binario de deepfakes de voz desarrollado por DeepFense. Combina un frontend auto-supervisado XLS-R-300M (Wav2Vec2) con un backend AASIST, ambos entrenados de extremo a extremo sin congelar el codificador. La particularidad de esta variante es que el SSL frontend está completamente descongelado ("unfrozen"), a diferencia del modelo congelado del mismo autor.

El modelo se entrenó sobre el corpus AffectDF con audio a 16 kHz y ventanas fijas de 64.600 muestras (aproximadamente 4 segundos), sin aumentación de datos, usando una receta reproducible con semilla 42. Es una de tres ejecuciones independientes (semillas 2, 42 y 240), no un ensamble.

Su relevancia radica en que proporciona métricas EER (equal error rate) en tres particiones de test completas (AffectDF, InTheWild y ASV19) y artefactos de reproducibilidad completos (configuraciones, manifiestos, hashes SHA-256), orientado a investigación en detección de voz sintética.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | XLS-R-300M (Wav2Vec2 SSL) + AASIST |
| Parámetros totales | no disponible (el frontend XLS-R-300M ronda 300M; total exacto no indicado) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 64.600 muestras a 16 kHz (~4 s) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (XLS-R es multilingüe, pero no se declara) |
| Licencia | no disponible para los pesos; código DeepFense Apache-2.0; datos AffectDF CC BY-NC 4.0 |
| Formato de pesos | checkpoint PyTorch (`best_model.pth`) con diccionario `model_state` de DeepFense |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos componentes: un frontend XLS-R-300M (Wav2Vec2 auto-supervisado, inicializado desde `xlsr2_300m.pt` de fairseq) que extrae representaciones del audio, y un backend AASIST que realiza la clasificación binaria (0 = spoof, 1 = bonafide). En esta variante el frontend está descongelado, de modo que tanto el codificador SSL como el backend se entrenan conjuntamente.

La receta de entrenamiento usa las particiones oficiales de train/validation de AffectDF, audio a 16 kHz con los primeros 64.600 muestras, relleno por repetición en clips más cortos y sin recorte aleatorio. No hay aumentación. Se emplea batch de 16, Adam con learning rate 0,0001 y weight decay 0,0001, scheduler exponencial con gamma 0,9, máximo 10 épocas y paciencia de early stopping 3. La pérdida es cross-entropy con pesos [1,0, 1,0]. La selección del checkpoint se hace por mejor EER de validación. Entorno: PyTorch 2.4.1+cu121 y CUDA 12.1.

## Capacidades

- Clasificación binaria de audio: distingue voz real (bonafide) de voz sintética o manipulada (spoof).
- Detección de deepfakes de voz sobre ventanas fijas de ~4 segundos a 16 kHz.
- Extracción de logits por clase; el score de decisión puede ser el logit bonafide (project score) o la diferencia de logits.
- No incluye generación de texto, tool calling, agentes, visión ni capacidades multimodales.
- No se declaran capacidades multilingües explícitas, aunque el frontend XLS-R es multilingüe por diseño.

## Casos de uso

- Verificación de autenticidad en llamadas entrantes: el modelo puntúa cada segmento de ~4 s y permite marcar llamadas con voz sintética antes de escalar a un agente humano.
- Moderación de contenido en plataformas de audio: análisis por lotes de grabaciones subidas para detectar clips generados por TTS o clonación de voz.
- Investigación en detección de deepfakes: punto de partida reproducible (semilla 42, configs y hashes) para comparar variantes congeladas frente a descongeladas.
- Evaluación de sistemas anti-spoofing en biometría de voz: uso como componente en pipelines de verificación de hablante para filtrar ataques de presentación.
- Auditoría de datasets de audio: cribado automático de corpus para identificar muestras sintéticas antes de reutilizarlas en entrenamiento.
- Análisis forense de evidencia sonora: generación de scores EER sobre particiones de test estandarizadas (InTheWild, ASV19) para comparar con la literatura.

## Benchmarks y rendimiento

Resultados held-out para la semilla 42 (EER, menor es mejor; ventanas fijas de 64.600 muestras):

| Partición de test | Enunciados | EER logit difference (%) | EER project score (%) |
|---|---:|---:|---:|
| AffectDF | 175.468 | 9,7130 | 9,7068 |
| InTheWild | 31.779 | 30,8568 | 30,3222 |
| ASV19 | 71.237 | 43,8225 | 43,8578 |

Mejor EER de validación (project score): 0,1959 % en la época 10, paso 54380. La validación se usa para selección de checkpoint y está separada de los test. No se publican comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el repo ocupa 3,8 GB y el frontend XLS-R-300M en fp32 ronda ~1,2 GB de pesos, por lo que se espera un consumo moderado en GPU, pero no se da cifra oficial.
- GPU recomendadas: no disponible. El entrenamiento usó CUDA 12.1; no se especifica el hardware exacto.
- Compatibilidad con GPU de consumo: no confirmada en la documentación; el tamaño del checkpoint sugiere que podría caber en GPUs consumer con suficiente VRAM, pero no hay dato oficial.
- Opciones de despliegue: el modelo requiere DeepFense (commit `3f2fe1146c48ea4bacc480dd96d806b6c72c09cf`) y dependencias de fairseq; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Frontend | Backend | Frontend congelado | Semilla | Licencia pesos |
|---|---|---|---|---|---|
| AffectDF_Wav2Vec2_AASIST_NoAug_Unfrozen_Seed42 (este) | XLS-R-300M | AASIST | No | 42 | no disponible |
| AffectDF_Wav2Vec2_AASIST_NoAug_Seed42 | XLS-R-300M | AASIST | Sí | 42 | no disponible |
| Otras semillas del estudio (2, 240) | XLS-R-300M | AASIST | No | 2, 240 | no disponible |

No se dispone de comparativas con modelos externos de detección de deepfakes de voz en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado sobre ventanas fijas de 64.600 muestras (~4 s); no es una evaluación de enunciado completo.
- El EER en ASV19 (43,86 %) y en InTheWild (30,32 %) es notablemente alto, lo que indica degradación fuera del dominio AffectDF.
- No se declara licencia específica para los pesos; el código es Apache-2.0 y los datos AffectDF son CC BY-NC 4.0 (uso no comercial). No se infiere licencia de pesos a partir de la del código.
- Uso previsto: investigación en detección de deepfakes de voz. No hay garantía de aptitud para producción.
- Riesgo de alucinación no aplica (es un clasificador), pero sí de falsos positivos/negativos según la partición.
- La evaluación requiere materializar los shards de audio embebidos del dataset AffectDF y configurar rutas locales; el script `evaluation_reference.py` depende del layout original del estudio, Slurm y datasets del clúster.
- El comando `test.py` documentado no se volvió a ejecutar tras la subida; solo se comprobó su sintaxis por inspección del código.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepFense/AffectDF_Wav2Vec2_AASIST_NoAug_Unfrozen_Seed42
- Modelo congelado de referencia: https://huggingface.co/DeepFense/AffectDF_Wav2Vec2_AASIST_NoAug_Seed42
- Dataset AffectDF: https://huggingface.co/datasets/DeepFense/AffectDF
- Código DeepFense: https://github.com/Yaselley/deepfense-framework
