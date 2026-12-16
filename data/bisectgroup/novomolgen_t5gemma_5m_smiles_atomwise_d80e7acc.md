# bisectgroup/NovoMolGen_t5gemma_5m_smiles_atomwise_d80e7acc

## Resumen

NovoMolGen_t5gemma_5m_smiles_atomwise_d80e7acc es un checkpoint de lenguaje quimico basado en la arquitectura t5gemma (encoder-decoder derivada de Gemma 2 con adaptacion T5) desarrollado por bisectgroup dentro del proyecto NovoMolGen. El modelo esta especializado en generacion de moleculas representadas como cadenas SMILES y se presenta como un checkpoint preentrenado de aproximadamente 4,85 millones de parametros, lo que lo situa en la categoria de modelos ultraligeros para quimica computacional.

Su relevancia radica en dos aspectos tecnicos: por un lado, emplea parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`, lo que permite escalar hiperparametros de forma consistente entre distintos tamanos de modelo; por otro lado, su ligereza permite ejecutarlo en hardware muy modesto (incluso CPU) para tareas de generacion y filtrado de moleculas a gran escala. El checkpoint se publica bajo licencia Apache-2.0 y sigue el formato estandar de Hugging Face (safetensors + transformers).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer derivada de Gemma 2) |
| Parametros totales | 4.855.040 (~4,85 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de dominio quimico, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Anchura del modelo (d_model) | 160 |
| Multiplicador de logits muP | 384 / 160 = 2,4 |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una adaptacion encoder-decoder de los bloques de Gemma 2 con normalizacion RMSNorm y atencion multi-cabeza estandar, reentrenada bajo el esquema de parametrizacion muP. En concreto, este checkpoint tiene `d_model = 160` y fue entrenado con anchura base `d_base = 384`, por lo que la capa de salida debe escalarse con un multiplicador de `384 / 160 = 2,4` sobre los logits crudos para mantener la temperatura efectiva correcta.

El entrenamiento se ha realizado sobre representaciones SMILES de moleculas con un esquema de tokenizacion atomwise (tokenizacion por atomos), segun indica el sufijo `smiles_atomwise` del identificador. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF, DPO u otras tecnicas de alineacion. La innovacion tecnica destacable es el uso de muP, que permite transferir hiperparametros entre modelos de distinta anchura dentro de la familia NovoMolGen.

## Capacidades

- Generacion de moleculas en formato SMILES a partir de prompts o condiciones de entrada.
- Tokenizacion atomwise, orientada a preservar la estructura atomica de las moleculas durante la generacion.
- Modelo text2text-generation: acepta texto (SMILES o descripciones) y produce texto (SMILES generados).
- Compatible con la libreria transformers de Hugging Face.
- Soporte de parametrizacion muP con escalado de logits para inferencia consistente entre anchuras.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.
- No se documentan capacidades multilingues: es un modelo de dominio especifico (quimica).

## Casos de uso

- Generacion de moleculas candidatas en drug discovery: el modelo puede muestrear SMILES validos como punto de partida para cribado virtual, aprovechando su ligereza para generar miles de candidatos en poco tiempo.
- Filtrado y priorizacion de bibliotecas quimicas: al ser un modelo de ~4,85 M de parametros, puede ejecutarse en CPU o GPU de gama baja para puntuar o completar moleculas dentro de pipelines de alto rendimiento (HTS).
- Aumento de datos para modelos de quimica: generacion de moleculas sinteticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (ADMET, solubilidad, toxicidad).
- Optimizacion de moleculas guiada por prompt: uso de la entrada text2text para condicionar la generacion hacia familias quimicas concretas (por ejemplo, scaffolds especificos) y explorar el espacio quimico cercano.
- Integracion en pipelines de CI/CD de quimica computacional: al cargarse via `load_novomolgen` con el hook de escalado muP, puede incorporarse en tests de regresion de generacion molecular y validacion de SMILES.
- Prototipado e investigacion academica: modelo pequeno y de licencia permisiva (Apache-2.0) adecuado para experimentos de investigacion sobre tokenizacion atomwise y parametrizacion muP en modelos quimicos.
- Educacion y demos interactivas: su reducido tamano permite desplegarlo en entornos con recursos limitados (notebooks, contenedores ligeros) para demostrar generacion molecular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (fp32) para ~4,85 M de parametros; menos de 0,5 GB en fp16/bf16.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (via `load_novomolgen` con el hook muP), endpoints compatibles segun tags del Hub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_5m (este) | ~4,85 M | no disponible | Apache-2.0 | Hugging Face |
| Otros modelos quimicos de la familia NovoMolGen | no disponible | no disponible | Apache-2.0 (segun repo) | Hugging Face |
| Modelos generalistas tipo T5/Gemma base | orden de 10^8-10^9 | variable | variable | Hugging Face |

No se dispone de datos de rendimiento ni de comparativas publicadas frente a alternativas especificas de generacion molecular (por ejemplo, modelos basados en GPT para SMILES o modelos de grafos). La comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- **Escalado muP obligatorio**: no se debe muestrear directamente con `AutoModelForCausalLM` / `AutoModelForSeq2SeqLM` sin aplicar el multiplicador `logit_mult = 384 / d_model = 2,4`. Hacerlo produce una temperatura efectiva incorrecta y muestras degeneradas. Es imprescindible cargar via `load_novomolgen`.
- Sesgos conocidos: no documentados, pero al entrenarse sobre datasets de moleculas puede heredar sesgos hacia espacios quimicos sobrerrepresentados (moleculas organicas pequenas, scaffolds comunes).
- Riesgo de alucinacion: como todo modelo generativo, puede producir SMILES sintacticamente invalidos o quimicamente inestables; se recomienda validacion con RDKit u otra herramienta antes de uso en produccion.
- Limitaciones de contexto o idioma: no se documenta longitud de contexto; es un modelo de dominio quimico, no linguistico, por lo que no debe usarse para tareas de lenguaje natural general.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantias; revisar obligaciones de redistribucion.
- Caveats para produccion: checkpoint con 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un modelo experimental o de investigacion; no hay benchmarks publicados que respalden su calidad.
- El codigo de carga (`src.utils.runtime`) no forma parte del repo de Hugging Face segun la informacion disponible; es necesario obtenerlo del repositorio del proyecto NovoMolGen.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_5m_smiles_atomwise_d80e7acc
- Repositorio del proyecto NovoMolGen: no disponible en la informacion proporcionada
- Paper: no disponible
- Demo: no disponible
