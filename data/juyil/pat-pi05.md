# juyil/PAT-pi05

## Resumen

PAT-pi05 es un conjunto de checkpoints de robótica publicados por el usuario juyil, que empaqueta los "executors" de π0.5 (pi05) del proyecto PAT (Policy Adaptation Transformer, presumiblemente) en el formato de la librería openpi de Physical Intelligence. El modelo está orientado a tareas de robótica y control de políticas (pipeline `robotics`), y se distribuye como checkpoints específicos por benchmark: `robolab`, `molmospaces`, `libero` y `domino`.

El repositorio ocupa 43,6 GB y contiene pesos en el formato nativo de openpi, una librería de inferencia y entrenamiento para modelos de política robótica. La licencia declarada es `gemma`, lo que implica restricciones de uso comercial heredadas de la licencia de Gemma. El modelo se asocia al artículo arXiv 2612.04896 y al repositorio GitHub del proyecto PAT.

No se dispone de información sobre arquitectura interna, número de parámetros, longitud de contexto ni datos de entrenamiento en la model card proporcionada, más allá de la referencia a π0.5 como base de los executors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (executors de π0.5 sobre openpi) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | checkpoints openpi (no se especifica safetensors/GGUF) |

## Arquitectura y entrenamiento

La model card indica únicamente que se trata de los executors de π0.5 del proyecto PAT, empaquetados como checkpoints de openpi. No se proporcionan detalles sobre la arquitectura interna (transformer, MoE, SSM u otra), el número de parámetros, la composición del dataset de entrenamiento, el número de tokens vistos ni si se emplearon técnicas de alineación como RLHF o DPO.

Los checkpoints están organizados por benchmark de destino (`robolab`, `molmospaces`, `libero`, `domino`), lo que sugiere que cada carpeta contiene pesos especializados o adaptados para el entorno robótico correspondiente. La referencia al artículo arXiv 2612.04896 y al repositorio GitHub del proyecto PAT es la única fuente adicional para consultar detalles técnicos.

## Capacidades

- Ejecución de políticas robóticas en entornos simulados correspondientes a los benchmarks RoboVoLo, Robolab-Vague, RoboLab-120, RoboLab-Long, MolmoSpaces, LIBERO-Plus, LIBERO-MAX y DOMINO.
- Integración con la librería openpi para carga y despliegue de checkpoints.
- Descarga selectiva por carpeta de benchmark mediante `hf download --include`.
- No se documentan capacidades de generación de texto, código, matemáticas, visión general, tool calling, agentes multi-paso ni multilingüismo en la información disponible.

## Casos de uso

- Evaluación de políticas robóticas en RoboLab: cargar la carpeta `robolab` y ejecutar los checkpoints sobre los entornos RoboVoLo, Robolab-Vague, RoboLab-120 y RoboLab-Long para reproducir los resultados del artículo.
- Benchmarking en MolmoSpaces: usar la carpeta `molmospaces` para evaluar la política en escenas de MolmoSpaces y comparar frente a otros métodos.
- Investigación en manipulación con LIBERO: emplear `libero` para correr LIBERO-Plus y LIBERO-MAX, entornos estándar de evaluación de políticas de manipulación.
- Experimentos en DOMINO: utilizar la carpeta `domino` para reproducir resultados en el benchmark DOMINO.
- Integración en pipelines de openpi: cargar los checkpoints en el framework openpi para entrenamiento posterior, fine-tuning o inferencia dentro de un flujo de investigación robótica.
- Reproducibilidad de resultados: descargar selectivamente solo la carpeta relevante para reducir el consumo de disco (el repo completo son 43,6 GB) y validar los números publicados en el paper.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card solo enumera los benchmarks evaluados (RoboVoLo, Robolab-Vague, RoboLab-120, RoboLab-Long, MolmoSpaces, LIBERO-Plus, LIBERO-MAX, DOMINO) sin incluir métricas.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repo es de 43,6 GB, lo que da una cota inferior del espacio en disco necesario para todos los checkpoints; la VRAM dependerá del checkpoint concreto y de la precisión de carga.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: openpi (librería declarada en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PAT-pi05 (juyil) | no disponible | no disponible | gemma | Hugging Face (juyil/PAT-pi05) |
| π0.5 (openpi, Physical Intelligence) | no disponible | no disponible | no disponible | openpi GitHub |
| Alternativas robóticas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con modelos equivalentes.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo de política robótica, el riesgo principal es el fallo de ejecución en entornos fuera de distribución.
- No se especifican idiomas soportados ni capacidades de lenguaje natural.
- La licencia `gemma` impone restricciones de uso comercial que deben revisarse antes de cualquier despliegue productivo.
- Los checkpoints están especializados por benchmark; su rendimiento fuera de los entornos para los que fueron entrenados no está garantizado.
- El tamaño del repositorio (43,6 GB) exige planificación de almacenamiento; se recomienda descarga selectiva por carpeta.
- No hay información sobre cuantización, por lo que el despliegue en hardware limitado no está documentado.
- La model card no incluye detalles de entrenamiento ni de arquitectura, lo que dificulta la auditoría técnica.

## Enlaces

- Hugging Face: https://huggingface.co/juyil/PAT-pi05
- Artículo: https://arxiv.org/abs/2612.04896
- Proyecto PAT: https://lukelin-web.github.io/pat-website/
- Código PAT: https://github.com/LukeLIN-web/PAT
- openpi: https://github.com/Physical-Intelligence/openpi
