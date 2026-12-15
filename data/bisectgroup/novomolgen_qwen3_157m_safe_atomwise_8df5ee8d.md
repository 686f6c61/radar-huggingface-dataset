# bisectgroup/NovoMolGen_qwen3_157m_safe_atomwise_8df5ee8d

## Resumen

NovoMolGen_qwen3_157m_safe_atomwise_8df5ee8d es un checkpoint de lenguaje quimico preentrenado de la familia NovoMolGen, desarrollado por el grupo bisectgroup. Se basa en la arquitectura Qwen3 (transformer decoder-only) con 158.240.256 parametros totales y esta especializado en generacion de moleculas representadas como cadenas de texto (SMILES u otra notacion quimica lineal), tarea conocida como generacion molecular atomwise en modo "safe".

El modelo se entrena bajo parametrizacion de actualizacion maxima (muP, maximal-update parameterization) con anchura base d_base = 384, lo que permite escalar la anchura del modelo sin reajustar hiperparametros de entrenamiento. Esta caracteristica obliga a aplicar un multiplicador de lectura (logit_mult = 384 / d_model = 0.5 para este checkpoint con d_model = 768) antes de muestrear, por lo que debe cargarse mediante la utilidad load_novomolgen del repositorio en lugar de AutoModelForCausalLM directamente.

Su relevancia radica en ser un modelo pequeno (157M) y de licencia Apache 2.0, pensado para tareas de quimica computacional y descubrimiento de farmacos donde se requiere generar moleculas validas y seguras con recursos de computo modestos. El repositorio ocupa 5.7 GB, lo que sugiere la presencia de multiples artefactos ademas de los pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) con parametrizacion muP |
| Parametros totales | 158.240.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: notacion quimica / SMILES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3, un transformer decoder-only con atencion causal, adaptada al dominio quimico mediante el framework NovoMolGen. El checkpoint tiene 158.240.256 parametros y una anchura de modelo d_model = 768, el doble de la anchura base d_base = 384 usada en el entrenamiento muP.

La innovacion tecnica principal es el uso de muP (maximal-update parameterization), que permite transferir hiperparametros optimos entre distintos anchos de modelo. Como consecuencia, la capa de lectura (readout) debe escalarse con logit_mult = 384 / d_model; para este checkpoint, logit_mult = 0.5. Sin esta correccion, la temperatura efectiva de muestreo seria incorrecta. El sufijo "safe_atomwise" indica un regimen de entrenamiento orientado a la generacion atomo a atomo con criterios de seguridad quimica (probablemente validez y filtros de toxicidad o reactividad), aunque no se detalla la composicion exacta del dataset ni el numero de tokens de entrenamiento.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del corpus, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en el dominio de notacion quimica lineal (SMILES u otra representacion atomwise), orientada a la generacion de moleculas.
- Generacion molecular atomo a atomo ("atomwise") con un regimen etiquetado como "safe".
- Modelo de lenguaje causal estandar: puede emplearse para completar secuencias, muestrear moleculas y puntuar probabilidades de secuencias quimicas.
- Compatible con el ecosistema transformers y con text-generation-inference (tags del Hub: text-generation-inference, endpoints_compatible).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles (el dominio es notacion quimica, no lenguaje natural).

## Casos de uso

- Generacion de librerias de moleculas candidatas para cribado virtual: el modelo puede muestrear moleculas validas en notacion SMILES que luego se filtran por propiedades fisicoquimicas (peso molecular, logP, reglas de Lipinski) en pipelines de descubrimiento de farmacos.
- Diseno de moleculas de novo en quimica medicinal: al estar entrenado en modo atomwise, permite construir moleculas paso a paso y explorar el espacio quimico con un modelo de 157M parametros ejecutable en GPU consumer.
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos QSAR o de prediccion de toxicidad.
- Puntuacion de secuencias quimicas: usar las probabilidades del modelo para rankear o filtrar moleculas propuestas por otros generadores.
- Prototipado rapido en investigacion academica: su tamano reducido y licencia Apache 2.0 facilitan experimentos reproducibles en entornos con recursos limitados.
- Integracion en pipelines de generacion con filtros de seguridad: el sufijo "safe" sugiere que el modelo esta ajustado para reducir la generacion de estructuras invalidas o problematicas, util en flujos automatizados de generacion y validacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0.63 GB solo para pesos (158M x 4 bytes), mas overhead de activaciones y contexto.
- En fp16/bf16: aproximadamente 0.32 GB para pesos; cabe holgadamente en cualquier GPU consumer.
- En cuantizacion de 8 bits: aproximadamente 0.16 GB; en 4 bits: aproximadamente 0.08 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo esta claramente orientado a hardware modesto.
- Cabe en GPU consumer y en CPU (inferencia lenta pero viable).
- Opciones de despliegue: transformers con la utilidad load_novomolgen del repositorio (obligatorio para aplicar el escalado muP); compatible con text-generation-inference segun los tags del Hub. No se documenta soporte para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_157m_safe_atomwise (este) | 158M | no disponible | Generacion molecular (SMILES) | Apache 2.0 | Hugging Face |
| Modelos Qwen3 base de ~150M-500M | ~150M-500M | no disponible | Lenguaje general | Apache 2.0 | Hugging Face |
| Generadores moleculares tipo ChemGPT / MolGPT | no disponible | no disponible | Generacion molecular | variable | Hugging Face / GitHub |

No se dispone de datos comparativos de rendimiento entre este checkpoint y alternativas de generacion molecular, ya que no se han publicado benchmarks en la informacion disponible.

## Limitaciones y advertencias

- El modelo requiere aplicar el multiplicador muP (logit_mult = 0.5 para d_model = 768) antes de muestrear; cargarlo con AutoModelForCausalLM sin la utilidad load_novomolgen produce una temperatura efectiva incorrecta.
- No se documentan sesgos conocidos, pero al ser un modelo de dominio quimico entrenado sobre un corpus no especificado, puede reflejar sesgos de la distribucion de datos de entrenamiento (sobrerrepresentacion de ciertas clases de moleculas).
- Riesgo de alucinacion en el sentido de generar moleculas quimicamente invalidas o no sintetizables; el sufijo "safe" sugiere mitigaciones, pero no se cuantifica su eficacia.
- Limitaciones de contexto e idioma no documentadas.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, siempre que se respeten las condiciones de atribucion.
- Para produccion: la dependencia de una utilidad de carga especifica (load_novomolgen) y la ausencia de benchmarks publicados obligan a validar el modelo en el caso de uso concreto antes de desplegarlo.
- El repositorio ocupa 5.7 GB, muy por encima de lo esperado para 158M parametros, lo que sugiere artefactos adicionales (posiblemente multiples checkpoints o datos) que conviene inspeccionar.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_safe_atomwise_8df5ee8d
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
