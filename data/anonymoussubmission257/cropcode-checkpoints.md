# anonymoussubmission257/CropCode-checkpoints

## Resumen

CropCode es una familia de checkpoints de investigación para fenotipado de plantas basado en nubes de puntos 3D y reconstrucción multimodal. Los pesos los publica el autor anónimo `anonymoussubmission257` como material de reproducibilidad del paper asociado, con el código de entrenamiento y evaluación alojado en un repositorio anónimo (anonymous.4open.science). No es un modelo de lenguaje: es un conjunto de codificadores ViT-Base de 114 millones de parámetros entrenados con un objetivo de masked autoencoder sobre cuatro flujos de datos de plantas (presumiblemente imagen, profundidad, nube de puntos y otras modalidades derivadas), orientados a extraer representaciones útiles para tareas agronómicas.

El repositorio contiene 14 checkpoints organizados por especie (sorgo y maíz) y por etapa de entrenamiento: preentrenamiento enmascarado multimodal, destilación a un generalista que acepta un único flujo de entrada, y ajuste fino con oclusión de hileras en escenarios simulados y reales. Cada checkpoint pesa 457 MB en fp32 y el repositorio completo ocupa 6,4 GB. La relevancia actual es acotada: se trata de artefactos de investigación reproducibles, no de un modelo listo para producción, y su interés se limita a la comunidad de visión por computador aplicada a agricultura de precisión.

La licencia Apache 2.0 permite uso comercial y modificación, pero la ausencia de model card detallada, de datos de benchmarks públicos en esta información y de documentación sobre los flujos de entrada hace que cualquier adopción fuera del contexto del paper requiera inspeccionar el código de entrenamiento y los `config.json` de cada run.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-Base (Vision Transformer) con masked autoencoder multimodal |
| Parametros totales | 114 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre nubes de puntos y flujos multimodales) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (PyTorch, `model_state_dict` en fp32) |

## Arquitectura y entrenamiento

Todos los checkpoints comparten un backbone ViT-Base de 114 M de parámetros. El entrenamiento se organiza en tres etapas. La etapa 1 es un preentrenamiento enmascarado sobre cuatro flujos de datos simultáneos ("all four streams"), que constituye el modelo principal o *headline*. La etapa 2 destila ese modelo multimodal en un generalista capaz de aceptar un único flujo de entrada, lo que reduce los requisitos de sensores en inferencia. La etapa 3 aplica ajuste fino con oclusión de hileras sobre plantas simuladas, con un control aislado de la misma programación para medir el efecto de la oclusión. Sobre esa base, hay ajustes finos adicionales con hileras de plantas reales (etapas de 12 a 27 épocas) y variantes con entrenamiento de *leaf-slot* que además emiten un recuento de hojas.

El preentrenamiento enmascarado se ejecuta durante 1000 épocas sobre 15 000 muestras (`15k` en los nombres de run), y los ajustes finos entre 100 y 1000 épocas según la variante. No se documenta en la información disponible el número de tokens, la composición exacta del dataset ni si hubo RLHF/DPO (no aplicable a este tipo de modelo). La innovación técnica destacable es la destilación multimodal→monomodal y el esquema de oclusión de hileras para forzar al modelo a razonar sobre plantas parcialmente ocultas en escenas de campo.

## Capacidades

- Extracción de representaciones de plantas a partir de nubes de puntos 3D y flujos multimodales asociados.
- Reconstrucción 3D y modelado de geometría de plantas (objetivo masked autoencoder).
- Fenotipado: estimación de estructura de la planta, útil para conteo y caracterización morfológica.
- Recuento de hojas en las variantes con entrenamiento *leaf-slot* (`sorghum_real_ft_f1000_count` y `_count2`).
- Robustez a oclusión de hileras en escenas de campo, gracias al ajuste fino con oclusión simulada y real.
- Generalización entre especies: hay checkpoints específicos para sorgo y maíz con el mismo backbone.
- Inferencia monomodal tras la destilación (etapa 2), lo que permite desplegar con un solo sensor.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingües ni de generación de texto.

## Casos de uso

- Fenotipado de sorgo en campo: cargar `sorghum_real_ft_f1000` y procesar nubes de puntos de hileras reales para extraer representaciones morfológicas que alimenten modelos posteriores de rendimiento o estrés hídrico.
- Recuento automatizado de hojas en sorgo: usar `sorghum_real_ft_f1000_count2` con batches monoflujo para emitir un recuento de hojas por planta, adecuado en programas de selección varietal de alto rendimiento.
- Evaluación comparativa de pipelines de reconstrucción 3D: los checkpoints de etapa 1 (preentrenamiento enmascarado) sirven como referencia reproducible para medir la calidad de nuevas arquitecturas sobre el mismo dataset.
- Investigación en destilación multimodal: el par etapa 1 / etapa 2 permite estudiar cuánta información se pierde al pasar de cuatro flujos a uno solo, con código de entrenamiento disponible.
- Análisis de robustez a oclusión: comparar `sorghum_row_ft` frente a `sorghum_row_iso` cuantifica el efecto del entrenamiento con oclusión de hileras en escenas de campo reales.
- Transferencia a maíz: reutilizar el backbone ViT-Base preentrenado en sorgo como inicialización para maíz, dado que ambos usan la misma arquitectura y esquema de entrenamiento.
- Reproducibilidad de resultados del paper: los comandos de evaluación (`eval/eval_row.py`) permiten regenerar las tablas del artículo con los mismos pesos y splits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia tablas del paper (Table 3, Table S21, Table S22, Figs. S4, S5, S10, S11) pero no incluye sus valores numéricos en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: un ViT-Base de 114 M en fp32 ocupa aproximadamente 457 MB de pesos; con activaciones y batches pequeños, cabe holgadamente en 4-8 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 8 GB, incluidas RTX 3060, RTX 4060, RTX 4090; para entrenamiento o evaluación a gran escala, A100 o H100.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más.
- Opciones de despliegue: PyTorch nativo (los checkpoints son `.pth` con `model_state_dict`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo. La inferencia se realiza mediante el script `eval/eval_row.py` del repositorio de código.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de fenotipado 3D con masked autoencoders ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Modelo de investigación: los checkpoints están pensados para reproducir resultados de un paper, no para producción; la model card no documenta API, pipeline ni formato de entrada detallado.
- Sin model card completa: no se describen sesgos, composición del dataset, ni limitaciones conocidas por el autor.
- Dominio muy restringido: solo sorgo y maíz, con datos de un número limitado de entornos; la generalización a otras especies o condiciones de cultivo no está validada.
- Riesgo de sobreajuste a los splits del paper: los ajustes finos con plantas reales usan pocas épocas (12-27) sobre datasets presumiblemente pequeños.
- Dependencia del código externo: los pesos solo son utilizables con el repositorio de entrenamiento/evaluación, cuya disponibilidad a largo plazo no está garantizada (enlace anónimo).
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar el fichero `LICENSE` y los términos del dataset original, que no se detallan.
- Formato fp32 sin cuantizaciones publicadas: no hay versiones GGUF, ONNX ni int8, lo que limita el despliegue en entornos de borde sin conversión manual.
- Sin información sobre sesgos: al operar sobre datos de cultivo, puede heredar sesgos de las condiciones de captura (iluminación, densidad de siembra, variedad).

## Enlaces

- Hugging Face (checkpoints): https://huggingface.co/anonymoussubmission257/CropCode-checkpoints
- Hugging Face (inferencia y script independiente): https://huggingface.co/anonymoussubmission257/CropCode
- Repositorio de código (anónimo): https://anonymous.4open.science/r/CropCode
