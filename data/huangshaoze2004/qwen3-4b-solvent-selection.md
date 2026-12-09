# huangshaoze2004/qwen3-4b-solvent-selection

## Resumen

Qwen3-4B Solvent Selection es un conjunto de seis adaptadores LoRA (QLoRA) publicados por el usuario huangshaoze2004 sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. El modelo está especializado en una tarea muy concreta de química computacional: comparar y ordenar disolventes puros candidatos para solutos orgánicos no vistos durante el entrenamiento. La entrada combina el SMILES del soluto, los SMILES de los disolventes candidatos y una temperatura, y la salida es una decisión de selección u ordenación entre las opciones proporcionadas.

El repositorio no contiene un modelo completo, sino adaptadores PEFT entrenados con QLoRA sobre BigSolDB 2.0, una base de datos de solubilidad. Se publican tres semillas (17, 42 y 2026) para el conjunto de entrenamiento completo y otras tres para un control reducido de 732 solutos. Cada adaptador procede del checkpoint seleccionado por validación de una ejecución de 625 actualizaciones.

La relevancia es acotada pero clara: demuestra que un modelo de 4.000 millones de parámetros, ajustado con LoRA, puede abordar decisiones de selección de disolventes dentro de un conjunto de candidatos medido, sin necesidad de un modelo químico dedicado de mayor tamaño. No es un modelo de propósito general ni sustituye a métodos de predicción de propiedades fisicoquímicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3-4B-Instruct-2507) con adaptadores LoRA/QLoRA |
| Parametros totales | 4.000 millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | QLoRA en entrenamiento; cuantizaciones de inferencia del adaptador no disponibles |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parámetros. El ajuste se realizó con QLoRA, es decir, cuantización del modelo base durante el entrenamiento y entrenamiento de matrices de bajo rango. Se publican seis adaptadores: tres sobre el conjunto de entrenamiento completo (semillas 17, 42 y 2026) y tres sobre un control de 732 solutos (mismas semillas). Cada adaptador corresponde al checkpoint seleccionado por validación de una ejecución de 625 actualizaciones.

Los datos de entrenamiento provienen de BigSolDB 2.0. La tarea formulada es la comparación y ordenación de disolventes puros candidatos para solutos orgánicos no vistos, con la temperatura como variable de entrada. La evaluación descrita en el repositorio se basa en puntuaciones de recuperación de condiciones usando los prompts del estudio, conjuntos de candidatos medidos y una biblioteca de recuperación construida solo con datos de entrenamiento. No se detalla en la información disponible la composición exacta del dataset, el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades

- Selección y ordenación de disolventes candidatos para un soluto orgánico dado, a partir de SMILES y temperatura.
- Procesamiento de entradas químicas en formato SMILES para soluto y disolventes.
- Razonamiento restringido al conjunto de candidatos proporcionado; no genera candidatos nuevos.
- Generación de texto (pipeline text-generation) heredada del modelo base.
- Soporte de tool calling, agentes y razonamiento multi-paso: no documentado para este adaptador.
- Capacidades multilingües: no documentadas.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Filtrado previo de disolventes en diseño de experimentos: dado un soluto y una lista de disolventes candidatos, el adaptador ordena las opciones para priorizar experimentos de laboratorio y reducir el número de ensayos.
- Apoyo a química de proceso: selección entre disolventes alternativos para una reacción o cristalización concreta, usando la temperatura como variable de entrada.
- Comparación de disolventes verdes: ordenación de candidatos según su idoneidad dentro de un conjunto acotado, como paso previo a una evaluación de sostenibilidad.
- Herramienta docente o de prototipado: demostración de cómo un modelo de lenguaje pequeño ajustado con LoRA puede abordar tareas de selección química dentro de un benchmark controlado.
- Reproducción de investigación: uso de los seis adaptadores y semillas para replicar el estudio y comparar la variabilidad entre ejecuciones.
- Integración en pipelines de cribado: el adaptador se puede cargar con PEFT y Transformers y ejecutar sobre lotes de pares soluto-disolvente para generar rankings preliminares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio remite a evaluation_summary.json para las métricas por semilla y a los controles de entrada, pero los valores numéricos no se incluyen en la información proporcionada.

## Requisitos de hardware

- El modelo base tiene 4.000 millones de parámetros; en bfloat16 requiere aproximadamente 8 GB solo para pesos, más memoria para activaciones y caché KV.
- GPU recomendadas: A100 o H100 para despliegue con alta concurrencia; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16 con margen.
- En GPUs consumer de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) es previsible que quepa en cuantización de 8 bits o 4 bits, aunque no se documenta en la información disponible.
- Opciones de despliegue: Transformers con PEFT (carga documentada en la model card), y previsiblemente vLLM o TGI con soporte de adaptadores LoRA; llama.cpp y Ollama requerirían conversión a GGUF, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B Solvent Selection (este) | 4.000 M (base) + LoRA | no disponible | Seleccion de disolventes | apache-2.0 | Hugging Face (adaptadores) |
| Qwen3-4B-Instruct-2507 (base) | 4.000 M | no disponible | Proposito general | apache-2.0 | Hugging Face |
| Modelos quimicos dedicados de seleccion de disolventes | no disponible | no disponible | Prediccion de solubilidad | variable | no disponible |

No se dispone de datos de rendimiento comparables en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El adaptador solo decide entre los candidatos suministrados; no genera ni descubre disolventes nuevos.
- El alcance está limitado al benchmark del estudio (BigSolDB 2.0) y a solutos orgánicos; el comportamiento fuera de esa distribución no está validado.
- Riesgo de alucinación en la salida de texto: al ser un modelo de lenguaje, puede producir respuestas no fundamentadas si se le consulta fuera de la tarea para la que fue ajustado.
- Sesgos conocidos: no documentados en la información disponible; hereda los del modelo base.
- Idiomas soportados no documentados; el ajuste se realizó presumiblemente en inglés técnico.
- La licencia apache-2.0 del adaptador debe verificarse junto con la licencia del modelo base Qwen3-4B-Instruct-2507 para uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación externa independiente.
- El repositorio tiene 0,8 GB, coherente con adaptadores LoRA, no con pesos completos.

## Enlaces

- Hugging Face: https://huggingface.co/huangshaoze2004/qwen3-4b-solvent-selection
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/cdbee75f17c01a7cc42f958dc650907174af0554/LICENSE
- Codigo y reproduccion del estudio: https://github.com/HuangShaoze2004/Small-language-models-for-solvent-selection-on-unseen-organic-solutes/blob/55ae9a50f77737de347ac628cf12cfe394d3921c/docs/REVISION.md
- Dataset BigSolDB 2.0: https://doi.org/10.5281/zenodo.15094979
