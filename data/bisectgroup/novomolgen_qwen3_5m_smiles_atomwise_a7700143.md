# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_a7700143

## Resumen

NovoMolGen es un modelo de lenguaje quimico de tipo decoder-only basado en la arquitectura Qwen3, desarrollado por bisectgroup para la generacion de moleculas representadas en formato SMILES. Con 4.755.840 parametros totales, es un modelo de escala muy reducida disenado especificamente para tareas de quimica computacional (molecular generation), no para proposito general. El checkpoint concreto es `NovoMolGen_qwen3_5m_smiles_atomwise_a7700143`, entrenado con representacion atomwise de SMILES.

Su relevancia tecnica radica en que se entrena bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que permite transferir hiperparametros entre anchuras de red. El checkpoint tiene `d_model = 192`, por lo que requiere un multiplicador de readout `logit_mult = 384 / 192 = 2` sobre los logits. Este detalle es critico: muestrear directamente con `AutoModelForCausalLM` sin aplicar el factor muP produce temperaturas efectivas incorrectas. El autor proporciona la funcion `load_novomolgen` para instalar automaticamente el hook de escalado.

El modelo se distribuye bajo licencia Apache 2.0, en formato safetensors, con un tamano de repositorio de 0,3 GB. Es compatible con text-generation-inference y endpoints. No se dispone de informacion sobre idiomas soportados ni de resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basado en Qwen3 (según tags del repo) |
| Parametros totales | 4.755.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Anchura del modelo (`d_model`) | 192 |
| Anchura base muP (`d_base`) | 384 |
| Multiplicador de readout muP | 2 (`384 / 192`) |
| Tamano del repositorio | 0,3 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en configuracion decoder-only, con `d_model = 192` y 4.755.840 parametros totales. Se entrena bajo maximal-update parameterization (muP), una tecnica de reparametrizacion que estandariza la escala de inicializacion y actualizacion por capa, permitiendo transferir hiperparametros (tasa de aprendizaje, inicializacion, escalado de readout) entre modelos de distinta anchura. En concreto, los logits deben escalarse por `384 / d_model`; para este checkpoint, `d_model = 192`, el factor es 2.

El entrenamiento se orienta a generacion de moleculas en notacion SMILES con representacion atomwise. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en el dominio de quimica, especificamente cadenas SMILES que representan moleculas.
- Generacion de moleculas con representacion atomwise (tokenizacion a nivel de atomo).
- Compatible con el pipeline `text-generation` de transformers y con text-generation-inference.
- Compatible con endpoints.
- No se documentan capacidades de razonamiento general, codigo, matematicas, vision, audio ni tool calling.
- No se documenta soporte multilingue (los idiomas figuran como no disponibles).
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Generacion de librerias de moleculas candidatas: el modelo autocompleta cadenas SMILES a partir de un prefijo o prompt quimico, util para generar conjuntos amplios de estructuras candidatas antes de filtrarlas por propiedades fisicoquimicas.
- Filtrado y enriquecimiento de datasets quimicos: dada una semilla de SMILES, el modelo puede producir variantes estructurales para aumentar la cobertura de un dataset de entrenamiento o de cribado virtual.
- Prototipado rapido en pipelines de descubrimiento de farmacos: al ser un modelo de 4,7 M de parametros, puede ejecutarse en CPU o en GPUs consumer pequenas, lo que permite iterar sobre prompts y tokenizaciones sin infraestructura dedicada.
- Experimentacion academica con muP: el checkpoint sirve como caso de estudio para validar tecnicas de transferencia de hiperparametros entre anchuras de red en dominios cientificos.
- Generacion condicionada por prefijo estructural: en combinacion con un prompt que fije un fragmento molecular, el modelo puede completar el resto de la estructura, util en tareas de scaffold hopping o decoracion de nucleos.
- Validacion de pipelines de tokenizacion atomwise: el modelo permite comprobar que la tokenizacion a nivel de atomo y el escalado muP se implementan correctamente antes de escalar a checkpoints mayores.
- Generacion de datos sinteticos para preentrenamiento de modelos quimicos mayores: las moleculas generadas pueden servir como datos aumentados en fases previas de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precision completa (4,7 M de parametros en fp32 ocupan aproximadamente 19 MB; en fp16, unos 9,5 MB), mas el overhead de activaciones y cache KV, que depende de la longitud de contexto (no disponible).
- GPU recomendadas: cualquier GPU moderna; el modelo cabe holgadamente en GPUs consumer como RTX 3060, RTX 4060, RTX 4090, asi como en A100 o H100.
- Cabe en CPU: si, con latencia mayor pero funcional para inferencia de un modelo de este tamano.
- Opciones de despliegue: transformers (con `load_novomolgen` para aplicar el escalado muP), text-generation-inference (segun tags), endpoints. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NovoMolGen qwen3 5m smiles atomwise (este) | 4.755.840 | no disponible | Apache 2.0 | Hugging Face (bisectgroup) | muP con `d_base = 384`, `logit_mult = 2`, tokenizacion atomwise |
| Otros checkpoints NovoMolGen de bisectgroup | no disponible | no disponible | Apache 2.0 (segun tags del repo) | Hugging Face | El autor indica que todos los modelos NovoMolGen se entrenan con muP; no se dispone de tabla comparativa detallada |
| Modelos quimicos SMILES de proposito general | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de comparativas cuantitativas con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Escalado muP obligatorio: muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar `logit_mult = 384 / d_model` produce logits con temperatura efectiva incorrecta. Para este checkpoint, el factor es 2. Debe cargarse mediante `load_novomolgen` o aplicar manualmente el escalado.
- Dominio restringido: el modelo esta entrenado para generacion de moleculas en SMILES atomwise; no es un modelo de proposito general y su uso fuera del dominio quimico no esta documentado.
- Riesgo de alucinacion: como todo modelo generativo de lenguaje, puede producir cadenas SMILES sintacticamente invalidas o quimicamente inestables; se recomienda validacion con RDKit u otra herramienta antes de usar las moleculas generadas.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados figuran como no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; conviene revisar los terminos completos antes de uso en produccion.
- Caveat de produccion: el modelo tiene 4,7 M de parametros y 7 descargas en el Hub; no se documenta validacion en produccion ni resultados de benchmarks, por lo que debe tratarse como un checkpoint experimental o de investigacion.
- Dependencia de codigo externo: la carga recomendada usa `src.utils.runtime.download_revision` y `load_novomolgen`, funciones que no forman parte de transformers y deben obtenerse del repositorio del autor.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_a7700143
- Repositorio del autor (bisectgroup): no disponible en la informacion proporcionada
- Paper: no disponible en la informacion proporcionada
- Blog o demo: no disponible en la informacion proporcionada
