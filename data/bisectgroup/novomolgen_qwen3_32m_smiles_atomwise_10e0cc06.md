# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_10e0cc06

## Resumen

NovoMolGen_qwen3_32m_smiles_atomwise_10e0cc06 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup y construido sobre la arquitectura Qwen3. Con 31.928.064 parametros (aproximadamente 32 millones), esta disenado para la generacion de moleculas representadas en formato SMILES mediante un enfoque atomwise, es decir, generando la secuencia de atomos y enlaces que constituyen la molecula.

El modelo se entrena bajo maximal-update parameterization (muP) con una anchura base de 384, lo que permite escalar hiperparametros de forma consistente a traves de distintas anchuras de red. Este checkpoint concreto tiene d_model = 384, por lo que su multiplicador de lectura muP es 1, pero la model card advierte explicitamente de que no debe muestrearse con AutoModelForCausalLM sin aplicar dicho multiplicador en anchuras distintas, siendo necesario cargarlo mediante la utilidad load_novomolgen.

Su relevancia radica en el uso de modelos de lenguaje pequenos y especializados para quimica computacional, donde un modelo de 32 millones de parametros puede desplegarse en hardware modesto y servir como base para tareas de diseno molecular, filtrado de candidatos o generacion condicionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal language model) |
| Parametros totales | 31.928.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de tipo Qwen3 orientada a generacion de texto autoregresiva, aplicada al dominio de la quimica mediante representaciones SMILES. El checkpoint pertenece a la familia NovoMolGen y se entrena con maximal-update parameterization (muP), una tecnica de escalado de hiperparametros que fija una anchura base d_base = 384 y aplica un multiplicador de lectura logit_mult = 384 / d_model sobre los logits crudos. Para este checkpoint, al coincidir d_model con la anchura base, el multiplicador es 1, pero la carga correcta debe hacerse con load_novomolgen para garantizar la instalacion automatica del hook de escalado de lectura muP.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El sufijo "smiles_atomwise" indica que la tokenizacion y el objetivo de generacion operan a nivel de atomo sobre cadenas SMILES, y "10e0cc06" parece identificar una ejecucion o configuracion concreta de entrenamiento.

## Capacidades

- Generacion de moleculas en formato SMILES mediante decodificacion autoregresiva atomwise.
- Modelado de lenguaje causal sobre secuencias quimicas.
- Compatibilidad con la libreria transformers y con text-generation-inference (tag endpoints_compatible).
- Carga mediante utilidad especifica load_novomolgen que aplica el escalado de lectura muP.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- No se documenta soporte multilingue en lenguaje natural; el dominio es quimico.

## Casos de uso

- Generacion de moleculas candidatas: el modelo puede muestrear cadenas SMILES validas para alimentar pipelines de cribado virtual, aprovechando su entrenamiento especifico en representaciones atomicas.
- Filtrado y priorizacion de espacios quimicos: al ser un modelo de 32 millones de parametros, puede ejecutarse en GPU de consumo para puntuar o generar rapidamente grandes lotes de moleculas en fases tempranas de descubrimiento.
- Aumento de datos para modelos predictivos: las moleculas generadas pueden usarse para ampliar datasets de entrenamiento de modelos de propiedades (solubilidad, toxicidad, afinidad) en entornos con pocos datos.
- Exploracion de regiones inexploradas del espacio quimico: la generacion atomwise permite proponer estructuras novedosas que luego se validan con herramientas de quimioinformatica como RDKit.
- Integracion en pipelines de investigacion reproducibles: la carga via load_novomolgen y el formato safetensors facilitan la inclusion del checkpoint en flujos de experimentacion con control de versiones.
- Prototipado en entornos academicos con recursos limitados: su tamano reducido permite iterar rapidamente en estaciones de trabajo con una sola GPU, sin necesidad de infraestructura de gran escala.
- Servicio de inferencia ligero: el tag endpoints_compatible y el soporte de text-generation-inference permiten desplegarlo como endpoint de generacion para aplicaciones internas de quimica computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 31,9 millones de parametros, en precision FP32 ocuparia aproximadamente 128 MB de pesos; en FP16 unos 64 MB; en cuantizacion de 8 bits unos 32 MB, sin contar overhead de activaciones y cache KV.
- GPU recomendadas: cualquier GPU moderna es suficiente; se puede ejecutar en RTX 3060, RTX 4090, A100 o H100 sin limitaciones de memoria apreciables.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con al menos 1-2 GB de VRAM libre, e incluso en CPU.
- Opciones de despliegue: transformers con la utilidad load_novomolgen del autor, text-generation-inference (tag endpoints_compatible). No se documenta soporte explicito para vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, este checkpoint comparte arquitectura base con la familia Qwen3 y se posiciona en la categoria de modelos quimicos pequenos (decenas de millones de parametros) orientados a generacion de SMILES, pero no se aportan datos de alternativas concretas para comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Riesgo de generar SMILES sintacticamente invalidos o moleculas quimicamente inestables; se recomienda validacion con RDKit u otras herramientas antes de su uso.
- Advertencia critica de la model card: no muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador de lectura muP (logit_mult = 384 / d_model), ya que en anchuras distintas de 384 la temperatura efectiva de los logits seria incorrecta. Cargar siempre mediante load_novomolgen.
- No se documentan sesgos conocidos ni evaluaciones de seguridad quimica; el modelo podria generar estructuras con propiedades indeseadas si se usa sin filtros.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que limita el diseno de prompts y la generacion de moleculas grandes.
- No se documenta soporte multilingue en lenguaje natural; el modelo esta especializado en notacion SMILES.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la idoneidad de las moleculas generadas para aplicaciones reales.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_10e0cc06
