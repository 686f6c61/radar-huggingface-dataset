# BurnyCoder/gphyt-attnres-uniform-block

## Resumen

GPhyT-S con enrutamiento Uniform Block es un modelo de simulación de campos físicos bidimensionales entrenado desde cero por Libor Burian (BurnyCoder) como parte de un estudio emparejado sobre *attention residuals*. Sustituye las conexiones residuales aditivas clásicas de un transformer por un mecanismo de agregación ponderada entre bloques, con el objetivo de mejorar la propagación de información entre capas en un dominio donde la precisión a largo plazo es crítica.

El modelo opera sobre campos de 128x64 con cinco canales canónicos y cuatro fotogramas de contexto, y predice la evolución radiativa del flujo a 12 y 24 pasos. En el estudio del autor, la variante Block Attention Residuals obtiene un NMSE normalizado medio a 12 pasos de 0,28917, un 26,38 % inferior al GPhyT sin attention residuals (0,39277) y un 30,99 % inferior a persistencia (0,41901), aunque el propio autor advierte de que este ranking se eligió a posteriori y varía según la semilla.

Su relevancia es metodológica más que de producto: es un ejemplo reproducible de cómo modificar el flujo residual de un transformer afecta al error en simulaciones físicas autorregresivas, con protocolo, código de evaluación, auditoría de arquitectura y revisión independiente publicados. No es un modelo de propósito general ni un solver numérico validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con attention residuals en modo `uniform_block` (bloques de agregación ponderada sobre el flujo residual) |
| Parametros totales | no disponible (el repo pesa 0,2 GB; la model card no declara el recuento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4 fotogramas de campo 128x64; sin contexto textual |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors BF16/FP32; no se documentan variantes GGUF) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (`seedN/model.safetensors`) |

Especificaciones adicionales declaradas: doce capas, anchura 192, anchura de MLP 768, tres cabezas de atención, cinco canales canónicos, 3.175 actualizaciones de entrenamiento. La model card cita 40 descargas, 0 likes y actualización el 29 de diciembre de 2026.

## Arquitectura y entrenamiento

El backbone es un transformer de doce capas con anchura 192, MLP de 768 y tres cabezas. La innovación central son las *attention residuals* en modo `uniform_block`: en lugar de sumar la salida de cada subcapa al flujo residual de forma aditiva, se aplica una ruta de atención entre bloques que agrega las representaciones intermedias antes de reintegrarlas en el flujo residual. El estudio compara cuatro configuraciones (Standard sin attention residuals, Block, Full y Uniform Block) sobre el mismo backbone y el mismo procedimiento de inicialización emparejada por semillas.

El entrenamiento se realizó desde cero sobre el subconjunto preregistrado de The Well (arXiv:2412.00568), con las particiones oficiales de trayectorias y normalización calculada solo con datos de entrenamiento. Se usó AdamW con el mismo schedule en todas las variantes, tamaño de lote efectivo 16, autocast en BF16 y un número fijo de actualizaciones (3.175), de modo que las variantes están emparejadas en cómputo de entrenamiento pero no en tiempo de GPU. Standard y Block usan seis semillas cada uno; Full y Uniform Block, tres semillas exploratorias cada uno; persistencia no tiene semilla. La model card documenta una discrepancia de precisión detectada después del congelado del estudio: las contracciones de enrutamiento FLA heredan el autocast a pesar de las conversiones explícitas a FP32, mientras que las sumas del modo Block se acumulan en el flujo residual en FP32. La configuración validada es `residual_mode="uniform_block"` con modelo construido mediante `make_model(config, residual_mode, seed)`.

## Capacidades

- Predicción autoregresiva de campos físicos 2D de 128x64 con cinco canales canónicos.
- Pronóstico a un paso, 12 pasos y 24 pasos sobre el split de test radiativo del estudio.
- Modelado de flujo radiativo como tarea principal; el canal de flotabilidad (buoyancy) se predice por separado y no equivale a temperatura.
- Agregación entre bloques mediante attention residuals, que el autor sitúa como la mejora principal frente al baseline aditivo.
- Compatibilidad con el código de evaluación del repositorio del estudio, incluido el enmascarado de canales ausentes en métricas y en la realimentación autoregresiva.
- Sin soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.
- Sin modo extendido de razonamiento: la model card no menciona etiquetas think ni cadenas de pensamiento.

## Casos de uso

