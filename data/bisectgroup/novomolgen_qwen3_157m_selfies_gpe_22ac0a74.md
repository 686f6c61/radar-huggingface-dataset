# bisectgroup/NovoMolGen_qwen3_157m_selfies_gpe_22ac0a74

## Resumen

NovoMolGen_qwen3_157m_selfies_gpe_22ac0a74 es un checkpoint de un modelo de lenguaje quimico de tipo causativo, desarrollado por bisectgroup, que adapta la arquitectura Qwen3 a la generacion de moleculas representadas en formato SELFIES. El modelo se presenta como un modelo de lenguaje quimico preentrenado ("chemical language model") dentro del proyecto NovoMolGen, orientado a la generacion de moleculas validas mediante decodificacion autorregresiva de texto.

Con 162,5 millones de parametros en pesos completos y una dimension de modelo (`d_model`) de 768, el checkpoint se ha entrenado bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`. Esta caracteristica es critica en la practica: el modelo requiere aplicar un multiplicador de lectura (`logit_mult = 384 / 768 = 0,5`) a los logits, lo que obliga a cargarlo mediante el helper `load_novomolgen` del proyecto en lugar de usar directamente `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM`.

El modelo se distribuye en formato safetensors bajo licencia Apache 2.0, con un tamano de repositorio de 1,3 GB. No se dispone de informacion sobre idiomas soportados, datos de entrenamiento ni resultados de benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3) adaptado a generacion de moleculas en SELFIES |
| Parametros totales | 162.511.104 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el dominio es notacion quimica SELFIES, no lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3, un transformer causal estandar, adaptado al dominio de la generacion molecular. La representacion de entrada y salida es SELFIES (Self-Referencing Embedded Strings), una notacion textual que garantiza la validez quimica de las cadenas generadas, lo que reduce el problema de generar moleculas invalidas respecto a representaciones como SMILES.

El entrenamiento se ha realizado bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`. En este checkpoint, con `d_model = 768`, la escala de lectura de logits es `logit_mult = 384 / 768 = 0,5`. La model card advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar este multiplicador, ya que la temperatura efectiva de los logits seria incorrecta. El proyecto proporciona la funcion `load_novomolgen` que instala automaticamente el hook de escalado de lectura muP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en notacion SELFIES mediante decodificacion autorregresiva de texto.
- Modelado de lenguaje sobre cadenas quimicas validas por construccion (SELFIES garantiza validez sintactica).
- Generacion condicionada por prefijo (pipeline `text-generation`), lo que permite guiar la generacion con fragmentos iniciales.
- Compatibilidad con `text-generation-inference` y endpoints compatibles segun las etiquetas del Hub.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se dispone de informacion sobre modos especiales (thinking, vision, audio).

## Casos de uso

- Generacion de librerias de moleculas candidatas para cribado virtual: el modelo puede muestrear cientos o miles de cadenas SELFIES validas que se convierten a SMILES y se filtran por propiedades fisicoquimicas antes de pasar a docking o simulacion.
- Exploracion de espacio quimico en drug discovery: partiendo de un prefijo SELFIES que codifica un farmacoforo conocido, el modelo completa la molecula generando analogos estructurales utiles para estudios de relacion estructura-actividad.
- Aumento de datos para modelos predictivos de propiedades: las moleculas generadas se pueden etiquetar con propiedades calculadas (logP, peso molecular, TPSA) para ampliar datasets de entrenamiento de modelos QSAR.
- Generacion condicionada en pipelines de optimizacion molecular: integrado en bucles de optimizacion (por ejemplo, algoritmos geneticos o Bayesian optimization) donde el modelo actua como generador de mutaciones sobre moleculas existentes.
- Prototipado de modelos de lenguaje quimico en investigacion: al ser un checkpoint de 162,5 M de parametros, sirve como base para fine-tuning en dominios quimicos especificos (polimeros, materiales, peptidos) con recursos de computo moderados.
- Educacion y demos de generacion molecular: el modelo se puede desplegar en notebooks o demos interactivas para ilustrar generacion autorregresiva de moleculas y el efecto de la escala muP en la temperatura efectiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 325 MB para los pesos (162,5 M de parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, menos de 1 GB para secuencias cortas.
- VRAM estimada en cuantizacion int8: aproximadamente 165 MB para pesos; en int4: aproximadamente 85 MB. No se dispone de informacion sobre cuantizaciones oficiales publicadas.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente (RTX 3050, RTX 4060, RTX 4090); tambien cabe en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna.
- Opciones de despliegue: `transformers` con `load_novomolgen` (obligatorio para aplicar el escalado muP); compatible con `text-generation-inference` segun las etiquetas del Hub. No se dispone de informacion sobre soporte en llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia de categoria, existen modelos de lenguaje quimico como ChemGPT o MolGPT, pero no se dispone de datos verificables de sus especificaciones en la informacion disponible para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_157m_selfies_gpe_22ac0a74 | 162,5 M | No disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Escalado muP obligatorio: no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar `logit_mult = 384 / 768 = 0,5`; de lo contrario, la temperatura efectiva de los logits sera incorrecta y la calidad de la generacion se degradara.
- Dependencia de codigo externo: la carga correcta requiere el helper `load_novomolgen` del proyecto NovoMolGen (`src.utils.runtime`), lo que anade una dependencia no estandar respecto a un checkpoint de transformers convencional.
- Dominio restringido: el modelo genera notacion SELFIES, no lenguaje natural; no debe esperarse capacidad conversacional ni de comprension de texto general.
- Validez quimica frente a utilidad: SELFIES garantiza validez sintactica, pero no que las moleculas generadas sean sintetizables, estables o farmacologicamente relevantes; se requiere filtrado posterior.
- Sesgos de dataset: no se dispone de informacion sobre la composicion del dataset de entrenamiento, por lo que no se pueden evaluar sesgos hacia clases quimicas concretas.
- Riesgo de alucinacion: como modelo generativo, puede producir moleculas con propiedades no realistas o fragmentos quimicamente improbables; no debe usarse como unica fuente en decisiones de sintesis.
- Licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft, pero se recomienda revisar las condiciones del proyecto NovoMolGen para dependencias adicionales.
- Caveat de produccion: el checkpoint tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, y fue creado en diciembre de 2026; se trata de un artefacto de investigacion sin validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_selfies_gpe_22ac0a74
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
