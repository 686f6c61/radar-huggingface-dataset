# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_7a9ed723

## Resumen

NovoMolGen_qwen3_5m_smiles_atomwise_7a9ed723 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo de generacion de texto basado en la arquitectura Qwen3, con aproximadamente 4,76 millones de parametros, especializado en la generacion de moleculas representadas como cadenas SMILES en modo atomwise. Su proposito es servir como modelo de lenguaje quimico para tareas de diseno y generacion molecular.

El modelo es relevante dentro de su nicho porque aplica parametrizacion muP (maximal-update parameterization) con una anchura base de 384, lo que obliga a aplicar un multiplicador de readout (`logit_mult = 384 / d_model`) durante la inferencia. Para este checkpoint, con `d_model = 192`, dicho multiplicador es 2. La model card advierte explicitamente de que no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar ese escalado, ya que la temperatura efectiva de los logits seria incorrecta.

Se distribuye bajo licencia Apache 2.0 en formato safetensors, con un tamano de repositorio de 0,3 GB, y esta orientado a su uso mediante la funcion `load_novomolgen`, que instala automaticamente el hook de escalado muP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (familia qwen3) |
| Parametros totales | 4.755.840 (aproximadamente 4,76 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer de tipo decoder-only para generacion de texto, configurado aqui con una anchura de modelo (`d_model`) de 192 y aproximadamente 4,76 millones de parametros totales. Esta entrenado bajo parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`, lo que implica que los logits deben escalarse como `logits = raw_logits * (384.0 / d_model)`. Para este checkpoint, el factor resultante es `384 / 192 = 2`.

La especializacion del modelo es la generacion molecular en representacion SMILES con enfoque atomwise, dentro del proyecto NovoMolGen. La model card no proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales mas alla del esquema muP y el hook de readout.

## Capacidades

- Generacion de texto especializada en quimica, concretamente generacion de moleculas en formato SMILES.
- Generacion molecular atomwise (construccion de moleculas atomo a atomo en la representacion SMILES).
- Modelo de lenguaje quimico preentrenado de la familia NovoMolGen.
- Compatible con el ecosistema transformers y con text-generation-inference (segun los tags del Hub).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas como punto de partida para cribado virtual, aprovechando su entrenamiento especifico en lenguaje quimico.
- Aumento de datos en quimioinformatica: generar moleculas sinteticas en formato SMILES para ampliar datasets de entrenamiento de modelos predictivos de propiedades, siempre aplicando el escalado muP correcto.
- Exploracion de espacio quimico en investigacion academica: usar el checkpoint como modelo base para experimentos de generacion molecular atomwise con arquitecturas Qwen3 de baja escala.
- Fine-tuning sobre conjuntos moleculares especificos: al ser un modelo pequeno (4,76 M de parametros) y con licencia Apache 2.0, es adecuado para ajuste fino en tareas concretas como generacion condicionada a propiedades.
- Integracion en pipelines de text-generation-inference: el tag `text-generation-inference` y `endpoints_compatible` permiten desplegarlo como endpoint de generacion de texto para flujos de generacion molecular.
- Experimentacion con parametrizacion muP: sirve como caso practico para estudiar el efecto del escalado de readout (`logit_mult = 384 / d_model`) en modelos pequenos de la familia Qwen3.
- Generacion de moleculas en entornos con recursos limitados: su reducido tamano (repo de 0,3 GB) permite ejecucion en hardware modesto, incluso en CPU, para prototipado rapido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de aproximadamente 4,76 M de parametros, el peso en precision completa (fp32) ocupa del orden de decenas de MB; el repo completo ocupa 0,3 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) o incluso CPU es suficiente.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: transformers (carga mediante `load_novomolgen`), text-generation-inference (segun tags), endpoints compatibles. No se mencionan llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo pertenece a la familia Qwen3 con 4,76 M de parametros y licencia Apache 2.0, pero no se aportan metricas para comparar con alternativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_5m_smiles_atomwise_7a9ed723 | 4,76 M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Escalado muP obligatorio: no debe muestrearse directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador `logit_mult = 384 / d_model` (2 en este checkpoint); de lo contrario, la temperatura efectiva de los logits sera incorrecta. Debe cargarse mediante `load_novomolgen`.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; al ser un modelo de generacion molecular, existe el riesgo de producir cadenas SMILES quimicamente invalidas, aunque no se detalla en la model card.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache 2.0, permite uso comercial con las obligaciones de la licencia (atribucion y aviso de cambios).
- Caveat de produccion: el modelo es un checkpoint preentrenado de investigacion con muy pocas descargas (9) y sin likes, por lo que su validacion en produccion es limitada; la documentacion disponible es minima y no incluye datos de entrenamiento ni evaluacion.
- Dependencia de codigo externo: la carga requiere el modulo `src.utils.runtime` del proyecto NovoMolGen, no incluido en el repositorio del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_7a9ed723
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
