# MaLA-LM/FineOPUS-Bilingual

## Resumen

FineOPUS-Bilingual es un repositorio de Hugging Face que agrupa los checkpoints finales exportados de una familia de modelos de traduccion automatica bilingue entrenados desde cero por MaLA-LM. Los modelos siguen la arquitectura Qwen3 (modelos de lenguaje causal) y se organizan por corpus de entrenamiento, tamano de parametros y par de idiomas, con carpetas como `stage1/0.4B/eng-ara_Arab`.

El proyecto forma parte de FineOPUS, una iniciativa centrada en filtrado de datos y entrenamiento de modelos de traduccion. Los corpus de entrenamiento se identifican con prefijos como `stageN` (etapa N de filtrado FineOPUS), `mala` (MaLA-Bi) y `nllb` (NLLB). Cada carpeta incluye tokenizador, pesos, configuracion y un fichero `checkpoint_info.json` con el nombre original del modelo y la iteracion del checkpoint.

Su relevancia radica en que ofrece modelos de traduccion bilingue basados en Qwen3 entrenados desde cero con datos filtrados por el pipeline FineOPUS, lo que permite evaluar el impacto del filtrado de datos en tareas de traduccion automatica. El repositorio ocupa 1.4 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (modelo de lenguaje causal, transformer) |
| Parametros totales | Variable por carpeta; se referencia un tamano de 0.4B en el ejemplo de la model card |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Bilingue por diseno; el ejemplo muestra el par eng-ara_Arab (ingles-arabe) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los modelos son Qwen3 causal language models entrenados desde cero (no fine-tuning de un Qwen3 preentrenado, segun indica la model card al hablar de "trained from scratch"). Se organizan por corpus de entrenamiento y tamano de parametros, con un subdirectorio adicional por par de idiomas. Los nombres de corpus siguen la convencion de FineOPUS-MarianMT: `stageN` para la etapa N de filtrado FineOPUS, `mala` para MaLA-Bi y `nllb` para NLLB.

No se proporcionan en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas especificas mas alla del uso de la arquitectura Qwen3 y del pipeline de filtrado FineOPUS.

## Capacidades

- Generacion de texto y traduccion automatica bilingue (pares de idiomas definidos por carpeta, como ingles-arabe).
- Modelo de lenguaje causal apto para tareas de generacion condicionada.
- Compatible con la libreria transformers y con endpoints compatibles (tag `endpoints_compatible`).
- Soporte multilingue limitado al par de idiomas de cada carpeta.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Traduccion automatica bilingue en produccion: cada carpeta del repositorio corresponde a un par de idiomas concreto (por ejemplo, eng-ara_Arab), por lo que puede desplegarse como servicio de traduccion dedicado para ese par mediante transformers.
- Evaluacion de pipelines de filtrado de datos: al existir variantes `stageN`, `mala` y `nllb`, permite comparar el efecto de distintas estrategias de filtrado sobre la calidad de traduccion.
- Investigacion en entrenamiento desde cero: util para estudiar el comportamiento de modelos Qwen3 entrenados con corpus controlados y reproducir experimentos con el codigo del proyecto FineOPUS.
- Generacion de texto condicionada en dominios bilingues: el modelo puede emplearse para tareas de generacion en el par de idiomas entrenado, integrado en pipelines de transformers.
- Benchmarking de traduccion: el repositorio FineOPUS incluye codigo de evaluacion de traduccion, por lo que estos checkpoints sirven como referencia para medir metricas de traduccion.
- Despliegue ligero: el ejemplo de la model card apunta a un checkpoint de 0.4B, tamano manejable para entornos con recursos moderados, aunque no se especifican requisitos de hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el ejemplo de la model card referencia un checkpoint de 0.4B, que en precision completa ocuparia del orden de 1.6 GB de pesos, pero no se confirma el tamano exacto ni la precision de exportacion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamano de 0.4B sugerido en el ejemplo seria compatible con GPU de consumo, pero no se confirma.
- Opciones de despliegue: transformers (documentado en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FineOPUS-Bilingual | Variable (ejemplo 0.4B) | No disponible | Traduccion bilingue Qwen3 desde cero | No disponible | Hugging Face (MaLA-LM) |
| FineOPUS-MarianMT | No disponible | No disponible | Traduccion basada en MarianMT | No disponible | Hugging Face (MaLA-LM) |
| Qwen3 (base) | Variable | No disponible | LLM causal generalista | No disponible en esta ficha | Hugging Face |

La comparativa se limita a los modelos mencionados en la model card (FineOPUS-MarianMT y Qwen3); no se dispone de datos de rendimiento ni de contexto para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser modelos de generacion causal, existe riesgo inherente en tareas abiertas.
- Limitaciones de contexto o idioma: el alcance linguistico se restringe al par de idiomas de cada carpeta; no se especifica la longitud de contexto.
- Restricciones de licencia: la licencia no esta disponible, por lo que no puede confirmarse el uso comercial.
- Caveats para produccion: el repositorio agrupa multiples checkpoints por carpeta (corpus, tamano y par de idiomas); es necesario seleccionar el subdirectorio correcto al cargar el modelo. No hay datos de benchmarks ni de descargas que avalen su rendimiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/MaLA-LM/FineOPUS-Bilingual
- FineOPUS-MarianMT: https://huggingface.co/MaLA-LM/FineOPUS-MarianMT
- Proyecto FineOPUS (GitHub): https://github.com/MaLA-LM/FineOPUS
