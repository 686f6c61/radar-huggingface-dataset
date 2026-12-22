# bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_f44abd60

## Resumen

NovoMolGen_t5gemma_157m_smiles_atomwise_f44abd60 es un checkpoint de un modelo de lenguaje quimico de tipo encoder-decoder basado en la arquitectura T5Gemma, desarrollado por bisectgroup dentro del proyecto NovoMolGen. El modelo esta especializado en generacion de moleculas representadas como cadenas SMILES, con un enfoque atomwise, y cuenta con 156.052.992 parametros totales. Su proposito es servir como modelo de lenguaje quimico preentrenado para tareas de generacion molecular condicionada, un campo relevante en descubrimiento de farmacos y diseno computacional de moleculas.

El checkpoint se distribuye bajo licencia Apache 2.0 y en formato safetensors, compatible con la libreria transformers. Un detalle tecnico critico es que fue entrenado bajo maximal-update parameterization (muP) con ancho base d_base = 384, por lo que para este checkpoint (d_model = 768) el multiplicador de logits es 0.5; no aplicar esta escala produce temperaturas efectivas incorrectas al muestrear. El modelo esta pensado para cargarse mediante la utilidad `load_novomolgen`, que instala automaticamente el hook de escalado muP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma (encoder-decoder transformer) |
| Parametros totales | 156.052.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico, SMILES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura T5Gemma, una variante encoder-decoder derivada de la familia Gemma adaptada al paradigma text2text de T5. El checkpoint corresponde a una configuracion de 157M de parametros con d_model = 768 y fue entrenado bajo maximal-update parameterization (muP) con ancho base d_base = 384. El entrenamiento se realizo sobre representaciones SMILES con un esquema atomwise, orientado a la generacion de moleculas a nivel de atomo.

La innovacion tecnica mas destacable es el uso de muP, que permite transferir hiperparametros entre anchos de modelo; sin embargo, impone la obligacion de aplicar el multiplicador de lectura `logit_mult = 384 / d_model = 0.5` en este checkpoint. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en formato SMILES mediante generacion text2text.
- Modelado de lenguaje quimico con representacion atomwise.
- Generacion condicionada (text2text), adecuada para tareas de diseno molecular guiado.
- Compatible con el ecosistema transformers y con endpoints compatibles.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (dominio especializado en notacion quimica).
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo produce cadenas SMILES validas como punto de partida para cribado virtual, aprovechando su entrenamiento especifico en notacion quimica.
- Diseno molecular condicionado: al ser un modelo text2text, puede recibir una descripcion o especificacion como entrada y generar moleculas que la satisfagan, util en campanas de optimizacion de leads.
- Aumento de datos para modelos predictivos de propiedades: generar bibliotecas sinteticas de SMILES para entrenar o aumentar modelos de prediccion de actividad o toxicidad.
- Exploracion de espacio quimico: muestrear moleculas diversas para analisis de cobertura de scaffolds o analisis de novedad estructural.
- Integracion en pipelines de quimica computacional: cargando el checkpoint con `load_novomolgen` y aplicando el escalado muP, puede insertarse en flujos automatizados de generacion y filtrado molecular.
- Investigacion en modelos de lenguaje quimico: servir como checkpoint preentrenado para fine-tuning en tareas especificas como generacion retrosintetica o diseno de moleculas con restricciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 156M de parametros en precision completa (fp32, ~0.62 GB de pesos) cabe holgadamente en GPUs consumer, y en fp16/bf16 ocupa aproximadamente 0.31 GB solo en pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: transformers con `load_novomolgen`; otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan confirmadas en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia de categoria, se trata de un modelo de lenguaje quimico encoder-decoder de ~157M de parametros especializado en SMILES, pero no se han facilitado datos de alternativas para comparar parametros, contexto, rendimiento ni licencia.

## Limitaciones y advertencias

- Critico: no muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP `logit_mult = 384 / d_model = 0.5`; de lo contrario la temperatura efectiva de los logits sera incorrecta. Cargar siempre mediante `load_novomolgen`.
- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas sintacticamente invalidas o moleculas quimicamente inestables; se requiere validacion quimica posterior.
- Sesgos conocidos: no disponibles; el modelo puede reflejar sesgos del dataset de entrenamiento (no documentado).
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el modelo esta orientado al dominio quimico y no a lenguaje natural general.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar obligaciones de la licencia.
- Caveat de produccion: el checkpoint tiene 1 descarga y 0 likes, lo que sugiere un uso muy limitado y poca validacion comunitaria; no hay benchmarks publicados que respalden su rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_f44abd60
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
