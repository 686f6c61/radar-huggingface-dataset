# bisectgroup/NovoMolGen_qwen3_5m_smiles_gpe_ad6f4d38

## Resumen

NovoMolGen (`qwen3`) es un checkpoint de modelo de lenguaje quimico preentrenado por bisectgroup, disenado para la generacion de moleculas representadas como cadenas SMILES. Se trata de un modelo de ~4,9 millones de parametros con arquitectura transformer tipo Qwen3, entrenado bajo parametrizacion muP (maximal-update parameterization) con ancho base `d_base = 384`. El checkpoint concreto tiene `d_model = 192`, lo que implica un multiplicador de lectura muP de 2.

El modelo resuelve el problema de la generacion de moleculas validas y quimicamente plausibles mediante un modelo de lenguaje especializado en el dominio quimico, etiquetado con `smiles` y `gpe` en el identificador. Su relevancia radica en que es un modelo extremadamente pequeno (4,9M parametros, repo de 0,3 GB) que puede ejecutarse en hardware muy modesto, y en que ilustra el uso de muP para escalar anchos de modelo manteniendo hiperparametros de entrenamiento transferibles.

La informacion publicada es muy limitada: no se documentan datos de entrenamiento, corpus, benchmarks ni idiomas. La model card solo advierte de la necesidad de aplicar el escalado muP en la lectura de logits, lo que es critico para la inferencia correcta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM) |
| Parametros totales | 4.922.304 (~4,9M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico: SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only causal para generacion de texto, adaptado al dominio quimico mediante representaciones SMILES. El checkpoint pertenece a la familia NovoMolGen y se entrena bajo parametrizacion muP con ancho base `d_base = 384`. Para este checkpoint, `d_model = 192`, por lo que el multiplicador de lectura de logits es `logit_mult = 384 / 192 = 2`.

La model card advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador muP, ya que en anchos distintos de 384 la temperatura efectiva de los logits seria incorrecta. La carga debe hacerse mediante `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de moleculas en formato SMILES (lenguaje quimico).
- Modelado de lenguaje causal autoregresivo sobre secuencias SMILES.
- Generacion condicionada por prefijo (prompt) de texto quimico.
- Compatible con `text-generation-inference` y endpoints compatibles segun los tags del Hub.
- Capacidades multilingues: no disponibles (el dominio es SMILES, no lenguaje natural).
- Tool calling, agentes, vision, audio o modo thinking: no disponibles en la informacion publicada.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear secuencias SMILES condicionadas por un prefijo para proponer estructuras quimicas que luego se filtran por propiedades calculadas (peso molecular, logP, reglas de Lipinski).
- Aumento de datos quimicos: generar variantes SMILES para ampliar datasets de entrenamiento de modelos de prediccion de propiedades, aprovechando el bajo coste de inferencia de un modelo de 4,9M parametros.
- Filtrado y priorizacion en pipelines de quimica computacional: integrar el modelo como generador de candidatos en un bucle de optimizacion (por ejemplo, optimizacion bayesiana de moleculas) donde cada iteracion requiere muestreo rapido.
- Prototipado en entornos con recursos limitados: al caber en CPU y en GPUs consumer muy basicas, permite experimentar con generacion molecular en portatiles o entornos de desarrollo sin GPU dedicada.
- Investigacion sobre parametrizacion muP: el checkpoint es un caso de estudio para validar tecnicas de escalado de ancho y transferencia de hiperparametros en modelos de dominio especifico.
- Generacion condicionada en tareas de edicion molecular: usar prefijos SMILES para guiar la generacion hacia subestructuras o scaffolds concretos en tareas de optimizacion de leads.
- Educacion y demos interactivas: servir el modelo via text-generation-inference o endpoints compatibles para demostraciones de generacion molecular en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (4,9M parametros en fp32 ~20 MB de pesos; el repo de 0,3 GB incluye artefactos adicionales). En la practica, el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM; tambien ejecutable en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: `transformers` con `load_novomolgen` (obligatorio para el escalado muP), `text-generation-inference` y endpoints compatibles segun los tags. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles en la informacion publicada; por el tamano del modelo se espera latencia muy baja en GPU y aceptable en CPU.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia de categoria, existen modelos de lenguaje quimico como ChemGPT o MolT5, pero no se han aportado datos que permitan una comparativa rigurosa de parametros, contexto, rendimiento y licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen qwen3 5m | 4,9M | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de dominio quimico | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de generar SMILES invalidos o quimicamente implausibles: al ser un modelo de lenguaje sobre cadenas, no garantiza validez sintactica ni quimica; requiere validacion posterior.
- Escalado muP obligatorio: muestrear con `AutoModelForCausalLM` sin aplicar `logit_mult = 384 / d_model` produce logits con temperatura efectiva incorrecta. Debe usarse `load_novomolgen`.
- Sesgos conocidos: no disponibles en la informacion publicada.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el dominio es SMILES, no lenguaje natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar obligaciones de la licencia.
- Caveats para produccion: la ausencia de benchmarks, datos de entrenamiento y documentacion de contexto limita la evaluacion de calidad; el checkpoint tiene 0 descargas y 0 likes, lo que sugiere un estado experimental o de investigacion.
- Dependencia de codigo externo: la carga requiere `src.utils.runtime` (funciones `download_revision` y `load_novomolgen`), que no forma parte del repo de pesos estandar y debe obtenerse del repositorio del autor.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_gpe_ad6f4d38
- Repositorio del autor (codigo de carga `load_novomolgen`): no disponible en la informacion proporcionada
- Paper: no disponible
- Blog o demo: no disponible
