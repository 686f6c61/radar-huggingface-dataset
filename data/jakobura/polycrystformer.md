# Jakobura/PolyCrystFormer

## Resumen

PolyCrystFormer es un modelo de aprendizaje automático científico de tipo "physics-informed" orientado a ciencia de materiales, publicado por el usuario Jakobura en Hugging Face bajo el identificador `Jakobura/PolyCrystFormer`. El repositorio contiene tres checkpoints completos de PyTorch (semillas 17, 42 y 73) entrenados sobre trayectorias sintéticas, junto con el código del modelo y del entrenamiento. El proyecto se distribuye como un espejo seleccionado de un repositorio GitHub versionado y archivado en Zenodo, no como una release nueva ni una relicencia.

El modelo aborda el problema del modelado de materiales cristalinos (de ahí el nombre "PolyCrystFormer") mediante un enfoque informado por la física, lo que sugiere el uso de restricciones o sesgos inductivos físicos en la arquitectura o en la función de pérdida. La relevancia actual reside en su carácter abierto y reproducible (código, checkpoints y semillas explícitas), aunque el propio autor advierte que los resultados son sintéticos y no constituyen mediciones experimentales.

No se dispone de información pública sobre el tamaño de parámetros, la longitud de contexto, los idiomas soportados ni la licencia en la información proporcionada; estos datos se marcan como no disponibles en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo PyTorch con enfoque physics-informed para ciencia de materiales) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible (el autor declara que no se declara licencia nueva de software ni de datos) |
| Formato de pesos | Checkpoints de PyTorch (tres semillas: 17, 42 y 73) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de etiquetarlo como `pytorch`, `scientific-ml`, `physics-informed` y `materials-science`. El nombre "PolyCrystFormer" sugiere una arquitectura basada en transformers aplicada a estructuras cristalinas poli-cristalinas, pero no se confirma ni el tipo exacto de transformer, ni el número de capas, ni el mecanismo de atención.

El entrenamiento se realizó sobre trayectorias sintéticas, según indica la model card. Se publican tres checkpoints correspondientes a las semillas 17, 42 y 73, lo que permite evaluar la variabilidad entre ejecuciones. No se especifica el número de tokens, la composición del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO. El autor advierte explícitamente que los resultados sintéticos no son mediciones y que se requiere validación independiente.

## Capacidades

- Modelado de propiedades y estructuras de materiales cristalinos mediante un enfoque informado por la física (según las etiquetas del repositorio).
- Generación de predicciones sobre trayectorias sintéticas de materiales.
- Reproducibilidad mediante tres semillas de entrenamiento independientes (17, 42, 73).
- Inclusión de código de modelo y de entrenamiento en el repositorio fuente enlazado.
- No se documentan capacidades de generación de texto, código, visión, tool calling, agentes ni multilingüismo.
- No se documenta ningún modo especial (thinking mode, audio, etc.).

## Casos de uso

- Exploración de estructura cristalina en laboratorio computacional: usar los checkpoints para generar o evaluar estructuras candidatas sobre trayectorias sintéticas antes de pasar a simulación DFT o a síntesis experimental.
- Reproducción de experimentos científicos: las tres semillas permiten medir la varianza del modelo y validar la estabilidad de los resultados en pipelines de investigación.
- Validación de modelos physics-informed: el código y los checkpoints sirven como referencia para comparar enfoques alternativos que incorporen restricciones físicas.
- Docencia y formación en ML científico: el repositorio ofrece un caso práctico de entrenamiento con semillas explícitas y código incluido.
- Desarrollo de pipelines de materiales asistidos por ML: integrar los checkpoints en flujos que filtren candidatos sintéticos antes de simulaciones más costosas.
- Estudio de provenance y reproducibilidad: el archivado en Zenodo y el espejo versionado en GitHub permiten auditar el origen del modelo en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica el número de parámetros).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio incluye checkpoints de PyTorch y código de modelo, por lo que la inferencia se realizaría con PyTorch; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PolyCrystFormer (Jakobura) | No disponible | No disponible | No disponible | No disponible | Hugging Face (repo de 0.0 GB) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría (ML científico physics-informed para ciencia de materiales) en la información proporcionada.

## Limitaciones y advertencias

- Los resultados provienen de trayectorias sintéticas y no constituyen mediciones experimentales; el autor exige validación independiente.
- No se declara licencia de software ni de datos; es necesario consultar los términos del proyecto original y del dataset antes de reutilizar o redistribuir.
- El repositorio es un espejo seleccionado, no una release nueva ni una relicencia; los términos de contribuyentes, datos y software existentes permanecen sin cambios.
- No se incluyen mediciones experimentales digitalizadas, resultados de calibración experimental, checkpoints de baselines ni notebook completo.
- Riesgo de seguridad: el autor advierte de no deserializar archivos no confiables al cargar los checkpoints de PyTorch.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica de forma documentada, pero al ser un modelo científico sin benchmarks publicados no hay evidencia de robustez.
- Limitaciones de contexto o idioma: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/Jakobura/PolyCrystFormer
- GitHub (revisión espejo): https://github.com/Jakobura/PolyCrystFormer/tree/a47ed0d9b78679a6fbd321f65a2c6ed723592ea7
- Archivo Zenodo del software de investigación: https://doi.org/10.5281/zenodo.25817631
