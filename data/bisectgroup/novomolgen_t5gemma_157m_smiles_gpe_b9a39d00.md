# bisectgroup/NovoMolGen_t5gemma_157m_smiles_gpe_b9a39d00

## Resumen

NovoMolGen es un modelo de lenguaje quimico preentrenado de tipo `t5gemma`, desarrollado por bisectgroup, especializado en generacion de moleculas representadas como cadenas SMILES. Se trata de un checkpoint de 157 millones de parametros (157.384.704 segun los metadatos del Hub) con arquitectura encoder-decoder derivada de Gemma, adaptada al dominio de la quimica computacional mediante preentrenamiento continuado sobre datos moleculares.

El modelo se entrena bajo parametrizacion de actualizacion maxima (muP) con ancho base `d_base = 384`, lo que permite transferir hiperparametros entre anchos de modelo. Para este checkpoint, con `d_model = 768`, el multiplicador de readout es `logit_mult = 384 / 768 = 0.5`; cargar el modelo directamente con `AutoModelForSeq2SeqLM` sin aplicar este factor produce logits con temperatura efectiva incorrecta. Su relevancia radica en que ofrece un backbone compacto y de licencia Apache 2.0 para tareas de generacion molecular condicionada, util en descubrimiento de farmacos y cribado virtual.

El repositorio ocupa 5,7 GB y esta publicado en formato safetensors compatible con transformers, con tags de quimica, generacion molecular, muP y novomolgen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder tipo transformer derivado de Gemma) |
| Parametros totales | 157.384.704 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: secuencias SMILES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `t5gemma`, un diseno encoder-decoder que combina el bloque transformer de Gemma con el esquema text2text de T5. El checkpoint tiene `d_model = 768`, coherente con un modelo de 157 millones de parametros. Se entrena bajo muP (maximal-update parameterization) con ancho base `d_base = 384`, lo que implica que la capa de readout debe escalarse por `384 / d_model = 0.5` en inferencia; la funcion `load_novomolgen` instala automaticamente el hook de escalado del readout.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset molecular, ni si se aplicaron etapas de RLHF, DPO o ajuste supervisado adicional. El sufijo `smiles_gpe` del identificador sugiere entrenamiento sobre cadenas SMILES, pero no se documenta el procedimiento exacto ni el significado de `gpe` en la model card.

## Capacidades

- Generacion de moleculas en notacion SMILES como tarea text2text (entrada condicionante, salida molecular).
- Modelado de lenguaje quimico preentrenado, apto para ajuste fino en tareas downstream de quimica computacional.
- Compatibilidad con la libreria transformers y con endpoints compatibles (tag `endpoints_compatible`).
- Soporte de escalado muP que permite transferir hiperparametros entre variantes de distinto ancho.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles (el dominio es notacion SMILES, no lenguaje natural).

## Casos de uso

- Generacion de moleculas candidatas en cribado virtual: el modelo produce cadenas SMILES validas condicionadas a un prefijo o descripcion, acelerando la propuesta de estructuras antes de filtrado por docking o propiedades ADMET.
- Ajuste fino para diseno de moleculas con propiedades objetivo: al ser un backbone preentrenado en quimica, se puede afinar con pares entrada-salida para tareas como generacion condicionada a logP, peso molecular o actividad frente a una diana.
- Aumento de datos en pipelines de quimioinformatica: generar moleculas sinteticas para ampliar datasets de entrenamiento de clasificadores de toxicidad o solubilidad.
- Exploracion de espacio quimico en investigacion academica: con licencia Apache 2.0 y 157M de parametros, es viable ejecutarlo en GPUs de gama media para experimentos de generacion y analisis de distribuciones moleculares.
- Integracion en servicios de generacion via API: el tag `endpoints_compatible` permite desplegarlo en infraestructura de inferencia gestionada para consultas de generacion molecular.
- Base para modelos especializados de menor coste: al soportar muP, los hiperparametros ajustados en este checkpoint pueden transferirse a variantes de distinto ancho sin reajuste completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 630 MB solo para pesos (157M parametros x 4 bytes), mas overhead de activaciones y KV cache; en fp16/bf16 alrededor de 315 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia en precision reducida; A100, H100 o RTX 4090 quedan sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers con `load_novomolgen` (obligatorio para aplicar el escalado muP del readout); no se documentan soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen t5gemma 157M | 157M | no disponible | Quimica (SMILES) | Apache 2.0 | Hugging Face |
| Modelos quimicos tipo ChemGPT / MolT5 | no disponible en la informacion | no disponible | Quimica (SMILES) | variable | no disponible |
| Backbones t5gemma genericos | no disponible en la informacion | no disponible | Lenguaje general | variable | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a categoria y licencia.

## Limitaciones y advertencias

- Cargar el modelo con `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP (`logit_mult = 0.5` para `d_model = 768`) produce logits con temperatura efectiva incorrecta; es imprescindible usar `load_novomolgen`.
- No se documentan sesgos conocidos ni evaluaciones de validez quimica de las moleculas generadas; conviene validar las salidas SMILES con herramientas de quimioinformatica antes de uso en produccion.
- Riesgo de alucinacion en el sentido de generar SMILES sintacticamente invalidos o quimicamente inestables; no hay metricas publicadas de validez.
- Longitud de contexto no disponible, lo que limita el diseno de entradas condicionantes largas.
- Idiomas soportados no disponibles; el modelo esta orientado a notacion SMILES y no a texto en lenguaje natural.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni condiciones de atribucion especificas mas alla de las de la propia licencia.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publica.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_157m_smiles_gpe_b9a39d00
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
