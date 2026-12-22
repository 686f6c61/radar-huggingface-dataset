# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_11e9b853

## Resumen

NovoMolGen es una familia de modelos de lenguaje químicos preentrenados por bisectgroup para la generación de moléculas, concretamente en representación SMILES. Este checkpoint concreto (`NovoMolGen_qwen3_5m_smiles_atomwise_11e9b853`) emplea una arquitectura Qwen3 con aproximadamente 4,76 millones de parámetros totales, lo que lo sitúa en la categoría de modelos muy pequeños, optimizados para tareas de dominio específico en química computacional.

El modelo está entrenado bajo maximal-update parameterization (muP) con ancho base `d_base = 384`, una decisión de diseño que permite transferir hiperparámetros entre distintos tamaños de la familia sin reajuste. Para este checkpoint en particular (`d_model = 192`), el multiplicador de readout es `logit_mult = 384 / 192 = 2`, un detalle crítico que debe aplicarse al muestrear para no distorsionar la temperatura efectiva de los logits.

Su relevancia radica en ser un ejemplo de modelo de dominio (química) extremadamente compacto, con licencia Apache 2.0 y compatible con transformers y text-generation-inference, lo que facilita su despliegue en entornos con recursos muy limitados o en pipelines de generación molecular masiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM) |
| Parametros totales | 4.755.840 (~4,76 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de dominio quimico, no linguistico general) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint sigue la arquitectura Qwen3 en configuracion de modelo causal de lenguaje, adaptada al dominio quimico mediante representacion SMILES. El entrenamiento se realiza bajo maximal-update parameterization (muP) con ancho base 384, lo que implica que las capas y escalados se ajustan segun el ancho del modelo. Para este checkpoint con `d_model = 192`, el readout de logits debe multiplicarse por `384 / 192 = 2` para preservar la temperatura efectiva.

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de ajuste. El identificador incluye la etiqueta `atomwise`, lo que sugiere un enfoque de tokenizacion o modelado a nivel de atomo en la representacion SMILES, aunque los detalles concretos no estan disponibles en la informacion proporcionada. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de cadenas SMILES correspondientes a moleculas quimicas.
- Modelado de lenguaje causal sobre representacion molecular (text-generation).
- Compatible con la libreria transformers y con text-generation-inference.
- Integracion con endpoints compatibles (tag `endpoints_compatible`).
- Sometido a escalado muP, lo que permite transferir hiperparametros entre tamanos de la familia NovoMolGen.
- No se documentan capacidades de tool calling, agentes, vision, audio, razonamiento multi-paso ni multilingue general.

## Casos de uso

- Generacion de moleculas candidatas en cribado virtual: el modelo puede muestrear SMILES validos para alimentar pipelines de docking o filtrado de propiedades, aprovechando su bajo coste computacional para generar grandes volumenes de candidatos.
- Aumento de datos en quimica computacional: al ser un modelo compacto (4,76 M parametros), puede ejecutarse en CPU o GPU consumer para generar variantes de moleculas que amplien datasets de entrenamiento de modelos predictivos de propiedades.
- Exploracion de espacio quimico en entornos con recursos limitados: su tamano permite desplegarlo en portatiles o contenedores pequenos, util para prototipado rapido en laboratorios con infraestructura reducida.
- Integracion en pipelines de text-generation-inference: al ser compatible con TGI y endpoints compatibles, puede servirse como microservicio junto a otros modelos en una plataforma de generacion.
- Filtrado y priorizacion de bibliotecas SMILES: el modelo puede puntuar o completar fragmentos de moleculas en tareas de diseno basado en fragmentos.
- Investigacion en parametrizaciones muP aplicadas a dominios cientificos: sirve como caso de estudio reproducible para transferencia de hiperparametros entre anchos en modelos de dominio quimico.
- Generacion condicionada por prefijos SMILES: util para completar esqueletos moleculares o explorar derivados de un compuesto base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (4,76 M parametros en fp32 ~19 MB de pesos; el repo ocupa 0,3 GB principalmente por ficheros auxiliares y tokenizer). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; tambien ejecutable en CPU sin problemas.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, GTX 1650, etc.) e incluso en CPU.
- Opciones de despliegue: transformers (via `load_novomolgen`), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se documenta soporte explicito para llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera throughput muy alto en GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_5m_smiles_atomwise (este) | 4,76 M | no disponible | Quimica (SMILES) | Apache 2.0 | Hugging Face |
| Modelos SMILES genericos tipo ChemGPT / MolGPT | no disponible | no disponible | Quimica (SMILES) | variable | Hugging Face / repos |
| Qwen3 base de similar tamano | no disponible | no disponible | Lenguaje general | Apache 2.0 (segun familia) | Hugging Face |

No se dispone de datos comparativos de rendimiento en benchmarks entre estos modelos en la informacion proporcionada. La comparativa se limita a categoria, licencia y disponibilidad.

## Limitaciones y advertencias

- **Escalado muP obligatorio**: muestrear directamente con `AutoModelForCausalLM` sin aplicar `logit_mult = 384 / d_model` produce temperaturas efectivas incorrectas. Debe cargarse via `load_novomolgen`.
- Riesgo de generar SMILES invalidos o quimicamente inverosimiles; no se documenta validacion quimica integrada.
- Sesgos conocidos: no documentados, pero al ser un modelo de dominio entrenado sobre un dataset no descrito, puede reflejar sesgos del corpus quimico subyacente.
- Limitaciones de contexto e idioma: no disponibles; el modelo no es linguistico general, por lo que no debe usarse para tareas de texto fuera de quimica.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar obligaciones de la licencia en produccion.
- Caveat de produccion: el checkpoint es muy pequeno (4,76 M parametros) y con solo 13 descargas y 0 likes en el Hub; no hay evidencia publica de validacion en produccion ni benchmarks.
- El identificador incluye `atomwise`, pero no se documenta el esquema de tokenizacion ni si requiere un tokenizer especifico distinto del estandar Qwen3.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_11e9b853
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
