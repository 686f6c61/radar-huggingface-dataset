# gatheluck/siglip2-giant-coco2017-attentive-probe-rank0

## Resumen

SigLIP 2 Giant con sondas atencionales para detección de objetos sobre COCO 2017 es un conjunto de cabezales de detección entrenados por el equipo Vision Model Baselines (usuario gatheluck) sobre el codificador visual congelado SigLIP 2 Giant. No es un modelo de lenguaje ni un modelo multimodal generativo: es un detector de objetos construido sobre un backbone de visión-lenguaje, con una arquitectura de tipo FPN + RPN + cabezales ROI que produce cajas delimitadoras sobre imágenes.

El repositorio contiene únicamente los parámetros entrenados de las sondas (tres semillas) y un adaptador espacial, no el codificador base, que debe descargarse por separado desde `google/siglip2-giant-opt-patch16-384`. El entrenamiento se realizó durante 12 épocas y cada fichero corresponde al guardado del proceso de rango 0 de una ejecución de ocho procesos. El tamaño del repositorio es de 0,3 GB.

Su relevancia es la de un baseline reproducible: ofrece métricas originales de Box AP (38,68, 38,75 y 38,56 para las semillas 0, 1 y 2) y una verificación de exportación que confirma que las sondas exportadas producen cajas, puntuaciones y etiquetas idénticas a las originales. Está pensado para investigadores que comparan estrategias de adaptación de encoders congelados en tareas de detección, no para despliegue de producto final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador SigLIP 2 Giant congelado + sonda atencional con feature pyramid, region proposal network y cabezales ROI |
| Parametros totales | no disponible (solo se publican los parametros entrenables de la sonda, sin cifra) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; resolución de entrada patch16-384) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (aplica a los parámetros de la sonda y a la documentación; materiales upstream bajo sus propios términos) |
| Formato de pesos | safetensors (un fichero por semilla) + task_config.json |

## Arquitectura y entrenamiento

El sistema combina un codificador visual SigLIP 2 Giant (variante opt, patch de 16 px, resolución 384) que permanece congelado durante todo el entrenamiento, y una sonda atencional entrenable que incluye un adaptador espacial, una feature pyramid, una region proposal network y cabezales de region of interest. Esta configuración sigue el paradigma de evaluación de encoders congelados: se mide cuánta información útil de detección contiene la representación del backbone sin ajustar sus pesos.

El entrenamiento se extendió 12 épocas y se ejecutó con ocho procesos, guardando cada semilla los parámetros desde el rango 0. Se publican tres semillas con Box AP calculado en la escala 0–100 y promediado sobre umbrales de IoU de 0,50 a 0,95. El autor advierte que la comprobación de exportación utilizó tres imágenes reales por semilla y no repitió el benchmark completo, por lo que las métricas reportadas son las originales de la ejecución de entrenamiento. No se detallan en la información disponible el número de tokens de imagen, la composición exacta del dataset ni si se aplicaron técnicas de aumento de datos más allá de lo implícito en COCO 2017.

## Capacidades

- Detección de objetos sobre imágenes con salida de cajas delimitadoras, puntuaciones de confianza y etiquetas de clase.
- Localización multiobjeto mediante region proposal network y refinamiento por cabezales ROI.
- Extracción de características visuales a través del codificador SigLIP 2 Giant congelado, reutilizable como backbone en otras tareas.
- Adaptación espacial de las características del encoder mediante un adaptador entrenable.
- Evaluación reproducible por semilla: tres conjuntos de pesos independientes con métricas propias.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo de visión para detección.
- Capacidades multilingües: no aplica, al no procesar texto de entrada.

## Casos de uso

- Baseline de investigación en adaptación de encoders congelados: sirve para comparar sondas atencionales frente a fine-tuning completo sobre el mismo backbone SigLIP 2 Giant, usando Box AP como métrica de referencia.
- Evaluación de la calidad representacional de SigLIP 2 Giant: al mantener el encoder congelado, permite aislar cuánta información de detección contiene su espacio latente sin contaminación por ajuste de pesos.
- Reproducción de experimentos con múltiples semillas: los tres ficheros publicados permiten estimar la varianza del entrenamiento (Box AP entre 38,56 y 38,75) y validar la estabilidad del pipeline.
- Prototipado de detección en dominios con anotaciones limitadas: el bajo coste de entrenar solo la sonda (sin tocar el encoder) facilita iterar sobre datasets pequeños propios.
- Verificación de pipelines de exportación: el script de carga con `safetensors` y la comprobación de claves entrenables sirven como test de integridad en CI para despliegues de modelos de visión.
- Docencia y divulgación sobre detección de objetos: la separación clara entre encoder congelado y cabezales entrenables hace el repositorio útil como ejemplo didáctico de arquitecturas FPN + RPN + ROI.

## Benchmarks y rendimiento

| Semilla | Box AP (IoU 0,50–0,95, escala 0–100) |
|---|---:|
| 0 | 38,682129 |
| 1 | 38,751745 |
| 2 | 38,561755 |

No se han publicado en la información disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) ni métricas adicionales como AP50 o AP75.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del codificador SigLIP 2 Giant, que debe cargarse aparte y no se cuantifica en la model card.
- GPU recomendadas: no disponible. El tamaño del repositorio (0,3 GB) corresponde solo a las sondas; el encoder base añade carga adicional no especificada.
- Compatibilidad con GPU de consumo: no disponible; el prefijo "giant" del encoder sugiere requisitos elevados, pero no se aportan cifras.
- Opciones de despliegue: carga mediante `safetensors.torch.load_file` con el `task_config.json`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no aplicables directamente aquí).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Box AP COCO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| siglip2-giant-coco2017-attentive-probe-rank0 | no disponible (solo sonda) | no aplica | 38,56–38,75 | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de otros baselines de sondas atencionales sobre SigLIP 2 con métricas publicadas que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El repositorio no incluye el codificador: sin descargar `google/siglip2-giant-opt-patch16-384` por separado, los pesos publicados no son utilizables.
- Solo se publican los parámetros entrenables de la sonda; no hay checkpoint completo ni pipeline de inferencia empaquetado.
- La verificación de exportación se hizo con tres imágenes por semilla, no con el benchmark completo, por lo que la equivalencia exportado/original está validada de forma parcial.
- Las métricas Box AP son las de la ejecución original de entrenamiento; no se han replicado de forma independiente.
- No se documentan sesgos, composición del dataset de entrenamiento ni evaluación de robustez ante dominios distintos de COCO 2017.
- La licencia MIT cubre los parámetros de la sonda y la documentación; los materiales upstream (encoder, imágenes, anotaciones) quedan sujetos a sus propios términos, lo que puede condicionar el uso comercial del conjunto.
- No apto para tareas de generación de texto, razonamiento, agentes ni aplicaciones multimodales conversacionales.
- Sin datos de cuantización ni de latencia, la planificación de despliegue en producción requiere medición empírica propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/siglip2-giant-coco2017-attentive-probe-rank0
- Codificador base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Página del proyecto: https://gatheluck.github.io/VisionModelBaselines/
