# bisectgroup/NovoMolGen_qwen3_0_5m_smiles_gpe_856a7229

## Resumen
NovoMolGen es una familia de modelos de lenguaje quimico preentrenados orientados a la generacion de moleculas representadas en notacion SMILES. Este checkpoint concreto, `bisectgroup/NovoMolGen_qwen3_0_5m_smiles_gpe_856a7229`, emplea una arquitectura basada en Qwen3 con un ancho de modelo (`d_model`) de 64 y un total de 528.512 parametros, lo que lo situa en la categoria de modelos ultraligeros para investigacion y prototipado.

La caracteristica tecnica mas relevante es que todos los modelos NovoMolGen se entrenan bajo parametrizacion de actualizacion maxima (muP) con un ancho base de 384. Para este checkpoint, el multiplicador de lectura es `logit_mult = 384 / 64 = 6`, lo que implica que no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar dicho factor, ya que los logits tendrian una temperatura efectiva incorrecta.

El modelo se distribuye bajo licencia Apache 2.0 con pesos en formato safetensors y es compatible con `transformers` y text-generation-inference. Su relevancia actual radica en el uso de muP para permitir el escalado controlado de hiperparametros entre distintos anchos de modelo dentro de la misma familia, algo poco habitual en modelos de dominio quimico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM) |
| Parametros totales | 528.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico, SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Qwen3, un transformer causal estandar para generacion de texto, adaptado al dominio de la quimica mediante representaciones SMILES. El checkpoint tiene un ancho de modelo (`d_model`) de 64, muy por debajo del ancho base de 384 usado en el entrenamiento bajo muP.

El entrenamiento se realiza con parametrizacion de actualizacion maxima (muP), una tecnica que permite transferir hiperparametros optimos entre modelos de distinto tamano dentro de la misma familia. Como consecuencia, la lectura de logits debe escalarse con `logit_mult = 384 / d_model`; para este checkpoint, `logit_mult = 6`. La model card advierte explicitamente de no muestrear con `AutoModelForCausalLM` sin aplicar este multiplicador, y recomienda cargar el modelo mediante `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades
- Generacion de texto en el dominio quimico, concretamente de cadenas SMILES que representan moleculas.
- Generacion de moleculas validas como tarea principal (molecular generation).
- Compatible con el ecosistema `transformers` y con text-generation-inference.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el modelo esta especializado en notacion SMILES.
- Modo de razonamiento (thinking mode), vision o audio: no disponible.

## Casos de uso
- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES como punto de partida para cribado virtual, aprovechando su especializacion en el dominio quimico.
- Aumento de datos para modelos predictivos de propiedades: se pueden generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos de QSAR o de prediccion de actividad.
- Exploracion de espacio quimico en investigacion: al ser un modelo ultraligero (528.512 parametros), permite ejecutar experimentos de muestreo masivo en hardware modesto para estudiar la distribucion aprendida.
- Prototipado de pipelines de generacion molecular: sirve como baseline rapido antes de escalar a checkpoints mayores de la misma familia NovoMolGen gracias a la coherencia muP entre anchos.
- Educacion e investigacion en modelado de lenguaje aplicado a quimica: su tamano reducido facilita la inspeccion de pesos, el analisis de logits y la reproducibilidad en entornos academicos.
- Integracion en servidores de inferencia ligeros: al ser compatible con text-generation-inference y `transformers`, puede desplegarse en endpoints de bajo coste para demos o pruebas internas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en precision completa (528.512 parametros); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: `transformers` con `load_novomolgen` (obligatorio para aplicar el escalado muP), text-generation-inference, endpoints compatibles. No se confirma soporte de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Como referencia estructural, este checkpoint pertenece a la familia NovoMolGen (variantes con distintos anchos bajo muP) y comparte arquitectura con la familia Qwen3, pero no se aportan datos de rendimiento ni de otros checkpoints concretos.

## Limitaciones y advertencias
- Riesgo critico de uso incorrecto: muestrear con `AutoModelForCausalLM` sin aplicar el multiplicador muP (`logit_mult = 6` para este checkpoint) produce logits con temperatura efectiva incorrecta. Es obligatorio cargar via `load_novomolgen`.
- Sesgos conocidos: no disponibles; al estar entrenado en un dominio especifico (SMILES), puede reflejar sesgos del dataset quimico utilizado.
- Riesgo de alucinacion: puede generar cadenas SMILES sintacticamente invalidas o moleculas quimicamente inestables; se recomienda validacion con herramientas de quimioinformatica (por ejemplo, RDKit).
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; el modelo esta orientado a notacion SMILES y no a lenguaje natural multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar obligaciones de la licencia.
- Caveat para produccion: el tamano extremadamente reducido (528.512 parametros) limita la calidad y diversidad de las moleculas generadas; es adecuado para prototipado e investigacion, no necesariamente para produccion sin evaluacion previa.

## Enlaces
- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_smiles_gpe_856a7229
