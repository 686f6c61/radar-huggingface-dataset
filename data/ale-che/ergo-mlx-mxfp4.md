# ale-che/Ergo-mlx-mxfp4

## Resumen

Ergo MLX MXFP4 es una conversión comunitaria del modelo Amazon-FMR/Ergo, un transformer de mezcla de expertos (MoE) desarrollado por Amazon FMR con 1,1 billones de parámetros totales y 55.000 millones de parámetros activos por token, además de una ventana de contexto de un millón de tokens. Esta variante, publicada por el usuario ale-che, reempaqueta los pesos originales en formato MXFP4 nativo de MLX para poder ejecutar el modelo sobre Apple Silicon mediante decodificación pipeline-parallel distribuida entre varias máquinas.

El interés técnico principal reside en que no se trata de una recuantización: los expertos enrutados ya estaban almacenados en MXFP4 (valores E2M1 con escalas E8M0, tamaño de grupo 32) en el modelo original, de modo que los bytes se reinterpretan sin pérdida y la decodificación es idéntica bit a bit. El resto de tensores conserva su precisión de origen.

Es relevante ahora porque demuestra que un modelo de escala frontera (1,1 billones de parámetros) puede inferirse en hardware de consumo profesional de Apple, eso sí, requiriendo dos Mac Studio con 512 GB de memoria unificada cada una y una interconexión Thunderbolt 5, con un rendimiento inicial de aproximadamente 10,7 tokens por segundo. La licencia es la Amazon Ergo Open-Weights License, con su política de uso aceptable asociada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención de ventana deslizante (512) y atención global cada 4 capas, MLP no gated con activación relu², router sigmoide top-8 con sesgo, experto compartido y primera capa densa |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | MXFP4 para expertos enrutados (E2M1 con escalas E8M0, grupo 32); resto de tensores en su precisión original |
| Idiomas soportados | Inglés (en) |
| Licencia | Amazon Ergo Open-Weights License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (65 shards, 626 GB / 583 GiB, 1403 tensores), librería MLX |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 1,1 billones de parámetros totales y 55.000 millones activos por token, diseñado para contextos de hasta un millón de tokens. La arquitectura incluye innovaciones específicas: MLP no gated con activación relu², normalización de query y key (q/k norm), atención de ventana deslizante de 512 tokens combinada con atención global cada cuarta capa, normas post-atención y post-FFN con puertas de escala residual, un router sigmoide top-8 con sesgo, normalización RMS por experto en la salida, una primera capa densa y un experto compartido.

Esta conversión concreta no reentrena ni modifica los pesos: los expertos enrutados se reinterpretan directamente como pesos `mxfp4` de MLX, formato que coincide exactamente con el almacenamiento upstream (E2M1 con escalas E8M0, grupo 32), por lo que la decodificación es idéntica bit a bit. El autor incluye una definición de arquitectura personalizada (`ergo.py`), portada desde el `modeling_ergo.py` de transformers, ya que `mlx-lm` no incorpora el modelo `ergo`. La validación se realizó comparando capas contra transformers con una configuración aleatoria pequeña: diferencias de aproximadamente 2e-6 en fp32 sobre CPU y dentro del ruido bf16 propio de transformers en bf16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original dentro de la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento de múltiples pasos y resolución de problemas complejos gracias a su escala (1,1 billones de parámetros totales).
- Generación de código: la model card etiqueta el modelo como "coding" y el ejemplo de uso incluido genera una búsqueda binaria en Rust.
- Procesamiento de contextos muy largos: ventana de hasta un millón de tokens, adecuada para documentos extensos o bases de código completas.
- Mezcla de expertos con enrutamiento top-8 más experto compartido, lo que permite activar solo 55.000 millones de parámetros por token.
- Capacidades multilingües limitadas al inglés según los metadatos del modelo.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Análisis de bases de código extensas: con un millón de tokens de contexto, el modelo puede ingerir repositorios completos o múltiples módulos y responder preguntas de arquitectura o detectar dependencias cruzadas sin fragmentar el código.
- Generación de código en lenguajes de sistemas: el ejemplo oficial (búsqueda binaria en Rust) y la etiqueta "coding" lo orientan a tareas de implementación algorítmica y refactorización en entornos donde se prioriza corrección sobre latencia.
- Investigación sobre escalado de MoE: sirve como banco de pruebas para estudiar el comportamiento de un modelo de 1,1 billones de parámetros con 55.000 millones activos en tareas de razonamiento, comparando resultados con modelos de menor escala.
- Procesamiento de documentación técnica de gran volumen: resúmenes y extracción de información sobre manuales, especificaciones o contratos largos que superan las ventanas de contexto habituales.
- Evaluación de infraestructuras Apple Silicon para IA: permite medir el rendimiento real de MLX con pipeline-parallel sobre Thunderbolt 5 en cargas de trabajo de escala frontera, útil para equipos que valoran alternativas a clústeres de GPU.
- Asistencia conversacional especializada en inglés: diálogos multi-turno con memoria de contexto amplia para dominios técnicos donde se requiere mantener el hilo durante sesiones prolongadas.
- Experimentación con cuantización MXFP4: al ser un reempaquetado sin pérdida, permite validar que la inferencia en 4 bits mantiene la calidad del modelo original en tareas de código y razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el modelo no se ha probado en ningún benchmark y que la corrección se verificó mediante comparaciones a nivel de capa contra transformers y mediante la generación de salida coherente en el modelo completo.

