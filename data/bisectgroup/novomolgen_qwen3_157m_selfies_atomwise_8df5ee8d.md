# bisectgroup/NovoMolGen_qwen3_157m_selfies_atomwise_8df5ee8d

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico preentrenados para generacion de moleculas, desarrollada por bisectgroup. Este checkpoint concreto (`NovoMolGen_qwen3_157m_selfies_atomwise_8df5ee8d`) emplea la arquitectura Qwen3 con aproximadamente 161,8 millones de parametros totales y esta entrenado sobre representaciones SELFIES (SMILES auto-referenciados) de moleculas, con un esquema de tokenizacion atomwise. El modelo se distribuye bajo licencia Apache 2.0 y en formato safetensors compatible con transformers.

La relevancia tecnica del checkpoint reside en su entrenamiento bajo maximal-update parameterization (muP) con ancho base `d_base = 384`, lo que exige aplicar un factor de escala en la lectura de logits (`logit_mult = 384 / d_model = 0,5` para este modelo con `d_model = 768`) para obtener temperaturas de muestreo correctas. El autor advierte explicitamente de que no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar dicho multiplicador, y recomienda cargar el modelo mediante `load_novomolgen`, que instala automaticamente el hook de escalado.

El modelo esta orientado a generacion de texto en el dominio quimico (pipeline `text-generation`), con soporte para text-generation-inference y endpoints compatibles. No se dispone de informacion publicada sobre idiomas soportados, datos de entrenamiento detallados ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) entrenado con muP, `d_model = 768`, `d_base = 384` |
| Parametros totales | 161.814.528 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint emplea la arquitectura Qwen3 en configuracion decoder-only con `d_model = 768`, entrenada bajo maximal-update parameterization (muP) con ancho base `d_base = 384`. Esta parametrizacion requiere escalar los logits por el factor `384 / d_model` (0,5 en este checkpoint) para mantener una temperatura efectiva coherente al muestrear. El autor proporciona la funcion `load_novomolgen` para instalar automaticamente el hook de escalado de lectura.

El modelo esta especializado en generacion de moleculas representadas como SELFIES con tokenizacion atomwise, orientado a tareas de quimica y generacion molecular. No se dispone de informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron fases de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o mecanismos de atencion lineal.

## Capacidades

- Generacion de texto en el dominio quimico, especificamente generacion de moleculas en formato SELFIES.
- Tokenizacion atomwise sobre representaciones SELFIES.
- Compatibilidad con el ecosistema transformers (pipeline `text-generation`).
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Soporte de parametrizacion muP con escalado de logits en la lectura (`logit_mult = 384 / d_model`).
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues, vision, audio ni modos de pensamiento.

## Casos de uso

- Generacion de moleculas candidatas en pipelines de descubrimiento de farmacos: el modelo puede muestrear moleculas validas en formato SELFIES a partir de prompts quimicos, sirviendo como generador previo a filtrado y evaluacion con docking o propiedades ADMET.
- Exploracion de espacio quimico en investigacion academica: al ser un modelo de 161,8 M de parametros bajo licencia Apache 2.0, es viable ejecutarlo en recursos modestos para experimentar con generacion molecular condicionada.
- Aumento de datos para modelos predictivos de propiedades: el modelo puede generar moleculas sinteticas en SELFIES para ampliar datasets de entrenamiento de modelos de regresion de propiedades fisicoquimicas.
- Prototipado de modelos de lenguaje quimico con muP: el checkpoint sirve como referencia para validar implementaciones de muP y del hook de escalado de logits en `d_model != d_base`.
- Integracion en pipelines de text-generation-inference: al ser compatible con TGI y endpoints compatibles, puede desplegarse como servicio de generacion de texto especializado en quimica.
- Fine-tuning posterior sobre tareas quimicas especificas: el tamano de 161,8 M de parametros permite ajuste fino en una unica GPU consumer para tareas como generacion condicionada a scaffolds o propiedades objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de pesos (161,8 M de parametros) se estima un consumo en el orden de 0,3-0,7 GB en fp16/bf16, aunque el autor no publica cifras.
- GPU recomendadas: no disponible; por tamano, cualquier GPU con al menos 2 GB de VRAM seria suficiente en precision completa.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores), aunque no se publican requisitos oficiales.
- Opciones de despliegue: transformers (carga mediante `load_novomolgen`), text-generation-inference y endpoints compatibles segun los tags del Hub. No se menciona soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. El autor no publica comparativas con otras familias de modelos de lenguaje quimico (por ejemplo, modelos basados en SMILES o SELFIES de otros grupos), ni resultados de benchmarks que permitan establecer una comparacion objetiva.

## Limitaciones y advertencias

- El muestreo directo con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP (`logit_mult = 384 / d_model = 0,5`) produce logits con temperatura efectiva incorrecta; es obligatorio cargar mediante `load_novomolgen`.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion quimica (generacion de moleculas invalidas o no sintetizables) ni evaluacion de validez de las moleculas generadas.
- No se publican datos sobre longitud de contexto, idiomas soportados ni composicion del dataset de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales ni condiciones de atribucion especificas.
- El checkpoint tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica ausencia de validacion comunitaria publica.
- No se dispone de informacion sobre estabilidad en produccion, comportamiento fuera de distribucion ni requisitos de post-procesado de las moleculas generadas.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_selfies_atomwise_8df5ee8d
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
