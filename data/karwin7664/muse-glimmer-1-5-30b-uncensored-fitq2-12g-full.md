# karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ2-12G-Full

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-FITQ2-12G-Full es una cuantización en formato FITQ 2.0 (trellis) del modelo multimodal OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicada por el usuario karwin7664. El checkpoint base es un modelo de 30.000 millones de parámetros nominales (3.636.022.416 parámetros almacenados en los metadatos del Hub) con capacidad de entrada image-text-to-text, es decir, procesa texto e imágenes y genera texto. La cuantización reduce el peso total del repositorio a 10,5 GB, con pesos de texto residentes en VRAM de 8,43 GiB y un codificador visual fq6 de 1,35 GiB (9,78 GiB en total), pensada para caber en GPUs de 12 GB de VRAM dejando margen para caché KV de 32k tokens y activaciones.

La publicación es relevante porque demuestra un caso práctico de cuantización trellis de 2,12 bits por peso (bpw) con corrección de escala (+0 B de "healing") que, según el autor, reduce la KL de validación un 14,12% (macro -14,87%) respecto al modelo BF16 original, manteniendo pesos de visión y texto en GPU. Su licencia es Apache-2.0, heredada del modelo base, y la cuantización se generó con la herramienta Morrowmake/fitq v2.0.1. No obstante, el ecosistema de ejecución asociado (CUDAXceed y sus forks) es externo al modelo y no está validado de forma independiente en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta de familia muse_glimmer; pipeline multimodal image-text-to-text) |
| Parametros totales | 3.636.022.416 (metadatos del Hub; el nombre del modelo indica 30B nominales) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la documentación (el autor menciona margen para caché KV de "32k+") |
| Tipos de cuantizacion | FITQ 2.0 (v2.0.1), trellis, 2,12 bpw; codificador visual en fq6 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería trellis) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base: solo indica que la cuantización es un tipo trellis produced con FITQ 2.0 (contenedor v2, cuantizador de 15 códigos) y que se aplicó redondeo trellis bilateral en `H_out` con verificación de corrección de escala de filas (`--heal`) y evaluación directa frente al modelo BF16 original mediante `fitq eval`. El resultado del proceso es una reducción del 14,12% (macro 14,87%) en la KL de validación tras la corrección de escala posterior a la cuantización.

Los datos de entrenamiento del modelo base no están disponibles en esta ficha: se desconoce el número de tokens, la composición del dataset y si hubo ajuste con RLHF, DPO u otras técnicas. Tampoco se documentan innovaciones técnicas del modelo original (por ejemplo, decodificación especulativa o atención lineal). La única innovación documentada corresponde al pipeline de cuantización (FITQ 2.0 con corrección de escala) y al software de inferencia asociado (CUDAXceed), con soporte declarado para GPUs NVIDIA desde `sm_61` hasta `sm_121a`.

## Capacidades

- Generación de texto y razonamiento conversacional en modalidad multimodal (image-text-to-text): acepta imágenes y texto como entrada.
- Procesamiento de imágenes y preguntas visuales (pipeline `image-text-to-text`), con codificador visual incluido en el checkpoint cuantizado.
- Conversación multiturno (etiqueta `conversational`).
- El modelo base está publicado como "Uncensored", lo que implica que los filtros de contenido han sido reducidos o eliminados en el ajuste del autor original.
- Capacidades especiales del modelo base (modo de razonamiento, tool calling, agentes, inglés u otros idiomas) no disponibles en la documentación.

## Casos de uso