- Investigación sobre mecanismos residuales en transformers: el modelo permite reproducir con semillas fijas el efecto de sustituir residuos aditivos por agregación tipo atención, lo que es útil para estudiar estabilidad de gradiente y propagación de señal en redes profundas.
- Prototipado de surrogates en simulación física: sirve como sustituto barato del solver numérico para explorar configuraciones de benchmark radiativo con resolución 128x64 y ventanas de 12 a 24 pasos, siempre como paso previo a validación numérica.
- Evaluación comparativa de técnicas de enrutamiento entre capas: el repositorio incluye `accuracy_summary.csv`, pesos por semilla y scripts de scoring, por lo que el modelo actúa como entrada controlada para comparar variantes (Standard, Block, Full, Uniform Block).
- Docencia y formación en ML científico: al ser un modelo pequeño (descarga de 0,2 GB) y con protocolo y tests publicados, se puede entrenar y auditar en un clúster modesto para ilustrar buenas prácticas de preregistro y control de semillas.
- Auditoría de reproducibilidad y buenas prácticas: la publicación de `runs.json` con semillas fallidas, la auditoría de arquitectura y la revisión independiente lo convierten en un caso de estudio idóneo sobre cómo declarar limitaciones en un paper/repositorio.
- Generación de ejemplos cualitativos de campos físicos: las animaciones guardadas en el repositorio permiten inspeccionar visualmente el error del primer horizonte de pronóstico y contrastarlo con persistencia, útil como base para herramientas de diagnóstico visual en investigación.
- Integración en pipelines de experimentos: el modelo se carga con `safetensors.torch.load_file` sobre `make_model`, lo que encaja en scripts de barrido de evaluación para comprobar si un cambio en el backbone reduce el error a 12 pasos antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Los únicos datos publicados provienen del estudio del propio autor sobre el split de test radiativo, comparando entre sí sus propias variantes y un baseline de persistencia. No son comparables con benchmarks estándar de NLP ni con modelos de terceros.

| Modelo (estudio del autor) | NMSE a 12 pasos normalizado | Semillas |
|---|---|---|
| Persistencia | 0,41901 | no aplica |
| GPhyT Standard (sin attention residuals) | 0,39277 | 6 |
| GPhyT Block Attention Residuals | 0,28917 | 6 |
| GPhyT Uniform Block (este modelo) | no desglosado en la model card | 3 exploratorias |
| GPhyT Full | no desglosado en la model card | 3 exploratorias |

Reducción declarada: Block frente a Standard, 26,38 %; Block frente a persistencia, 30,99 %. La model card advierte de que este ranking se eligió para destacar tras ver los resultados, que varía según la semilla, que los controles inicializados son post-hoc y que el test preregistrado de dos datasets no establece significancia frente a todos los comparadores. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Tampoco se exponen en la model card los errores a 12 y 24 pasos de esta variante concreta: se recomienda leer los ficheros `seedN/evaluation.json` de cada semilla.

## Requisitos de hardware

- Tamaño en disco: alrededor de 0,2 GB para todo el repositorio, muy por debajo de la VRAM de cualquier GPU doméstica.
- VRAM estimada para inferencia: no hay dato medido en la model card; con doce capas de anchura 192, MLP de 768 y campos de 128x64x5 con cuatro fotogramas de contexto, el modelo cabe holgadamente en GPUs consumer de 8 GB, previsiblemente en menos de 2 GB en BF16 incluyendo estado de inferencia. Es una estimación, no un dato publicado.
- GPU recomendadas: cualquiera con soporte PyTorch; no se requiere hardware de centro de datos. En el estudio se usó BF16 autocast en GPU, sin modelo concreto especificado.
- Compatibilidad con GPU consumer: sí, en cualquier tarjeta moderna con al menos unos pocos GB de VRAM (GTX/RTX con CUDA, incluso GPUs integradas de perfil alto). El cuello de botella será el bucle autoregresivo a 24 pasos, no la memoria.
- Opciones de despliegue: como es un modelo PyTorch con pesos safetensors y requiere construir la arquitectura con `make_model(config, residual_mode, seed)` antes de cargar los tensores, la ruta natural es el propio repositorio del estudio con `uv sync --locked`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a este caso de uso.
- Latencia y throughput: no disponibles. La model card no reporta tiempos por paso ni por ventana, solo errores.

## Comparativa con modelos similares

No existen resultados de terceros en la información disponible, y los resultados del propio autor no están desglosados por variante más allá de Standard y Block. La única comparativa con sustento en los datos proporcionados es interna al estudio:

| Variante | Parámetros | Contexto | Resultado principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uniform Block (este repo) | no disponible (mismo backbone: 12 capas, d=192, MLP 768) | 4 fotogramas | no desglosado; 3 semillas exploratorias | MIT | Hugging Face |
| Block Attention Residuals | no disponible | 4 fotogramas | NMSE 12 pasos 0,28917 | MIT | no disponible |
| Standard (aditivo, sin attention residuals) | no disponible | 4 fotogramas | NMSE 12 pasos 0,39277 | MIT | Hugging Face (6 semillas) |
| Persistencia | no aplica | no aplica | NMSE 12 pasos 0,41901 | no aplica | no aplica |