El único dato de rendimiento disponible es la velocidad de decodificación en estado estacionario: aproximadamente 10,7 tokens por segundo sobre dos Mac Studio (M5 Ultra, 512 GB) conectados por Thunderbolt 5, sin optimizaciones de kernel, decodificación especulativa ni trabajo de prefill. El autor advierte que estas cifras cambiarán.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan aproximadamente 584 GB, por lo que no caben en una sola máquina con 512 GB de memoria unificada.
- Configuración mínima viable: dos Apple Silicon Macs con 512 GB cada una, ejecutando el backend de pipeline-parallel en anillo de MLX (por ejemplo, sobre Thunderbolt 5), cada una con una copia local de los pesos y cargando solo su mitad de las capas (aproximadamente 320 GB por rango).
- GPU recomendadas: Apple Silicon de gama alta (Mac Studio M5 Ultra con 512 GB). No hay datos sobre ejecución en A100, H100 o RTX 4090, y el formato MLX no es compatible con CUDA.
- ¿Cabe en GPU de consumo? No. El tamaño del modelo excede con creces cualquier GPU de consumo o profesional individual; se requiere memoria unificada distribuida.
- Opciones de despliegue: `mlx` 0.32.5 y `mlx-lm` 0.32.2, con el lanzador `mlx.launch --backend ring` y el script de ejemplo `run_ergo.py`. Es necesario copiar `ergo.py` al directorio de modelos de `mlx-lm` para registrar la arquitectura. Los servidores basados en `mlx_lm.server`, LM Studio u oMLX no cargan el modelo en una sola máquina ni reconocen la arquitectura sin ese fichero.
- Ajuste crítico: llamar a `mx.set_wired_limit(mx.device_info()["max_recommended_working_set_size"])` antes de `pipeline_load`; de lo contrario, Metal reestablece la residencia de aproximadamente 320 GB de búferes en cada paso y la decodificación cae a aproximadamente 1,5 tok/s.
- Latencia: los primeros uno o dos tokens generados son lentos mientras los pesos se fijan en memoria. Parámetros de muestreo recomendados: `temperature=1.0`, `top_p=0.99`.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks del modelo original ni de alternativas, por lo que la comparación se limita a características estructurales. Los modelos comparables de escala similar (por ejemplo, otros MoE de más de un billón de parámetros) no se detallan en la información disponible.

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo MLX MXFP4 (esta ficha) | 1,1 billones | 55.000 millones | 1M | Amazon Ergo Open-Weights License | Hugging Face, formato MLX |
| Amazon-FMR/Ergo (original) | 1,1 billones | 55.000 millones | 1M | Amazon Ergo Open-Weights License | Hugging Face, transformers |
| Alternativas de escala comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Lanzamiento inicial sin optimizar: no se ha realizado ajuste de kernels, decodificación especulativa ni trabajo de prefill, por lo que el rendimiento de 10,7 tok/s puede variar y probablemente mejorar.
- Sin validación en benchmarks: la corrección se comprobó con comparaciones por capas y generación coherente, no con métricas estándar (MMLU, HumanEval, GSM8K).
- Requisito de hardware severo: dos Mac con 512 GB de memoria unificada y Thunderbolt 5; no es desplegable en una sola máquina ni en GPU convencionales.
- Incompatibilidad con servidores estándar: `mlx_lm.server`, LM Studio y oMLX no cargan el modelo ni reconocen la arquitectura sin el fichero `ergo.py`.
- Idiomas: solo inglés, lo que limita su uso en castellano u otros idiomas sin evaluación adicional.
- Licencia restrictiva: la Amazon Ergo Open-Weights License incluye una política de uso aceptable que se aplica a esta conversión derivada; es necesario revisar sus términos antes de cualquier uso comercial.
- Conversión no oficial: Amazon no respalda esta variante, lo que implica ausencia de soporte oficial y posibles divergencias futuras respecto al modelo original.
- Riesgo de alucinación: inherente a los modelos de lenguaje de gran escala; no se documentan evaluaciones específicas de fidelidad factual.
- Sesgos: no se dispone de información sobre sesgos conocidos en la documentación proporcionada.
- Arranque lento: los primeros tokens requieren tiempo adicional mientras los pesos se cargan en memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ale-che/Ergo-mlx-mxfp4
- Modelo base original: https://huggingface.co/Amazon-FMR/Ergo
- Repositorio MLX: https://github.com/ml-explore/mlx
- Fichero de arquitectura incluido en el repo: `ergo.py` (https://huggingface.co/ale-che/Ergo-mlx-mxfp4/blob/main/ergo.py)
- Script de generación de ejemplo: `run_ergo.py` (https://huggingface.co/ale-che/Ergo-mlx-mxfp4/blob/main/run_ergo.py)
- Configuración de hosts de ejemplo: `hosts.example.json` (https://huggingface.co/ale-che/Ergo-mlx-mxfp4/blob/main/hosts.example.json)
- Licencia: `LICENSE.md` (https://huggingface.co/ale-che/Ergo-mlx-mxfp4/blob/main/LICENSE.md)
