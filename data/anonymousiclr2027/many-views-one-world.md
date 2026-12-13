# anonymousICLR2027/many-views-one-world

## Resumen

SyncWM es un artefacto de inferencia presentado como contribución anónima a ICLR 2027 para generación de vídeo multi-vista con un modelo del mundo ("world model"). No es un modelo generativo autónomo: se distribuye como dos adaptadores LoRA (etiquetados LOW y HIGH) que deben montarse sobre un modelo base externo, LingBot-World, junto con un VAE Wan2.1 y un codificador de texto UMT5-XXL. El repositorio ocupa 2,1 GB e incluye el código del sampler de ruta mixta, el runtime de inferencia de LingBot y los checkpoints en formato PyTorch (`.pt`) del paso 8500.

La propuesta técnica es una ruta de denoising híbrida: durante la difusión, el adaptador HIGH (sin condicionamiento de interacción) se usa para pasos con nivel de ruido alto (t >= 0,947) y el adaptador LOW (con proyector de interacción) toma el relevo por debajo de ese umbral. El objetivo declarado es la generación de vídeo condicionada por cámara y por interacciones, con una resolución de salida de 832x480 a 16 FPS y 81 fotogramas en la configuración de ejemplo.

La relevancia es limitada en su estado actual: el artefacto no es autocontenido. Las revisiones públicas exactas del modelo base, el VAE y el codificador de texto figuran como "TODO" en la model card, los datos de condición (cachés densas, alineadas y de estado) debe aportarlos el usuario, y el propio autor reconoce que no se ha vuelto a ejecutar una generación completa de ruta mixta con el paquete publicado en las condiciones de hardware disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión para vídeo multi-vista con adaptadores LoRA sobre modelo base LingBot-World; sampler de ruta mixta LOW/HIGH |
| Parámetros totales | no disponible (solo se publican adaptadores; el recuento depende del modelo base no incluido) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (condicionamiento por clip: 81 fotogramas, 21 fotogramas latentes) |
| Tipos de cuantización | no disponible (checkpoints en PyTorch; runtime con soporte bf16 para el codificador de texto) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch, solo inferencia, sanitizados) |

## Arquitectura y entrenamiento

El sistema se organiza en dos expertos que comparten el proceso de denoising. El adaptador HIGH incorpora LoRA, un codificador denso y un proyector de estado, y opera en la fase de mayor ruido. El adaptador LOW añade además un proyector de interacción (dimensiones 134 -> 128) y se activa por debajo del umbral sigma 0,947, donde el condicionamiento de interacción pasa a estar activo. Ambos checkpoints corresponden al paso 8500 de entrenamiento y se han sanitizado eliminando estado del optimizador, rutas de entrenamiento y metadatos de reanudación, verificándose claves, formas, dtypes y valores contra los checkpoints originales.

Hay una discrepancia de resolución densa documentada por el propio autor: LOW se entrenó y ejecuta con un mapa de condición `[7,240,416]`, mientras que HIGH se entrenó con `[7,176,320]` pero en inferencia consume el mismo manifiesto compartido `[7,240,416]` que LOW. Esta mezcla de linajes de resolución se señala explícitamente como una advertencia de validación conocida. No se publican detalles sobre volumen de tokens de entrenamiento, composición del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generación de vídeo multi-vista condicionada por trayectoria de cámara (poses e intrínsecos por clip).
- Condicionamiento por texto mediante codificador UMT5-XXL y tokenizador `google/umt5-xxl`.
- Condicionamiento por interacción en la fase LOW del sampler (proyector de interacción dedicado).
- Ruta de muestreo mixta con frontera de ruido configurable (`--boundary-override`).
- Generación por chunks (`--chunk-size`) con pasos de muestreo y escala de guía configurables.
- Salida de vídeo a 832x480, 16 FPS, 81 fotogramas en la configuración de referencia.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni audio.

## Casos de uso

- Investigación en modelos del mundo: reproducción de experimentos de generación de vídeo con condicionamiento de cámara sobre el modelo base LingBot-World, usando los manifiestos de condición aportados por el usuario.
- Síntesis de vistas noveles para robótica y conducción autónoma: generar trayectorias de cámara alternativas a partir de un fotograma inicial y poses, útil para aumentar datos de entrenamiento de políticas visuales.
- Evaluación comparativa de adaptadores: el diseño de dos expertos con frontera de ruido ajustable permite estudiar el efecto del reparto LOW/HIGH en la calidad del vídeo generado.
- Prototipado de condicionamiento por interacción: el proyector 134 -> 128 del adaptador LOW sirve como banco de pruebas para investigar cómo inyectar señales de interacción en un difusor de vídeo.
- Reproducción académica de artefactos ICLR: el paquete incluye hashes SHA256, inventario de tensores y documentación de contratos de checkpoint, lo que facilita la verificación estática en revisiones por pares.
- Generación de clips cortos condicionados por prompt: con `prompt.txt` en el directorio del clip, el pipeline produce vídeos de 5 segundos aproximadamente a 16 FPS para demostraciones cualitativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio pesa 2,1 GB, pero la inferencia requiere además el modelo base LingBot-World, el VAE Wan2.1 y el codificador UMT5-XXL, cuyos tamaños no se especifican.
- GPU recomendadas: no disponible. El perfil de dependencias empaquetado apunta a CUDA 12.4 y requiere `flash-attn==2.7.4.post1`.
- Compatibilidad con GPU de consumo: no confirmada; el flag `--no-offload-model` sugiere que existe una ruta con offloading para reducir memoria, pero no se detallan requisitos mínimos.
- Despliegue: script propio `tools/sample_memory_dense_adapter_interaction_eval_v1.py` sobre el runtime `vendor/lingbot`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que no se ha reejecutado una generación completa de ruta mixta con el paquete publicado.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento frente a alternativas de generación de vídeo multi-vista.

## Limitaciones y advertencias

- El artefacto no es autocontenido: faltan el modelo base LingBot-World, el VAE Wan2.1 y los pesos del codificador UMT5-XXL, cuyas revisiones públicas exactas están marcadas como "TODO".
- Los checkpoints son adaptadores, no modelos generativos independientes; sin el modelo base no producen salida.
- El usuario debe aportar las cachés de condición densa, alineada y de estado/interacción en formatos y manifiestos concretos.
- Discrepancia de resolución densa entre entrenamiento de HIGH (`[7,176,320]`) e inferencia compartida (`[7,240,416]`), reconocida como caveat de validación.
- No se ha verificado una generación completa de ruta mixta desde el paquete publicado; solo se ha realizado validación estática (parseo de CLI, inventarios de tensores, hashes).
- El repositorio es anónimo y de fecha futura (creado en 2026), con cero descargas y cero likes; no hay evidencia de uso comunitario.
- No se documentan sesgos, comportamiento multilingüe ni tasas de alucinación; al ser generación de vídeo, el riesgo relevante es la producción de contenido visual plausible pero incorrecto.
- Licencia Apache 2.0 permite uso comercial, pero la licencia del modelo base externo no se especifica y puede imponer restricciones adicionales.
- El pipeline de Hugging Face no está definido, por lo que no se puede cargar con `transformers` de forma estándar.

## Enlaces

- Hugging Face: https://huggingface.co/anonymousICLR2027/many-views-one-world
- Documentación de inferencia incluida en el repo: `docs/INFERENCE.md`
- Documentación de checkpoints incluida en el repo: `docs/CHECKPOINTS.md`
- Manifiesto de checkpoints: `checkpoint_manifest.json`
- Configuración de ruta mixta: `configs/mixed_route.json`
- Paper, blog, repositorio de código o demo: no disponible