Modelos comparables de terceros: no disponible.

## Limitaciones y advertencias

- No es un solver numérico ni un predictor validado de física no vista; la model card lo describe explícitamente como surrogate de investigación.
- Resolución espacial grosera (128x64) y presupuesto de cómputo local acotado.
- Todas las variantes entrenadas pierden frente a persistencia en la tarea de convección bajo la métrica fija del estudio.
- Las predicciones radiativas presentan con frecuencia densidad negativa.
- El ranking publicado (Block en primer lugar) se eligió a posteriori tras observar los resultados y varía por semilla; Uniform Block solo tiene tres semillas exploratorias, lo que limita la inferencia estadística.
- El test preregistrado de dos datasets no establece significancia frente a todos los comparadores, y los controles inicializados son post-hoc.
- Las trayectorias de held-out seleccionadas comparten su primer fotograma con datos de entrenamiento de otro ajuste de parámetros físicos, lo que puede inflar métricas de corto plazo.
- La normalización debe aplicarse con `normalization.json` por dataset; los canales ausentes se quedan a cero y deben enmascararse tanto en métricas como en la realimentación autoregresiva, o el modelo degrada.
- Sesgos conocidos: no disponibles en la información publicada; el estudio no analiza sesgos más allá de las limitaciones estadísticas.
- Restricciones de licencia: MIT, uso comercial permitido con atribución y sin garantía; no obstante, el uso en producción de predicciones físicas sin validación independiente no es recomendable.
- Caveat de precisión: la model card documenta una discrepancia de precisión (contracciones FLA que heredan autocast pese a casts explícitos a FP32, sumas Block en el flujo residual en FP32) detectada tras el congelado del estudio y una corrección de intervención previa a la evaluación.

## Enlaces

- [Hugging Face: BurnyCoder/gphyt-attnres-uniform-block](https://huggingface.co/BurnyCoder/gphyt-attnres-uniform-block)
- [Baseline GPhyT sin attention residuals](https://huggingface.co/BurnyCoder/gphyt-attnres-standard)
- [Repositorio del estudio en GitHub](https://github.com/BurnyCoder/general-physics-attention-residuals-transformer)
- [Tabla de baseline y ejemplos de campos físicos](https://github.com/BurnyCoder/general-physics-attention-residuals-transformer#readme)
- [Análisis primario](https://github.com/BurnyCoder/general-physics-attention-residuals-transformer/blob/main/reports/primary_analysis.json)
- [Protocolo](https://github.com/BurnyCoder/general-physics-attention-residuals-transformer/blob/main/docs/protocol.md)
- [Resumen de precisión (todos los modelos entrenados)](https://github.com/BurnyCoder/general-physics-attention-residuals-transformer/blob/main/reports/accuracy_summary.csv)
- [Puntuaciones de modelos inicializados](https://github.com/BurnyCoder/general-physics-attention-residuals-transformer/blob/main/reports/untrained/accuracy_summary.csv)
- [Errores por ventana de pronóstico](https://github.com/BurnyCoder/general-physics-attention-residuals-transformer/blob/main/reports/window_errors.csv)
- [Ejemplos y animaciones guardadas](https://github.com/BurnyCoder/general-physics-attention-residuals-transformer/blob/main/reports/animations/README.md)
- [Revisión independiente](https://github.com/BurnyCoder/general-physics-attention-residuals-transformer/blob/main/reports/reviews/independent-study.md)
- [Código de pronóstico y scoring](https://github.com/BurnyCoder/general-physics-attention-residuals-transformer/blob/main/src/gphyt_attnres_study/evaluation.py)
- [Tests del experimento](https://github.com/BurnyCoder/general-physics-attention-residuals-transformer/blob/main/tests/test_experiment.py)
- [Interpretación medida](https://github.com/BurnyCoder/general-physics-attention-residuals-transformer/blob/main/reports/interpretation.md)
- [Auditoría de arquitectura](https://github.com/BurnyCoder/general-physics-attention-residuals-transformer/blob/main/reports/architecture-audit.md)
- [The Well (arXiv:2412.00568)](https://arxiv.org/abs/2412.00568)
- [Referencias adicionales citadas en los tags: arXiv:2509.13805](https://arxiv.org/abs/2509.13805)
- [Referencias adicionales citadas en los tags: arXiv:2603.15031](https://arxiv.org/abs/2603.15031)