- Atención al cliente con soporte visual: el modelo puede recibir imágenes de capturas o productos y texto del usuario para responder consultas; el margen de ~2 GiB que deja el checkpoint tras cargar los 9,78 GiB de pesos permite mantener una caché KV de 32k tokens en GPUs de 12 GB.
- Descripción y análisis de imágenes en pipelines de contenido: generación de descripciones, etiquetas o resúmenes de imágenes subidas por usuarios en un flujo de publicación (imagen de entrada, texto generado como salida).
- Demostraciones de inferencia multimodal en hardware de consumo: el formato FITQ 2.0 de 10,5 GB en disco está pensado explícitamente para GPUs de 12 GB, lo que permite ejecutar un modelo multimodal de ~30B nominales en equipos de rango medio.
- Investigación sobre cuantización trellis: el checkpoint incluye métricas de KL de validación frente al BF16 base, por lo que sirve como punto de referencia para estudiar el efecto de cuantizar a 2,12 bpw con corrección de escala.
- Entornos con requisitos de licencia permisiva: al conservar Apache-2.0, puede integrarse en productos o servicios con atribución y sin cláusulas adicionales de uso no comercial, siempre que se respete la licencia del modelo base.
- Pruebas con contenido no filtrado: el modelo base "Uncensored" puede emplearse en tareas de análisis de texto sensible donde otros modelos rechazan la petición, bajo responsabilidad del operador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato cuantitativo aportado es la reducción de KL de validación tras la corrección de escala: -14,12% (macro -14,87%) respecto al BF16 original, según las métricas de `fitq eval` del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,43 GiB de pesos de texto + 1,35 GiB de visión (fq6) = 9,78 GiB en GPU, con cabeza para caché KV de 32k tokens y activaciones, dentro de una GPU de 12 GB.
- GPU recomendadas: cualquier GPU NVIDIA de 12 GB o más con soporte CUDA; el ecosistema CUDAXceed declara compilaciones para `sm_61` (Pascal) hasta `sm_121a` (Blackwell) y forks específicos para Volta (V100), Turing, Ampere (A100, RTX 30), Ada (RTX 40, L40S), Hopper (H100, H200) y Blackwell.
- ¿Cabe en GPU de consumo? Sí, según el autor, en GPUs de 12 GB como RTX 3060 12GB o RTX 4070; no se indica soporte para GPUs de menos de 12 GB.
- Opciones de despliegue: el formato FITQ 2.0 requiere la librería trellis y el motor CUDAXceed (o sus forks por arquitectura); no se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni generadores GGUF estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-FITQ2-12G-Full | 3.636.022.416 almacenados (30B nominales); 2,12 bpw | No disponible (margen para 32k+ KV) | Sin benchmarks; -14,12% KL vs BF16 | Apache-2.0 | Hub de Hugging Face, motor CUDAXceed |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B (BF16) | No disponible | Referencia BF16 del ajuste "Uncensored" | Apache-2.0 | Hub de Hugging Face |
| Otros modelos multimodales de 30B | No disponible | No disponible | No disponible | No disponible | No disponible |

La información disponible solo permite comparar el checkpoint cuantizado con su origen BF16 en el repositorio del autor; no se han proporcionado datos de modelos competidores.

## Limitaciones y advertencias

- Modelo "Uncensored": el ajuste del modelo base elimina o reduce los filtros de contenido; puede generar texto sensible o inadecuado y requiere supervisión en producción.
- No hay benchmarks públicos del modelo base ni del cuantizado en la información disponible: el -14,12% de KL es una métrica interna del autor, no una evaluación de calidad en tareas.
- La cuantización a 2,12 bpw puede degradar la calidad, especialmente en razonamiento y visión; no se dan métricas por tarea.
- Idiomas soportados no documentados: no se recomienda asumir multilingüismo.
- Latencia y throughput desconocidos; el autor recomienda GPUs de 12 GB, pero no se aportan medidas.
- El ecosistema de inferencia (CUDAXceed y forks) es de terceros, con enlaces de afiliación y despliegue en la nube (Vast.ai, RunPod) incluidos en la model card; debe evaluarse su madurez y seguridad antes de usarlo en producción.
- Licencia Apache-2.0: uso comercial permitido con atribución; no obstante, el origen "Uncensored" puede ser incompatible con políticas internas de contenido o requisitos regulatorios.
- La ficha del Hub no incluye la model card del modelo base: faltan detalles de arquitectura, entrenamiento y contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ2-12G-Full
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Motor CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks de CUDAXceed: https://github.com/wjsghk7664/CUDAXceed/discussions
- Herramienta de cuantización FITQ: https://github.com/Morrowmake/fitq
- Forks de arquitectura: https://github.com/wjsghk7664/VoltaXceed · https://github.com/wjsghk7664/TuringXceed · https://github.com/wjsghk7664/AmpereXceed · https://github.com/wjsghk7664/AdaXceed · https://github.com/wjsghk7664/HopperXceed · https://github.com/wjsghk7664/BlackwellXceed
- Despliegue en la nube (enlaces de la model card): https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FMuse-Glimmer-1.5-30B-Uncensored-FITQ2-12G-Full · https://runpod.io?ref=f5b5tjov · https://github.com/wjsghk7664/cudaxceed-cloud
