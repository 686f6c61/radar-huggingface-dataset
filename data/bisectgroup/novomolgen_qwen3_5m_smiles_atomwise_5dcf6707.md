# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_5dcf6707

## Resumen

NovoMolGen_qwen3_5m_smiles_atomwise_5dcf6707 es un checkpoint de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generacion de texto especializado en generacion molecular, entrenado sobre representaciones SMILES con tokenizacion atomwise (un token por atomo) y arquitectura basada en Qwen3. Con 4.755.840 parametros totales y una dimension de modelo (d_model) de 192, es un modelo pequeno disenado para tareas de quimica computacional como la generacion de moleculas validas.

El aspecto mas relevante tecnicamente es que el modelo se entrena bajo parametrizacion muP (maximal-update parameterization) con anchura base d_base = 384. Esto implica que la escala de los logits debe corregirse con un multiplicador de lectura (logit_mult = 384 / 192 = 2) cuando se usa en anchuras distintas a la base. El autor advierte explicitamente de que no debe muestrearse directamente con AutoModelForCausalLM sin aplicar dicho multiplicador, ya que la temperatura efectiva resultaria incorrecta. El modelo esta pensado para cargarse mediante la funcion load_novomolgen del repositorio del proyecto, que instala automaticamente el hook de escalado de lectura muP.

Su relevancia radica en ser un ejemplo de modelo de dominio especifico (quimica) de muy bajo coste computacional, con soporte para text-generation-inference y endpoints compatibles, lo que facilita su despliegue en entornos de generacion molecular a escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3) |
| Parametros totales | 4.755.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, no multilingue general) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension del modelo (d_model) | 192 |
| Anchura base muP (d_base) | 384 |
| Multiplicador de lectura muP | 2 (384 / 192) |
| Tamano del repositorio | 0.3 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de la familia Qwen3 con 4.755.840 parametros y una dimension de modelo de 192. El entrenamiento se realiza bajo parametrizacion muP (maximal-update parameterization) con anchura base de 384, una tecnica que permite transferir hiperparametros optimos entre distintos tamanos de modelo y que en este caso exige aplicar un multiplicador de lectura de 2 sobre los logits en tiempo de inferencia. La tokenizacion es atomwise sobre cadenas SMILES, es decir, cada atomo se representa con un token, lo que condiciona la longitud de las secuencias generadas.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificacion especulativa o atencion lineal. El autor indica que el modelo es un checkpoint preentrenado de NovoMolGen, y recomienda cargarlo a traves de load_novomolgen para garantizar la aplicacion correcta del escalado muP.

## Capacidades

- Generacion de texto especializada en generacion molecular mediante cadenas SMILES con tokenizacion atomwise.
- Generacion de moleculas quimicamente validas dentro del dominio de entrenamiento.
- Compatible con text-generation-inference y endpoints compatibles.
- No se documentan capacidades de razonamiento general, codigo, matematicas, vision ni audio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta soporte multilingue general; el dominio es la notacion SMILES.
- No se documenta modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo produce cadenas SMILES que pueden filtrarse con herramientas de quimioinformatica (RDKit) para validar valencia, aromaticidad y propiedades fisicoquimicas antes de pasar a fases de docking o sintesis.
- Aumento de datos para modelos de quimica: generar moleculas sinteticas adicionales para ampliar datasets de entrenamiento de modelos predictivos de propiedades, siempre que se aplique el multiplicador muP correcto para controlar la temperatura de muestreo.
- Exploracion de espacios quimicos: muestrear multiples moleculas con distintas temperaturas efectivas (ajustando el logit_mult) para estudiar la diversidad del espacio generado.
- Integracion en pipelines de generacion molecular a bajo coste: con 4.755.840 parametros y 0.3 GB de repositorio, el modelo puede ejecutarse en CPU o GPU de gama baja para tareas de generacion masiva sin grandes requisitos de infraestructura.
- Prototipado de modelos de dominio en investigacion: servir como punto de partida o baseline para experimentos de parametrizacion muP aplicada a lenguajes quimicos.
- Servicio de generacion via TGI: al ser compatible con text-generation-inference y endpoints compatibles, puede desplegarse como endpoint HTTP para generar SMILES bajo demanda en aplicaciones de quimica computacional.
- Validacion de tokenizacion atomwise: usar el modelo para estudiar como la representacion atomo a atomo afecta a la validez y diversidad de las moleculas generadas frente a tokenizaciones basadas en subcadenas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 4.755.840 parametros en safetensors (aproximadamente 19 MB en fp32 o 9.5 MB en fp16), la huella de pesos es minima. La VRAM total dependera de la longitud de contexto y del batch, pero en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es mas que suficiente; tambien puede ejecutarse en CPU para inferencia de baja latencia.
- Cabe en GPU consumer: si, con amplio margen, en cualquier GPU con al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: transformers con load_novomolgen (metodo recomendado por el autor), text-generation-inference, endpoints compatibles. No se documenta soporte explicito de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks ni de modelos comparables de la misma categoria (generacion molecular con tokenizacion atomwise y parametrizacion muP). Los modelos de generacion molecular basados en transformers (como ChemGPT o MolGPT) existen en el ecosistema, pero no se han aportado datos comparativos en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_5m_smiles_atomwise_5dcf6707 | 4.755.840 | no disponible | Apache 2.0 | Hugging Face (16 descargas) |
| Alternativas de generacion molecular | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo critico de uso incorrecto: si se carga directamente con AutoModelForCausalLM sin aplicar el multiplicador de lectura muP (logit_mult = 2 para d_model = 192), la temperatura efectiva de muestreo sera incorrecta y la calidad de las moleculas generadas se degradara. El autor recomienda usar load_novomolgen.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo de dominio quimico, su comportamiento esta limitado al espacio quimico representado en los datos de entrenamiento.
- Riesgo de alucinacion: como modelo generativo de texto, puede producir cadenas SMILES sintacticamente invalidas o quimicamente implausibles; se recomienda validacion con RDKit u otras herramientas antes de cualquier uso en produccion.
- Limitaciones de contexto o idioma: no se documenta la longitud de contexto; el dominio es la notacion SMILES, no el lenguaje natural multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y conservacion de avisos; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: el modelo tiene 16 descargas y 0 likes, lo que sugiere un uso muy limitado y poca validacion por parte de la comunidad; el repositorio depende de codigo externo (src.utils.runtime) para la carga correcta, lo que anade una dependencia no incluida en el propio repositorio.
- Fecha de creacion del checkpoint: 2026-12-22, segun los metadatos del Hub.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_5dcf6707
- Repositorio del proyecto NovoMolGen: no disponible en la informacion proporcionada
- Paper: no disponible en la informacion proporcionada
- Blog o demo: no disponible en la informacion proporcionada
