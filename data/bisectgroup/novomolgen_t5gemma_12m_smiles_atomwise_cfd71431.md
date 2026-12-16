# bisectgroup/NovoMolGen_t5gemma_12m_smiles_atomwise_cfd71431

## Resumen

NovoMolGen_t5gemma_12m_smiles_atomwise_cfd71431 es un checkpoint de un modelo de lenguaje quimico de tipo encoder-decoder basado en la arquitectura t5gemma, publicado por bisectgroup bajo el marco de trabajo NovoMolGen. Con 12.489.216 parametros totales, esta disenado para la generacion de moleculas representadas como cadenas SMILES, empleando una tokenizacion atomwise (token a nivel de atomo) en lugar de una tokenizacion subword convencional.

El modelo se ha entrenado bajo maximal-update parameterization (muP) con una anchura base de referencia d_base = 384, lo que implica que este checkpoint, con d_model = 256, requiere aplicar un multiplicador de lectura de logits de 384/256 = 1.5 para obtener una temperatura efectiva correcta. La model card advierte explicitamente de que la carga mediante las clases estandar de transformers (AutoModelForCausalLM o AutoModelForSeq2SeqLM) sin aplicar dicho multiplicador produce logits con una temperatura incorrecta.

Su relevancia radica en que ejemplifica el uso de modelos de lenguaje pequenos y especializados (12 millones de parametros) para tareas de diseno molecular generativo, con licencia Apache 2.0 y compatibilidad con la libreria transformers. Al tratarse de un checkpoint de investigacion con 0 descargas y 0 likes en el momento de la consulta, debe considerarse un modelo experimental mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder basado en transformer) |
| Parametros totales | 12.489.216 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico: SMILES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una variante de tipo encoder-decoder de la familia T5 adaptada a los bloques de Gemma. Se trata de un checkpoint de 12,49 millones de parametros con anchura de modelo d_model = 256, entrenado bajo maximal-update parameterization (muP) con anchura base d_base = 384. La tarea de entrenamiento es text2text-generation aplicada a cadenas SMILES con tokenizacion atomwise, es decir, cada atomo de la molecula se representa como un token independiente en la secuencia de entrada y salida.

La innovacion tecnica mas destacable documentada es el esquema de escalado de lectura de muP: los logits en bruto se multiplican por el factor 384/d_model (en este checkpoint, 1.5) para mantener una temperatura efectiva consistente entre anchuras de modelo distintas. La model card indica que debe cargarse mediante la funcion `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP, y que no debe muestrearse directamente con las clases estandar de transformers sin dicho multiplicador. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en formato SMILES a partir de texto o de otras representaciones moleculares (tarea text2text).
- Tokenizacion atomwise: representacion a nivel de atomo, adecuada para tareas de quimica computacional.
- Generacion condicionada (seq2seq), apta para tareas de transformacion molecula-a-molecula.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el dominio es quimico (SMILES).
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Generacion de moleculas candidatas en drug discovery: el modelo puede producir cadenas SMILES validas a partir de especificaciones textuales, sirviendo como generador rapido en pipelines de cribado virtual donde se necesitan miles de candidatos por iteracion.
- Transformacion molecula-a-molecula (scaffold hopping, optimizacion de leads): al ser un modelo seq2seq, puede condicionarse con una molecula de entrada y generar variantes modificadas, util en campanas de optimizacion de propiedades.
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas con SMILES atomwise permite ampliar datasets de entrenamiento de modelos QSAR o de prediccion ADMET.
- Prototipado rapido en investigacion academica: con 12,49 millones de parametros, el modelo se puede entrenar y evaluar en una unica GPU consumer, lo que lo hace adecuado para experimentos de ablacion sobre tokenizacion atomwise frente a tokenizacion subword.
- Generacion condicionada en entornos con restricciones de computo: su tamano reducido permite desplegarlo en CPU o en GPU de gama baja para tareas de generacion por lotes donde no se requiere un modelo de gran escala.
- Base para fine-tuning especifico de dominio: al estar bajo licencia Apache 2.0 y en formato safetensors compatible con transformers, puede ajustarse con datasets propietarios de quimica sin restricciones de licencia comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision fp32 (12,49 millones de parametros equivalen a aproximadamente 50 MB de pesos en fp32 y unos 25 MB en fp16/bf16). En la practica, el consumo dominado por el runtime de PyTorch y el tokenizador es de unos cientos de MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no se requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (incluso integradas) y en CPU.
- Opciones de despliegue: transformers (carga mediante `load_novomolgen` segun la model card); no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_t5gemma_12m_smiles_atomwise_cfd71431 | 12,49 M | no disponible | Generacion molecular SMILES (text2text) | Apache 2.0 | Hugging Face (0 descargas) |
| Alternativas de generacion molecular SMILES | no disponible | no disponible | Generacion molecular | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada; la comparativa con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- Riesgo de generar SMILES invalidos o quimicamente inestables: no se documenta ningun mecanismo de validacion quimica en la model card.
- El uso incorrecto del multiplicador muP (logit_mult = 1.5 para d_model = 256) produce logits con temperatura efectiva incorrecta; la model card advierte explicitamente de no muestrear con las clases estandar de transformers sin aplicar el hook de escalado.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado sobre un dataset no especificado, los sesgos de dicho dataset son desconocidos.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que limita su uso en moleculas de gran tamano o en tareas de contexto largo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un checkpoint de investigacion sin validacion externa conocida.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de documentacion sobre el dataset de entrenamiento impide evaluar su idoneidad en produccion.
- No se documentan capacidades multilingues ni de otro tipo; el modelo esta restringido al dominio quimico SMILES.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_12m_smiles_atomwise_cfd71431
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
