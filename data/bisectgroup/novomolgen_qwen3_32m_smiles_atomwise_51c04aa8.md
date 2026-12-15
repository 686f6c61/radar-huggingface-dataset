# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_51c04aa8

## Resumen

NovoMolGen_qwen3_32m_smiles_atomwise_51c04aa8 es un punto de control preentrenado de NovoMolGen, un modelo de lenguaje quimico basado en la arquitectura Qwen3 y especializado en generacion de moleculas representadas como cadenas SMILES. Lo publica el grupo bisectgroup bajo licencia Apache 2.0 y esta disenado para tareas de generacion molecular atomwise, es decir, la construccion secuencial de moleculas atomo a atomo en la notacion SMILES.

Con 31.928.064 parametros totales y un tamano de repositorio de aproximadamente 0,1 GB, se trata de un modelo compacto orientado a investigacion en quimica computacional y diseno de farmacos asistido por IA. Su relevancia radica en que aplica parametrizacion muP (maximal-update parameterization) con un ancho base de 384, lo que permite escalar el modelo manteniendo hiperparametros de entrenamiento estables.

El checkpoint se distribuye en formato safetensors y es compatible con la libreria transformers y con text-generation-inference. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (basada en Qwen3) |
| Parametros totales | 31.928.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension del modelo (d_model) | 384 |
| Parametrizacion | muP (maximal-update parameterization), d_base = 384 |
| Factor de escala de logits (logit_mult) | 384 / d_model = 1 para este checkpoint |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only para generacion de texto, adaptado al dominio quimico mediante preentrenamiento sobre representaciones SMILES de moleculas. La innovacion tecnica principal es el uso de muP (maximal-update parameterization) con ancho base d_base = 384. Bajo muP, la escala de los logits de salida se ajusta mediante el factor logit_mult = 384 / d_model; para este checkpoint concreto, cuyo d_model es 384, dicho factor vale 1.

La model card advierte de forma explicita que no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador de lectura muP, ya que en anchos distintos de 384 la temperatura efectiva de los logits seria incorrecta. Se recomienda cargar el modelo mediante la funcion load_novomolgen, que instala automaticamente el hook de escalado de lectura muP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto especializada en notacion SMILES para moleculas quimicas.
- Generacion molecular atomwise: construccion secuencial de moleculas atomo a atomo.
- Modelado de lenguaje autorregresivo para secuencias quimicas.
- Compatible con text-generation-inference y endpoints compatibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (dominio quimico, no lenguaje natural).
- Modo de razonamiento (thinking): no disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas como punto de partida para cribado virtual, aprovechando su preentrenamiento especifico en quimica.
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas en SMILES para ampliar datasets de entrenamiento de modelos de prediccion de actividad o toxicidad.
- Exploracion atomwise de espacio quimico: la generacion atomo a atomo permite controlar la construccion de la molecula paso a paso, util para estudio de rutas de sintesis o analisis de subestructuras.
- Fine-tuning para objetivos quimicos especificos: al ser un checkpoint preentrenado de 32M parametros, es ligero y adecuado para ajuste fino en tareas concretas como generacion de moleculas con propiedades diana.
- Integracion en pipelines de diseno molecular generativo: su formato safetensors y compatibilidad con transformers permiten incorporarlo a flujos automatizados de generacion y evaluacion de moleculas.
- Investigacion en parametrizacion muP aplicada a dominios cientificos: sirve como caso de estudio para replicar el escalado muP en modelos de lenguaje quimico y comparar comportamiento entre anchos de d_model.
- Prototipado en entornos con recursos limitados: con unos 32M de parametros y un repositorio de 0,1 GB, puede ejecutarse en hardware modesto para experimentos exploratorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31,9M de parametros en precision completa (fp32) se requieren aproximadamente 128 MB de pesos; en fp16 alrededor de 64 MB; en cuantizacion de 8 bits unos 32 MB. A ello hay que sumar la memoria del contexto y del runtime de transformers.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien funciona en CPU para inferencia puntual.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual e incluso en hardware integrado.
- Opciones de despliegue: transformers (carga recomendada mediante load_novomolgen), text-generation-inference y endpoints compatibles. No se confirma soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia generica de categoria, se trata de un modelo de lenguaje quimico de ~32M de parametros basado en Qwen3, pero no se han facilitado datos de alternativas para comparar parametros, contexto, rendimiento, licencia o disponibilidad.

## Limitaciones y advertencias

- La model card advierte que no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador de lectura muP; hacerlo en anchos distintos de 384 produce una temperatura efectiva incorrecta en los logits.
- Para este checkpoint concreto (d_model = 384) el factor logit_mult es 1, pero la advertencia sigue aplicando si se reutiliza el codigo con otros anchos.
- No hay informacion sobre sesgos conocidos del modelo.
- Riesgo de alucinacion: no documentado; en generacion molecular existe el riesgo de producir SMILES sintacticamente invalidos o moleculas quimicamente inestables, aunque no se detalla en la informacion disponible.
- Limitaciones de contexto o idioma: no disponibles; el modelo opera en el dominio de notacion SMILES, no en lenguaje natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no se documentan restricciones adicionales.
- Caveat para produccion: la carga debe hacerse mediante load_novomolgen para garantizar el escalado muP correcto; el checkpoint es de investigacion y no se documenta su validacion en entornos productivos.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_51c04aa8
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
