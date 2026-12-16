# bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_bd9db24e

## Resumen

NovoMolGen_qwen3_157m_smiles_atomwise_bd9db24e es un checkpoint de un modelo de lenguaje quimico preentrenado de tipo qwen3, desarrollado por el grupo bisectgroup, orientado a la generacion de moleculas representadas como cadenas SMILES (atomwise). Se trata de un modelo causal de 158.240.256 parametros con un ancho de modelo (d_model) de 768, entrenado bajo parametrizacion de actualizacion maxima (muP) con ancho base d_base = 384, lo que implica una escala de lectura de logits de 0,5 (384/768).

El modelo resuelve el problema de generar y modelar moleculas validas en quimica computacional, un dominio donde los modelos de lenguaje generalistas tienen dificultades para respetar reglas de valencia y sintaxis SMILES. Es relevante porque aplica tecnicas de escalado muP (que permiten transferir hiperparametros entre anchos de modelo) a un dominio especializado, y expone una advertencia critica: la inferencia debe realizarse con la escala de logits correcta o la temperatura efectiva sera incorrecta.

La informacion disponible es escasa: la model card solo documenta el escalado muP y el procedimiento de carga, sin datos de dataset, benchmarks ni composicion de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo qwen3 (text-generation) |
| Parametros totales | 158.240.256 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: SMILES / quimica) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint emplea una arquitectura transformer causal de la familia qwen3, con d_model = 768 y 158.240.256 parametros totales. El entrenamiento se realizo bajo parametrizacion de actualizacion maxima (muP) con ancho base d_base = 384, de modo que la lectura de logits debe escalarse por logit_mult = 384 / d_model = 0,5. Esta parametrizacion permite que los hiperparametros (learning rate, inicializacion) transferidos entre anchos de modelo se comporten de forma consistente al escalar.

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se describe ninguna innovacion tecnica adicional mas alla del uso de muP y la naturaleza "atomwise" del modelado de SMILES. El procedimiento de carga recomendado es `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP; usar directamente `AutoModelForCausalLM` sin ese hook produce logits con temperatura efectiva incorrecta para anchos distintos de 384.

## Capacidades

- Generacion de texto en el dominio de quimica: cadenas SMILES atomwise.
- Modelado de moleculas como lenguaje quimico (molecular-generation).
- Generacion autoregresiva de secuencias SMILES con el modelo causal qwen3.
- Compatibilidad con text-generation-inference y endpoints compatibles (segun tags del Hub).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Generacion de bibliotecas de moleculas candidatas: el modelo puede muestrear secuencias SMILES para construir conjuntos de moleculas virtuales que alimenten cribado virtual en pipelines de descubrimiento de farmacos.
- Modelado de espacio quimico para busqueda: al ser un modelo atomwise sobre SMILES, permite puntuar y ordenar moleculas por probabilidad para priorizar candidatos en optimizacion molecular.
- Preentrenamiento base para ajuste fino en tareas de quimica: el checkpoint sirve como inicializacion para fine-tuning supervisado en prediccion de propiedades o generacion condicionada.
- Evaluacion de representaciones quimicas: su naturaleza atomwise permite estudiar como un transformer captura la sintaxis y las reglas de valencia de SMILES.
- Integracion en servicios de generacion via TGI: los tags indican compatibilidad con text-generation-inference y endpoints, lo que permite desplegar el modelo como servidor de generacion.
- Experimentos de escalado con muP: por estar entrenado bajo muP con d_base = 384, es util para estudiar transferencia de hiperparametros entre anchos de modelo en el dominio quimico.
- Generacion de moleculas en flujos de diseno generativo: combinado con filtros de validez y descriptores, puede integrarse en ciclos de generacion-evaluacion para proponer moleculas nuevas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 158,2 M de parametros, en fp16 el peso ocupa aproximadamente 0,32 GB; en fp32, aproximadamente 0,63 GB. El repo ocupa 4,4 GB, lo que sugiere la presencia de multiples ficheros o pesos adicionales no detallados.
- GPU recomendadas: no disponible. Por tamano, el modelo cabe en GPUs consumer (por ejemplo, RTX 4090) y en aceleradores de datacenter (A100, H100) sin problema de memoria.
- Cabe en GPU consumer: si, por el numero de parametros (158 M); no se especifica la cuantizacion soportada.
- Opciones de despliegue: transformers (carga via `load_novomolgen`), text-generation-inference y endpoints compatibles segun tags. No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada. La comparativa se limita a parametros y licencia:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_157m_smiles_atomwise_bd9db24e | 158.240.256 | no disponible | apache-2.0 | Hugging Face (bisectgroup) |
| Alternativas de generacion molecular | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo critico de inferencia incorrecta: si se carga con `AutoModelForCausalLM` sin el hook de escalado muP, los logits tienen temperatura efectiva incorrecta (logit_mult = 0,5 para d_model = 768). Es obligatorio usar `load_novomolgen`.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no documentado; en generacion de SMILES existe riesgo de producir cadenas invalidas o quimicamente improbables, aunque no se cuantifica en la informacion disponible.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: apache-2.0, permisiva para uso comercial con atribucion; no se indican restricciones adicionales.
- Caveats para produccion: la model card no documenta dataset, benchmarks ni validacion de validez quimica; el repo de 4,4 GB para 158 M de parametros sugiere artefactos adicionales no descritos. No hay informacion sobre cuantizacion ni sobre el tokenizador SMILES.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_bd9db24e
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
