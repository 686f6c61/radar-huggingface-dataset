# Carangueijo-Labs/Carangas-2B-MLX-4bit

## Resumen

Carangas-2B-MLX-4bit es la version cuantizada a 4 bits en formato MLX del modelo base Carangueijo-Labs/Carangas-2B, desarrollado por Carangueijo-Labs. Se trata de un modelo de lenguaje de 2.000 millones de parametros orientado a portugues (con variante pt-br) e ingles, pensado para ejecutarse en Apple Silicon (M1, M2, M3 y M4) mediante la libreria MLX de Apple.

La ficha del autor indica que se construye sobre la arquitectura Qwen3.5 (segun el tag `qwen3_5`), aunque no se detallan en la informacion disponible ni la longitud de contexto ni la composicion del dataset de entrenamiento. La relevancia de esta publicacion radica en que ofrece una compilacion ligera (repositorio de 1,1 GB) que permite inferencia local en Mac sin GPU dedicada, con licencia Apache-2.0 permisiva para uso comercial.

El modelo se distribuye exclusivamente en formato MLX safetensors de 4 bits, por lo que no es directamente utilizable en entornos CUDA o con llama.cpp sin conversion previa. El autor remite al modelo base para benchmarks en BF16 y metodologia completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5 (segun tag `qwen3_5`; detalles no disponibles) |
| Parametros totales | 2B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | Portugues (pt, pt-br) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (4-bit) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla del tag `qwen3_5`, que sugiere una base Qwen3.5. No se especifican el numero de capas, dimensiones de atencion, mecanismos de atencion (estandar o lineal), ni si se emplearon tecnicas como decodificacion especulativa o atencion lineal. Tampoco se indica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

Lo unico documentado es que esta version es una cuantizacion a 4 bits del modelo base Carangueijo-Labs/Carangas-2B realizada con MLX para Apple Silicon. El autor advierte explicitamente que los resultados en BF16 del modelo base no representan el rendimiento de esta version cuantizada, por lo que cualquier evaluacion debe hacerse sobre la build de 4 bits.

## Capacidades

- Generacion de texto en portugues (incluido pt-br) e ingles.
- Razonamiento y generacion de codigo: no se documentan capacidades especificas en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a portugues e ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion local en Apple Silicon mediante `mlx-lm`.

## Casos de uso

- Asistentes de texto en portugues para aplicaciones locales en Mac: el modelo puede generar respuestas en pt-br dentro de aplicaciones de escritorio o prototipos que se ejecuten en Apple Silicon, aprovechando la cuantizacion 4-bit para reducir el consumo de memoria unificada.
- Prototipado rapido de chatbots en portuguES: con `mlx-lm` y `mlx_lm.chat` se puede levantar un chat interactivo en minutos sin infraestructura de servidor, adecuado para validar ideas de producto antes de escalar a un modelo mayor.
- Generacion de contenido en portugues para blogs y documentacion: el modelo puede redactar borradores en pt-br o traducir entre portugues e ingles en flujos editoriales locales.
- Clasificacion y resumen de textos en portugues: util como componente de pipelines de procesamiento de documentos en una Mac de desarrollo, siempre que la longitud de los textos no exceda el contexto del modelo (no disponible en la informacion).
- Educacion y experimentacion con cuantizacion: sirve como caso de estudio para investigadores que quieran comparar el rendimiento BF16 del modelo base frente a la version 4-bit en MLX.
- Inferencia offline en entornos con privacidad: al ejecutarse localmente en Apple Silicon, permite procesar texto sensible en portugues sin enviar datos a servicios externos.
- Evaluacion de modelos pequenos para despliegue en edge: como referencia para decidir si un modelo de 2B en 4-bit es suficiente para una tarea concreta antes de invertir en hardware mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite al modelo base Carangueijo-Labs/Carangas-2B para los resultados en BF16, y advierte que estos no son representativos de la version cuantizada a 4 bits.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 1,1 GB, por lo que la inferencia en 4 bits deberia requerir del orden de 1,5 a 2,5 GB de memoria unificada, incluyendo overhead de ejecucion (estimacion orientativa; no confirmada por el autor).
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4) segun la model card; no se soporta CUDA de forma nativa.
- Cabe en consumer GPU: si, en equipos Apple Silicon con al menos 8 GB de memoria unificada (estimacion orientativa).
- Opciones de despliegue: `mlx-lm` (comando `uvx --from mlx-lm mlx_lm.chat --model Carangueijo-Labs/Carangas-2B-MLX-4bit`). No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Carangas-2B-MLX-4bit | 2B (no verificado) | no disponible | pt, en | Apache-2.0 | MLX safetensors 4-bit | Solo Apple Silicon |
| Carangas-2B (base) | 2B (no verificado) | no disponible | pt, en | Apache-2.0 | BF16 (presumible) | Referencia del autor para benchmarks |
| Alternativas de 2B en portugues | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede degradar la calidad respecto al modelo base en BF16; el autor lo advierte explicitamente.
- No hay benchmarks publicados para esta version cuantizada, por lo que su rendimiento real es desconocido.
- Cobertura linguistica limitada a portugues e ingles; no se garantiza un buen comportamiento en castellano u otros idiomas.
- Longitud de contexto no documentada: riesgo de truncamiento en tareas con entradas largas.
- Formato MLX exclusivo para Apple Silicon: no es portable a CUDA, ROCm ni CPU convencional sin conversion.
- Riesgo de alucinacion inherente a modelos de 2B; no se documentan mitigaciones.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar los terminos del modelo base por si hubiera condiciones adicionales no reflejadas en esta ficha.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano de pesos ni los requisitos de memoria a partir de el.

## Enlaces

- Hugging Face (esta version): https://huggingface.co/Carangueijo-Labs/Carangas-2B-MLX-4bit
- Modelo base: https://huggingface.co/Carangueijo-Labs/Carangas-2B
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
