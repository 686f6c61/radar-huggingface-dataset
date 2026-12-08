# cyun9286/IGGT4D-causal-v19r10-step5676

## Resumen

IGGT4D-causal-v19r10-step5676 es un modelo de geometría causal para vídeo desarrollado por el usuario cyun9286 y publicado en Hugging Face. No es un modelo generativo de texto ni de imagen: dado un flujo de fotogramas RGB, predice profundidad por píxel, rayos, parámetros de cámara (matrices intrínsecas y extrínsecas) y, opcionalmente, características de instancia. El modelo no reconstruye ni genera RGB; su salida es puramente geométrica.

La arquitectura es un transformer con atención causal sobre el eje temporal, con RoPE espacial, tokens de cámara aprendidos y cabezas específicas para profundidad, rayos, cámara e instancias. El checkpoint exportado contiene 1.359.504.347 parámetros (aproximadamente 1,36 mil millones) en safetensors, con un repositorio de 5,4 GB. La ventana de atención operativa es de 64 fotogramas, incluyendo el fotograma actual y un ancla persistente del fotograma cero; tras cada llamada se retienen como máximo 63 fotogramas de KV.

Su relevancia radica en que ofrece una implementación de inferencia en streaming autocontenida, sin dependencia del repositorio de entrenamiento, del profesor DA3, de un VAE ni de pesos adicionales. Esto permite reconstrucción geométrica incremental de secuencias de vídeo con memoria acotada, algo útil para SLAM, odometría visual y pipelines de percepción en tiempo real. El modelo tiene 25 descargas y ningún "like" en el momento de la consulta, lo que indica un uso muy incipiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con atención sobre el eje temporal, RoPE espacial, tokens de cámara aprendidos y cabezas de profundidad, rayos, cámara e instancias |
| Parámetros totales | 1.359.504.347 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | ventana de atención de 64 fotogramas (fotograma actual + ancla del fotograma cero; hasta 63 fotogramas de KV retenidos) |
| Tipos de cuantización | no disponible (el checkpoint se distribuye en los dtypes originales) |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | no disponible en los metadatos; el repo incluye `LICENSE` y `THIRD_PARTY_NOTICES.md` |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un transformer causal que procesa un fotograma RGB por llamada a `stream_step`, usando únicamente el KV histórico. Conserva la arquitectura del backbone, el RoPE espacial, los tokens de cámara aprendidos y las cabezas de profundidad, rayos, cámara e instancias. El wrapper de streaming añade recorte acotado de KV y extracción estable de pose. Las cuatro capas de características están en los índices 19, 27, 33 y 39. La normalización ImageNet se aplica dentro de `stream_step`, por lo que no debe normalizarse dos veces.

El checkpoint corresponde al paso 5676 de un entrenamiento cuyo repositorio no se distribuye. La model card menciona un profesor DA3 y métodos de entrenamiento causal completo en el árbol de código fuente, pero el wrapper de streaming no los invoca: usa la ruta evaluada de un solo fotograma con `use_cache=True`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El estado exportado incluye backbone, cabeza de profundidad/rayos, componentes de cámara y cabeza de instancias, pero excluye el estado del optimizador, por lo que reanudar el entrenamiento exacto requiere el checkpoint original.

## Capacidades

- Estimación de profundidad por píxel a partir de RGB, con mapa de confianza asociado.
- Predicción de rayos y extracción de matrices de cámara mediante un solver de rayos oficial con confianza y semilla fija por fotograma.
- Predicción de pose de cámara mediante cabeza dedicada (`camera_encoding`), con salida en convención OpenCV cámara-a-mundo (c2w) de 4×4 e intrínsecos en unidades de píxel.
- Extracción opcional de un mapa de características de instancia de ocho canales (no son IDs de instancia agrupados).
- Inferencia en streaming causal: un fotograma por llamada, sin reescritura de predicciones anteriores.
- Exportación opcional de nube de puntos RGB en PLY con memoria de host acotada.
- Generación de vídeo de previsualización comparando entrada y profundidad.
- Soporte de lotes en `stream_step` a bajo nivel; las utilidades de pose y la CLI están pensadas para tamaño de lote uno.
- No soporta tool calling, function calling, agentes ni capacidades lingüísticas: es un modelo puramente visual-geométrico.

## Casos de uso

