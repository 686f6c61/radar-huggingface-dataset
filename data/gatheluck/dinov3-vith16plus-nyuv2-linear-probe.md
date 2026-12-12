# gatheluck/dinov3-vith16plus-nyuv2-linear-probe

## Resumen

DINOv3 ViT-H+/16 frozen-feature probes for NYU Depth V2 es un conjunto de tres cabezas de regresión lineal (una por semilla) entrenadas sobre las características congeladas del codificador DINOv3 ViT-H+/16 de Meta. Lo publica el usuario gatheluck como material reproducible del artículo *Revisiting Vision Model Baselines in the Deep Learning Era*, y su función es servir de referencia (baseline) para estimación de profundidad monocular sobre el conjunto NYU Depth V2. No es un modelo generativo ni un sistema multimodal: es un readout de profundidad que proyecta la rejilla espacial final de tokens de parche del ViT a un mapa de profundidad denso.

La relevancia es metodológica: fija un punto de comparación limpio y auditable para evaluar hasta qué punto un backbone congelado de gran tamaño (ViT-H+/16, aproximadamente 840 millones de parámetros en el codificador) resuelve profundidad sin ajuste fino. El error reportado es un RMSE de 0,700 ± 0,002 en tres semillas (0,698 / 0,701 / 0,701), una cifra que cualquier propuesta posterior debe batir en igualdad de condiciones.

El repositorio solo contiene los pesos de la cabeza de tarea (los tres ficheros safetensors) y la documentación; el encoder debe descargarse por separado desde el repositorio oficial de Facebook. El tamaño del repo es de 0,0 GB, lo que confirma que no se redistribuye el backbone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Probe lineal (proyección de profundidad) sobre ViT-H+/16 congelado de DINOv3 |
| Parametros totales | No disponible para la cabeza; el encoder base ViT-H+/16 ronda los 840 M (dato no confirmado en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; parches de 16x16 sobre imagen fija) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | DINOv3 License (license_name: dinov3, license: other) |
| Formato de pesos | safetensors (tres ficheros: seed-0, seed-1, seed-2) |

## Arquitectura y entrenamiento

El sistema consta de dos piezas. La primera es el codificador DINOv3 ViT-H+/16 preentrenado (facebook/dinov3-vith16plus-pretrain-lvd1689m), que se mantiene completamente congelado. La segunda es una proyección de profundidad entrenada que lee la rejilla espacial final de tokens de parche y produce el mapa de profundidad. Se trata, por tanto, de una sonda lineal en el sentido estricto de evaluación de representaciones: no hay ajuste fino del backbone ni destilación.

El entrenamiento se realizó sobre NYU Depth V2 (Silberman et al.) y se repitió con tres semillas (0, 1 y 2) para estimar la varianza del readout. Los resultados completos de la evaluación provienen de las ejecuciones originales; los ficheros exportados se verificaron comparando sus salidas con los checkpoints de origen en tres imágenes reales de evaluación. No se especifican en la información disponible el número de épocas, el optimizador, la función de pérdida ni el tamaño exacto del conjunto de entrenamiento.

## Capacidades

- Estimación de profundidad monocular densa a partir de una imagen RGB, mediante regresión sobre características congeladas de DINOv3.
- Evaluación reproducible de representaciones: tres semillas independientes permiten medir la estabilidad del readout (desviación de 0,002 en RMSE).
- Integración como baseline en comparativas de backbones de visión: al mantener el encoder congelado, aísla el efecto de la representación del efecto del ajuste fino.
- Exportación en safetensors compatible con el modelo de evaluación construido a partir de task_config.json.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto, código, matemáticas, visión-lenguaje ni audio.
- No hay capacidades multilingües: el modelo no procesa lenguaje.

## Casos de uso

- Benchmark de backbones para profundidad: usar el RMSE de 0,700 como referencia fija al evaluar codificadores alternativos con el mismo protocolo de sonda congelada, garantizando comparaciones justas entre arquitecturas.
- Validación de pipelines de evaluación de representaciones: comprobar que una implementación propia de la sonda lineal reproduce las cifras publicadas (0,698 / 0,701 / 0,701) antes de confiar en ella para experimentos nuevos.
- Estimación de profundidad en prototipos de robótica móvil o navegación: al no requerir ajuste fino, se puede desplegar el encoder congelado más la cabeza y obtener mapas de profundidad con un coste de entrenamiento mínimo.
- Reconstrucción 3D y realidad aumentada en interiores: NYU Depth V2 está dominado por escenas de interior, el dominio natural de este readout.
- Estudio de la varianza del readout: las tres semillas permiten analizar la sensibilidad de la tarea a la inicialización, útil en trabajos de metodología de evaluación.
- Docencia y reproducción de artículos: el paquete incluye configuración de tarea y pesos, lo que facilita replicar la Tabla Suplementaria 30 del artículo sin reentrenar desde cero.
- Análisis de saturación de ViT-H+/16: comparar el rendimiento de un backbone grande congelado frente a alternativas más pequeñas ajustadas, para decidir si merece la pena el coste computacional del encoder.

