# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_789e4c2a

## Resumen

NovoMolGen es un modelo de lenguaje químico preentrenado de tipo causal (arquitectura Qwen3) desarrollado por bisectgroup, especializado en generación de moléculas representadas como cadenas SMILES. Con 4,76 millones de parámetros y una anchura de modelo (`d_model`) de 192, se trata de un modelo compacto orientado a tareas de química computacional, concretamente a la generación atomwise de moléculas en notación SMILES.

El checkpoint se ha entrenado bajo parametrización de actualización máxima (muP, maximal-update parameterization) con anchura base `d_base = 384`. Esta decisión de diseño implica que la escala de lectura de los logits debe ajustarse mediante el multiplicador `logit_mult = 384 / d_model = 2` para este checkpoint concreto; de lo contrario, la temperatura efectiva del muestreo sería incorrecta. El modelo se distribuye bajo licencia Apache 2.0 y en formato safetensors compatible con la librería transformers.

Su relevancia radica en que ejemplifica una tendencia creciente: modelos de dominio específico (química, biología, materiales) de tamaño muy reducido que pueden ejecutarse en hardware modesto y servir como base para experimentación en generación molecular, filtrado de espacios químicos o integración en pipelines de descubrimiento de fármacos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3) con parametrizacion muP |
| Parametros totales | 4.755.840 (aproximadamente 4,76 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico: SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal derivada de Qwen3, con una anchura de capa oculta (`d_model`) de 192 y aproximadamente 4,76 millones de parámetros totales. Se ha entrenado bajo parametrización de actualización máxima (muP) con anchura base `d_base = 384`, una técnica que permite transferir hiperparámetros óptimos entre distintos tamaños de modelo sin reajustar la tasa de aprendizaje ni la inicialización.

La consecuencia práctica de muP es que la lectura final de logits debe escalarse por el factor `logit_mult = 384 / d_model = 2` en este checkpoint. La model card advierte explícitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar ese multiplicador, y recomienda cargar el modelo mediante la función `load_novomolgen`, que instala automáticamente el hook de escalado de lectura muP. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en el dominio químico, específicamente cadenas SMILES que representan moléculas.
- Generación atomwise de moléculas, según indica el sufijo `smiles_atomwise` del identificador.
- Modelo de lenguaje causal autoregresivo apto para tareas de continuación y muestreo condicionado.
- Compatible con el ecosistema transformers y con text-generation-inference (TGI), según los tags del repositorio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Soporte multilingüe: no disponible; el dominio efectivo es la notación SMILES.

## Casos de uso

- Generación de moléculas candidatas en descubrimiento de fármacos: el modelo puede muestrear cadenas SMILES válidas para construir bibliotecas virtuales de compuestos que después se filtran por propiedades fisicoquímicas o docking.
- Aumento de datos químicos: dado un conjunto pequeño de SMILES etiquetados, el modelo puede generar variantes sintácticamente plausibles para ampliar datasets de entrenamiento de modelos predictivos de propiedades.
- Filtrado previo en pipelines de química computacional: al ser un modelo de 4,76 M de parámetros, puede ejecutarse en CPU o GPU modesta para descartar rápidamente regiones del espacio químico antes de pasar a simulaciones costosas.
- Experimentación con parametrización muP: sirve como caso de estudio reproducible para investigar cómo escalar modelos de dominio específico manteniendo hiperparámetros transferibles entre anchuras.
- Integración en servicios de generación de texto: al ser compatible con TGI y endpoints, puede desplegarse como microservicio que reciba prefijos SMILES y devuelva continuaciones.
- Educación e investigación en modelos de lenguaje químicos: su tamaño reducido permite entrenar, ajustar y analizar el modelo en una única GPU de consumo, facilitando la reproducción de experimentos.
- Prototipado de asistentes de química computacional: combinado con validadores de SMILES (por ejemplo, RDKit), puede integrarse en herramientas que sugieran modificaciones estructurales sobre una molécula dada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 19 MB solo para pesos (4,76 M × 4 bytes), más overhead de activaciones y contexto; en la práctica, menos de 1 GB en cualquier configuración razonable.
- VRAM estimada en fp16/bf16: aproximadamente 10 MB para pesos; el cuello de botella será el contexto y el batch, no el modelo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU sin problemas.
- Cabe holgadamente en GPU de consumo, incluso en iGPU o CPU.
- Opciones de despliegue: transformers (con `load_novomolgen` para aplicar el escalado muP), text-generation-inference (TGI) según los tags del repositorio, y potencialmente llama.cpp u Ollama si se convierte a GGUF (no confirmado en la información disponible).
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo se espera latencia muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, existirían modelos de lenguaje químico como ChemBERTa, MolGPT o ChemGPT, pero no se han aportado datos de parámetros, contexto ni rendimiento que permitan una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen qwen3 5m smiles atomwise | 4,76 M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de dominio quimico | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de generar SMILES sintácticamente inválidos o químicamente inestables; se recomienda validar con RDKit u otra herramienta antes de usar en producción.
- La model card advierte de que no se debe muestrear con `AutoModelForCausalLM` sin aplicar el multiplicador muP `logit_mult = 384 / d_model = 2`; hacerlo produce temperaturas efectivas incorrectas y degrada la calidad de las muestras.
- No se documentan sesgos específicos, pero al ser un modelo entrenado en un dominio químico concreto, su distribución de salida estará sesgada hacia el conjunto de entrenamiento (no disponible).
- Longitud de contexto no disponible; no se puede garantizar el manejo de secuencias largas ni de moléculas grandes.
- Licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales ni avisos sobre datos de entrenamiento.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de uso en producción ni validación externa.
- No se han publicado benchmarks, por lo que no es posible evaluar su calidad frente a alternativas.
- El repositorio ocupa 0,3 GB, lo que sugiere que puede incluir archivos adicionales (tokenizador, configuración, posibles checkpoints auxiliares); conviene revisar el contenido antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_789e4c2a
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
