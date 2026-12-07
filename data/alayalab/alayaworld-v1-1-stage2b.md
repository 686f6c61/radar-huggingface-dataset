# AlayaLab/AlayaWorld-v1.1-stage2b

## Resumen

AlayaWorld v1.1-stage2b es un checkpoint intermedio del modelo generativo de vídeo AlayaWorld, desarrollado por AlayaLab. Se trata del profesor autorregresivo (AR teacher) obtenido tras un ajuste fino supervisado (SFT) sobre LTX-2.3-22B, y sirve como base para la destilación de la etapa 3 que produce el modelo final de inferencia en 30 pasos. No es, por tanto, un modelo listo para uso directo en producción, sino una pieza de una cadena de entrenamiento publicada para reproducibilidad e investigación.

El modelo se enmarca en la categoría de world models de vídeo: genera vídeo condicionado por imagen (image-to-video) manteniendo coherencia temporal y memoria espacial a lo largo de la secuencia. Incorpora un mecanismo denominado ViGeo de memoria espacial, junto con un codificador comprimido de historial de fotogramas que aporta contexto a la generación autorregresiva.

La relevancia actual reside en su enfoque autorregresivo para vídeo de largo horizonte, una alternativa a los modelos de difusión puramente bidireccionales, y en su publicación abierta bajo la licencia comunitaria de LTX-2. El repositorio ocupa 26,3 GB y contiene los pesos completos del DiT ajustado más el codificador de historial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) autorregresivo con memoria espacial ViGeo, derivado de LTX-2.3-22B |
| Parametros totales | aproximadamente 22B (heredados de LTX-2.3-22B; no se detalla el recuento exacto del checkpoint) |
| Parametros activos | no disponible (no es un modelo MoE según la informacion proporcionada) |
| Longitud de contexto | no disponible (depende del historial de fotogramas codificado por `history_encoder.pt`) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en `transformer.pt` de 26,2 GB, presumiblemente fp16/bf16) |
| Idiomas soportados | no disponible (modelo de vídeo; no se documenta soporte lingüístico) |
| Licencia | LTX-2 Community License Agreement (académico y no comercial; uso comercial por entidades con ingresos anuales ≥ 10 M USD requiere licencia de Lightricks) |
| Formato de pesos | PyTorch `.pt` (`transformer.pt`, `history_encoder.pt`); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer (DiT) de aproximadamente 22B parámetros, inicializado desde LTX-2.3-22B y sometido a un ajuste fino completo (full fine-tuning) en la etapa 2b del pipeline de AlayaWorld. La innovación principal es el componente ViGeo de memoria espacial, que dota al modelo de un mecanismo de retención de información geométrica y espacial entre fotogramas, y un codificador de historial de fotogramas comprimido (`history_encoder.pt`, 33 MB) que resume el contexto pasado para la generación autorregresiva. El modo de inferencia objetivo es de 30 pasos, y este checkpoint actúa como profesor en la destilación de la etapa 3.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El pipeline documentado abarca las etapas 0 a 3 de entrenamiento y tres rutas de inferencia distintas, descritas en el repositorio del proyecto y en los informes técnicos asociados.

## Capacidades

- Generación de vídeo condicionada por imagen (image-to-video) con coherencia temporal.
- Generación autorregresiva de secuencias de vídeo con memoria espacial ViGeo.
- Mantenimiento de contexto mediante codificador de historial de fotogramas comprimido.
- Generación en 30 pasos de inferencia (configuración objetivo del pipeline).
- Actúa como profesor para destilación (etapa 3) hacia modelos de inferencia más rápidos.
- Integración con la librería `diffusers` mediante `AlayaWorldPipeline`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible (el modelo es exclusivamente de generación de vídeo).

## Casos de uso

