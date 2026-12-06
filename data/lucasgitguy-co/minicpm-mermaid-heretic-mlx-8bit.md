# Lucasgitguy-co/minicpm-mermaid-heretic-MLX-8bit

## Resumen

MiniCPM Mermaid Heretic MLX 8-bit es una cuantización en 8 bits del modelo Lucasgitguy-co/minicpm-mermaid-heretic, publicada por el mismo autor (Lucasgitguy-co) y orientada al ecosistema MLX de Apple Silicon. El modelo base pertenece a la familia MiniCPM (arquitectura MiniCPMV4_7, según los tags de Hugging Face) y este artefacto concreto se distribuye en formato safetensors con pesos de 8 bits para su uso con la librería mlx y mlx_vlm. Cuenta con 1.554.476.272 parámetros totales y un repositorio de 2,8 GB.

La relevancia de esta ficha es acotada: se trata de una cuantización derivada de un modelo base de autoría independiente, sin model card técnica detallada, sin resultados de benchmarks publicados y con cero descargas y cero likes en el momento de la consulta. No hay información sobre el proceso de entrenamiento del modelo base, los datos utilizados ni las capacidades exactas más allá de lo que sugieren los tags. La model card únicamente documenta el comando de generación con mlx_vlm y un smoke test greedy que produce una salida truncada.

El valor práctico del artefacto reside en permitir ejecutar un modelo de la familia MiniCPM en hardware Apple Silicon mediante MLX con cuantización de 8 bits, lo que reduce el peso en memoria respecto a los pesos originales. Cualquier evaluación adicional sobre calidad, idiomas o comportamiento requiere consultar el modelo base, cuya información tampoco está disponible en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPMV4_7 (familia MiniCPM; detalles de arquitectura interna no disponibles) |
| Parametros totales | 1.554.476.272 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX); el modelo base dispone de cuantizaciones GGUF dinámicas según la model card |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 8-bit) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base. Los tags de Hugging Face indican la variante MiniCPMV4_7, lo que sitúa el modelo en la familia MiniCPM, pero no se especifica si se trata de un transformer denso, un modelo multimodal con torre de visión u otra configuración. El número de parámetros totales (1.554.476.272, aproximadamente 1,55 mil millones) es el único dato estructural confirmado.

Respecto al entrenamiento, la model card no describe el corpus, el número de tokens, ni si hubo fases de RLHF, DPO u otro ajuste por preferencias. La model card menciona un directorio `training/` que explicaría cómo se entrenó el modelo y cómo reajustarlo, y un directorio `calibration/` con el conjunto de calibración, el conjunto de validación y los comandos para las cuantizaciones GGUF dinámicas, generados con la herramienta lvw-calibrate. Esta cuantización MLX 8-bit se produjo con `mlx_vlm.convert`. No hay información sobre innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autoregresiva: el smoke test de la model card muestra una respuesta a la pregunta "The capital of France is" con un estilo de razonamiento explícito ("Let me think about this. The question is about the capital of France. I...").
- Posible capacidad multimodal: el tag MiniCPMV4_7 y el uso de mlx_vlm (librería de visión-lenguaje para MLX) sugieren soporte de entrada visual, aunque no está confirmado en la documentación.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; no se listan idiomas.
- Capacidades especiales (modo thinking, visión, audio): no confirmadas; el modelo base se denomina "heretic", término que en la práctica habitual indica un ajuste para reducir rechazos, pero no hay documentación que lo confirme.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX 8-bit permite cargar el modelo con mlx_vlm en equipos con memoria unificada, usando el comando documentado `mlx_vlm.generate --model Lucasgitguy-co/minicpm-mermaid-heretic-MLX-8bit`. Es adecuado por su tamaño reducido (2,8 GB de repositorio) frente a pesos sin cuantizar.
- Prototipado rápido de pipelines de generación de texto: al ser un modelo de ~1,55 mil millones de parámetros, sirve para validar prompts, plantillas y flujos antes de escalar a modelos mayores, con tiempos de carga bajos en MLX.
- Experimentación con cuantización: el repositorio incluye material de calibración y comandos para cuantizaciones GGUF dinámicas, útil para comparar calidad entre 8-bit MLX y otras precisiones sobre el mismo modelo base.
- Generación de diagramas Mermaid: el nombre del modelo ("mermaid") sugiere un ajuste orientado a producir diagramas Mermaid, lo que permitiría integrarlo en herramientas de documentación que conviertan descripciones textuales en diagramas; esta capacidad no está verificada en la documentación.
- Evaluación de modelos "heretic" en entornos controlados: si el ajuste heretic reduce rechazos, el modelo podría emplearse en tareas de redacción donde otros modelos censuran en exceso; requiere validación propia por la ausencia de benchmarks.
- Base para fine-tuning ligero: al ser apache-2.0 y de tamaño contenido, puede servir como punto de partida para ajustes específicos de dominio en hardware de consumo, consultando el directorio `training/` del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: con 1,55 mil millones de parámetros en 8 bits, los pesos ocupan aproximadamente 1,6 GB; el repositorio completo es de 2,8 GB, por lo que se necesita al menos esa cantidad de memoria unificada más el overhead del runtime.
- GPU recomendadas: el formato MLX está diseñado para Apple Silicon (series M1, M2, M3, M4); no es compatible de forma nativa con CUDA.
- GPU de consumo: cabe holgadamente en cualquier Mac con memoria unificada de 8 GB o superior; en GPUs NVIDIA no aplica sin conversión a otro formato.
- Opciones de despliegue: mlx y mlx_vlm (comando documentado); para otros entornos habría que recurrir a las cuantizaciones GGUF del modelo base con llama.cpp u Ollama, no incluidas en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| minicpm-mermaid-heretic-MLX-8bit | 1,55 B | no disponible | apache-2.0 | safetensors MLX 8-bit | Cuantización de autor independiente, sin benchmarks ni descargas |
| Modelo base minicpm-mermaid-heretic | no disponible | no disponible | apache-2.0 | no disponible | Origen de esta cuantización; incluye calibración y guía de entrenamiento |
| Alternativas de ~1-2 B parámetros | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados de modelos comparables en la información proporcionada |

No hay datos de rendimiento que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay métricas publicadas de MMLU, HumanEval, GSM8K ni similares, por lo que la calidad real del modelo es desconocida.
- Model card mínima: solo documenta el comando de generación y un smoke test truncado; no hay información sobre datos de entrenamiento, idiomas ni sesgos.
- Riesgo de alucinación: inherente a los modelos de lenguaje de este tamaño; sin evaluaciones publicadas no puede acotarse.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles, lo que impide garantizar su idoneidad en producción multilingüe o con documentos largos.
- Trazabilidad limitada: es una cuantización de un modelo de autoría independiente con cero descargas y cero likes; no hay evidencia de validación por parte de la comunidad.
- Licencia: apache-2.0 permite uso comercial, pero conviene verificar que el modelo base y sus datos de entrenamiento no impongan restricciones adicionales, dato no disponible.
- Compatibilidad: los pesos MLX no son portables a CUDA ni a la mayoría de servidores de inferencia estándar (vLLM, TGI), lo que limita su uso a entornos Apple.
- El término "heretic" sugiere un ajuste para reducir rechazos; sin documentación, el comportamiento en temas sensibles es incierto y requiere pruebas propias antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic-MLX-8bit
- Modelo base: https://huggingface.co/Lucasgitguy-co/minicpm-mermaid-heretic
- Herramienta de calibración lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
- Documentación de MLX: https://github.com/ml-explore/mlx
- Documentación de mlx_vlm: https://github.com/Blaizzy/mlx-vlm
