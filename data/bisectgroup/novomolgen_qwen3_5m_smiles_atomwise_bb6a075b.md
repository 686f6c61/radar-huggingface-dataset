# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_bb6a075b

## Resumen

NovoMolGen (`bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_bb6a075b`) es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, construido sobre la arquitectura Qwen3 y orientado a la generacion de moleculas en notacion SMILES con tokenizacion atomwise. Lo publica el usuario `bisectgroup` en Hugging Face bajo licencia Apache 2.0 y con 4.755.840 parametros totales, lo que lo situa en la categoria de modelos muy pequenos (aproximadamente 5 millones de parametros), adecuados para experimentacion rapida y despliegue en entornos con recursos limitados.

El modelo resuelve la tarea de text-generation aplicada a quimica computacional: generar cadenas SMILES validas que representen moleculas. Su rasgo tecnico mas distintivo es que se ha entrenado bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que obliga a aplicar un multiplicador de readout (`logit_mult = 384 / d_model = 2` en este checkpoint) para muestrear correctamente. Es relevante ahora porque los modelos de lenguaje quimicos pequenos y bien parametrizados permiten explorar espacios moleculares con coste computacional minimo, y este checkpoint expone explicitamente la necesidad de cargar el modelo mediante `load_novomolgen` en lugar de `AutoModelForCausalLM`.

La informacion disponible es escasa: la model card es muy breve y se centra en la advertencia sobre muP. No hay datos publicados sobre corpus de entrenamiento, benchmarks ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3) con parametrizacion muP, `d_model = 192`, `d_base = 384` |
| Parametros totales | 4.755.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (el dominio es SMILES, no lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint emplea la arquitectura Qwen3, un transformer causal estandar, pero con una anchura reducida (`d_model = 192`) y entrenado bajo maximal-update parameterization (muP) con anchura base `d_base = 384`. En muP, los logits deben escalarse como `logits = raw_logits * (384.0 / d_model)`; para este checkpoint el factor es `logit_mult = 2`. La model card advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar ese multiplicador, porque la temperatura efectiva de los logits seria incorrecta en anchuras distintas de 384. La carga correcta se realiza mediante `load_novomolgen`, que instala automaticamente el hook de escalado de readout.

La tokenizacion es atomwise sobre cadenas SMILES, segun indica el nombre del checkpoint (`smiles_atomwise`). No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de ajuste. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en el dominio quimico: produccion de cadenas SMILES que representan moleculas.
- Generacion de moleculas validas bajo tokenizacion atomwise.
- Modelo de lenguaje causal apto para tareas de continuacion y muestreo autoregresivo.
- Compatible con `text-generation-inference` y `endpoints_compatible`, segun las etiquetas del Hub.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento.
- No se documentan capacidades multilingues, de vision ni de audio.
- No se documenta soporte de contexto largo ni de instrucciones conversacionales.

## Casos de uso

- Generacion de moleculas candidatas para cribado virtual: el modelo puede muestrear cadenas SMILES que luego se filtran por reglas quimicas (validez, Lipinski, toxicidad) antes de pasar a docking o simulacion. Su tamano de 4,7 millones de parametros permite generar miles de candidatas por segundo en una sola GPU consumer.
- Aumento de datos en quimica computacional: dado un conjunto pequeno de moleculas etiquetadas, el modelo puede generar variantes estructurales para ampliar el dataset de entrenamiento de modelos predictivos de propiedades.
- Exploracion de espacios quimicos en investigacion academica: al ser un checkpoint pequeno con licencia Apache 2.0, es adecuado para prototipos de generacion molecular en laboratorios con presupuesto de computo limitado.
- Fine-tuning especifico de dominio: con 4,7 millones de parametros, el ajuste fino sobre familias concretas de compuestos (por ejemplo, inhibidores de una diana) es viable en una unica GPU consumer en minutos u horas.
- Integracion en pipelines de descubrimiento de farmacos: el modelo puede actuar como generador de propuestas dentro de un bucle de optimizacion (generar, evaluar con un oraculo, reentrenar), siempre que se respete el escalado muP al muestrear.
- Educacion y divulgacion tecnica: permite demostrar tecnicas de muP y modelado de lenguaje quimico en entornos docentes sin requerir infraestructura GPU grande.
- Baseline para comparativas: sirve como referencia de modelo pequeno en estudios que comparen arquitecturas o parametrizaciones (muP frente a parametrizacion estandar) en generacion molecular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 4,76 millones de parametros en safetensors (repo de 0,2 GB), la inferencia en precision completa (fp32) ocupa aproximadamente 19 MB de pesos; en fp16 aproximadamente 10 MB. La VRAM real dependera del contexto y del overhead de PyTorch, pero cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no se requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso una GPU integrada moderna con soporte CUDA/ROCm puede ejecutarlo.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer con soporte CUDA, ROCm o incluso en CPU.
- Opciones de despliegue: transformers con `load_novomolgen` (metodo recomendado por el autor), text-generation-inference y endpoints compatibles segun las etiquetas del Hub. No se documenta compatibilidad con llama.cpp, Ollama ni vLLM; dado que el modelo requiere el hook de escalado muP, el despliegue fuera de `load_novomolgen` exige aplicar manualmente `logit_mult = 2`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables en la informacion proporcionada para establecer una comparativa rigurosa. Como referencia estructural, el modelo pertenece a la categoria de modelos de lenguaje quimicos pequenos basados en transformers, pero no se han encontrado en la informacion disponible alternativas concretas con las que comparar parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Riesgo critico de muestreo incorrecto: si se carga con `AutoModelForCausalLM` sin aplicar el multiplicador muP (`logit_mult = 2`), la temperatura efectiva de los logits sera incorrecta y la calidad de las moleculas generadas se degradara. Es obligatorio usar `load_novomolgen`.
- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo entrenado sobre datos quimicos, heredara los sesgos de la distribucion de moleculas del corpus de entrenamiento, que no se ha hecho publico.
- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas sintacticamente invalidas o moleculas quimicamente inestables; se recomienda validacion con RDKit u otra herramienta antes de cualquier uso downstream.
- Limitaciones de contexto e idioma: no se documenta la longitud de contexto; el dominio es SMILES, no lenguaje natural, por lo que no debe esperarse competencia en tareas de texto general.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; no se documentan restricciones adicionales.
- Caveat de produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y la model card no incluye informacion sobre datos de entrenamiento, evaluacion ni reproducibilidad; debe tratarse como un checkpoint experimental de investigacion.
- Dependencia de codigo externo: la carga recomendada hace referencia a `src.utils.runtime` (`download_revision`, `load_novomolgen`), que no forma parte del repositorio del modelo en el Hub; es necesario disponer del repositorio de codigo del autor para reproducir el flujo.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_bb6a075b
