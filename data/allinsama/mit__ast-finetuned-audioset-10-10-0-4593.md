# Allinsama/MIT__ast-finetuned-audioset-10-10-0.4593

## Resumen

El Audio Spectrogram Transformer (AST) es un modelo de clasificación de audio que adapta la arquitectura Vision Transformer (ViT) al dominio sonoro: la señal de audio se convierte primero en un espectrograma tratado como una imagen y, a continuación, se procesa con un transformer estándar. Fue introducido por Gong et al. en el artículo "AST: Audio Spectrogram Transformer" (arXiv:2104.01778) y esta ficha corresponde a la versión fine-tuned sobre AudioSet publicada en el Hub bajo el identificador `Allinsama/MIT__ast-finetuned-audioset-10-10-0.4593`, un espejo de la versión oficial de MIT.

El modelo resuelve el problema de etiquetado automático de audio en las 527 clases de AudioSet (sonidos ambientales, instrumentos, voces, eventos acústicos, etc.) y alcanza resultados state-of-the-art en diversos benchmarks de clasificación de audio. Con aproximadamente 86,6 millones de parámetros y un repositorio de 0,7 GB en formato safetensors, es lo bastante compacto para desplegarse en GPU de consumo y para integrarse en pipelines de análisis de audio en producción.

Su relevancia actual radica en que demuestra que un transformer puro de visión, sin convoluciones específicas de audio, puede superar a arquitecturas CNN especializadas cuando se entrena con suficientes datos (AudioSet e ImageNet), y sigue siendo una referencia habitual como extractor de características y clasificador base en tareas de audio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Audio Spectrogram Transformer (ViT aplicado sobre espectrogramas) |
| Parámetros totales | 86.594.063 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio fija de 10,24 s en la configuración estándar de AudioSet) |
| Tipos de cuantización | no disponible en la información proporcionada; compatible con cuantización estándar de PyTorch/safetensors (fp32, fp16, int8) |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

AST es un transformer puro de tipo ViT: el audio se transforma en un espectrograma Mel, se divide en parches (patches) de 16x16 y se pasa por una capa de proyección lineal seguida de una pila de bloques transformer con self-attention. La innovación clave del artículo original es que este enfoque, sin sesgos inductivos convolucionales específicos de audio, iguala o supera a CNN como PANNs cuando se preentrena con ImageNet y se fine-tunea con AudioSet.

Según la model card, esta versión está fine-tuned sobre AudioSet con la configuración `10-10-0.4593` (ventana de 10 s, stride de 10 s, mAP de 0,4593 en AudioSet). El entrenamiento original descrito en el paper utiliza AudioSet (aproximadamente 2 millones de clips etiquetados) y, en el caso del modelo base, preentrenamiento en ImageNet. No se detalla en la información disponible si hubo técnicas adicionales como mixup, espec-augment o decodificación especulativa; el paper original sí emplea SpecAugment y mixup durante el entrenamiento.

## Capacidades

- Clasificación de audio en las 527 clases de AudioSet (etiquetado multi-etiqueta).
- Extracción de embeddings de audio para tareas downstream (detección de eventos, segmentación, búsqueda por similitud).
- Procesamiento de clips de audio de duración fija (10,24 s en la configuración estándar).
- Funciona como backbone para fine-tuning en dominios específicos (habla, música, sonidos industriales, etc.).
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo puramente discriminativo de audio.
- Capacidades multilingües: no aplica (no procesa texto).

## Casos de uso

- **Etiquetado automático de archivos de audio en bibliotecas y archivos sonoros**: el modelo clasifica clips de 10 s en las 527 clases de AudioSet, permitiendo indexar y buscar contenido por eventos acústicos sin anotación manual.
- **Monitorización ambiental y detección de eventos**: en sistemas de vigilancia acústica (detección de cristales rotos, alarmas, disparos, llanto), AST actúa como clasificador multi-etiqueta sobre ventanas deslizantes de audio.
- **Análisis de contenido para plataformas de vídeo y podcast**: extracción de etiquetas temáticas (música, voz, ruido de fondo) para moderación, recomendación y generación de metadatos automáticos.
- **Detección de fallos en entornos industriales**: fine-tuning ligero sobre grabaciones de maquinaria para clasificar sonidos anómalos (rodamientos, fugas, cavitación) aprovechando el backbone preentrenado.
- **Preprocesado para pipelines de ASR y diarización**: usar los embeddings de AST como características para segmentar habla vs. música vs. ruido antes de pasar a un modelo de reconocimiento de voz.
- **Investigación en bioacústica**: clasificación de cantos de aves, vocalizaciones de mamíferos o sonidos marinos mediante fine-tuning sobre el backbone, con la ventaja de requerir menos datos que entrenar desde cero.
- **Generación de datasets etiquetados**: uso del modelo como anotador automático (weak labeling) para preetiquetar grandes corpus de audio antes de una revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que el modelo obtiene resultados state-of-the-art en varios benchmarks de clasificación de audio y que la configuración `10-10-0.4593` corresponde a un mAP de 0,4593 en AudioSet, pero no se incluyen tablas comparativas con otros modelos en la información proporcionada.

