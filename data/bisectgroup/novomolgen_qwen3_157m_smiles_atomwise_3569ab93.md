# bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_3569ab93

## Resumen

NovoMolGen_qwen3_157m_smiles_atomwise_3569ab93 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, publicado por bisectgroup en Hugging Face el 16 de diciembre de 2026. Se trata de un modelo de generacion de texto basado en la arquitectura Qwen3, con 158.240.256 parametros totales y ficheros en formato safetensors, disenado especificamente para la generacion de moleculas representadas como cadenas SMILES.

El modelo ha sido entrenado bajo parametrizacion de actualizacion maxima (muP, maximal-update parameterization) con ancho base d_base = 384, lo que implica que el escalado de logits debe ajustarse mediante el multiplicador logit_mult = 384 / d_model. Para este checkpoint, con d_model = 768, dicho multiplicador es 0,5. Este detalle es critico para la inferencia correcta: cargar el modelo con AutoModelForCausalLM sin aplicar el escalado produce logits con una temperatura efectiva incorrecta.

La relevancia del modelo radica en su especializacion en generacion molecular atomwise a partir de SMILES, un dominio donde los modelos de lenguaje generalistas rinden peor sin ajuste. La licencia Apache 2.0 facilita su uso comercial e investigador, y su tamano compacto (157M parametros) permite desplegarlo en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3 |
| Parametros totales | 158.240.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| d_model | 768 |
| d_base (muP) | 384 |
| logit_mult | 0,5 (384 / 768) |
| Tamano del repositorio | 5,7 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de la familia Qwen3, con dimension de modelo d_model = 768 y 158.240.256 parametros totales. Se ha entrenado bajo parametrizacion de actualizacion maxima (muP) con ancho base d_base = 384, una tecnica que permite transferir hiperparametros optimos entre anchos de modelo y que exige aplicar un multiplicador de logits (logit_mult = 384 / d_model) durante la inferencia para mantener la temperatura efectiva correcta.

El checkpoint pertenece a la familia NovoMolGen y esta especializado en generacion molecular atomwise a partir de representaciones SMILES. Los detalles concretos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO y otras innovaciones tecnicas no estan disponibles en la informacion proporcionada. El autor indica que todos los modelos NovoMolGen se entrenan bajo muP y que la carga debe realizarse mediante la funcion load_novomolgen, que instala automaticamente el hook de escalado de la lectura muP.

## Capacidades

- Generacion de texto especializada en quimica y generacion molecular.
- Generacion de moleculas en formato SMILES mediante representacion atomwise.
- Modelado de lenguaje autorregresivo sobre secuencias quimicas.
- Compatible con la libreria transformers y con text-generation-inference (endpoints_compatible).
- Capacidad multilingue: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento (thinking): no disponible.
- Vision y audio: no disponible.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas de forma autorregresiva para proponer candidatos que despues se filtran con docking molecular o modelos de propiedades. Su especializacion atomwise en SMILES lo hace adecuado para este flujo frente a modelos generalistas.
- Aumento de datos quimicos: dado un dataset de moleculas existente, el modelo puede generar variantes estructurales para ampliar el conjunto de entrenamiento de modelos predictivos de propiedades (QSAR, toxicidad, solubilidad).
- Exploracion de espacio quimico en investigacion de materiales: generacion de moleculas con patrones estructurales especificos para cribado de materiales organicos, baterias o polimeros.
- Preentrenamiento base para ajuste fino en tareas quimicas: al ser un checkpoint preentrenado de 157M parametros, sirve como punto de partida para fine-tuning supervisado en tareas como prediccion de propiedades o generacion condicionada.
- Integracion en pipelines de quimica computacional via text-generation-inference: su compatibilidad con endpoints permite exponer el modelo como servicio HTTP para consumo desde herramientas de quimioinformatica.
- Prototipado en entornos con recursos limitados: con 158M parametros y pesos safetensors, el modelo puede ejecutarse en GPU de consumo, lo que facilita experimentacion academica sin infraestructura de gran escala.
- Generacion de librerias combinatorias: muestreo controlado de SMILES para construir librerias virtuales destinadas a cribado virtual masivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 158.240.256 parametros, en precision fp16 los pesos ocupan aproximadamente 0,3 GB; en fp32, aproximadamente 0,6 GB. El tamano del repositorio es de 5,7 GB, lo que sugiere que puede contener multiples ficheros o revisiones adicionales.
- GPU recomendadas: no disponible. Por tamano, cabe en cualquier GPU de consumo moderna (RTX 3060, RTX 4090, etc.) y tambien en A100/H100.
- Cabe en GPU de consumo: si, por el numero de parametros (157M).
- Opciones de despliegue: transformers (carga via load_novomolgen), text-generation-inference (el tag endpoints_compatible lo indica). Otras opciones como vLLM, llama.cpp u Ollama no estan confirmadas en la informacion disponible.
- Latencia y throughput estimados: no disponible.
- Nota critica: la carga debe hacerse con load_novomolgen para aplicar el escalado muP (logit_mult = 0,5); no se debe muestrear directamente con AutoModelForCausalLM sin ese ajuste.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. La comparativa con alternativas de generacion molecular basadas en lenguaje (como ChemGPT, MolGPT u otros modelos SMILES) no puede realizarse con rigor sin datos publicados.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_157m_smiles_atomwise_3569ab93 | 158.240.256 | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas que no correspondan a moleculas quimicamente validas; se recomienda validacion con RDKit u otra herramienta quimioinformatica antes de su uso.
- Escalado muP obligatorio: muestrear con AutoModelForCausalLM sin aplicar logit_mult = 0,5 produce logits con temperatura efectiva incorrecta. Es imprescindible usar load_novomolgen.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles; el modelo esta orientado a SMILES, no a texto natural general.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica una validacion comunitaria inexistente; conviene evaluar su calidad quimica antes de integrarlo en pipelines productivos.
- Dependencia de codigo externo: la carga requiere el modulo src.utils.runtime del autor (download_revision, load_novomolgen), no incluido en el repositorio de Hugging Face segun la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_3569ab93
- Paper, blog, repositorio o demo adicionales: no disponible en la informacion proporcionada.
