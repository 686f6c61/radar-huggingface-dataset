# bisectgroup/NovoMolGen_t5gemma_5m_smiles_atomwise_5476ae6f

## Resumen

NovoMolGen_t5gemma_5m_smiles_atomwise_5476ae6f es un checkpoint de un modelo de lenguaje quimico de tipo t5gemma (encoder-decoder) desarrollado por bisectgroup dentro del proyecto NovoMolGen, orientado a la generacion de moleculas en formato SMILES mediante una tokenizacion atomwise. El modelo cuenta con 4.855.040 parametros y una anchura de modelo (d_model) de 160, y se distribuye bajo licencia Apache 2.0 en formato safetensors compatible con la libreria transformers.

Su relevancia radica en que implementa una parametrizacion muP (maximal-update parameterization) con anchura base d_base = 384, lo que exige aplicar un factor de escala en la lectura de logits (logit_mult = 384 / 160 = 2.4) para que la temperatura efectiva del muestreo sea correcta. El modelo esta pensado como punto de partida preentrenado (pretrained) para tareas de generacion molecular, no como un asistente conversacional general.

No se dispone de informacion sobre el pipeline, los idiomas soportados ni los datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer) |
| Parametros totales | 4.855.040 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 0.3 GB) |

Datos adicionales: d_model = 160; anchura base muP d_base = 384; factor de lectura muP logit_mult = 2.4; libreria transformers; pipeline no disponible.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura t5gemma, es decir, un transformer encoder-decoder de la familia T5 adaptado al backbone Gemma, con 4.855.040 parametros y una dimension de modelo de 160. La tokenizacion empleada es atomwise sobre cadenas SMILES, segun indica el nombre del checkpoint (smiles_atomwise), lo que implica que la unidad de tokenizacion son los atomos y no subpalabras genericas.

El entrenamiento se realiza bajo parametrizacion muP (maximal-update parameterization) con anchura base d_base = 384. Esto implica que los logits deben escalarse por el factor 384 / d_model (en este caso 2.4) antes del muestreo; de lo contrario, la temperatura efectiva del muestreo sera incorrecta. La model card advierte explicitamente de que no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador de lectura muP, y recomienda cargar el modelo mediante load_novomolgen, que instala el hook de escalado automaticamente. No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de moleculas en formato SMILES mediante tokenizacion atomwise.
- Modelo preentrenado (pretrained), orientado a tareas de generacion molecular y no a conversacion general.
- Compatible con la libreria transformers y con la etiqueta endpoints_compatible del Hub.
- Integracion con el ecosistema NovoMolGen a traves de load_novomolgen, que aplica el escalado muP de lectura.
- No consta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles (los idiomas no estan declarados en los metadatos).

## Casos de uso

- Generacion de moleculas candidatas en quimica computacional: el modelo puede muestrear cadenas SMILES validas como punto de partida para cribado virtual, aprovechando su tokenizacion atomwise para construir moleculas atomo a atomo.
- Filtrado y enriquecimiento de librerias quimicas: dado un prompt o prefijo SMILES, el modelo completa estructuras para ampliar librerias existentes antes de pasar por filtros de propiedades (Lipinski, solubilidad, etc.).
- Fine-tuning especifico de dominio: al ser un checkpoint preentrenado de 4,85 M de parametros, es adecuado como base para ajuste fino en tareas como generacion condicionada a propiedades o diseno de moleculas con restricciones.
- Investigacion en parametrizacion muP: el checkpoint sirve como caso de estudio reproducible para validar el escalado de logits en anchuras distintas de d_base = 384 (aqui d_model = 160, factor 2.4).
- Prototipado en entornos con recursos limitados: con 4,85 M de parametros y un repo de 0,3 GB, permite experimentar en GPU de consumo o incluso en CPU para pruebas iniciales.
- Generacion de datos sinteticos para entrenamiento de modelos quimicos: el modelo puede producir conjuntos de SMILES para aumentar datasets de quimica en pipelines de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano (4,85 M de parametros, repo de 0,3 GB), es previsible que quepa en cualquier GPU de consumo, aunque no se aportan cifras oficiales.
- GPU recomendadas: no disponibles.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo, aunque no se confirma en la informacion.
- Opciones de despliegue: transformers con load_novomolgen (recomendado por la model card); otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (ni parametros, ni contexto, ni rendimiento de alternativas de generacion molecular). Se indica "no disponible".

## Limitaciones y advertencias

- El muestreo directo con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador muP (logit_mult = 2.4) produce logits con temperatura efectiva incorrecta; es obligatorio usar load_novomolgen o aplicar el escalado manualmente.
- Modelo preentrenado (pretrained): no esta ajustado para instrucciones ni para conversacion; su uso esperado es como base para fine-tuning o generacion condicionada.
- No se declaran idiomas soportados ni datos de entrenamiento, por lo que no se puede evaluar cobertura linguistica ni sesgos de datos.
- No hay benchmarks publicados que permitan estimar la calidad de las moleculas generadas (validez SMILES, novedad, sintetizabilidad, etc.).
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Alucinacion: no se documenta comportamiento especifico, pero al ser un modelo generativo de SMILES existe riesgo de producir cadenas quimicamente invalidas o no sintetizables; se recomienda validacion posterior.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_5m_smiles_atomwise_5476ae6f
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
