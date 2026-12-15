# bisectgroup/NovoMolGen_qwen3_0_5m_smiles_gpe_8e75ae66

## Resumen

NovoMolGen_qwen3_0_5m_smiles_gpe_8e75ae66 es un checkpoint de un modelo de lenguaje quimico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo de generacion de texto especializado en quimica y generacion molecular, entrenado sobre representaciones SMILES (lineas de texto que codifican estructuras moleculares). El modelo emplea la arquitectura Qwen3 como base y sigue la parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`.

El modelo es extremadamente pequeno: sus metadatos del Hub indican 528.512 parametros totales y una dimension de modelo (`d_model`) de 64, lo que lo situa en la categoria de modelos de juguete o de investigacion mas que en la de modelos de produccion. Su relevancia radica en el uso de muP y en la necesidad de aplicar un multiplicador de lectura (`logit_mult = 384 / d_model = 6`) para que la temperatura efectiva de muestreo sea correcta; cargarlo directamente con `AutoModelForCausalLM` produce logits con escala incorrecta.

La licencia es Apache 2.0 y el modelo se distribuye en formato safetensors con libreria transformers. No se dispone de informacion sobre idiomas soportados ni sobre datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM) con parametrizacion muP |
| Parametros totales | 528.512 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion estandar de transformers aplicable) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension del modelo (d_model) | 64 |
| Anchura base muP (d_base) | 384 |
| Multiplicador de logits muP | 6 (384 / 64) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal de tipo Qwen3 con una dimension de modelo muy reducida (`d_model = 64`), lo que explica su bajo numero de parametros (528.512). La innovacion tecnica destacable es el entrenamiento bajo maximal-update parameterization (muP) con anchura base `d_base = 384`: los logits en bruto deben multiplicarse por `384.0 / d_model` para obtener logits con la escala correcta. Para este checkpoint, el multiplicador es 6.

El autor advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura muP, ya que la temperatura efectiva seria incorrecta en anchuras distintas de 384. La carga debe realizarse mediante `load_novomolgen`, que instala el hook de escalado de lectura muP automaticamente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto especializada en quimica y representaciones moleculares SMILES.
- Generacion molecular: produccion de cadenas SMILES que codifican estructuras quimicas.
- Modelado de lenguaje causal (text-generation) con la arquitectura Qwen3.
- Compatible con text-generation-inference y endpoints compatibles segun los tags del Hub.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear secuencias SMILES validas como punto de partida para cribado virtual, aunque su tamano reducido limita la calidad quimica de las propuestas.
- Aumento de datos quimicos sinteticos: generar SMILES adicionales para ampliar datasets de entrenamiento de modelos de propiedad molecular o de prediccion de actividad.
- Investigacion sobre parametrizacion muP en modelos de dominio especifico: el checkpoint sirve como caso de estudio reproducible de como escala la temperatura efectiva con la anchura del modelo.
- Prototipado rapido de pipelines de generacion molecular: al ser un modelo de 528.512 parametros, permite iterar en CPU o GPU consumer con coste minimo antes de escalar a modelos mayores.
- Validacion de infraestructura de inferencia: util para probar integraciones con transformers, text-generation-inference y endpoints compatibles sin consumir recursos significativos.
- Educacion y demostraciones: ejemplo didactico de modelado de lenguaje quimico y de los detalles practicos de muP en la lectura de logits.
- Filtrado y priorizacion de espacios quimicos: combinado con filtros de validez SMILES y reglas de Lipinski, puede generar bibliotecas iniciales para experimentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (528.512 parametros), y aun menor en fp16 o cuantizacion de 8/4 bits.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna y en CPU.
- Opciones de despliegue: transformers (via `load_novomolgen` con el hook muP), text-generation-inference y endpoints compatibles segun los tags del Hub. No se indica soporte explicito de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Como referencia de categoria, los modelos de generacion molecular basados en lenguaje (por ejemplo, variantes de ChemGPT o MolGPT) suelen tener ordenes de magnitud mas parametros, pero no se aportan datos verificables en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_0_5m_smiles_gpe_8e75ae66 | 528.512 | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo es extremadamente pequeno (528.512 parametros, `d_model = 64`); su capacidad de generar moleculas quimicamente validas y diversas es previsiblemente muy limitada.
- Riesgo critico de uso incorrecto: muestrear con `AutoModelForCausalLM` sin aplicar el multiplicador muP (`logit_mult = 6`) produce logits con temperatura efectiva incorrecta. Es obligatorio cargar via `load_novomolgen`.
- No se dispone de informacion sobre sesgos, composicion del dataset de entrenamiento ni calidad de las moleculas generadas.
- No se dispone de informacion sobre longitud de contexto ni idiomas soportados.
- Riesgo de alucinacion: como modelo de lenguaje generativo, puede producir cadenas SMILES sintacticamente invalidas o quimicamente inverosimiles; se recomienda validacion con RDKit u herramientas equivalentes.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no se indican restricciones adicionales.
- Caveat para produccion: el modelo parece orientado a investigacion y prototipado; no se recomienda su uso en produccion sin evaluacion previa de calidad quimica.
- No se indica soporte explicito de llama.cpp, Ollama o vLLM; el despliegue recomendado es via transformers con `load_novomolgen`.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_smiles_gpe_8e75ae66
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
