# bisectgroup/NovoMolGen_qwen3_5m_smiles_gpe_bb6a075b

## Resumen

NovoMolGen es un modelo de lenguaje quimico preentrenado orientado a la generacion de moleculas representadas como cadenas SMILES. Lo desarrolla el grupo bisectgroup y se distribuye como checkpoint de la familia Qwen3 bajo licencia Apache 2.0. El modelo resuelve el problema de generar estructuras moleculares validas y plausibles mediante un modelo autorregresivo de texto especializado en el dominio quimico.

El checkpoint tiene 4.922.304 parametros totales (aproximadamente 5 millones), con una anchura de modelo `d_model = 192`, y un tamano de repositorio de 0,3 GB. Se entrenó bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que implica que la lectura de logits debe escalarse por un factor `logit_mult = 384 / 192 = 2` para obtener una temperatura efectiva correcta.

Su relevancia radica en que ejemplifica el uso de modelos de lenguaje pequenos y especializados para generacion molecular, con un mecanismo de escalado muP que permite transferir hiperparametros entre anchuras de modelo. Es un checkpoint de investigacion con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (familia Qwen3) |
| Parametros totales | 4.922.304 (aproximadamente 5M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico, cadenas SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer autorregresivo de tipo decoder-only, con `d_model = 192`. Se entrenó bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, una tecnica que permite transferir hiperparametros de optimizacion entre modelos de distinta anchura. Como consecuencia, la lectura de logits debe multiplicarse por `logit_mult = 384 / d_model = 2` en este checkpoint; de lo contrario, la temperatura efectiva durante el muestreo sera incorrecta.

La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El modelo esta especializado en generacion de moleculas en formato SMILES, con la etiqueta `gpe` en el nombre del checkpoint (posiblemente relacionada con un esquema de generacion o preentrenamiento especifico, aunque no se documenta). La carga debe realizarse mediante la funcion `load_novomolgen`, que instala automaticamente el hook de escalado muP; no se recomienda muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador.

## Capacidades

- Generacion de texto especializado en cadenas SMILES para representar moleculas.
- Generacion autorregresiva de estructuras moleculares validas y plausibles.
- Modelo de dominio quimico, no orientado a conversacion general.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el dominio es SMILES, no lenguaje natural).
- Capacidades especiales: escalado muP de logits para temperatura efectiva correcta; requiere carga via `load_novomolgen`.

## Casos de uso

- Generacion de librerias moleculares virtuales: el modelo puede muestrear cadenas SMILES para construir conjuntos de moleculas candidatas en pipelines de cribado virtual, aprovechando su especializacion en el dominio quimico.
- Filtrado y priorizacion en descubrimiento de farmacos: se puede usar como generador previo a un filtro de propiedades (Lipinski, toxicidad) para reducir el espacio de busqueda antes de simulaciones costosas.
- Aumento de datos en quimioinformatica: generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades.
- Exploracion de espacio quimico en investigacion: muestrear variantes estructurales alrededor de scaffolds conocidos para estudiar relaciones estructura-actividad.
- Integracion en pipelines de generacion condicionada: al ser un modelo autorregresivo, puede condicionarse con prefijos SMILES para generar derivados o analogos.
- Prototipado de modelos muP: sirve como caso de estudio para validar el escalado de logits en modelos de distinta anchura dentro de la familia NovoMolGen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (aproximadamente 20 MB de pesos en fp32 para 5M parametros, mas overhead de activaciones y contexto).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (con `load_novomolgen`), text-generation-inference (el tag `text-generation-inference` y `endpoints_compatible` estan presentes), potencialmente llama.cpp/Ollama si se convierte a GGUF (no confirmado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el checkpoint pertenece a la familia Qwen3 (arquitectura transformer decoder-only) con 5M parametros, una escala muy inferior a los modelos Qwen3 publicados por Alibaba (que van desde cientos de millones a decenas de miles de millones de parametros), por lo que no es directamente comparable en capacidad general.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen qwen3 5M | 4.922.304 | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de generar SMILES invalidos o moleculas quimicamente inestables; se recomienda validacion con herramientas de quimioinformatica (RDKit) antes de usar las salidas.
- Requiere aplicar el multiplicador muP (`logit_mult = 2`) al leer logits; omitirlo produce una temperatura efectiva incorrecta y degrada la calidad del muestreo.
- No se documentan sesgos conocidos ni composicion del dataset de entrenamiento.
- Limitaciones de contexto e idioma: no disponibles; el modelo esta especializado en SMILES, no en lenguaje natural.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el modelo es un checkpoint de investigacion sin validacion en produccion.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso o validacion por la comunidad.
- No se especifica la longitud de contexto soportada, lo que limita el diseno de generaciones largas o condicionadas con prefijos extensos.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_gpe_bb6a075b
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
