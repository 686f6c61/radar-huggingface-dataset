# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_d6bffee1

## Resumen

NovoMolGen_qwen3_5m_smiles_atomwise_d6bffee1 es un modelo de lenguaje quimico preentrenado de tipo "chemical language model" desarrollado por bisectgroup, orientado a la generacion de moleculas representadas como cadenas SMILES. Se trata de un checkpoint pequeno (4.755.840 parametros totales) construido sobre una arquitectura Qwen3, lo que lo convierte en un modelo ligero apto para experimentacion en dominios de quimica computacional y drug discovery.

El modelo forma parte de la familia NovoMolGen y se entrena bajo maximal-update parameterization (muP) con anchura base `d_base = 384`. En este checkpoint concreto (`d_model = 192`), el multiplicador de readout muP es `logit_mult = 384 / 192 = 2`, un detalle critico que afecta a la temperatura efectiva de muestreo.

Su relevancia radica en ser un modelo de dominio especifico (generacion molecular atom-wise en SMILES) extremadamente compacto y con licencia Apache 2.0, lo que facilita su integracion en pipelines de generacion de moleculas, cribado virtual y experimentacion con decodificacion controlada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) con parametrizacion muP |
| Parametros totales | 4.755.840 (~5M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de dominio: SMILES / quimica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de tipo Qwen3 con `d_model = 192` y un total de 4.755.840 parametros. Se entrena bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que introduce un escalado de readout en los logits: `logits = raw_logits * (384.0 / d_model)`. Para este checkpoint (`d_model = 192`), el factor es `logit_mult = 2`.

La model card advierte explicitamente de que no debe muestrearse directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de readout muP, ya que en anchuras distintas de 384 los logits tendrian una temperatura efectiva incorrecta. El uso recomendado es cargar mediante `load_novomolgen`, que instala automaticamente el hook de escalado de readout muP.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF/DPO. La nomenclatura "smiles_atomwise" sugiere generacion token a token de cadenas SMILES a nivel de atomo, pero no se documenta el esquema exacto de tokenizacion.

## Capacidades

- Generacion de moleculas en representacion SMILES (generacion de texto de dominio quimico).
- Modelado de lenguaje autoregresivo sobre cadenas SMILES.
- Generacion atom-wise (segun la nomenclatura del checkpoint).
- Compatible con el ecosistema transformers y text-generation-inference / endpoints_compatible.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles (dominio especifico de notacion quimica).

## Casos de uso

- Generacion de moleculas candidatas para cribado virtual: el modelo genera cadenas SMILES que pueden filtrarse por propiedades fisicoquimicas y validarse con herramientas como RDKit antes de pasar a simulacion o sintesis.
- Aumento de datos en quimica computacional: al ser un modelo de ~5M de parametros, permite generar grandes volumenes de moleculas sinteticas para entrenar o aumentar datasets de modelos predictivos de propiedades.
- Experimentacion con decodificacion controlada: su tamano reducido y la parametrizacion muP lo hacen adecuado para estudiar efectos de temperatura y escalado de logits en generacion molecular.
- Prototipado rapido en pipelines de drug discovery: al ser ligero y con licencia Apache 2.0, puede desplegarse en entornos de investigacion con recursos limitados para generar y explorar espacios quimicos.
- Fine-tuning especifico de dominio: el checkpoint preentrenado sirve como base para ajuste fino en tareas concretas (generacion condicionada a propiedades, familias quimicas especificas) con coste computacional bajo.
- Integracion en servicios de generacion via text-generation-inference: al ser endpoints_compatible, puede exponerse como endpoint de generacion de texto para aplicaciones internas de quimica.
- Educacion y benchmarking de modelos quimicos pequenos: util como linea base para comparar arquitecturas y estrategias de tokenizacion en generacion molecular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~4,8M de parametros, la inferencia en precision completa (fp32) requiere aproximadamente 20 MB de pesos, mas overhead de activaciones y contexto; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) o incluso CPU; tambien A100/H100 para despliegues por lotes a gran escala.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (carga mediante `load_novomolgen`), text-generation-inference (endpoints_compatible). No se documenta soporte para llama.cpp, Ollama ni GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el modelo pertenece a la categoria de modelos quimicos pequenos basados en transformers para generacion SMILES, pero no se han encontrado comparativas publicadas en los materiales disponibles.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_5m_smiles_atomwise_d6bffee1 | ~4,8M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de generar SMILES invalidos o moleculas quimicamente inestables; se recomienda validacion con RDKit u otras herramientas antes de cualquier uso downstream.
- Uso incorrecto del escalado muP: muestrear con `AutoModelForCausalLM` sin aplicar `logit_mult = 2` produce logits con temperatura efectiva incorrecta. Es obligatorio cargar via `load_novomolgen`.
- Sesgos conocidos: no documentados, pero al ser un modelo entrenado sobre un dataset quimico concreto puede reflejar sesgos de la distribucion de moleculas de entrenamiento (familias quimicas sobrerrepresentadas).
- Limitaciones de idioma: el modelo esta orientado a notacion SMILES, no a lenguaje natural multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar obligaciones de la licencia antes de produccion.
- Caveat de produccion: el modelo es extremadamente pequeno (~5M parametros), por lo que su calidad de generacion sera limitada en comparacion con modelos quimicos de mayor escala; no se han publicado metricas que respalden su rendimiento en tareas concretas.
- La model card no documenta longitud de contexto, tokenizador ni esquema de entrenamiento, lo que limita la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_d6bffee1
