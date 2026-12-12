# luotianze666/RiT_ckpts

## Resumen

RiT_ckpts es el repositorio de checkpoints oficiales en PyTorch del trabajo "What kills v-prediction? A Patch-wise PCA Perspective on Pixel-Space Flow Matching", aceptado como Spotlight en NeurIPS 2026. Lo desarrollan Tianze Luo, Haofeng Huang y Yuan Yao, del grupo THUMAI-Lab de la Universidad de Tsinghua. No se trata de un modelo de lenguaje conversacional, sino de un conjunto de pesos para modelos generativos de imagen que operan en espacio de píxeles mediante flow matching.

El trabajo investiga por qué la parametrización v-prediction (predicción de velocidad) rinde peor que otras alternativas en modelos de difusión y flow matching en espacio de píxeles, y propone un análisis basado en PCA por parches para explicar el fenómeno. Los checkpoints publicados permiten reproducir los experimentos y evaluaciones descritos en el artículo.

El repositorio ocupa 396,3 GB y contiene múltiples modelos con sus respectivos directorios `ckpts/` y ficheros `config.yaml`. La licencia es MIT. No hay información pública sobre el número de parámetros, la longitud de contexto (no aplica a un modelo generativo de imagen en el sentido habitual) ni los idiomas soportados, ya que no es un modelo lingüístico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo generativo de imagen basado en flow matching en espacio de píxeles, con análisis PCA por parches (detalles exactos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a generación de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (`.ckpt`/`.pt`), acompañados de `config.yaml` por modelo |

## Arquitectura y entrenamiento

La información disponible indica que se trata de modelos de flow matching en espacio de píxeles, una familia de modelos generativos que aprenden un campo de velocidades que transforma ruido en imágenes directamente en el espacio de píxeles, sin autoencoder latente intermedio. El artículo propone un análisis mediante PCA aplicado por parches para estudiar el comportamiento de la parametrización v-prediction y explicar sus deficiencias frente a alternativas como x-prediction o predicción de ruido.

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO (no aplicables habitualmente a modelos generativos de imagen). Tampoco se detallan innovaciones como decodificación especulativa o atención lineal. El repositorio incluye varios checkpoints, cada uno con su `config.yaml`, lo que sugiere configuraciones experimentales distintas que el usuario debe conservar junto a los pesos al descargarlos.

## Capacidades

- Generación de imágenes en espacio de píxeles mediante flow matching.
- Reproducción de los experimentos del artículo sobre parametrizaciones de predicción (v-prediction frente a alternativas).
- Análisis de componentes principales por parches para estudiar la dinámica de entrenamiento.
- Evaluación comparativa de distintos checkpoints según su `config.yaml` asociado.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo ni modos de pensamiento, al no ser un modelo de lenguaje.
- No se documentan capacidades de visión por comprensión (el modelo genera imágenes, no las interpreta).

## Casos de uso

- Investigación académica sobre flow matching: el repositorio permite reproducir los experimentos del artículo y validar el análisis PCA por parches en espacio de píxeles.
- Estudio de parametrizaciones de difusión: comparar v-prediction con x-prediction u otras variantes usando los checkpoints publicados y sus configuraciones.
- Generación de imágenes sin autoencoder latente: útil para pipelines que requieren salida directa en píxeles y quieren evitar artefactos de decodificación VAE.
- Baseline para nuevos métodos generativos: sirve como referencia reproducible (licencia MIT) en trabajos que propongan mejoras sobre flow matching en píxeles.
- Docencia y formación: material práctico para cursos sobre modelos generativos, con pesos y configuración listos para cargar en PyTorch.
- Análisis de dinámica de entrenamiento: el enfoque PCA por parches puede reutilizarse para diagnosticar el comportamiento de otros modelos generativos.
- Evaluación de robustez de checkpoints: al incluir varios modelos, permite estudiar la estabilidad de distintas configuraciones de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (396,3 GB) sugiere múltiples checkpoints de gran tamaño; cada checkpoint individual podría requerir decenas de GB de VRAM, pero no se especifica.
- GPU recomendadas: no disponible. Por el volumen de los checkpoints, es probable que se requieran GPUs de datacenter (A100, H100) para cargar los modelos completos, pero no se confirma.
- Compatibilidad con GPU de consumo: no disponible; depende del tamaño de cada checkpoint individual, que no se detalla.
- Opciones de despliegue: PyTorch (según el repositorio oficial en GitHub). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (flow matching en espacio de píxeles con análisis PCA por parches), ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como tal; las expectativas de contexto, idiomas o tool calling no aplican.
- Información técnica incompleta: no se publican número de parámetros, dataset de entrenamiento ni métricas de rendimiento en la información disponible.
- Tamaño del repositorio elevado (396,3 GB): requiere almacenamiento considerable y posiblemente descarga selectiva de checkpoints.
- Dependencia de la configuración: cada checkpoint necesita su `config.yaml` correspondiente; una carga incorrecta puede producir resultados inválidos.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar el repositorio de código para dependencias de terceros con licencias distintas.
- Riesgo de sesgos y alucinación: no aplica en el sentido lingüístico, pero los modelos generativos de imagen pueden reproducir sesgos presentes en sus datos de entrenamiento, no documentados aquí.
- Sin garantías de producción: al ser checkpoints de investigación (Spotlight NeurIPS), no se documenta soporte, mantenimiento ni estabilidad de API.

## Enlaces

- Hugging Face: https://huggingface.co/luotianze666/RiT_ckpts
- Artículo (arXiv): https://arxiv.org/abs/2611.12852
- Repositorio de código: https://github.com/THUMAI-Lab/RiT
