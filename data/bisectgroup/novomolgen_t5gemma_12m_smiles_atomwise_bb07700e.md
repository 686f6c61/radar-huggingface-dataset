# bisectgroup/NovoMolGen_t5gemma_12m_smiles_atomwise_bb07700e

## Resumen

NovoMolGen (`NovoMolGen_t5gemma_12m_smiles_atomwise_bb07700e`) es un checkpoint preentrenado de un modelo de lenguaje quimico basado en la arquitectura `t5gemma`, desarrollado por bisectgroup. Su objetivo es la generacion y el modelado de moleculas representadas como cadenas SMILES, una tarea central en descubrimiento de farmacos y diseno generativo de compuestos. El modelo tiene 12.489.216 parametros totales y un ancho de modelo (`d_model`) de 256, lo que lo situa en la categoria de modelos muy pequenos, aptos para entrenamiento e inferencia en GPU de consumo.

Su relevancia tecnica reside en que fue entrenado bajo parametrizacion muP (maximal-update parameterization) con ancho base `d_base = 384`, lo que exige aplicar un multiplicador de lectura (`logit_mult = 384 / d_model = 1.5` para este checkpoint) antes de muestrear. La model card advierte explicitamente de que no debe usarse directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin ese ajuste, sino a traves de `load_novomolgen`, que instala el hook de escalado automaticamente. Se distribuye bajo licencia Apache 2.0 en formato safetensors y es compatible con la libreria `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (text2text-generation, transformer encoder-decoder) |
| Parametros totales | 12.489.216 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, salida SMILES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Ancho de modelo (d_model) | 256 |
| Ancho base muP (d_base) | 384 |
| Multiplicador de lectura muP | 1.5 (384 / 256) |
| Tamano del repositorio | 0.5 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `t5gemma`, una variante de transformer encoder-decoder de la familia T5 adaptada con componentes de Gemma. El checkpoint corresponde a la variante "atomwise" con representacion SMILES, segun el identificador del repositorio. Con 12,49 millones de parametros y `d_model = 256`, se trata de un modelo de escala reducida disenado para tareas de generacion molecular mas que para lenguaje natural general.

El entrenamiento se realizo bajo parametrizacion muP con ancho base `d_base = 384`. Esta parametrizacion permite transferir hiperparametros entre anchos de modelo, pero introduce un requisito critico en inferencia: los logits en crudo deben multiplicarse por `384 / d_model` (1.5 en este checkpoint) para obtener una temperatura efectiva correcta. La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de moleculas en formato SMILES a partir de texto de entrada (pipeline text2text-generation).
- Modelado de lenguaje quimico de dominio especifico, orientado a representaciones atomwise.
- Compatibilidad con la libreria `transformers` y con endpoints compatibles.
- Carga mediante la utilidad `load_novomolgen`, que aplica el escalado muP de lectura.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: no disponible (el dominio es quimico y la salida son cadenas SMILES).

## Casos de uso

- Generacion de moleculas candidatas: el modelo puede producir cadenas SMILES validas a partir de una descripcion o condicion de entrada, util como generador base en pipelines de diseno de compuestos.
- Filtrado y priorizacion en descubrimiento de farmacos: al ser un modelo pequeno (12,49 M de parametros), puede ejecutarse en lote sobre miles de candidatos para puntuar o generar variantes antes de pasar a modelos de docking o simulacion.
- Aumento de datos quimicos: generacion de moleculas sinteticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (ADMET, toxicidad, solubilidad).
- Experimentacion academica en modelado de lenguaje quimico: su tamano reducido y su licencia Apache 2.0 lo hacen adecuado para reproducir experimentos de muP y comparar parametrizaciones en tareas de generacion molecular.
- Fine-tuning de dominio: al ser un checkpoint preentrenado, puede ajustarse a subdominios concretos (por ejemplo, familias de compuestos o restricciones estructurales) con coste computacional bajo.
- Integracion en pipelines de CI/CD de quimica computacional: su formato safetensors y su compatibilidad con `transformers` facilitan el despliegue en servicios de generacion molecular, siempre que se respete el escalado muP.
- Prototipado de modelos generativos en entornos con GPU de consumo: el reducido numero de parametros permite iterar rapidamente en tarjetas como RTX 4090 o incluso GPU de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 12,49 M de parametros en precision de 16 bits, el peso ocupa aproximadamente 25 MB, por lo que la VRAM necesaria es muy reducida (del orden de cientos de MB incluyendo activaciones y overhead).
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el modelo cabe holgadamente en GPU de consumo como RTX 4090, RTX 3090 o inferiores.
- Cabe en consumer GPU: si, practicamente en cualquier GPU moderna.
- Opciones de despliegue: `transformers` con `load_novomolgen` (metodo recomendado por el autor); no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. La comparativa con alternativas de generacion molecular (por ejemplo, otros modelos quimicos basados en T5 o transformers) no puede realizarse con rigor sin datos publicados.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_12m_smiles_atomwise_bb07700e | 12,49 M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requisito critico de muP: no debe muestrearse directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura `logit_mult = 384 / d_model = 1.5`; de lo contrario, la temperatura efectiva de los logits sera incorrecta. La carga debe hacerse via `load_novomolgen`.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no documentado; en generacion molecular, el riesgo se traduce en SMILES invalidos o estructuras quimicamente improbables, que deben validarse con herramientas de quimica computacional.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el modelo es de dominio quimico y no esta orientado a lenguaje natural multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no se documentan restricciones adicionales.
- Caveats para produccion: el modelo tiene 12,49 M de parametros, por lo que su capacidad generativa es limitada; se recomienda validar exhaustivamente las moleculas generadas antes de cualquier uso en descubrimiento real. La model card no documenta el dataset de entrenamiento ni metricas de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_12m_smiles_atomwise_bb07700e
- Repositorio de codigo (`src.utils.runtime`, `load_novomolgen`): no disponible como URL en la informacion proporcionada
- Paper, blog o demo: no disponible
