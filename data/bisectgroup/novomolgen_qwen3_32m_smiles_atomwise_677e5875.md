# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_677e5875

## Resumen

NovoMolGen_qwen3_32m_smiles_atomwise_677e5875 es un checkpoint preentrenado de un modelo de lenguaje quimico basado en la arquitectura Qwen3, desarrollado por bisectgroup. Con 31.928.064 parametros, el modelo esta especializado en generacion de moleculas representadas como cadenas SMILES, empleando una tokenizacion atomwise (token a token por atomo) en lugar de la tokenizacion BPE habitual.

El modelo se entrena bajo parametrizacion de actualizacion maxima (muP) con anchura base d_base = 384. En este checkpoint concreto d_model = 384, por lo que el multiplicador de lectura logit_mult = 384/384 = 1, aunque el autor advierte que la carga debe hacerse mediante load_novomolgen para instalar correctamente el hook de escalado muP y evitar temperaturas efectivas incorrectas en anchuras distintas.

Su relevancia radica en ser un ejemplo de modelo de dominio especifico (quimica) de tamano reducido, distribuido con licencia Apache 2.0 y compatible con transformers, lo que facilita su integracion en pipelines de generacion molecular y su uso como base para ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (text-generation) |
| Parametros totales | 31.928.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: cadenas SMILES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal de tipo decoder-only orientado a generacion de texto. La particularidad del proyecto NovoMolGen es el uso de muP (maximal-update parameterization) con anchura base d_base = 384: los logits se escalan como raw_logits * (384.0 / d_model), de modo que el checkpoint actual, con d_model = 384, tiene logit_mult = 1. El autor insiste en cargar el modelo mediante load_novomolgen para que se instale automaticamente el hook de escalado de lectura muP.

La especializacion quimica se refleja en la tokenizacion atomwise sobre cadenas SMILES, que representa cada atomo como una unidad de tokenizacion, a diferencia de la tokenizacion subword convencional. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en el dominio de la quimica, concretamente generacion de moleculas en notacion SMILES.
- Tokenizacion atomwise adaptada a la estructura de las cadenas SMILES.
- Compatibilidad con la libreria transformers y con text-generation-inference (endpoints_compatible).
- Soporte de inferencia mediante el pipeline text-generation.
- Capacidad de servir como checkpoint preentrenado para ajuste fino en tareas de generacion molecular.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo produce cadenas SMILES validas que pueden filtrarse posteriormente con herramientas de quimioinformatica (RDKit) para cribar propiedades como peso molecular o solubilidad.
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas en SMILES para ampliar datasets de entrenamiento de modelos QSAR o de prediccion de actividad.
- Exploracion de espacio quimico en diseno generativo: muestrear moleculas condicionadas por prefijos SMILES para explorar analogos de compuestos conocidos.
- Integracion en pipelines de transformers: al ser compatible con la libreria transformers y con text-generation-inference, puede desplegarse como endpoint de generacion en infraestructura existente.
- Base para ajuste fino supervisado: partir del checkpoint preentrenado y ajustar con datasets de moleculas de un dominio concreto (por ejemplo, inhibidores de una diana terapeutica).
- Educacion e investigacion en modelos de lenguaje de dominio: servir como caso de estudio de tokenizacion atomwise y parametrizacion muP en modelos pequenos de quimica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31,9 millones de parametros, en precision fp32 el modelo ocupa aproximadamente 128 MB de pesos; en fp16/bf16 unos 64 MB; en cuantizacion de 8 bits unos 32 MB. La VRAM total depende del contexto y del overhead de activaciones, pero cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no se requiere A100 ni H100. Funciona en RTX 3060, RTX 4090, GPUs integradas con suficiente memoria o incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna.
- Opciones de despliegue: transformers (carga mediante load_novomolgen), text-generation-inference (endpoints_compatible segun tags). No se documentan soporte para llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el checkpoint comparte arquitectura Qwen3 con otros modelos de la familia Qwen3, pero no se aportan metricas que permitan una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_32m_smiles_atomwise_677e5875 | 31,9 M | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Otros modelos Qwen3 de menor tamano | no disponible | no disponible | no disponible | no disponible |
| Modelos de generacion molecular SMILES comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Carga obligatoria mediante load_novomolgen: si se carga directamente con AutoModelForCausalLM sin aplicar el multiplicador de lectura muP, los logits tendran una temperatura efectiva incorrecta en anchuras d_model distintas de 384. En este checkpoint concreto logit_mult = 1, pero la advertencia del autor sigue vigente para el flujo de carga.
- Dominio muy restringido: el modelo esta especializado en cadenas SMILES; no debe esperarse un comportamiento generalista de lenguaje natural.
- Riesgo de generar SMILES invalidos: como todo modelo generativo de moleculas, puede producir cadenas que no correspondan a moleculas quimicamente validas, por lo que se recomienda validacion con RDKit u herramientas equivalentes.
- Sesgos y cobertura del dataset de entrenamiento: no se documenta la composicion del dataset, por lo que se desconoce la cobertura del espacio quimico y los posibles sesgos hacia clases de compuestos sobrerrepresentadas.
- Idiomas soportados no documentados: no hay informacion sobre capacidades multilingues.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del proyecto NovoMolGen y de los datos de entrenamiento subyacentes, no disponibles en la informacion proporcionada.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad de generacion en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_677e5875
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
