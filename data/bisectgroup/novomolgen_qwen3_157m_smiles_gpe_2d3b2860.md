# bisectgroup/NovoMolGen_qwen3_157m_smiles_gpe_2d3b2860

## Resumen

NovoMolGen_qwen3_157m_smiles_gpe_2d3b2860 es un checkpoint de un modelo de lenguaje quimico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo de generacion de texto basado en la arquitectura Qwen3, con 158,9 millones de parametros, especializado en generacion de moleculas representadas como cadenas SMILES. El sufijo "smiles_gpe" indica que esta orientado a la generacion de moleculas en notacion SMILES, y el identificador "2d3b2860" corresponde a un hash de configuracion o experimento concreto dentro de la familia de modelos NovoMolGen.

El modelo se entrena bajo parametrizacion de actualizacion maxima (muP, maximal-update parameterization) con anchura base `d_base = 384`, lo que permite transferir hiperparametros entre distintas anchuras de modelo. Para este checkpoint, con `d_model = 768`, el multiplicador de lectura de logits es `logit_mult = 384 / 768 = 0.5`. Es relevante ahora porque representa un ejemplo de modelo pequeno de dominio especifico (quimica) que puede ejecutarse en hardware modesto y que aplica tecnicas de escalado de hiperparametros (muP) para estabilizar el entrenamiento y la transferencia entre tamanos.

El modelo se distribuye bajo licencia Apache 2.0 en formato safetensors, con un tamano de repositorio de 0,6 GB, y es compatible con la libreria transformers y con text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (text-generation) |
| Parametros totales | 158.906.112 (aproximadamente 158,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, una familia de transformers decoder-only orientada a generacion de texto, adaptada aqui al dominio de la quimica molecular. El checkpoint tiene 158,9 millones de parametros y una anchura de modelo `d_model = 768`. El entrenamiento se realiza bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`, una tecnica que permite escalar hiperparametros de forma consistente entre modelos de distinto tamano y que en este caso requiere aplicar un multiplicador de lectura de logits de `384 / 768 = 0.5` para obtener una temperatura efectiva correcta.

La model card advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura muP, ya que los logits a anchuras distintas de `d_model = 384` tendrian una temperatura efectiva incorrecta. En su lugar, debe cargarse mediante `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto especializada en quimica: produccion de moleculas en notacion SMILES.
- Generacion de moleculas condicionada (el sufijo "gpe" sugiere generacion guiada o condicionada, aunque no se detalla en la informacion disponible).
- Modelo de lenguaje causal compatible con la libreria transformers (pipeline text-generation).
- Compatible con text-generation-inference y endpoints compatibles.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues, vision, audio ni modos de pensamiento.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo genera cadenas SMILES validas que pueden filtrarse y evaluarse posteriormente con herramientas de quimioinformatica, acelerando la exploracion del espacio quimico.
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas en SMILES para ampliar datasets de entrenamiento de modelos de prediccion de propiedades (solubilidad, toxicidad, actividad biologica).
- Diseno de moleculas condicionado: si el sufijo "gpe" implica generacion guiada, el modelo podria usarse para generar moleculas con restricciones o propiedades objetivo especificadas en el prompt.
- Prototipado rapido en entornos con recursos limitados: con 158,9 M de parametros, el modelo puede ejecutarse en GPU de consumo o incluso en CPU, lo que facilita experimentacion en laboratorios sin infraestructura de alto rendimiento.
- Integracion en pipelines de quimioinformatica: al ser compatible con transformers y text-generation-inference, puede desplegarse como servicio de generacion de moleculas dentro de flujos automatizados de cribado virtual.
- Investigacion en escalado con muP: el checkpoint sirve como caso de estudio para validar tecnicas de parametrizacion muP y transferencia de hiperparametros entre anchuras de modelo en dominios cientificos.
- Educacion y demostraciones: modelo pequeno y ligero para ilustrar generacion de moleculas con modelos de lenguaje en cursos y talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en precision completa (fp32) para los pesos; alrededor de 0,3 GB en fp16/bf16; menos de 0,2 GB con cuantizacion de 8 bits o 4 bits (estimacion basada en 158,9 M de parametros).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo cabe holgadamente en GPU de consumo como RTX 3060, RTX 4060, RTX 4090, y tambien en GPUs de datacenter como A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: transformers (carga mediante `load_novomolgen` con el hook muP), text-generation-inference y endpoints compatibles. No se menciona soporte explicito de llama.cpp, Ollama o vLLM, aunque al ser un modelo transformers podria convertirse a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_157m_smiles_gpe_2d3b2860 | 158,9 M | no disponible | Quimica (SMILES) | Apache 2.0 | Hugging Face |
| Qwen3 base (tamano comparable) | ~150-200 M (segun variante) | no disponible | General | Apache 2.0 | Hugging Face |
| Modelos quimicos tipo ChemGPT / MolGPT | no disponible | no disponible | Quimica (SMILES) | variable | Hugging Face / repos academicos |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa se limita a parametros, dominio y licencia; no hay benchmarks publicados para este checkpoint.

## Limitaciones y advertencias

- Riesgo de alucinacion: como modelo de lenguaje generativo, puede producir cadenas SMILES sintacticamente invalidas o moleculas quimicamente inestables; es necesario validar con herramientas de quimioinformatica (por ejemplo, RDKit).
- Advertencia critica de muP: no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de lectura `logit_mult = 384 / 768 = 0.5`; de lo contrario, la temperatura efectiva sera incorrecta. Debe cargarse mediante `load_novomolgen`.
- Sesgos conocidos: no disponible; al entrenarse en un dominio cientifico concreto, puede estar sesgado hacia el espacio quimico presente en sus datos de entrenamiento.
- Limitaciones de contexto o idioma: no disponible; el modelo esta orientado a notacion SMILES, no a lenguaje natural multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es un checkpoint reciente o poco validado por la comunidad; se recomienda evaluacion exhaustiva antes de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_gpe_2d3b2860
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
