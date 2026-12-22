# bisectgroup/NovoMolGen_t5gemma_300m_smiles_atomwise_4ae877ea

## Resumen

NovoMolGen_t5gemma_300m_smiles_atomwise_4ae877ea es un checkpoint de un modelo de lenguaje quimico preentrenado por bisectgroup, construido sobre la arquitectura t5gemma (una variante encoder-decoder derivada de Gemma) con aproximadamente 302 millones de parametros. El modelo esta especializado en generacion molecular: trabaja con representaciones SMILES y un tokenizador "atomwise", es decir, orientado a atomos, para tareas de generacion de texto a texto (text2text-generation) en el dominio de la quimica computacional.

Su relevancia radica en que aplica parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`, una tecnica que permite transferir hiperparametros de forma controlada al escalar la anchura del modelo. En este checkpoint, con `d_model = 1024`, el multiplicador de readout muP es `logit_mult = 384 / 1024 = 0.375`, un detalle critico para la inferencia correcta: muestrear directamente con las clases estandar de `AutoModelForSeq2SeqLM` sin aplicar ese multiplicador produce logits con temperatura efectiva incorrecta.

El modelo se distribuye bajo licencia Apache 2.0 en formato safetensors y es compatible con la libreria transformers, con el tag `endpoints_compatible`. Su uso principal es la generacion y exploracion de moleculas representadas como cadenas SMILES, un caso de aplicacion tipico en descubrimiento de farmacos y diseno molecular asistido por IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder tipo T5/Gemma) con parametrizacion muP |
| Parametros totales | 302.452.736 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el dominio es SMILES, no lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una variante encoder-decoder derivada de Gemma, adaptada aqui a generacion de texto a texto con un vocabulario orientado a atomos (tokenizador "atomwise") para representaciones SMILES. La anchura del modelo es `d_model = 1024`, lo que da lugar a los aproximadamente 302 millones de parametros reportados en los metadatos del Hub.

El entrenamiento se realiza bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, de modo que los logits se escalan como `logits = raw_logits * (384.0 / d_model)`. Para este checkpoint, `logit_mult = 0.375`. La model card advierte explicitamente que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar dicho multiplicador, y recomienda cargar el modelo mediante `load_novomolgen`, que instala automaticamente el hook de escalado de readout muP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en formato SMILES mediante generacion de texto a texto.
- Tokenizacion atomwise, orientada a la estructura atomica de las moleculas.
- Soporte de parametrizacion muP con escalado de logits en la lectura (`logit_mult = 0.375` para `d_model = 1024`).
- Compatible con la libreria transformers y con el tag `endpoints_compatible` del Hub.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues en lenguaje natural: no disponibles (el modelo opera sobre representaciones SMILES).

## Casos de uso

- Generacion de librerias de moleculas candidatas: el modelo puede muestrear cadenas SMILES validas a partir de prompts para construir colecciones de candidatos que despues se filtran con docking o simulacion molecular.
- Diseno molecular asistido por IA en descubrimiento de farmacos: se usa como generador de estructuras que luego se evaluacion con predictores de actividad, ADMET o toxicidad en un pipeline de screening virtual.
- Exploracion de espacio quimico: dado un fragmento o esqueleto SMILES, el modelo puede generar variantes estructurales para estudiar analogos y relaciones estructura-actividad.
- Aumento de datos en quimica computacional: generacion de moleculas sinteticas para ampliar datasets de entrenamiento de modelos predictivos cuando hay escasez de compuestos etiquetados.
- Prototipado de pipelines de generacion de moleculas: al ser un checkpoint de 302 millones de parametros y licencia Apache 2.0, es adecuado para experimentar con tokenizacion atomwise y parametrizacion muP en entornos de investigacion.
- Integracion en servicios de generacion molecular: al ser compatible con transformers y endpoints, puede desplegarse como servicio de texto a texto para generar SMILES bajo demanda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 302 millones de parametros en precision completa (fp32) se situaria en torno a 1,2 GB solo de pesos, y en fp16/bf16 alrededor de 0,6 GB, mas el overhead de activaciones y KV cache (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor; por tamano, el modelo es ejecutable en GPUs consumer modernas.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 8 GB o mas de VRAM (estimacion orientativa).
- Opciones de despliegue: la model card indica carga mediante `load_novomolgen` (utilidad del propio repositorio `src/utils/runtime.py`) sobre `torch.device("cuda")`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de informacion sobre modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo se basa en t5gemma con 302 millones de parametros y licencia Apache 2.0, pero no se han facilitado metricas que permitan una comparacion rigurosa con alternativas de generacion molecular.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_300m_smiles_atomwise_4ae877ea | 302.452.736 | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Critico: no muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP de readout (`logit_mult = 384 / 1024 = 0.375`); de lo contrario, la temperatura efectiva de los logits sera incorrecta.
- La carga recomendada es mediante `load_novomolgen`, que instala el hook de escalado; usar otras rutas de carga requiere implementar manualmente el escalado.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no documentado; en generacion molecular, el riesgo se traduce en SMILES sintacticamente invalidos o quimicamente implausibles, que deben validarse con herramientas como RDKit.
- Limitaciones de contexto o idioma: no disponibles; el modelo opera sobre SMILES y no sobre lenguaje natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar los terminos completos de la licencia.
- Caveat para produccion: el repositorio ocupa 18,1 GB, muy superior al tamano de los pesos (302 millones de parametros), lo que sugiere la presencia de artefactos adicionales (posiblemente multiples checkpoints o ficheros auxiliares) que deben revisarse antes de desplegar.
- El modelo tiene muy pocas descargas (7) y ningun like en el momento de la consulta, lo que indica un uso limitado y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_300m_smiles_atomwise_4ae877ea
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
