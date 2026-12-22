# bisectgroup/NovoMolGen_qwen3_71m_smiles_atomwise_2676a5b0

## Resumen

NovoMolGen es un modelo de lenguaje quimico preentrenado por bisectgroup, construido sobre la arquitectura Qwen3 y especializado en generacion de moleculas representadas como cadenas SMILES. El checkpoint concreto, `NovoMolGen_qwen3_71m_smiles_atomwise_2676a5b0`, tiene 70.202.240 parametros y una dimension de modelo (`d_model`) de 512, y se distribuye en formato safetensors bajo licencia Apache 2.0.

El modelo resuelve la tarea de generacion y modelado de moleculas validas mediante un enfoque de lenguaje natural sobre notacion SMILES, con una variante de tokenizacion "atomwise" que trata los atomos como unidades discretas. Su relevancia tecnica radica en que fue entrenado bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que exige aplicar un multiplicador de logits (`logit_mult = 384 / 512 = 0.75`) en la lectura para obtener una temperatura efectiva correcta.

El checkpoint esta pensado para ser cargado mediante la utilidad `load_novomolgen` del repositorio del autor, que instala automaticamente el hook de escalado muP. Es un modelo de investigacion con un uso muy limitado en el Hub (1 descarga, 0 likes) y sin datos publicados de benchmarks ni de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basado en Qwen3 |
| Parametros totales | 70.202.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: SMILES quimico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales: `d_model = 512`, `d_base = 384` (muP), `logit_mult = 0.75`, tamano del repo 4.2 GB, libreria `transformers`, pipeline `text-generation`.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 (transformer decoder-only) adaptada a generacion de texto sobre notacion SMILES. El entrenamiento se realizo bajo maximal-update parameterization (muP), una tecnica que permite transferir hiperparametros de una anchura base (`d_base = 384`) a otras anchuras de modelo. En este checkpoint, con `d_model = 512`, la lectura de logits debe escalarse por `384 / 512 = 0.75`; de lo contrario, la temperatura efectiva del muestreo sera incorrecta.

La variante "atomwise" sugiere una tokenizacion orientada a atomos en lugar de a caracteres o subcadenas SMILES, aunque la model card no detalla la composicion del dataset, el numero de tokens de entrenamiento ni si se aplico RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal. La unica innovacion tecnica destacable documentada es el escalado muP del readout.

## Capacidades

- Generacion de texto en el dominio de notacion SMILES para moleculas.
- Modelado de secuencias quimicas con tokenizacion atomwise.
- Generacion autoregresiva condicionada por prefijo (pipeline `text-generation`).
- Compatible con `transformers` y con text-generation-inference / endpoints compatibles.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento.
- Capacidades multilingues: no disponibles (el dominio es SMILES, no lenguaje natural).

## Casos de uso

- Generacion de moleculas candidatas: muestrear SMILES validos condicionados por un prefijo para explorar espacio quimico en fases tempranas de descubrimiento de farmacos.
- Filtrado y priorizacion de librerias: usar el modelo como estimador de probabilidad sobre SMILES para puntuar y ordenar compuestos generados por otros metodos.
- Data augmentation quimica: generar variantes de SMILES validos a partir de moleculas semilla para ampliar datasets de entrenamiento de modelos predictivos de propiedades.
- Exploracion de analogos: completar prefijos SMILES para producir analogos estructurales de un compuesto de referencia en estudios de relacion estructura-actividad.
- Investigacion en modelos de lenguaje quimico: servir como checkpoint base para experimentos de muP, tokenizacion atomwise o ajuste fino en tareas de quimica computacional.
- Integracion en pipelines de generacion de texto: al ser compatible con `text-generation-inference` y endpoints, puede desplegarse como servicio de generacion de SMILES en un flujo automatizado de cribado virtual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 70,2 M de parametros, en fp32 serian aproximadamente 0,28 GB de pesos; en fp16/bf16 unos 0,14 GB; en int8 unos 0,07 GB. El tamano del repo (4,2 GB) sugiere que incluye otros artefactos ademas de los pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090); tambien A100/H100, aunque son sobredimensionadas para este tamano.
- Cabe en GPU consumer y en CPU; el cuello de botella sera la latencia, no la memoria.
- Opciones de despliegue: `transformers` con `load_novomolgen` (obligatorio para el escalado muP), text-generation-inference y endpoints compatibles. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia de categoria, otros modelos de lenguaje quimico sobre SMILES (por ejemplo, ChemGPT o MolGen) operan en rangos de decenas a cientos de millones de parametros, pero no se aportan cifras verificables para comparar parametros, contexto, rendimiento ni licencia.

## Limitaciones y advertencias

- **Escalado muP obligatorio**: no se debe muestrear con `AutoModelForCausalLM` en crudo; sin aplicar `logit_mult = 0.75` la temperatura efectiva es incorrecta. Cargar siempre con `load_novomolgen`.
- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas sintacticamente invalidas o moleculas quimicamente inestables; es necesario validar con un parser/validador SMILES (por ejemplo, RDKit) antes de usar las salidas.
- Sesgos: no documentados, pero el modelo refleja la distribucion del dataset de entrenamiento, no especificado.
- Limitaciones de contexto e idioma: la longitud de contexto no esta disponible; el dominio es SMILES, no lenguaje natural multilingue.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; revisar los terminos completos.
- Caveat de produccion: es un checkpoint de investigacion con 1 descarga y 0 likes, sin benchmarks publicados; no se recomienda su uso en produccion sin evaluacion propia.
- La dependencia de utilidades del repositorio del autor (`src.utils.runtime`) implica acoplamiento a su codigo para la carga correcta.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_71m_smiles_atomwise_2676a5b0
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
