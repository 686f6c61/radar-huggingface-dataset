# GENTEL-Lab/EVA-21M

## Resumen

EVA-21M es un modelo fundacional generativo de tipo denso, decoder-only, especializado en secuencias de ARN (RNA). Lo desarrolla GENTEL-Lab y forma parte de la familia EVA, publicada en *Nature Machine Intelligence* (2026). Su proposito es servir como modelo de lenguaje de secuencias biologicas capaz de generar y disenar ARN funcional (desde ARNm hasta ARN no codificante) tratando las secuencias como texto sobre un alfabeto de nucleotidos.

Con 20.652.288 parametros reales (21M nominales), una ventana de contexto de 8.192 tokens y entrenamiento sobre el corpus OpenRNA-v1-114M (114 millones de secuencias de ARN de longitud completa), EVA-21M se posiciona como la variante ligera de la familia: pensada para prototipado rapido, pruebas en CPU/Colab y como base de fine-tuning. Los checkpoints mayores de la familia no se detallan en la informacion disponible.

Su relevancia actual radica en aplicar el paradigma de los modelos de lenguaje generativos al diseno de ARN con contexto largo, una tarea donde los modelos previos solian limitarse a contextos cortos o a tareas discriminativas. La licencia Apache-2.0 y el formato safetensors facilitan su adopcion tanto en investigacion como en pipelines comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only |
| Parametros totales | 20.652.288 (21M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de la model card; el dominio real es secuencias de ARN) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, conversion sin perdida desde el archivo fijado `EVA_21M`) |

## Arquitectura y entrenamiento

EVA-21M es un transformer denso decoder-only con 21M de parametros y ventana de contexto de 8.192 tokens. La model card indica que se entrena con dos objetivos combinados: modelado de lenguaje causal (CLM) y modelado de lenguaje generalizado (GLM), lo que permite tanto generacion autoregresiva de secuencias como tareas de infilling o reconstruccion condicionada. El vocabulario opera sobre el alfabeto de nucleotidos del ARN.

El corpus de entrenamiento es OpenRNA-v1-114M, un conjunto de 114 millones de secuencias de ARN de longitud completa publicado por el mismo laboratorio. La model card no detalla el numero total de tokens vistos, la composicion exacta del dataset (proporcion de ARNm, ARN no codificante, estructuras, etc.) ni si se aplicaron etapas de RLHF o DPO; esos datos deben consultarse en el paper. La innovacion principal declarada es el tratamiento generativo de ARN con contexto largo (8.192 tokens), que permite condicionar el diseno sobre regiones extensas de secuencia.

## Capacidades

- Generacion de secuencias de ARN: modelado autoregresivo sobre el alfabeto de nucleotidos.
- Modelado de lenguaje generalizado (GLM): soporte de tareas de infilling y reconstruccion condicionada, segun los objetivos declarados.
- Diseno de secuencias: generacion de candidatos de ARN con propiedades o contextos dados (sequence design).
- Contexto largo: ventana de 8.192 tokens, adecuada para secuencias de ARN de longitud considerable.
- Fine-tuning como base: tamano reducido que lo hace util como punto de partida para ajuste en tareas especificas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica; el dominio es secuencial biologico, no lenguaje natural.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Prototipado rapido de pipelines de diseno de ARN: el modelo cabe en CPU y en entornos Colab, lo que permite validar una idea de generacion de secuencias antes de escalar a variantes mayores de la familia.
- Pruebas de humo en CI: al ser un checkpoint de 21M en safetensors, se puede integrar en tests automatizados que verifiquen que el pipeline de inferencia y tokenizacion funciona sin coste de GPU.
- Generacion de candidatos de ARN para cribado experimental: usar `eva-generate` para producir lotes de secuencias que luego se filtran in silico o se validan en laboratorio.
- Optimizacion dirigida de secuencias: con `eva-evolve` (CLI del repositorio) se pueden iterar secuencias hacia objetivos definidos por el usuario, aprovechando el contexto de 8.192 tokens.
- Fine-tuning para tareas especificas de ARN: ajustar el checkpoint base sobre un dataset propio (por ejemplo, familias de ARN concretas) partiendo de una base ya preentrenada en 114M de secuencias.
- Investigacion en modelos de lenguaje biologicos: servir como baseline ligero y reproducible (archivo fijado y pesos safetensors) para comparar metodos de generacion de ARN.
- Uso sin codigo en la nube: la integracion en Tamarind Bio permite ejecutar EVA desde un servidor web sin escribir codigo, util para biologos experimentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 20,65M de parametros, en FP32 ocupa aproximadamente 83 MB de pesos; en FP16 unos 41 MB; en cuantizaciones de 8 bits o 4 bits, del orden de 20 MB o 10 MB respectivamente (estimacion a partir del numero de parametros; la model card no publica cifras de cuantizacion).
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo esta disenado explicitamente para CPU y Colab, por lo que no requiere A100 ni H100.
- Cabe en GPU de consumo: si, en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: el repositorio oficial proporciona `ModelLoader` y los CLI `eva-predict`, `eva-generate` y `eva-evolve`, con guia de instalacion en Docker. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de parametros, contexto, rendimiento ni licencia de modelos comparables de diseno de ARN, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, dentro de la propia familia EVA existen checkpoints de mayor tamano (archivo fijado `GENTEL-Lab/EVA`), pero sus especificaciones no se detallan en la model card de EVA-21M.

## Limitaciones y advertencias

- Dominio restringido: el modelo genera secuencias de ARN, no lenguaje natural; la etiqueta de idioma "en" de la model card no implica capacidades linguisticas generales.
- Riesgo de generar secuencias no viables o no funcionales: como todo modelo generativo en biologia, las salidas requieren validacion in silico y experimental; no hay garantia de plegamiento, estabilidad ni funcion biologica.
- Datos de entrenamiento no detallados: se desconoce la composicion exacta de OpenRNA-v1-114M y posibles sesgos hacia ciertos tipos de ARN u organismos.
- Sin benchmarks publicados en la informacion disponible: no es posible comparar su rendimiento con alternativas de forma cuantitativa a partir de la model card.
- Contexto limitado a 8.192 tokens: secuencias de ARN mas largas requeriran truncamiento o estrategias de ventana.
- Sin soporte documentado de tool calling ni agentes: no apto para esos escenarios.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion; conviene revisar el paper y el repositorio para condiciones adicionales de los datos de entrenamiento.
- Modelo de investigacion: su uso en produccion clinica o biotecnologica exigiria validacion regulatoria y experimental independiente.

## Enlaces

- Hugging Face: https://huggingface.co/GENTEL-Lab/EVA-21M
- Dataset de entrenamiento: https://huggingface.co/datasets/GENTEL-Lab/OpenRNA-v1-114M
- Paper (Nature Machine Intelligence, DOI 10.1038/s42256-026-01321-w): https://www.nature.com/articles/s42256-026-01321-w
- Repositorio GitHub: https://github.com/GENTEL-lab/EVA
- Archivo fijado de reproduccion del paper: https://huggingface.co/GENTEL-Lab/EVA
- Servidor web sin codigo (Tamarind Bio): https://app.tamarind.bio/tools/eva
- Sitio web: https://evabio.net/
- Colab de inicio rapido: https://colab.research.google.com/github/GENTEL-lab/EVA/blob/main/examples/notebooks/EVA_QuickStart_Colab.ipynb
- Guia de instalacion: https://github.com/GENTEL-lab/EVA/blob/main/docs/INSTALLATION.md
- Guia de uso: https://github.com/GENTEL-lab/EVA/blob/main/docs/USAGE.md
