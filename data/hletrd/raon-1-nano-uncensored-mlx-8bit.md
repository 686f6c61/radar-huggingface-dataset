# hletrd/Raon-1-nano-Uncensored-MLX-8bit

## Resumen

Raon-1-nano-Uncensored-MLX-8bit es una cuantizacion en 8 bits del modelo KRAFTON/Raon-1-nano, realizada por el usuario hletrd y publicada en formato MLX para su ejecucion en hardware de Apple. Se trata de un ajuste fino derivado (finetune) del modelo base de KRAFTON, marcado como "abliterated" y "uncensored", lo que indica que se han eliminado o atenuado los mecanismos de rechazo y alineacion de seguridad del modelo original.

El modelo esta orientado a generacion de texto y conversacion, con soporte declarado para coreano (ko) e ingles (en). Su relevancia practica radica en que ofrece una variante descensurada y cuantizada de Raon-1-nano compatible con la libreria MLX, lo que permite desplegarla localmente en ordenadores Apple Silicon sin depender de infraestructura GPU tradicional.

La ficha tecnica se elabora exclusivamente con los metadatos publicos de la model card; no hay informacion disponible sobre arquitectura interna, numero de parametros, ventana de contexto ni datos de entrenamiento. El acceso al modelo esta restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base KRAFTON/Raon-1-nano ni sobre su proceso de entrenamiento: no hay datos sobre tipo de transformer, numero de capas, atencion, datos de preentrenamiento, numero de tokens ni si se empleo RLHF, DPO u otras tecnicas de alineacion.

La unica informacion disponible es que este repositorio contiene una cuantizacion a 8 bits en formato MLX del modelo base, etiquetada como "abliterated" y "uncensored", lo que implica una modificacion orientada a eliminar los comportamientos de rechazo del modelo original. El repositorio ocupa 3,4 GB, dato que corresponde al conjunto de pesos cuantizados y metadatos, no a un recuento verificado de parametros.

## Capacidades

- Generacion de texto y conversacion en coreano e ingles.
- Modelo de tipo "uncensored" / "abliterated": no aplica filtros de rechazo en la generacion.
- Compatibilidad con la libreria MLX para inferencia en Apple Silicon.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponible.

## Casos de uso

- Generacion de texto local en macOS: el modelo se ejecuta mediante MLX en ordenadores Apple Silicon, lo que permite inferencia sin conexion y sin GPU dedicada.
- Prototipado de aplicaciones conversacionales en coreano e ingles: la cuantizacion a 8 bits reduce el consumo de memoria, facilitando pruebas en portatiles.
- Investigacion sobre alineacion y seguridad: al tratarse de una variante abliterated, puede emplearse para estudiar el efecto de eliminar los mecanismos de rechazo frente al modelo base.
- Generacion de contenido sin filtros editoriales: util en escenarios de escritura creativa o generacion de datos sinteticos donde los rechazos del modelo alineado resultan indeseados.
- Evaluacion comparativa de cuantizaciones: util para medir el impacto de la cuantizacion a 8 bits en MLX frente al modelo base en tareas de generacion.
- Integracion en pipelines locales de generacion de texto: su formato MLX permite usarlo como componente en scripts y herramientas de escritorio en entornos Apple sin servidor remoto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Espacio en disco: el repositorio ocupa 3,4 GB, requisito minimo de almacenamiento ademas de la memoria necesaria en ejecucion.
- VRAM/RAM estimada: no disponible (no se dispone del recuento de parametros verificado). Como referencia, un modelo de 3,4 GB en 8 bits requiere al menos memoria equivalente al tamano de los pesos, con overhead adicional del runtime MLX, pero no hay dato confirmado.
- GPU recomendadas: no disponible. El formato MLX esta orientado a Apple Silicon (series M1/M2/M3/M4).
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: libreria MLX (mlx, mlx-lm) en macOS. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Raon-1-nano-Uncensored-MLX-8bit | no disponible | no disponible | 8-bit MLX | Apache 2.0 | Gated en HF |
| KRAFTON/Raon-1-nano (base) | no disponible | no disponible | no disponible | no disponible | HF |
| Variantes abliterated de otros modelos nano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar el rendimiento con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Modelo "uncensored"/"abliterated": no aplica filtros de seguridad, por lo que puede generar contenido inapropiado, danino o sesgado; no se recomienda su uso sin moderacion adicional.
- Riesgo de alucinacion: no hay evaluaciones publicadas sobre fidelidad factual.
- Idiomas: solo se declara soporte para coreano e ingles; el rendimiento en castellano no esta documentado.
- Datos tecnicos incompletos: se desconoce ventana de contexto, parametros y arquitectura, lo que dificulta estimar su rendimiento en produccion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la distribucion automatizada o el uso en pipelines de CI/CD.
- Dependencia de MLX: el formato esta orientado a Apple Silicon; no es directamente portable a CUDA sin conversion previa.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe asumir la responsabilidad sobre el contenido generado por una variante sin alineacion de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Libreria MLX: https://github.com/ml-explore/mlx
