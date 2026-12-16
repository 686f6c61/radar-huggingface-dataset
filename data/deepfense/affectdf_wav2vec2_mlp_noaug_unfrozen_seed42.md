# DeepFense/AffectDF_Wav2Vec2_MLP_NoAug_Unfrozen_Seed42

## Resumen

AffectDF_Wav2Vec2_MLP_NoAug_Unfrozen_Seed42 es un detector binario de deepfakes de voz desarrollado por DeepFense, construido sobre el codificador auto-supervisado XLS-R-300M (wav2vec2) de fairseq y una cabeza de clasificación MLP. A diferencia de la variante con frontend congelado del mismo proyecto, aquí el encoder SSL se entrena de extremo a extremo, partiendo del inicializador preentrenado xlsr2_300m.pt. El modelo se entrena sobre el conjunto AffectDF y forma parte de un estudio de tres semillas (2, 42 y 240), siendo esta la ejecución independiente con semilla 42.

El modelo resuelve la clasificación de audio como bonafide (voz real) o spoof (voz sintética o manipulada), con etiquetas 0=spoof y 1=bonafide. Es relevante porque publica un protocolo de evaluación completo con particiones held-out externas (InTheWild y ASV19) además de AffectDF, y porque expone las métricas de EER tanto con la puntuación del proyecto como con la diferencia de logits. El repositorio ocupa 3,8 GB y el checkpoint se distribuye en formato PyTorch (.pth) con el diccionario model_state de DeepFense.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLS-R-300M (wav2vec2 SSL, frontend no congelado) + MLP backend |
| Parametros totales | ~300M en el encoder XLS-R-300M (tamaño exacto del MLP no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64.600 muestras de audio a 16 kHz (~4,04 s por ventana fija) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (XLS-R es multilingue por preentrenamiento, pero el modelo card no lo declara) |
| Licencia | no disponible para los pesos; datos AffectDF bajo CC BY-NC 4.0; código DeepFense Apache-2.0 |
| Formato de pesos | PyTorch (.pth, checkpoint best_model.pth con model_state de DeepFense) |

## Arquitectura y entrenamiento

El modelo combina un frontend XLS-R-300M (wav2vec2 auto-supervisado de fairseq) con un backend MLP cuya arquitectura exacta está definida en la configuración guardada. El frontend se inicializa desde el checkpoint preentrenado xlsr2_300m.pt (SHA-256 b08927597f2c9eb2ebd7dcc3ac78ee4b5f6021cbac4b3a6c5a9deec445d80ed9) y se entrena sin congelar junto con el backend. La receta repite la ejecución congelada cambiando únicamente model.frontend.args.freeze de true a false.

El entrenamiento usa las particiones oficiales train/validation de AffectDF, audio a 16 kHz, primeros 64.600 muestras por clip (relleno por repetición si es más corto, sin recorte aleatorio), sin aumentación de datos, batch size 16, Adam con learning rate 0,0001 y weight decay 0,0001, scheduler exponencial con gamma 0,9, máximo 10 épocas y early stopping con paciencia 3. La pérdida es cross-entropy con pesos [1.0, 1.0] y etiquetas 0=spoof, 1=bonafide. La selección de checkpoint se hace por mejor EER de validación (proyecto). Entorno: PyTorch 2.4.1+cu121, CUDA 12.1.

## Capacidades

- Clasificación binaria de audio: distingue voz bonafide de voz spoof (deepfake) en ventanas fijas de 64.600 muestras a 16 kHz.
- Puntuación continua mediante logits: el modelo expone logit_bonafide y logit_spoof, y la evaluación usa logit_bonafide - logit_spoof como puntuación de diferencia.
- Detección multilingue potencial: al estar basado en XLS-R, el encoder tiene preentrenamiento multilingue, aunque el modelo card no declara idiomas soportados.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio generativo: es un clasificador de audio.
- No dispone de modo thinking ni capacidades de generación de texto.

## Casos de uso

- Moderación de contenido en plataformas de audio: el modelo puntúa clips cortos de ~4 s y permite filtrar llamadas, notas de voz o audios subidos por usuarios sospechosos de síntesis, usando la diferencia de logits como umbral configurable.
- Verificación en sistemas de autenticación por voz: como capa adicional en pipelines de antifraude, detectando intentos de suplantación con voz clonada antes de aceptar una verificación biométrica.
- Análisis forense de grabaciones: apoyo a peritos que necesitan una primera señal automática sobre si un fragmento es real o manipulado, con la ventaja de contar con evaluaciones en dominios externos (InTheWild, ASV19).
- Investigación en detección de deepfakes: el repositorio publica protocolo, configuraciones, hashes y métricas por semilla, lo que lo hace adecuado como baseline reproducible para comparar variantes con frontend congelado o con aumentación.
- Filtrado en pipelines de recogida de datos: descartar automáticamente muestras sintéticas en corpus de voz antes de usarlos para entrenar otros modelos de ASR o TTS.
- Monitorización de centros de atención telefónica: detectar llamadas generadas o reproducidas por sistemas TTS en flujos de atención al cliente, procesando cada segmento de 64.600 muestras de forma independiente.

## Benchmarks y rendimiento

Resultados held-out para la semilla 42 (EER, menor es mejor; evaluación con ventanas fijas de 64.600 muestras):

| Objetivo held-out | Enunciados | EER logit difference (%) | EER project score (%) |
|---|---:|---:|---:|
| AffectDF | 175.468 | 11,4981 | 11,1374 |
| InTheWild | 31.779 | 38,3898 | 38,5067 |
| ASV19 | 71.237 | 29,1658 | 27,5737 |

Mejor EER de validación (project score): 0,2323% en la época 10, paso 54.380. La validación se usa para seleccionar el checkpoint y está separada de los resultados de test. El archivo study_summary.json recoge medias y desviaciones estándar muestrales de las tres semillas (2, 42, 240) para los cuatro grupos de modelos, sin agrupar resultados entre semillas. No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el encoder XLS-R-300M en fp32 ronda los 1,2 GB de pesos, pero el modelo card no publica mediciones.
- GPU recomendadas: no disponible; el entrenamiento se ejecutó con PyTorch 2.4.1+cu121 y CUDA 12.1 en un clúster con Slurm (entorno hg-ssl-sdd.sqsh).
- Cabe en GPU consumer: no confirmado en la información disponible.
- Opciones de despliegue: el checkpoint usa el diccionario model_state de DeepFense y debe cargarse con el framework DeepFense (commit 3f2fe1146c48ea4bacc480dd96d806b6c72c09cf) y sus dependencias de fairseq. No se documentan exportaciones a ONNX, GGUF, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. Dentro del propio proyecto DeepFense existe la variante con frontend congelado (DeepFense/AffectDF_Wav2Vec2_MLP_NoAug_Seed42), que comparte receta salvo el flag freeze y la semilla, pero el modelo card no ofrece una tabla comparativa directa entre ambas variantes; solo indica que study_summary.json contiene medias y desviaciones estándar de los cuatro grupos de modelos evaluados.

## Limitaciones y advertencias

- Evaluación en ventanas fijas de 64.600 muestras (~4 s), no en enunciados completos; el rendimiento en audios más largos no está caracterizado.
- El EER en dominios externos es alto (38,39% en InTheWild, 29,17% en ASV19), lo que indica una generalización limitada fuera de AffectDF.
- Riesgo de sesgo por dominio y por condiciones de grabación: el modelo se entrenó sin aumentación de datos, lo que puede afectar a la robustez ante ruido, códecs o micrófonos distintos.
- Licencia de los pesos no disponible explícitamente; el modelo card advierte de que la licencia del código (Apache-2.0) no implica una licencia de pesos. Los datos AffectDF están bajo CC BY-NC 4.0, con uso previsto para investigación.
- Restricciones de uso comercial: no confirmadas; la naturaleza no comercial de los datos de entrenamiento y la ausencia de licencia de pesos son un caveat importante para producción.
- La carga del modelo requiere materializar los shards de audio embebido del dataset AffectDF, editar rutas en config.yaml y disponer del inicializador xlsr2_300m.pt; el script evaluation_reference.py exige el layout original del estudio, código DeepFense, Slurm y los datasets del clúster.
- El comando de evaluación con test.py no se volvió a ejecutar tras la subida; solo se comprobó su sintaxis por inspección del código.
- Riesgo de alucinación no aplica (es un clasificador), pero sí existe riesgo de falsos positivos y negativos en la detección, con umbral dependiente del dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepFense/AffectDF_Wav2Vec2_MLP_NoAug_Unfrozen_Seed42
- Variante con frontend congelado: https://huggingface.co/DeepFense/AffectDF_Wav2Vec2_MLP_NoAug_Seed42
- Dataset AffectDF: https://huggingface.co/datasets/DeepFense/AffectDF
- Código DeepFense: https://github.com/Yaselley/deepfense-framework