- Reconstrucción 3D incremental de vídeo: procesar una secuencia fotograma a fotograma y acumular la nube de puntos PLY para obtener una reconstrucción densa con memoria acotada, adecuada para escenas largas sin cargar todo el vídeo en memoria.
- Odometría visual y SLAM: usar las matrices c2w y los intrínsecos por fotograma como entrada de un sistema de seguimiento de cámara, aprovechando que las predicciones pasadas no se reescriben y el KV se recorta a 64 fotogramas.
- Percepción para robótica móvil: estimar profundidad y pose en tiempo real desde una cámara monocular, con la ventaja de que el modelo no requiere pose de ground-truth ni lookahead de RGB futuro.
- Preprocesado para pipelines de NeRF o Gaussian Splatting: generar poses de cámara y mapas de profundidad por fotograma como inicialización geométrica antes de un ajuste posterior.
- Análisis de vídeo en streaming con memoria limitada: procesar directorios de imágenes o vídeos largos con `--max-frames`, `--start-frame` y `--stride` para controlar el muestreo y el coste computacional.
- Segmentación geométrica asistida: usar el mapa de instancia de ocho canales como característica intermedia para tareas posteriores de agrupación o segmentación, teniendo en cuenta que no son IDs finales.
- Evaluación de calidad geométrica: comparar la profundidad predicha con la entrada RGB mediante el vídeo de previsualización para detectar fallos en escenas con poca textura o movimiento rápido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye un `validation_report.json` con comprobaciones reales en GPU sobre el archivo de pesos exportado, incluyendo coincidencia de salidas y caché con el wrapper de entrenamiento sobre 70 fotogramas, cruce del límite de evicción de 64 fotogramas y verificaciones del solver de rayos y del RNG por fotograma, pero no se proporcionan métricas numéricas de precisión (por ejemplo, error de profundidad o de pose) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el `summary.json` generado por la CLI registra el pico de memoria GPU asignada por PyTorch, lo que permite medirla en cada ejecución. Con 1,36 mil millones de parámetros en float32, los pesos ocupan aproximadamente 5,4 GB, a lo que hay que sumar activaciones y caché KV.
- GPU recomendadas: la validación se realizó en una GPU H20 con PyTorch 2.6.0+cu124. El código de atención fusionada requiere CUDA.
- Cabe en GPU de consumo: no confirmado en la información disponible; el requisito de CUDA y el tamaño del checkpoint sugieren que GPUs de consumo con suficiente VRAM podrían ejecutarlo, pero no hay datos que lo verifiquen.
- Opciones de despliegue: el paquete incluye su propia CLI (`inference.py`) y API de Python (`load_iggt`, `stream_step`, `ray_geometry`, `camera_geometry`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El `summary.json` registra el tiempo transcurrido por ejecución.
- Multi-GPU: se recomienda un proceso por GPU.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de estimación de profundidad y pose causal, ni datos de rendimiento que permitan establecer una comparación rigurosa.

## Limitaciones y advertencias

- No genera ni reconstruye RGB: solo predice geometría (profundidad, rayos, cámara e instancias).
- La ventana de atención está limitada a 64 fotogramas; escenas que requieran memoria más allá de ese horizonte pueden degradarse.
- No hay entrada de pose de ground-truth, ni lookahead de RGB futuro, ni ajuste de escala por vídeo, ni inferencia del profesor en la ruta de streaming.
- La CLI no ejecuta el fusionador de IDs de instancia del proyecto original ni la reescritura opcional de máscaras históricas; el mapa de instancia son características crudas de ocho canales.
- La nube de puntos usa la pose predicha y la escala cruda predicha, sin alineación con ground-truth; solo se eliminan puntos con profundidad inválida o no positiva.
- El solver de rayos usa una semilla fija por fotograma de cero y estado RNG aislado; aplicaciones que dependan de otra aleatoriedad deben tenerlo en cuenta.
- La normalización ImageNet ya se aplica dentro de `stream_step`; normalizar de nuevo introduce un error.
- La licencia no está disponible en los metadatos; antes de uso comercial debe revisarse `LICENSE` y `THIRD_PARTY_NOTICES.md` del repositorio.
- El modelo tiene un uso muy incipiente (25 descargas, 0 likes) y no se han publicado métricas de precisión en la información disponible, por lo que su robustez en producción no está validada de forma independiente.
- Riesgo de alucinación geométrica en escenas con poca textura, movimiento rápido u oclusiones; no hay datos que cuantifiquen este riesgo.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/cyun9286/IGGT4D-causal-v19r10-step5676
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