- Investigación en world models de vídeo: el checkpoint permite reproducir la etapa 2b del pipeline y analizar el efecto del profesor autorregresivo en la destilación posterior, usando los scripts de entrenamiento del repositorio.
- Prototipado de image-to-video con memoria espacial: útil para experimentar con la coherencia geométrica entre fotogramas en secuencias sintéticas, ejecutando `infer_i2v_camera_ar.yaml` en modo validación.
- Generación de vídeo con control de cámara: la configuración de inferencia incluye control de cámara (`infer_i2v_camera_ar`), adecuada para previsualizaciones cinematográficas o de previsualización de escenas.
- Destilación de modelos de vídeo: sirve como base para entrenar variantes de menos pasos, aprovechando su rol de profesor en la etapa 3.
- Evaluación comparativa de arquitecturas AR frente a difusión bidireccional: permite medir diferencias de calidad y consistencia temporal en un mismo dataset.
- Reproducción académica de resultados: al estar publicados los pesos y los informes técnicos, facilita la verificación de resultados en entornos de investigación con licencia académica.
- Desarrollo de extensiones del pipeline: el codificador de historial separado permite experimentar con estrategias de compresión de contexto sin reentrenar el DiT completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos del DiT ocupan 26,2 GB en el formato distribuido; en fp16/bf16 se requiere al menos ~30 GB de VRAM solo para pesos, más memoria para activaciones y el codificador de historial. Con cuantización a 8 bits podría reducirse a ~15-20 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: A100 80 GB, H100 80 GB o GPUs con 48 GB o más para inferencia sin cuantizar; A6000 48 GB como mínimo práctico.
- Cabe en GPU de consumo: improbable en RTX 4090 (24 GB) sin cuantización agresiva; no se documenta soporte para cuantización en el repositorio.
- Opciones de despliegue: el pipeline oficial usa scripts propios (`scripts/finetune/train.sh`) con `diffusers`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM, no a difusión de vídeo).
- Latencia y throughput estimados: no disponible; la inferencia se realiza en 30 pasos, pero no se publican tiempos por fotograma ni resolución.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlayaWorld v1.1-stage2b | ~22B | no disponible | DiT autorregresivo con memoria espacial | LTX-2 Community (académico/no comercial) | Pesos abiertos en HF |
| LTX-2.3-22B | ~22B | no disponible | DiT de difusión para vídeo | LTX-2 Community | Pesos abiertos |
| Otros modelos image-to-video open source | no disponible | no disponible | difusión / AR | variable | variable |

La comparación se limita al modelo base del que deriva, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: no es un modelo final de inferencia; está pensado como profesor para destilación y requiere el pipeline completo de AlayaWorld para funcionar.
- Licencia restrictiva: uso académico y no comercial; las entidades con ingresos anuales ≥ 10 M USD necesitan licencia comercial de Lightricks.
- No se documentan sesgos específicos, pero al ser un modelo de vídeo entrenado con datos no especificados, puede reproducir sesgos visuales y demográficos del dataset.
- Riesgo de alucinación visual: como modelo generativo, puede producir contenido incoherente o no fiel a la imagen de entrada, especialmente en secuencias largas.
- Sin datos de benchmarks: no es posible evaluar su calidad objetiva frente a alternativas.
- Formato de pesos propietario (`.pt`) y ausencia de cuantizaciones oficiales, lo que limita el despliegue en hardware de consumo.
- No se documenta soporte multilingüe ni de texto; el modelo es exclusivamente de vídeo.
- La fecha de creación (2026-08-17) y los identificadores arXiv (2607.06291, 2607.18367, 2608.13492) deben verificarse en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/AlayaLab/AlayaWorld-v1.1-stage2b
- Repositorio GitHub: https://github.com/AlayaLab/AlayaWorld
- Licencia LTX-2: https://github.com/Lightricks/LTX-2/blob/main/LICENSE
- Informe introductorio: https://arxiv.org/abs/2607.06291
- Informe completo: https://arxiv.org/abs/2607.18367
- Informe v1.1: https://arxiv.org/abs/2608.13492
