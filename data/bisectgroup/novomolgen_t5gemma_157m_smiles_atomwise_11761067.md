# bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_11761067

## Resumen

NovoMolGen_t5gemma_157m_smiles_atomwise_11761067 es un checkpoint de un modelo de lenguaje quimico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo encoder-decoder basado en la arquitectura T5Gemma (una adaptacion de Gemma 2 a la familia T5) con 156.052.992 parametros (aproximadamente 157 millones) y una dimension de modelo (`d_model`) de 768. Su proposito es la generacion de moleculas representadas como cadenas SMILES, entrenado con una estrategia atomwise sobre el dataset identificado con el numero 11761067.

El modelo emplea parametrizacion de actualizacion maxima (muP, maximal-update parameterization) con anchura base `d_base = 384`, lo que implica que la lectura de logits debe escalarse por un factor `logit_mult = 384 / d_model = 0.5` para este checkpoint. Esta es una advertencia critica del autor: la inferencia directa con las clases estandar de Transformers (`AutoModelForCausalLM` o `AutoModelForSeq2SeqLM`) produce logits con una temperatura efectiva incorrecta si no se aplica dicho multiplicador.

Su relevancia actual radica en el nicho de generacion molecular asistida por IA, donde modelos especializados de tamano contenido (157M) pueden desplegarse en hardware modesto y fine-tunearse para tareas de diseno de farmacos, cribado virtual o generacion condicionada de compuestos, con licencia Apache 2.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma (encoder-decoder transformer derivado de Gemma 2) |
| Parametros totales | 156.052.992 (156M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico, representaciones SMILES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura T5Gemma, una adaptacion encoder-decoder de los bloques de Gemma 2 a la formulacion T5, con `d_model = 768` y 156M de parametros totales. Se entrenó bajo parametrizacion muP con anchura base `d_base = 384`, lo que permite transferir hiperparametros entre distintos anchos de modelo. La salida de logits debe multiplicarse por `logit_mult = 384 / d_model = 0.5` para obtener la temperatura efectiva correcta; el autor proporciona la funcion `load_novomolgen` que instala automaticamente el hook de escalado de lectura muP.

El checkpoint corresponde a una variante "atomwise" entrenada sobre el dataset identificado como 11761067, orientada a la generacion de moleculas en notacion SMILES. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card no documenta innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de moleculas en notacion SMILES a partir de texto o contexto quimico.
- Modelo text2text (encoder-decoder), adecuado para tareas de traduccion entre representaciones o generacion condicionada.
- Especializacion en dominio quimico (chemistry, molecular-generation) segun las etiquetas del Hub.
- Entrenamiento atomwise, orientado a la generacion token a token de atomos en la cadena SMILES.
- Compatible con el ecosistema `transformers` y con endpoints del Hub (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Generacion de moleculas candidatas para cribado virtual: el modelo produce cadenas SMILES que pueden pasarse a un pipeline de validacion quimica (RDKit) para filtrar validez y propiedades drug-like antes de simulaciones de docking.
- Diseno de farmacos asistido por IA en fase temprana: al ser un modelo de 157M con licencia Apache 2.0, puede fine-tunearse sobre conjuntos propietarios de compuestos para generar analogos de una familia quimica concreta.
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas validas para ampliar datasets de entrenamiento de modelos de QSAR o prediccion de toxicidad.
- Traduccion entre representaciones quimicas: al ser encoder-decoder text2text, puede adaptarse para convertir entre SMILES, InChI u otras notaciones mediante fine-tuning supervisado.
- Generacion condicionada por prompt: usar el encoder para condicionar la generacion a descriptores textuales (por ejemplo, "molecula con grupo carboxilo y anillo aromatico") y obtener SMILES candidatos.
- Experimentacion academica en modelos de lenguaje quimico: checkpoint ligero para reproducir experimentos de muP, comparar estrategias de tokenizacion atomwise frente a tokenwise o estudiar el efecto del escalado de logits en generacion molecular.
- Prototipado en entornos con recursos limitados: 157M de parametros permiten inferencia en GPU consumer, lo que facilita demos interactivas de generacion molecular sin infraestructura de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,3-0,5 GB para los pesos (156M parametros x 2 bytes), mas overhead de activaciones y KV cache; en la practica, menos de 2 GB en la mayoria de configuraciones.
- VRAM estimada en cuantizacion 8 bits: alrededor de 0,2 GB de pesos; en 4 bits, aproximadamente 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100, H100 funcionan sin problema. Tambien es viable en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (incluso integradas con suficiente memoria compartida).
- Opciones de despliegue: `transformers` con la funcion `load_novomolgen` del repositorio del autor (obligatoria para aplicar el escalado muP); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El tag `endpoints_compatible` sugiere compatibilidad con Inference Endpoints del Hub, pero la advertencia sobre muP puede requerir validacion adicional.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_t5gemma_157m (este) | 156M | no disponible | Generacion molecular (SMILES) | Apache 2.0 | Hugging Face |
| Modelos de generacion molecular comparables | no disponible | no disponible | Quimica | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada; no se han identificado alternativas concretas con datos verificables de parametros, contexto o rendimiento para esta comparativa.

## Limitaciones y advertencias

- Escalado muP obligatorio: no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar `logit_mult = 384 / d_model = 0.5`; de lo contrario, la temperatura efectiva de los logits sera incorrecta y la calidad de la generacion se degradara.
- Dependencia del codigo del autor: la carga correcta requiere `load_novomolgen` y utilidades del repositorio `src.utils.runtime`, lo que anade una dependencia externa al flujo estandar de Transformers.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre un dataset quimico concreto (11761067), el modelo puede sobrerrepresentar el espacio quimico de dicho dataset y generar moleculas poco diversas o con sesgo hacia los scaffolds dominantes.
- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas sintacticamente invalidas o moleculas quimicamente inestables; se recomienda validacion con RDKit u otras herramientas antes de cualquier uso.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el modelo esta orientado a notacion SMILES y no se garantiza soporte multilingue en lenguaje natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, con obligacion de incluir aviso de licencia y atribucion; no hay restricciones adicionales documentadas.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la ficha, lo que sugiere poca validacion comunitaria; el tamano del repositorio (5,0 GB) es desproporcionado frente a los 156M de parametros, probablemente por artefactos de entrenamiento incluidos, lo que conviene revisar antes de descargar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_157m_smiles_atomwise_11761067
- Repositorio del autor / organizacion: https://huggingface.co/bisectgroup
- No se han encontrado otros enlaces (papers, blogs, repositorios de codigo o demos) en la informacion proporcionada.
