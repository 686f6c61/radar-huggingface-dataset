# bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_7851a105

## Resumen

NovoMolGen_qwen3_157m_smiles_atomwise_7851a105 es un modelo de lenguaje químico preentrenado desarrollado por bisectgroup, orientado a la generación de moléculas representadas en formato SMILES. Se construye sobre la arquitectura Qwen3, con 158.240.256 parámetros totales según los metadatos del Hub, y se distribuye en formato safetensors bajo licencia Apache 2.0.

El modelo está entrenado bajo parametrización de actualización máxima (muP) con anchura base `d_base = 384`, lo que introduce un requisito crítico de inferencia: los logits deben escalarse con el multiplicador `384 / d_model`. En este checkpoint, con `d_model = 768`, dicho multiplicador es 0.5. La model card advierte explícitamente de que no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar ese escalado, ya que la temperatura efectiva de los logits sería incorrecta.

Su relevancia radica en su especialización en química y generación molecular, con el tag `atomwise` que sugiere un tratamiento a nivel de átomo en la representación SMILES, y en su integración con el ecosistema transformers y text-generation-inference. No obstante, la información pública disponible es muy limitada: no se detallan idiomas, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer causal de decodificacion) |
| Parametros totales | 158.240.256 (158M) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3, un transformer causal de decodificacion para generacion de texto, adaptado al dominio de la quimica mediante generacion de cadenas SMILES. Los metadatos indican 158.240.256 parametros y una dimension de modelo (`d_model`) de 768, coherente con el multiplicador muP `384 / 768 = 0.5` indicado en la model card.

El entrenamiento se realiza bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`. Esta tecnica permite transferir hiperparametros de ajuste fino entre anchuras de modelo, pero exige aplicar el escalado `logits = raw_logits * (384.0 / d_model)` en la lectura. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto especializada en quimica y generacion molecular en formato SMILES.
- Representacion atomwise, segun el identificador del checkpoint (`smiles_atomwise`).
- Compatible con la libreria transformers y con text-generation-inference.
- Compatible con endpoints (`endpoints_compatible` en los tags).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo produce cadenas SMILES que pueden filtrarse posteriormente con herramientas de quimioinformatica (RDKit) para evaluar propiedades como validez, lipofilia o similitud con compuestos conocidos.
- Exploracion de espacio quimico en proyectos de investigacion: permite muestrear moleculas novedosas a partir de prompts quimicos, reduciendo el coste inicial de busqueda manual en bases de datos.
- Aumento de datos para modelos predictivos de propiedades: las moleculas generadas pueden emplearse como datos sinteticos para entrenar o aumentar modelos de prediccion de actividad o toxicidad.
- Prototipado rapido de pipelines de generacion molecular: al ser compatible con transformers y text-generation-inference, puede integrarse en entornos de experimentacion sin infraestructura adicional.
- Filtrado y priorizacion en cribado virtual: combinado con modelos de docking o de propiedades, el modelo genera candidatos que luego se ordenan por criterios fisicoquimicos.
- Investigacion academica en modelos de lenguaje para quimica: sirve como checkpoint base o punto de partida para ajuste fino en tareas especificas de generacion molecular.
- Demostraciones y pruebas de concepto en entornos con GPU de consumo: con 158M parametros, el modelo es manejable en hardware modesto, siempre que se aplique correctamente el escalado muP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,63 GB solo para pesos, mas overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 0,32 GB para pesos.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,16 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 0,08 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia en fp16, incluyendo RTX 3060, RTX 4090, A100 o H100; el modelo cabe holgadamente en GPU de consumo.
- Opciones de despliegue: transformers (con `load_novomolgen` para aplicar el escalado muP), text-generation-inference y endpoints compatibles. No se confirma soporte de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa rigurosa con modelos comparables de generacion molecular. Los modelos de la misma categoria (por ejemplo, checkpoints de lenguaje quimico basados en transformers) no aparecen referenciados en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_157m_smiles_atomwise_7851a105 | 158M | no disponible | apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requisito critico de escalado muP: no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar `logit_mult = 384 / d_model` (0.5 en este checkpoint). Omitirlo produce una temperatura efectiva incorrecta en los logits.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; al tratarse de un modelo generativo de SMILES, existe el riesgo de producir cadenas quimicamente invalidas que deben validarse con herramientas externas.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se detallan condiciones adicionales del autor.
- Caveats para produccion: el modelo parece requerir codigo auxiliar (`src.utils.runtime.load_novomolgen`) no incluido en el repositorio del Hub, lo que puede complicar su integracion directa. El tamano del repositorio (9,5 GB) es desproporcionado respecto a los 158M parametros, lo que sugiere artefactos adicionales no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_7851a105
- Paper: no disponible
- Blog: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
