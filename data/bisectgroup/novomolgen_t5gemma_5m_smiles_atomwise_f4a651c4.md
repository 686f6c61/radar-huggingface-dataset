# bisectgroup/NovoMolGen_t5gemma_5m_smiles_atomwise_f4a651c4

## Resumen

NovoMolGen_t5gemma_5m_smiles_atomwise_f4a651c4 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup y construido sobre la arquitectura t5gemma (un modelo encoder-decoder de tipo T5 basado en Gemma). El modelo esta orientado a la generacion de moleculas representadas como cadenas SMILES, lo que lo convierte en una herramienta de text2text-generation aplicada a quimica computacional y diseno de farmacos.

Con 4.855.040 parametros totales (aproximadamente 4,86 millones), se trata de un modelo muy compacto, pensado para entrenamiento e investigacion bajo parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`. El checkpoint concreto tiene `d_model = 160`, lo que implica un factor de escala de logits de `logit_mult = 384 / 160 = 2.4`.

Su relevancia actual radica en que ejemplifica el uso de modelos de lenguaje pequenos y especializados en dominios cientificos, entrenados con tecnicas de escalado de hiperparametros (muP) que permiten transferir configuraciones entre anchuras de modelo. La licencia es Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines de descubrimiento de farmacos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder tipo T5 basado en Gemma) |
| Parametros totales | 4.855.040 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (dominio: SMILES / quimica) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura t5gemma, una variante encoder-decoder de tipo T5 construida sobre componentes de Gemma. Esta disenado para tareas de text2text-generation, en este caso la generacion de cadenas SMILES que representan moleculas. El checkpoint pertenece a la familia NovoMolGen y se entrena bajo parametrizacion muP con anchura base `d_base = 384`; el checkpoint concreto tiene `d_model = 160`.

Un detalle tecnico critico es el escalado de lectura muP: los logits deben multiplicarse por `384 / d_model` (aqui `2.4`) para mantener la temperatura efectiva correcta. El autor advierte explicitamente de no muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar este multiplicador, y recomienda cargar el modelo mediante `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en formato SMILES a partir de texto (text2text-generation).
- Modelado de lenguaje quimico especializado en representaciones atomwise de moleculas.
- Entrenamiento bajo parametrizacion muP, lo que facilita el escalado de hiperparametros entre anchuras de modelo.
- Compatible con la libreria transformers y con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento (thinking).
- Capacidades multilingues: no disponibles (el dominio es quimico, no linguistico general).

## Casos de uso

- Generacion de moleculas candidatas en pipelines de descubrimiento de farmacos: el modelo produce cadenas SMILES validas que pueden filtrarse posteriormente con herramientas de quimioinformatica (RDKit) para evaluar propiedades drug-like.
- Aumento de datos para entrenamiento de modelos predictivos de propiedades moleculares: al generar moleculas sinteticas en SMILES se pueden ampliar datasets escasos de compuestos etiquetados.
- Exploracion de espacio quimico en investigacion academica: con solo ~4,86 millones de parametros, el modelo puede ejecutarse en hardware modesto para experimentar con generacion condicionada de moleculas.
- Prototipado rapido de modelos de lenguaje quimico: sirve como baseline ligero para comparar arquitecturas t5gemma frente a otros enfoques en tareas de generacion molecular.
- Integracion en servicios de generacion de moleculas via endpoints compatibles con transformers: su tamano reducido permite desplegarlo en contenedores pequenos con baja latencia.
- Estudio de tecnicas muP aplicadas a dominios cientificos: el checkpoint permite reproducir y analizar el efecto del escalado de lectura `logit_mult = 384 / d_model` en modelos de anchura reducida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~4,86 millones de parametros, los pesos en fp32 ocupan aproximadamente 19,4 MB (4.855.040 x 4 bytes); en fp16/bf16 unos 9,7 MB. La VRAM total dependera del contexto y del batch, pero es del orden de cientos de MB como maximo.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien puede ejecutarse en CPU sin problemas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: transformers (libreria nativa), con la advertencia de cargar via `load_novomolgen` para aplicar el escalado muP. No se documentan soportes especificos para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el modelo se apoya en la familia t5gemma y en el ecosistema NovoMolGen, pero no se han publicado comparativas cuantitativas con alternativas de generacion molecular en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion: como modelo generativo de cadenas SMILES, puede producir moleculas quimicamente invalidas o no sintetizables; es imprescindible validar con herramientas de quimioinformatica.
- Advertencia critica de uso: no muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP `logit_mult = 384 / d_model = 2.4`; de lo contrario, la temperatura efectiva de los logits sera incorrecta. Cargar siempre via `load_novomolgen`.
- Sesgos conocidos: no disponibles; el modelo esta especializado en un dominio estrecho (SMILES) y no debe usarse como modelo de lenguaje general.
- Limitaciones de contexto o idioma: no se documenta la longitud de contexto ni el soporte multilingue; el dominio es quimico.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y avisos correspondientes.
- Caveat para produccion: el checkpoint tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en 2026; conviene verificar su mantenimiento y la disponibilidad del codigo de carga `src.utils.runtime` antes de integrarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_5m_smiles_atomwise_f4a651c4
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
