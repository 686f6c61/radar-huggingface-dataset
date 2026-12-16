# DeepFense/AffectDF_Wav2Vec2_AASIST_NoAug_Unfrozen_Seed240

## Resumen

DeepFense/AffectDF_Wav2Vec2_AASIST_NoAug_Unfrozen_Seed240 es un detector binario de deepfakes de voz que combina un codificador auto-supervisado XLS-R-300M (de fairseq) con un backend de clasificación AASIST. Lo desarrolla el proyecto DeepFense y se ha entrenado sobre el conjunto AffectDF, con el frontend completamente descongelado (fine-tuning total del encoder) y sin técnicas de aumento de datos. Se trata de una ejecución independiente de la semilla 240 dentro de un estudio de tres semillas (2, 42 y 240), no de un ensamble.

El modelo clasifica fragmentos de audio de 16 kHz en dos clases: 0 = spoof (falso) y 1 = bonafide (auténtico). Su relevancia radica en que cuantifica el efecto de descongelar el encoder auto-supervisado frente a la versión congelada del mismo estudio, y publica resultados sobre tres conjuntos de test retenidos (AffectDF, InTheWild y ASV19). El repositorio ocupa 3,8 GB e incluye el checkpoint, las configuraciones de entrenamiento y los registros de métricas y procedencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLS-R-300M (wav2vec2 auto-supervisado, fairseq) como frontend + AASIST como backend de clasificación |
| Parametros totales | No disponible de forma explícita; el frontend es XLS-R-300M (aproximadamente 300 M) más el backend AASIST |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como ventana de texto; entrada fija de 64.600 muestras a 16 kHz (aproximadamente 4,04 s) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible para los pesos (el código DeepFense es Apache-2.0; el dataset AffectDF es CC BY-NC 4.0) |
| Formato de pesos | Checkpoint PyTorch `.pth` (`best_model.pth`) con diccionario `model_state` de DeepFense |

## Arquitectura y entrenamiento

El modelo sigue un esquema híbrido de dos etapas: un frontend XLS-R-300M, encoder auto-supervisado de wav2vec2 de 300 millones de parámetros inicializado desde el checkpoint pretrenado de fairseq (`xlsr2_300m.pt`), y un backend AASIST que actúa como clasificador anti-spoofing. En esta variante el frontend está descongelado, de modo que se entrenan tanto el encoder como el backend; la receta parte del mismo inicializador pretrenado y no del checkpoint del detector congelado. El backend se especifica en la configuración guardada.

El entrenamiento usa las particiones oficiales de train y validación de AffectDF, con selección del checkpoint según el mejor EER de validación. Se emplean 16 kHz de audio, los primeros 64.600 muestras, relleno por repetición en clips más cortos y sin recorte aleatorio ni aumento de datos. Hiperparámetros: batch de 16, Adam con learning rate 0,0001 y weight decay 0,0001, scheduler exponencial con gamma 0,9, máximo de 10 épocas con paciencia de early stopping de 3, pesos de entropía cruzada [1,0, 1,0] y etiquetas 0=spoof, 1=bonafide. Entorno PyTorch 2.4.1+cu121 con CUDA 12.1. El mejor checkpoint de validación se alcanzó en la época 8, paso 43.504, con un EER de validación (project score) del 0,1257 %.

## Capacidades

- Detección binaria de voz sintética o manipulada (spoof) frente a voz auténtica (bonafide) en audio de 16 kHz.
- Clasificación de fragmentos de audio de duración fija (primeras 64.600 muestras, aproximadamente 4 s).
- Puntuación continua mediante logits; el estudio reporta tanto la diferencia de logits (`logit_bonafide - logit_spoof`) como el logit bonafide (project score).
- Evaluación reproducible sobre tres conjuntos retenidos: AffectDF, InTheWild y ASV19.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades de visión o audio generativo.
- No se documentan capacidades multilingües específicas ni modo de razonamiento.

## Casos de uso

- Verificación anti-spoofing en sistemas de autenticación biométrica por voz: el modelo puede actuar como filtro previo a un sistema de reconocimiento de locutor para rechazar grabaciones sintéticas o reproducidas, dado que se ha evaluado sobre ASV19, un conjunto orientado a este escenario.
- Moderación de contenido en plataformas de audio: análisis de fragmentos cortos (unos 4 s) para marcar posibles voces generadas por IA en llamadas, notas de voz o publicaciones.
- Investigación en detección de deepfakes: línea base reproducible con semilla fija (240), configuración y métricas publicadas para comparar el efecto de descongelar el frontend XLS-R frente a la versión congelada.
- Auditoría de pipelines de datos de voz: filtrado de datasets de audio para retirar muestras sintéticas antes de usarlos en entrenamiento de modelos de habla.
- Detección en entornos de call center: integración en el flujo de atención telefónica para señalar llamadas con voz clonada, evaluando primero el umbral sobre un conjunto de validación propio.
- Evaluación comparativa de robustez: uso de los resultados en InTheWild (EER del 41,78 % en logit difference) para estudiar la degradación del detector en condiciones fuera de dominio y decidir si requiere reentrenamiento o adaptación.