## Benchmarks y rendimiento

| Metrica | Seed 0 | Seed 1 | Seed 2 | Media |
|---|---:|---:|---:|---:|
| Depth RMSE en NYU Depth V2 (menor es mejor) | 0,698 | 0,701 | 0,701 | 0,700 ± 0,002 |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros), ni comparaciones numéricas con modelos alternativos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de orden de magnitud, un ViT-H/16 congelado en fp16 requiere del orden de 1,7 GB solo para pesos, más activaciones y memoria del procesador de imagen; la cifra exacta no está publicada.
- GPU recomendadas: no especificadas por el autor. Por tamaño del encoder, cabría esperar GPU con al menos 8-16 GB de VRAM para inferencia en precisión reducida, pero es una estimación, no un dato del repositorio.
- ¿Cabe en GPU de consumo? Previsiblemente sí en tarjetas de gama alta con suficiente VRAM, aunque no hay confirmación en la información disponible.
- Opciones de despliegue: el autor indica construir el modelo de evaluación a partir de task_config.json y cargar los safetensors en los parámetros entrenables correspondientes. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Encoder | Contexto / entrada | RMSE NYU Depth V2 | Licencia |
|---|---|---|---:|---:|---|
| gatheluck/dinov3-vith16plus-nyuv2-linear-probe | Sonda lineal congelada | DINOv3 ViT-H+/16 | Imagen RGB, parches 16x16 | 0,700 ± 0,002 | DINOv3 License |
| Otros baselines del artículo *Revisiting Vision Model Baselines* | Sondas congeladas sobre otros backbones | No disponible | No disponible | No disponible en la información proporcionada | No disponible |
| Modelos especializados de profundidad monocular (p. ej. familias Depth Anything, MiDaS) | Redes dedicadas con ajuste completo | No disponible | No disponible | No disponible en la información proporcionada | No disponible |

No se dispone de cifras comparativas verificadas en la información proporcionada; la comparativa numérica con alternativas queda pendiente de consultar la Tabla Suplementaria 30 del artículo referenciado.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar por separado el encoder DINOv3 ViT-H+/16 y construir el modelo de evaluación con task_config.json; cargar los safetensors sin esa estructura fallará por desajuste de claves y formas.
- Dominio restringido: entrenado y evaluado en NYU Depth V2, compuesto por escenas de interior; el rendimiento en exteriores, escenas nocturnas o imágenes sintéticas no está caracterizado.
- RMSE de 0,700 es un baseline, no un estado del arte: no debe presentarse como solución de producción para profundidad de alta precisión.
- Riesgo de sesgo de dominio y de dataset: NYU Depth V2 tiene una distribución concreta de cámaras, iluminación y geometría de interiores que puede no generalizar.
- Licencia DINOv3: es una licencia propia (license: other, license_name: dinov3) con obligaciones de atribución recogidas en NOTICE; es imprescindible revisar sus términos antes de cualquier uso comercial.
- Solo se incluyen parámetros de tarea y documentación; no hay garantía de mantenimiento ni de soporte por parte del autor.
- Sin datos publicados sobre cuantización, latencia o consumo, lo que dificulta planificar un despliegue en producción.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/dinov3-vith16plus-nyuv2-linear-probe
- Encoder base DINOv3 ViT-H+/16: https://huggingface.co/facebook/dinov3-vith16plus-pretrain-lvd1689m
- Revisión concreta del encoder usada: https://huggingface.co/facebook/dinov3-vith16plus-pretrain-lvd1689m/tree/c807c9eeea853df70aec4069e6f56b28ddc82acc
- Recursos del proyecto y del artículo: https://gatheluck.github.io/VisionModelBaselines/
- Dataset NYU Depth V2: https://cs.nyu.edu/~fergus/datasets/nyu_depth_v2.html
- Pesos por semilla: weights/seed-0.safetensors, weights/seed-1.safetensors, weights/seed-2.safetensors (dentro del repositorio)
- Configuración de tarea: task_config.json (dentro del repositorio)
- Licencia: LICENSE (DINOv3 License) y NOTICE (atribución), en el repositorio
