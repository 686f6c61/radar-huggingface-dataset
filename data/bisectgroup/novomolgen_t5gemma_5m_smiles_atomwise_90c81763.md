# bisectgroup/NovoMolGen_t5gemma_5m_smiles_atomwise_90c81763

## Resumen

NovoMolGen_t5gemma_5m_smiles_atomwise_90c81763 es un checkpoint preentrenado de un modelo de lenguaje quimico basado en la arquitectura t5gemma, publicado por bisectgroup bajo el marco NovoMolGen. El modelo esta disenado para generacion de moleculas representadas como cadenas SMILES en un esquema atomwise, es decir, generando la secuencia de atomos y enlaces de forma autoregresiva condicionada a texto. Con aproximadamente 4,86 millones de parametros y un ancho de modelo (`d_model`) de 160, se trata de un modelo muy compacto orientado a experimentacion en quimica computacional y generacion molecular.

Su relevancia tecnica principal es que se entrena bajo maximal-update parameterization (muP) con ancho base `d_base = 384`, lo que exige aplicar un factor de escala en la lectura de logits (`logit_mult = 384 / 160 = 2.4`) para que la temperatura efectiva del muestreo sea correcta. El checkpoint se distribuye en formato safetensors con licencia Apache 2.0 y es compatible con la libreria transformers, aunque la model card advierte explicitamente de que no debe muestrearse directamente con clases estandar sin instalar el hook de escalado muP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder tipo T5/Gemma, text2text-generation) |
| Parametros totales | 4.855.040 (~4,86 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una variante encoder-decoder derivada del diseno T5 combinada con componentes de Gemma, orientada a tareas de generacion texto-a-texto (`text2text-generation`). El checkpoint tiene un ancho de modelo `d_model = 160` y un total de 4.855.040 parametros. Se entrena bajo maximal-update parameterization (muP) con ancho base `d_base = 384`, tecnica que permite transferir hiperparametros de entrenamiento entre distintos anchos de modelo y que en este caso obliga a aplicar un multiplicador de lectura `logit_mult = 384 / 160 = 2.4` sobre los logits brutos para mantener la temperatura efectiva correcta durante la inferencia.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La unica informacion sobre el entrenamiento es que corresponde a un esquema atomwise sobre representaciones SMILES y que el checkpoint es un preentrenamiento del marco NovoMolGen. La funcion de carga recomendada es `load_novomolgen`, que instala automaticamente el hook de escalado muP en la lectura de logits.

## Capacidades

- Generacion de moleculas en formato SMILES mediante decodificacion autoregresiva atomwise.
- Generacion texto-a-texto condicionada a una entrada textual (`text2text-generation`).
- Modelado de lenguaje quimico preentrenado, adecuado como base para fine-tuning en tareas de diseno molecular.
- Compatibilidad con la libreria transformers y con el ecosistema de pesos safetensors.
- Soporte de endpoints compatibles segun los tags del Hub (`endpoints_compatible`).
- No se documentan capacidades de razonamiento general, codigo, matematicas, vision, tool calling, agentes ni multilingue.

## Casos de uso

- Generacion de candidatos moleculares: el modelo puede muestrear cadenas SMILES validas condicionadas a una descripcion textual, sirviendo como generador base para cribado virtual en fases tempranas de descubrimiento de farmacos.
- Fine-tuning en quimica atomwise: al ser un checkpoint preentrenado de 4,86 M de parametros, es adecuado como punto de partida para ajuste fino supervisado sobre conjuntos de moleculas etiquetadas (propiedades, actividad, toxicidad) con coste computacional minimo.
- Experimentacion con muP: el checkpoint permite validar tecnicas de maximal-update parameterization y transferencia de hiperparametros entre anchos de modelo en un dominio cientifico concreto.
- Generacion condicionada en pipelines de quimioinformatica: puede integrarse en flujos que conviertan SMILES generados a grafos moleculares con RDKit para calcular descriptores y filtrar candidatos.
- Prototipado en entornos con recursos limitados: su tamano reducido permite ejecutar inferencia en CPU o en GPUs consumer, facilitando pruebas rapidas de ideas de generacion molecular.
- Investigacion academica sobre modelos de lenguaje quimico: sirve como linea base compacta para comparar estrategias de tokenizacion atomwise frente a enfoques basados en fragmentos o en BPE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (4,86 M de parametros, ~19 MB en fp32), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con al menos 1 GB de VRAM.
- Opciones de despliegue: transformers con `load_novomolgen` (obligatorio para el escalado muP); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_5m_smiles_atomwise_90c81763 | 4,86 M | no disponible | Apache 2.0 | Hugging Face |
| Otros checkpoints NovoMolGen (t5gemma) | no disponible | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Modelos de lenguaje quimico de mayor tamano | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la informacion proporcionada solo identifica este checkpoint dentro de la familia NovoMolGen.

## Limitaciones y advertencias

- La model card advierte de que no debe muestrearse directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador muP (`logit_mult = 2.4` para `d_model = 160`); hacerlo produce una temperatura efectiva incorrecta.
- La carga debe realizarse mediante `load_novomolgen`, que instala el hook de escalado; el codigo de ejemplo de la model card importa utilidades de un modulo `src.utils.runtime` no incluido en el repositorio del Hub.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluacion de validez quimica de los SMILES generados.
- No se especifican idiomas soportados ni longitud de contexto.
- El modelo es un preentrenamiento atomwise de 4,86 M de parametros; su capacidad generativa es limitada y no esta pensado para tareas generales de lenguaje.
- Aunque la licencia es Apache 2.0 y permite uso comercial, no se documentan garantias de calidad ni evaluaciones de seguridad para aplicaciones farmaceuticas reales.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_5m_smiles_atomwise_90c81763