## Benchmarks y rendimiento

Resultados retenidos para la semilla 240 (EER, menor es mejor; evaluaciones de 64.600 muestras fijas, no de locución completa):

| Conjunto de test | Enunciados | EER logit difference (%) | EER project score (%) |
|---|---:|---:|---:|
| AffectDF | 175.468 | 18,2923 | 18,5779 |
| InTheWild | 31.779 | 41,7823 | 42,1126 |
| ASV19 | 71.237 | 57,7427 | 57,6066 |

EER de validación (project score): 0,1257 % en la época 8, paso 43.504. El archivo `study_summary.json` recoge medias y desviaciones estándar muestrales de las cuatro configuraciones de modelo del estudio, sin agrupar resultados entre semillas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 3,8 GB y el frontend XLS-R-300M más el backend AASIST requieren cargar el checkpoint completo en memoria.
- GPU recomendadas: no disponibles en la información proporcionada; el entrenamiento se ejecutó en un clúster con Slurm y el entorno `hg-ssl-sdd.sqsh`.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del encoder (aproximadamente 300 M de parámetros) es plausible en GPUs con suficiente VRAM, pero no hay datos publicados.
- Opciones de despliegue: carga mediante el framework DeepFense (commit `3f2fe1146c48ea4bacc480dd96d806b6c72c09cf`) con dependencias de fairseq; el checkpoint usa el diccionario `model_state` de DeepFense y no es directamente compatible con llama.cpp, Ollama o vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AffectDF_Wav2Vec2_AASIST_NoAug_Unfrozen_Seed240 | XLS-R-300M + AASIST | 64.600 muestras (aprox. 4 s) | EER 18,29 % AffectDF, 41,78 % InTheWild, 57,74 % ASV19 | No disponible (código Apache-2.0, dataset CC BY-NC 4.0) | Hugging Face, requiere DeepFense |
| AffectDF_Wav2Vec2_AASIST_NoAug_Seed240 (versión congelada) | XLS-R-300M congelado + AASIST | 64.600 muestras | No disponible en la información proporcionada | No disponible | Hugging Face |
| Otras variantes del estudio AffectDF (semillas 2 y 42) | XLS-R-300M + AASIST | 64.600 muestras | No disponible en la información proporcionada | No disponible | Hugging Face |

## Limitaciones y advertencias

- El EER en ASV19 supera el 50 % (57,74 %), lo que indica un rendimiento pobre fuera de dominio; en InTheWild también es elevado (41,78 %). El modelo no es fiable en condiciones distintas a las de AffectDF sin adaptación.
- Las evaluaciones se realizan sobre fragmentos fijos de 64.600 muestras, no sobre locuciones completas, por lo que el rendimiento en audio largo no está caracterizado.
- No se ha publicado licencia específica para los pesos; el código DeepFense es Apache-2.0 y el dataset AffectDF es CC BY-NC 4.0, lo que restringe el uso comercial de los datos de entrenamiento.
- El uso previsto es investigación en detección de deepfakes de voz; no hay validación para producción.
- La carga requiere el framework DeepFense y dependencias de fairseq, además del inicializador XLS-R-300M (`xlsr2_300m.pt`) y la materialización de los shards de audio del dataset; la configuración debe editarse con rutas locales.
- El comando de evaluación con `test.py` no se volvió a ejecutar tras la subida; solo se comprobó su sintaxis por inspección del código.
- Riesgo de sesgos y de alucinación no aplica en el sentido habitual de modelos generativos, pero no se documentan sesgos por idioma, acento o canal de grabación.
- No se dispone de información sobre cuantización, latencia ni requisitos de hardware verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeepFense/AffectDF_Wav2Vec2_AASIST_NoAug_Unfrozen_Seed240
- Versión congelada del mismo estudio: https://huggingface.co/DeepFense/AffectDF_Wav2Vec2_AASIST_NoAug_Seed240
- Dataset AffectDF: https://huggingface.co/datasets/DeepFense/AffectDF
- Código DeepFense: https://github.com/Yaselley/deepfense-framework
