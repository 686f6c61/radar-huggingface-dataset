# bisectgroup/NovoMolGen_t5gemma_0_5m_smiles_atomwise_95722da4

## Resumen

NovoMolGen es un modelo de lenguaje químico de la familia t5gemma, desarrollado por bisectgroup, especializado en generación de moléculas representadas como cadenas SMILES. El checkpoint concreto `NovoMolGen_t5gemma_0_5m_smiles_atomwise_95722da4` es un modelo preentrenado de muy pequeño tamano (485.248 parametros de pesos completos segun los metadatos del Hub, con `d_model = 64`), orientado a la tarea text2text-generation dentro del dominio de la quimica computacional.

El modelo se entrena bajo parameterizacion muP (maximal-update parameterization) con anchura base `d_base = 384`, lo que implica que la lectura de logits debe escalarse con el factor `logit_mult = 384 / d_model`. Para este checkpoint, con `d_model = 64`, el multiplicador es 6. Esta caracteristica es critica: muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador produce temperaturas efectivas incorrectas.

Su relevancia radica en ser un ejemplo de modelo de dominio especifico (quimica) de escala minima, distribuido con licencia Apache 2.0 y compatible con la libreria transformers, pensado para experimentacion en generacion molecular y como base para tecnicas de escalado muP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer, text2text-generation) |
| Parametros totales | 485.248 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura t5gemma, una variante encoder-decoder de tipo transformer adaptada del ecosistema Gemma a la familia T5. El checkpoint corresponde a una configuracion de anchura reducida (`d_model = 64`) dentro de un esquema de entrenamiento muP con anchura base `d_base = 384`. Bajo muP, los hiperparametros de entrenamiento se definen respecto a la anchura base y se transfieren a anchuras menores, de modo que el modelo pequeno hereda el comportamiento del modelo base.

El entrenamiento se realiza sobre representaciones SMILES de moleculas con tokenizacion atomwise (tag `smiles_atomwise`), lo que indica que la tokenizacion opera a nivel de atomo dentro de la cadena SMILES. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron fases de RLHF o DPO. La innovacion tecnica destacable es el escalado de lectura muP: los logits en bruto deben multiplicarse por `384 / d_model` (factor 6 en este checkpoint) para obtener una temperatura efectiva correcta, y la funcion `load_novomolgen` instala automaticamente el hook de escalado.

## Capacidades

- Generacion de texto en el dominio quimico: produccion de cadenas SMILES que representan moleculas.
- Tarea text2text-generation: transformacion de secuencias de entrada en secuencias de salida (por ejemplo, condicionamiento a propiedades o plantillas moleculares).
- Tokenizacion atomwise de SMILES, adecuada para manipular estructuras moleculares a nivel de atomo.
- Compatibilidad con la libreria transformers y con endpoints compatibles (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles; el dominio es quimico y no se especifican idiomas naturales.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas como punto de partida para cribado virtual, dado su entrenamiento especifico en representaciones moleculares atomwise.
- Aumento de datos en quimica computacional: generar variantes de SMILES para ampliar datasets de entrenamiento de modelos predictivos de propiedades, aprovechando su licencia Apache 2.0 para uso comercial.
- Experimentacion con escalado muP: servir como checkpoint de referencia para validar tecnicas de transferencia de hiperparametros entre anchuras (`d_model = 64` frente a `d_base = 384`) en modelos de dominio.
- Prototipado rapido en entornos con recursos limitados: al tener 485.248 parametros, puede ejecutarse en CPU o GPU consumer para pruebas de concepto de pipelines de generacion molecular.
- Integracion en pipelines de transformers: al ser compatible con endpoints y con la libreria transformers, puede desplegarse en servicios de inferencia text2text para tareas de transformacion de SMILES.
- Base para fine-tuning especifico: partir de este checkpoint preentrenado para ajustar tareas concretas como generacion condicionada a propiedades (solubilidad, toxicidad) o edicion molecular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa dado el tamano de 485.248 parametros; en la practica, el consumo dominado por overhead de runtime.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: transformers (libreria declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y el formato safetensors no es directamente compatible con llama.cpp sin conversion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen t5gemma 0.5m (este) | 485.248 | no disponible | Quimica (SMILES) | Apache 2.0 | Hugging Face |
| Modelos quimicos tipo ChemGPT | no disponible | no disponible | Quimica (SMILES) | no disponible | no disponible |
| Modelos genericos t5gemma | no disponible | no disponible | General | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas sintacticamente validas pero quimicamente invalidas o no sintetizables; se recomienda validacion con herramientas de quimica computacional (RDKit u similares).
- Advertencia critica de uso: no muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP `384 / d_model` (6 en este checkpoint); hacerlo produce temperaturas efectivas incorrectas. Usar siempre `load_novomolgen`.
- Sesgos conocidos: no disponibles; el modelo se limita al dominio quimico y no se documenta su cobertura de espacio quimico.
- Limitaciones de contexto o idioma: longitud de contexto no disponible; idiomas no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar obligaciones de notificacion de cambios.
- Caveat de produccion: el checkpoint tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que sugiere ausencia de validacion comunitaria; el tamano de repo es 0.0 GB y la documentacion es minima.
- Dependencia de codigo externo: el ejemplo de carga referencia `src.utils.runtime`, que no forma parte del repositorio del modelo y debe obtenerse del proyecto NovoMolGen.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_0_5m_smiles_atomwise_95722da4
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
