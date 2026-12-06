# Lucasgitguy-co/Unlimited-Vector-MLX

## Resumen

Unlimited-Vector-MLX es la conversión al formato MLX (Apple Silicon) de Unlimited-Vector, un modelo de autor único (Lucasgitguy-co) especializado en vectorización de imágenes a SVG. No es un modelo de lenguaje generativo al uso: su pipeline declarado es image-to-text, entendido aquí como la conversión de una imagen rasterizada en una representación vectorial textual (código SVG). El repositorio contiene contenedores sin pérdida de los tensores entrenados, con nombres, formas y dtypes originales, y el SHA-256 de cada tensor verificado tras la escritura.

La relevancia de esta ficha es acotada: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, la arquitectura es personalizada y no es compatible con los runners estándar (llama.cpp, Ollama, mlx-lm no pueden ejecutarlo directamente). El repositorio ocupa 6,7 GB y requiere cargar los pesos con el script `tensor_export.py` incluido y el código del proyecto original.

No se dispone de información pública sobre número de parámetros, longitud de contexto, idiomas soportados ni datos de entrenamiento en la información proporcionada. Cualquier evaluación de producción debería partir de la validación directa contra el repositorio original y su código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Personalizada (custom_code); no es un transformer estándar ejecutable por llama.cpp, Ollama ni mlx-lm |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el repo MLX contiene tensores en sus dtypes originales (contenedor sin pérdida) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Contenedores MLX propios (arrays MLX y state dict de PyTorch vía `tensor_export.py`); existe variante GGUF en repo separado |

## Arquitectura y entrenamiento

La model card indica que la arquitectura es personalizada y que los ficheros de este repositorio son contenedores sin pérdida de los tensores entrenados: se preservan nombres, formas y dtypes originales, y cada tensor incluye su SHA-256 en `parameters.json`, verificado tras la escritura. La carga se realiza con `load_weights('chart-head', 'MLX')` para arrays MLX o `torch_state('chart-head', 'MLX')` para obtener un state dict de PyTorch compatible con la red original. El identificador `chart-head` sugiere un componente orientado a gráficos o diagramas, aunque la documentación disponible no detalla la topología completa.

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. La model card remite a `training/` del repositorio de GitHub para los detalles de entrenamiento y ajuste fino, y a `calibration/README.md` para la calibración aplicable a este repo, con la herramienta `lvw-calibrate`. La innovación técnica destacable es el empaquetado verificable por hash de los tensores y la exportación dual (MLX y PyTorch) para una arquitectura no estándar.

## Capacidades

- Conversión de imagen a texto con salida SVG (vectorización), según el pipeline declarado image-to-text y las etiquetas `svg` y `vectorization`.
- Generación de representaciones vectoriales a partir de gráficos o diagramas, a juzgar por el identificador de componente `chart-head` (no confirmado en la documentación).
- Carga de pesos en dos ecosistemas: arrays nativos MLX para Apple Silicon y state dict de PyTorch para la red original.
- Verificación de integridad de pesos mediante SHA-256 por tensor.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, visión general, audio ni capacidades multilingües.
- No se documenta generación de texto libre, código ni matemáticas; el pipeline es específico de image-to-text.

## Casos de uso

- Vectorización de gráficos y diagramas técnicos: dado que el componente se identifica como `chart-head`, el uso natural es convertir capturas de gráficas en SVG editable; requiere cargar los pesos con `tensor_export.py` y el código del proyecto.
- Digitalización de logotipos e iconos: transformar imágenes raster en SVG escalable para su uso en diseño y web, aprovechando la salida textual SVG del pipeline image-to-text.
- Preparación de assets para impresión: generar vectores sin pérdida de resolución a partir de originales de baja calidad, con la ventaja de que los pesos se distribuyen sin cuantizar.
- Integración en flujos de diseño en macOS: al ser un contenedor MLX, encaja en pipelines que ya usan el stack MLX sobre Apple Silicon, evitando conversiones adicionales.
- Investigación y ajuste fino: el repositorio incluye instrucciones de entrenamiento y fine-tuning en `training/`, lo que permite adaptar el modelo a dominios específicos de vectorización.
- Reproducibilidad y auditoría de modelos: el hash SHA-256 por tensor y el contenedor sin pérdida facilitan verificar que los pesos desplegados coinciden con los entrenados, útil en entornos con requisitos de trazabilidad.
- Conversión a otros runtimes: la variante GGUF en repositorio separado permite desplegar en entornos no Apple, aunque la arquitectura personalizada exige el código del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 6,7 GB en disco, lo que da una cota inferior del espacio necesario para los pesos, pero no se especifica el consumo en ejecución.
- GPU recomendadas: no disponible; el formato MLX está orientado a Apple Silicon (memoria unificada), no a GPU NVIDIA.
- Compatibilidad con GPU de consumo: no confirmada; no se documenta ejecución en RTX 4090 ni similares.
- Opciones de despliegue: carga mediante `tensor_export.py` y el código del proyecto (GitHub `Gitguy268/unlimited-vector`); llama.cpp, Ollama y mlx-lm no pueden ejecutarlo directamente según la model card. Existe variante GGUF en `Lucasgitguy-co/Unlimited-Vector-GGUF`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de vectorización de imágenes a SVG ni datos de rendimiento que permitan una comparación rigurosa. Las alternativas habituales del ecosistema (por ejemplo, convertidores de trazas vectoriales basados en reglas) no se documentan aquí y no se dispone de métricas del modelo para contrastarlas.

## Limitaciones y advertencias

- Arquitectura personalizada: no es ejecutable con llama.cpp, Ollama ni mlx-lm; requiere el código del proyecto y el script `tensor_export.py`.
- Modelo sin tracción pública: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación por terceros.
- Ausencia de datos técnicos clave: no se publican parámetros, contexto, idiomas ni composición del dataset, lo que impide estimar rendimiento y sesgos.
- Riesgo de alucinación: no evaluado; en tareas de vectorización, el riesgo se traduce en SVG mal formados o geometrías incorrectas, no verificadas en la documentación.
- Sesgos conocidos: no documentados.
- Limitaciones de idioma: no se declaran idiomas soportados.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar las licencias de las dependencias del código del proyecto y de los datasets de entrenamiento, no detalladas aquí.
- Fecha de creación futura en los metadatos (2026-12-06): conviene verificar la procedencia y el estado real del repositorio antes de usarlo en producción.
- El contenedor MLX preserva dtypes originales; no se ofrecen variantes cuantizadas, lo que puede encarecer el despliegue en memoria.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-MLX
- Modelo original: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/Unlimited-Vector-GGUF
- Código, scripts de entrenamiento y evaluación: https://github.com/Gitguy268/unlimited-vector
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
