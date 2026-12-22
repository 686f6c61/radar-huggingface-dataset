# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_b994a3ec

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico preentrenados orientados a la generacion de moleculas, desarrollada por bisectgroup. Este checkpoint concreto, `NovoMolGen_qwen3_5m_smiles_atomwise_b994a3ec`, emplea la arquitectura Qwen3 con aproximadamente 4,76 millones de parametros totales y esta especializado en la representacion SMILES con tokenizacion atomwise. El modelo se distribuye bajo licencia Apache 2.0 y en formato safetensors compatible con la libreria `transformers`.

Lo mas relevante tecnicamente es que todos los modelos NovoMolGen se entrenan bajo parametrizacion de actualizacion maxima (muP) con ancho base `d_base = 384`. Para este checkpoint, con `d_model = 192`, el multiplicador de logits es `384 / 192 = 2`. Esto implica que no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de lectura muP, ya que la temperatura efectiva de los logits seria incorrecta. El autor recomienda cargar siempre mediante `load_novomolgen`, que instala automaticamente el hook de escalado.

El modelo es relevante para quienes trabajan en generacion molecular asistida por IA, diseno de farmacos y quimica computacional con modelos de lenguaje de escala reducida que pueden ejecutarse en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (decoder-only, text-generation) |
| Parametros totales | 4.755.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico, SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint emplea la arquitectura Qwen3, un transformer decoder-only para generacion de texto, adaptado al dominio quimico mediante tokenizacion atomwise sobre cadenas SMILES. El modelo se entrena bajo maximal-update parameterization (muP) con ancho base `d_base = 384`; el checkpoint tiene `d_model = 192`, por lo que la lectura de logits requiere el factor `logit_mult = 384 / 192 = 2`. Esta parametrizacion permite transferir hiperparametros entre anchos de modelo sin reajuste.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El tag `novomolgen` y la referencia a `load_novomolgen` indican que forma parte de un framework propio del autor con utilidades de carga y runtime especificas.

## Capacidades

- Generacion de moleculas en formato SMILES con tokenizacion atomwise.
- Modelado de lenguaje quimico: prediccion de secuencias validas de atomos y enlaces.
- Generacion de texto autoregresiva (pipeline `text-generation`).
- Compatible con `text-generation-inference` y endpoints compatibles segun los tags del Hub.
- Capacidad de ejecucion en hardware de consumo gracias a su escala reducida (menos de 5 millones de parametros).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Generacion de moleculas candidatas en pipelines de descubrimiento temprano: el modelo puede muestrear cadenas SMILES validas como punto de partida para cribado virtual, aprovechando su escala reducida para generar grandes lotes en poco tiempo.
- Filtrado y priorizacion de espacios quimicos: integrado en scripts de quimica computacional para proponer estructuras antes de pasar por docking molecular o calculos DFT.
- Prototipado rapido en investigacion academica: al requerir poca VRAM, permite experimentar con generacion molecular en estaciones de trabajo con GPU consumer.
- Aumento de datos para entrenamiento de modelos predictivos: generar moleculas sinteticas para ampliar datasets de propiedades quimicas.
- Educacion y demostraciones de IA generativa aplicada a quimica: modelo ligero para ilustrar conceptos de modelado de lenguaje en dominios cientificos.
- Base para fine-tuning especifico: punto de partida para ajustar a familias quimicas concretas o propiedades objetivo (logP, solubilidad, etc.) con datasets propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (aproximadamente 19 MB solo de pesos, mas overhead de runtime y cache KV); en la practica, menos de 2 GB en cualquier configuracion.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es mas que suficiente; tambien funcional en CPU.
- Cabe holgadamente en GPU consumer y en entornos sin GPU dedicada.
- Opciones de despliegue: `transformers` (via `load_novomolgen` del framework del autor), `text-generation-inference` segun los tags del Hub. No se documenta soporte explicito de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_5m_smiles_atomwise_b994a3ec | 4,76 M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de generacion molecular (p. ej. MolGPT, ChemGPT) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- **Escalado muP obligatorio**: no muestrear directamente con `AutoModelForCausalLM` sin aplicar `logit_mult = 2`; de lo contrario, la temperatura efectiva de los logits es incorrecta y la calidad de generacion se degrada.
- **Dependencia del framework del autor**: la carga recomendada usa `load_novomolgen` desde `src.utils.runtime`, lo que implica una dependencia de codigo externo al ecosistema estandar de `transformers`.
- Riesgo de alucinacion: como modelo generativo de lenguaje, puede producir cadenas SMILES sintacticamente validas pero quimicamente invalidas o no sintetizables; se recomienda validacion con RDKit u otras herramientas.
- Sesgos conocidos: no documentados en la informacion disponible; dependen de la composicion del dataset de entrenamiento, no especificada.
- Limitaciones de idioma: el modelo esta orientado al dominio SMILES, no a lenguaje natural multilingue.
- No se documenta longitud de contexto maxima ni comportamiento fuera de distribucion.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; revisar obligaciones de la licencia en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_b994a3ec
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