## Requisitos de hardware

- **VRAM estimada para inferencia**: aproximadamente 0,35 GB en fp32 (86,6 M parámetros x 4 bytes) más el overhead de activaciones; en fp16 ronda los 0,2 GB. Con batch pequeño cabe holgadamente en cualquier GPU consumer.
- **GPU recomendadas**: cualquier GPU con al menos 2 GB de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4090, A100, H100). Para procesamiento de grandes volúmenes en batch conviene una GPU con más memoria y mayor ancho de banda (A100/H100 o RTX 4090).
- **Cabe en GPU de consumo**: sí, en prácticamente todas las GPU consumer modernas, e incluso en CPU para inferencia de clips individuales.
- **Opciones de despliegue**: `transformers` (PyTorch) con `ASTForAudioClassification`, exportación a ONNX, TorchScript y `optimum`. No hay versiones GGUF/llama.cpp porque no es un modelo de lenguaje.
- **Latencia y throughput estimados**: no disponibles en la información proporcionada. En la práctica, un clip de 10 s se procesa en decenas de milisegundos en GPU consumer, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AST (este modelo) | 86,6 M | 10,24 s (config. estándar) | Clasificación AudioSet (527 clases) | BSD-3-Clause | Hugging Face |
| PANNs (CNN14) | ~81 M | variable (segmentos de 10 s) | Clasificación AudioSet | Apache-2.0 (repo original) | GitHub / Hugging Face |
| Wav2Vec2 (base) | ~95 M | variable (hasta 30 s) | Representaciones de habla / ASR | MIT / Apache-2.0 según checkpoint | Hugging Face |
| BEATs | ~90 M (iter3) | 10 s | Clasificación AudioSet | MIT (repo Microsoft) | GitHub / Hugging Face |

AST se distingue de PANNs por usar un transformer puro en lugar de CNN, y de Wav2Vec2 por estar orientado a clasificación general de audio (no solo habla). BEATs es un sucesor más reciente con mejores resultados en AudioSet, pero AST sigue siendo una referencia ligera y bien soportada en `transformers`.

## Limitaciones y advertencias

- **Sesgos conocidos**: el modelo se entrenó sobre AudioSet, un dataset con sesgo hacia sonidos presentes en vídeos de YouTube (música occidental, habla inglesa, entornos urbanos); el rendimiento en dominios poco representados (bioacústica, sonidos industriales, idiomas no ingleses) puede degradarse.
- **Riesgo de alucinación**: al ser un clasificador multi-etiqueta, puede asignar etiquetas con confianza moderada a sonidos ambiguos o fuera de distribución; conviene aplicar umbrales de confianza y validación humana en aplicaciones críticas.
- **Limitaciones de contexto**: la ventana estándar es de 10,24 s; eventos más largos requieren segmentación con solapamiento y agregación de predicciones.
- **Restricciones de licencia**: BSD-3-Clause permite uso comercial con atribución y sin endoso; es una licencia permisiva, pero debe conservarse el aviso de copyright.
- **Caveats para producción**: el repositorio tiene 0 descargas y 0 likes y fue creado en 2026-12-25, lo que sugiere que es un espejo no verificado; para producción conviene usar el checkpoint oficial de MIT/Hugging Face (`MIT/ast-finetuned-audioset-10-10-0.4593`) y verificar la integridad de los pesos.
- **No es un modelo generativo**: no produce texto ni transcripciones; para ASR hay que combinarlo con un modelo de reconocimiento de voz.

## Enlaces

- Hugging Face: https://huggingface.co/Allinsama/MIT__ast-finetuned-audioset-10-10-0.4593
- Checkpoint oficial de referencia: https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593
- Paper AST: https://arxiv.org/abs/2104.01778
- Repositorio original: https://github.com/YuanGongND/ast
- Documentación de `transformers`: https://huggingface.co/docs/transformers/main/en/model_doc/audio-spectrogram-transformer
- AudioSet: https://research.google.com/audioset/
