# bisectgroup/NovoMolGen_t5gemma_5m_smiles_atomwise_4cc202ad

## Resumen

NovoMolGen_t5gemma_5m_smiles_atomwise_4cc202ad es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup y construido sobre la arquitectura t5gemma (encoder-decoder tipo T5 con inicializacion tipo Gemma). Con 4.855.040 parametros y una anchura de modelo (d_model) de 160, el modelo esta orientado a la generacion de moleculas representadas en notacion SMILES, lo que lo convierte en una herramienta especifica para tareas de diseno molecular y quimica computacional.

El checkpoint se entrena bajo parametrizacion de actualizacion maxima (muP) con anchura base d_base = 384, lo que implica que la escala de los logits debe corregirse mediante un multiplicador de lectura (logit_mult = 384 / 160 = 2.4) antes de muestrear. Este detalle es critico para la inferencia correcta y diferencia a este modelo de un uso directo con las clases estandar de transformers.

Su relevancia actual radica en que demuestra un enfoque de modelos quimicos pequenos y eficientes (menos de 5 millones de parametros) entrenados con muP, lo que permite transferir hiperparametros entre anchuras y facilita el escalado controlado en dominios cientificos especializados. La licencia Apache 2.0 y el formato safetensors lo hacen directamente utilizable en pipelines de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer) |
| Parametros totales | 4.855.040 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, entrada/salida en SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales relevantes: d_model = 160, d_base = 384 (muP), logit_mult = 2.4, tamano del repositorio 0.3 GB.

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una variante encoder-decoder derivada de la familia T5 con inicializacion y componentes inspirados en Gemma. La tarea declarada es text2text-generation aplicada a generacion molecular, con la etiqueta "smiles_atomwise" que sugiere un procesamiento a nivel de atomo sobre cadenas SMILES. El checkpoint tiene 4.855.040 parametros y una anchura d_model de 160.

El entrenamiento se realiza bajo parametrizacion de actualizacion maxima (muP) con anchura base d_base = 384. En muP, los logits en la salida deben multiplicarse por el factor 384 / d_model para mantener una temperatura efectiva consistente entre anchuras. Para este checkpoint, ese factor es 2.4. La model card indica explicitamente que no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar este multiplicador de lectura, y que debe cargarse mediante la funcion load_novomolgen, que instala el hook de escalado automaticamente. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de moleculas en notacion SMILES como tarea principal (text2text-generation).
- Procesamiento atomwise de cadenas SMILES segun la etiqueta del checkpoint.
- Modelo de dominio quimico, no un modelo de proposito general.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el dominio es quimico y la representacion es SMILES.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Generacion de candidatos moleculares en cribado virtual: el modelo puede producir cadenas SMILES validas a partir de una entrada textual, sirviendo como generador de moleculas candidatas para evaluacion posterior con herramientas de quimica computacional (RDKit, docking).
- Aumento de datos para modelos quimicos: al ser un modelo pequeno (4,86 M de parametros), puede ejecutarse en CPU o GPU modesta para generar grandes volumenes de SMILES sinteticos que amplien datasets de entrenamiento de modelos mayores.
- Filtrado y completado de fragmentos moleculares: el formato encoder-decoder permite condicionar la generacion a una descripcion o fragmento de entrada y obtener moleculas completas, util en tareas de diseno basado en fragmentos.
- Prototipado rapido de modelos muP en dominio cientifico: por su tamano reducido y su configuracion muP documentada, sirve como banco de pruebas para validar hiperparametros de escalado antes de entrenar variantes mayores.
- Integracion en pipelines de investigacion quimica: el checkpoint en safetensors y la licencia Apache 2.0 permiten incorporarlo a flujos de experimentacion sin restricciones de uso comercial.
- Generacion de moleculas en entornos con recursos limitados: con menos de 5 millones de parametros, es viable su despliegue en portatiles o entornos edge para experimentos de generacion molecular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (4,86 M de parametros, ~19 MB en fp32); el repositorio ocupa 0,3 GB, por lo que la huella real es muy reducida.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien es viable en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU (incluso integradas) y en CPU.
- Opciones de despliegue: transformers con la funcion load_novomolgen del repositorio del autor (obligatoria para aplicar el escalado muP); no se documentan soportes para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_t5gemma_5m_smiles_atomwise_4cc202ad | 4.855.040 | no disponible | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso incorrecto de la escala muP: muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar logit_mult = 2.4 produce una temperatura efectiva incorrecta. Es obligatorio cargar con load_novomolgen.
- Modelo de dominio muy especifico (quimica, SMILES): no es adecuado para tareas generales de lenguaje.
- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas sintacticamente invalidas o moleculas quimicamente implausibles; se recomienda validacion con herramientas como RDKit.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar los terminos completos.
- Caveat de produccion: el codigo de carga (src.utils.runtime, load_novomolgen) pertenece al repositorio del autor y no forma parte del paquete transformers estandar; su disponibilidad y mantenimiento deben verificarse antes de integrarlo en produccion.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_5m_smiles_atomwise_4cc202ad
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
