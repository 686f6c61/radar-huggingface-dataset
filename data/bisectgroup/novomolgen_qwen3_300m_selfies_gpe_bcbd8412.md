# bisectgroup/NovoMolGen_qwen3_300m_selfies_gpe_bcbd8412

## Resumen

NovoMolGen es un modelo de lenguaje químico preentrenado de la familia `qwen3`, desarrollado por bisectgroup y publicado en Hugging Face bajo licencia Apache 2.0. Está especializado en generación de moléculas mediante el formato SELFIES (representación lineal y robusta de estructuras químicas), y su nombre de checkpoint indica un ajuste con GPE (probablemente *goal-directed policy exploration* o similar) tras el preentrenamiento. El modelo emplea una arquitectura transformer tipo Qwen3 con 304.109.824 parámetros totales y una dimensión de modelo (`d_model`) de 1024.

La característica técnica más relevante es que el entrenamiento se realizó bajo parametrización muP (maximal-update parameterization) con ancho base `d_base = 384`, lo que obliga a aplicar un multiplicador de lectura (`logit_mult = 384 / 1024 = 0.375`) para muestrear correctamente. No se debe usar directamente con `AutoModelForCausalLM` sin ese ajuste, ya que la temperatura efectiva de los logits sería incorrecta. El modelo se publica como checkpoint de transformers en formato safetensors, orientado a pipelines de generación de texto químico.

Es relevante ahora porque demuestra la aplicación de técnicas de scaling muP a modelos de dominio científico (química molecular) y porque el ecosistema de modelos Qwen3 pequeños (300M) permite ejecutar generación molecular en hardware modesto, algo útil para cribado virtual y diseño de fármacos asistido por IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM), entrenado con muP (`d_base = 384`, `d_model = 1024`) |
| Parametros totales | 304.109.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible (modelo de dominio quimico; genera SELFIES, no lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 de tipo decoder-only causal, con 304M de parametros y `d_model = 1024`. Se entreno bajo maximal-update parameterization (muP) con ancho base `d_base = 384`, una tecnica que permite transferir hiperparametros optimos entre anchos de modelo. Como consecuencia, la capa de salida debe escalarse con `logit_mult = 384 / d_model = 0.375`; el autor proporciona la funcion `load_novomolgen` que instala un hook de escalado en la lectura de logits.

El checkpoint se denomina `selfies_gpe_bcbd8412`, lo que sugiere un preentrenamiento sobre cadenas SELFIES (representacion de moleculas como texto) seguido de una fase de ajuste GPE (no se detalla en la model card si es RL, DPO o busqueda guiada). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF/DPO. La unica innovacion tecnica documentada explicitamente es el escalado muP del readout.

## Capacidades

- Generacion de texto en formato SELFIES para representar moleculas validas.
- Generacion molecular condicionada (segun el sufijo `gpe` del checkpoint, orientada a objetivos).
- Modelado de lenguaje causal sobre secuencias quimicas.
- Compatible con `text-generation-inference` y `endpoints_compatible` segun los tags del Hub.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles (el dominio es SELFIES, no lenguaje natural).

## Casos de uso

- Cribado virtual de moleculas: generar candidatos en SELFIES a partir de un prompt quimico y filtrar por propiedades calculadas (peso molecular, logP, QED) antes de sintesis o simulacion.
- Diseno de moleculas guiado por objetivos: usar el checkpoint `gpe` para muestrear estructuras sesgadas hacia una propiedad diana, integrándolo en un bucle de optimizacion con un oraculo.
- Aumento de datos para modelos predictivos: generar moleculas sinteticas validas para ampliar datasets de entrenamiento de modelos de propiedad o toxicidad.
- Exploracion de espacio quimico en investigacion: muestrear regiones del espacio SELFIES no cubiertas por bases de datos existentes (ChEMBL, ZINC) para priorizar experimentos.
- Integracion en pipelines de descubrimiento de farmacos: servir el modelo via TGI o endpoints compatibles y encadenarlo con filtros ADMET.
- Educacion y prototipado: ejecutar generacion molecular en una GPU consumer gracias a sus 304M de parametros, util para demos y validacion de conceptos.
- Generacion de librerias combinatorias: producir lotes de moleculas relacionadas estructuralmente para estudios de relacion estructura-actividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,6-0,8 GB para los pesos (304M parametros), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 0,3-0,4 GB; en 4 bits, aproximadamente 0,2 GB (cuantizaciones no publicadas oficialmente).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien A100/H100 para despliegues por lotes.
- Cabe holgadamente en GPU consumer, incluso en GPUs integradas con suficiente memoria.
- Opciones de despliegue: transformers con `load_novomolgen` (obligatorio por el escalado muP), text-generation-inference (segun tags), endpoints compatibles del Hub. No se documenta soporte nativo en llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen qwen3 300M (este) | 304M | no disponible | Generacion molecular SELFIES | Apache 2.0 | Hugging Face |
| Modelos Qwen3 base de ~300M | ~300M | no disponible | Lenguaje general | Apache 2.0 | Hugging Face |
| Modelos de generacion molecular tipo ChemGPT / MolGPT | no disponible | no disponible | Quimica | variable | Hugging Face / papers |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- El uso incorrecto sin el multiplicador muP (`logit_mult = 0.375`) produce logits con temperatura efectiva erronea y muestras de baja calidad; es obligatorio cargar con `load_novomolgen`.
- Riesgo de generar SELFIES invalidos o moleculas quimicamente inestables; se recomienda validacion con RDKit antes de cualquier uso downstream.
- No se documentan sesgos, composicion del dataset ni cobertura quimica; el modelo puede estar sesgado hacia el espacio quimico de su corpus de entrenamiento.
- No hay informacion sobre longitud de contexto, idiomas ni capacidades fuera de SELFIES.
- Licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales ni garantias de idoneidad para uso farmaceutico real.
- El checkpoint tiene muy pocas descargas (11) y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validacion independiente.
- El tamano del repositorio (18,2 GB) es desproporcionado respecto a los 304M de parametros, lo que sugiere artefactos adicionales (optimizador, checkpoints intermedios) que deben revisarse antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_300m_selfies_gpe_bcbd8412
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
