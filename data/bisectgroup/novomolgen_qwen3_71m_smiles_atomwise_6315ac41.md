# bisectgroup/NovoMolGen_qwen3_71m_smiles_atomwise_6315ac41

## Resumen

NovoMolGen_qwen3_71m_smiles_atomwise_6315ac41 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un transformer de tipo Qwen3 con 70.202.240 parametros (aproximadamente 70 M) y un ancho de modelo (`d_model`) de 512, orientado a la generacion de moleculas representadas como cadenas SMILES en modo atomwise.

El modelo esta entrenado bajo parameterizacion de maxima actualizacion (muP) con ancho base `d_base = 384`, lo que implica un factor de escala en la lectura de logits (`logit_mult = 384 / 512 = 0.75`) que debe aplicarse obligatoriamente al muestrear. No es un modelo de proposito general: su dominio es la generacion molecular y su uso previsto es la investigacion en quimica computacional y diseno de farmacos.

Su relevancia radica en que ofrece un checkpoint ligero (repo de 4,2 GB, pesos safetensors) con licencia Apache 2.0, integrable en pipelines de transformers y TGI, y con un mecanismo de carga especifico (`load_novomolgen`) que instala el hook de escalado muP. La informacion publicada sobre entrenamiento, datos y benchmarks es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM), entrenado con muP (d_base = 384, d_model = 512) |
| Parametros totales | 70.202.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: SMILES / quimica) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal decoder-only, con un ancho de modelo de 512 dimensiones. Ha sido entrenado bajo maximal-update parameterization (muP) con ancho base 384, lo que exige aplicar un multiplicador de lectura de logits de `384 / 512 = 0.75` para obtener una temperatura efectiva correcta. La model card advierte explicitamente de no muestrear con `AutoModelForCausalLM` en crudo sin este escalado, y recomienda cargar mediante `load_novomolgen`, que instala el hook de escalado automaticamente.

La tarea de entrenamiento es generacion de texto en el dominio quimico, concretamente generacion de moleculas en notacion SMILES con un enfoque atomwise (segun el nombre del checkpoint). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla del uso de muP.

## Capacidades

- Generacion de texto en el dominio quimico: produccion de cadenas SMILES que representan moleculas.
- Generacion molecular atomwise (construccion de moleculas a nivel de atomo, segun la denominacion del checkpoint).
- Modelo de lenguaje causal autoregresivo, compatible con la libreria transformers y con text-generation-inference.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- No se documenta soporte multilingue; el "lenguaje" del modelo es la notacion SMILES.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo produce cadenas SMILES que pueden filtrarse posteriormente con herramientas de quimioinformatica (RDKit, validacion de valencia, reglas de Lipinski) para priorizar candidatos.
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas validas para ampliar datasets de entrenamiento de modelos de QSAR o de prediccion de actividad.
- Exploracion de espacio quimico en investigacion academica: muestrear moleculas diversas para estudiar distribuciones de propiedades fisicoquimicas.
- Integracion en pipelines de transformers/TGI: al ser compatible con text-generation-inference y endpoints, puede desplegarse como servicio de generacion molecular dentro de una infraestructura existente.
- Prototipado rapido en entornos con recursos limitados: con 70 M de parametros, el modelo cabe en GPU de consumo y permite iterar rapidamente en experimentos de generacion.
- Fine-tuning especifico de dominio: al estar bajo licencia Apache 2.0 y en formato safetensors, puede ajustarse con datos propios (por ejemplo, familias de moleculas concretas) respetando el escalado muP.
- Estudio de tecnicas muP: el checkpoint sirve como caso practico para validar implementaciones de muP y del hook de lectura de logits en modelos de lenguaje pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 70 M de parametros, en FP16/BF16 los pesos ocupan aproximadamente 140 MB; en FP32, unos 280 MB. El repo completo ocupa 4,2 GB, pero el checkpoint de pesos es mucho menor.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; tarjetas como RTX 3060, RTX 4090, A100 o H100 pueden ejecutarlo sin problemas, aunque las de gama alta estan sobredimensionadas.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna (incluso integradas con suficiente memoria).
- Opciones de despliegue: transformers (carga via `load_novomolgen`), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se documenta soporte de llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el checkpoint comparte arquitectura Qwen3 con modelos de la familia Qwen3 de mayor tamano, pero no hay datos publicados que permitan una comparacion cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_71m_smiles_atomwise_6315ac41 | 70,2 M | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos de generacion molecular | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de escalado incorrecto: si se muestrea con `AutoModelForCausalLM` sin aplicar el multiplicador muP (`logit_mult = 0.75` para `d_model = 512`), la temperatura efectiva sera incorrecta y la calidad de las muestras se degradara. Es obligatorio usar `load_novomolgen`.
- Sesgos conocidos: no documentados, pero al ser un modelo entrenado en un dataset quimico no especificado, puede reflejar sesgos de la distribucion de moleculas de entrenamiento (por ejemplo, sesgo hacia ciertas familias quimicas).
- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas sintacticamente invalidas o moleculas quimicamente inestables; se requiere validacion posterior con herramientas de quimioinformatica.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada y el modelo no esta orientado a lenguaje natural general.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la idoneidad de las moleculas generadas para aplicaciones reales.
- Caveat para produccion: la documentacion es minima (sin datos de entrenamiento ni benchmarks); para uso en produccion seria necesario evaluar exhaustivamente la validez quimica y la diversidad de las salidas.
- Descargas y likes muy bajos (1 descarga, 0 likes), lo que sugiere que el checkpoint es reciente o poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_71m_smiles_atomwise_6315ac41
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
