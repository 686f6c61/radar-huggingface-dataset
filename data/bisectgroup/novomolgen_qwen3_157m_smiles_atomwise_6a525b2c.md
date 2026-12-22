# bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_6a525b2c

## Resumen

NovoMolGen_qwen3_157m_smiles_atomwise_6a525b2c es un checkpoint preentrenado de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup, orientado a la generacion de moleculas representadas como cadenas SMILES. Se construye sobre la arquitectura Qwen3 (transformer decoder-only) con 158.240.256 parametros totales y una anchura de modelo (`d_model`) de 768, y se distribuye en formato safetensors bajo licencia Apache 2.0.

Su rasgo tecnico diferencial es que se entrena bajo parametrizacion de actualizacion maxima (muP), con anchura base `d_base = 384`. Esto implica que la lectura de logits debe escalarse con un multiplicador `logit_mult = 384 / d_model = 0.5` en este checkpoint; de no aplicarse, la temperatura efectiva del muestreo es incorrecta. El modelo esta especializado en generacion atomwise de SMILES, es decir, predice la secuencia de tokens atomo a atomo de una molecula.

Es relevante porque muestra el traslado de recetas de escalado tipo muP y arquitecturas Qwen3 al dominio de generacion molecular, un area donde los modelos de lenguaje quimico se usan para diseno de farmacos, cribado virtual y exploracion de espacio quimico. El repo ocupa 9,5 GB y registra 10 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen3 (text-generation) |
| Parametros totales | 158.240.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: SMILES / notacion quimica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Anchura del modelo (d_model) | 768 |
| Anchura base muP (d_base) | 384 |
| Multiplicador de logits (muP) | 0.5 (384 / 768) |
| Tamano del repositorio | 9,5 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo emplea un transformer decoder-only de la familia Qwen3 con 158,24 millones de parametros y `d_model = 768`. El entrenamiento sigue la parametrizacion muP (maximal-update parameterization) con anchura base 384, lo que permite transferir hiperparametros entre anchuras de modelo. La consecuencia practica es que la capa de salida debe aplicar `logits = raw_logits * (384.0 / d_model)`, es decir, un factor de 0,5 en este checkpoint. La model card advierte explicitamente de no muestrear directamente con `AutoModelForCausalLM` sin ese escalado, y recomienda cargar mediante `load_novomolgen`, que instala el hook de escalado de lectura muP.

La tarea de entrenamiento es generacion atomwise de SMILES: el modelo produce la representacion textual de una molecula token a token. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de moleculas en notacion SMILES mediante prediccion atomwise.
- Modelado de lenguaje autoregresivo sobre secuencias quimicas (text-generation).
- Compatible con la libreria transformers y con text-generation-inference (tags `text-generation-inference` y `endpoints_compatible`).
- Soporte de carga con escalado muP automatico via `load_novomolgen`.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo thinking, vision ni audio.
- Capacidades multilingues: no disponibles; el dominio es notacion SMILES.

## Casos de uso

- Generacion de moleculas candidatas para cribado virtual: el modelo muestrea SMILES validos que pueden filtrarse por propiedades fisicoquimicas antes de pasar a docking molecular.
- Exploracion de espacio quimico en diseno de farmacos: generacion atomwise permite construir moleculas nuevas condicionadas por prefijos o fragmentos, util en campanas de hit-to-lead.
- Aumento de datos para modelos predictivos de propiedades: generar SMILES sinteticos para ampliar datasets de entrenamiento de modelos QSAR.
- Fine-tuning de dominio: al ser un checkpoint preentrenado de 158M parametros con licencia Apache 2.0, sirve como base para ajuste supervisado en tareas quimicas especificas (solubilidad, toxicidad, sintetizabilidad).
- Integracion en pipelines de descubrimiento in silico: el modelo puede desplegarse con text-generation-inference o transformers en un servicio que reciba prompts y devuelva SMILES.
- Investigacion en escalado muP aplicado a quimica: el checkpoint permite reproducir y estudiar el efecto del multiplicador de logits en la calidad del muestreo a distintas anchuras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,63 GB solo de pesos (158,24M x 4 bytes), mas overhead de activaciones y KV cache.
- En fp16/bf16: aproximadamente 0,32 GB de pesos; en int8 alrededor de 0,16 GB; en int4 alrededor de 0,08 GB. Cifras estimadas a partir del numero de parametros, no publicadas por el autor.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- GPU recomendadas: no hay requisitos especificos publicados; por tamano, cualquier GPU con al menos 2 GB de VRAM es suficiente en fp16.
- Opciones de despliegue: transformers (via `load_novomolgen`), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.
- Nota critica: el repo ocupa 9,5 GB, muy por encima del tamano de los pesos, lo que sugiere artefactos adicionales (checkpoints, optimizador u otros ficheros) que deben revisarse antes de desplegar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_157m_smiles_atomwise_6a525b2c | 158,24M | no disponible | Apache 2.0 | Hugging Face (10 descargas) |
| Alternativas de generacion molecular (p. ej. modelos SMILES basados en GPT/transformer) | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos suficientes para establecer una comparativa cuantitativa con modelos comparables de generacion molecular.

## Limitaciones y advertencias

- Riesgo de muestreo incorrecto si no se aplica el multiplicador muP `logit_mult = 0.5`: usar `AutoModelForCausalLM` directamente produce logits con temperatura efectiva erronea.
- No se documentan sesgos conocidos ni evaluaciones de validez quimica de los SMILES generados.
- Riesgo de alucinacion en el sentido de generar SMILES sintacticamente validos pero quimicamente inviables o no sintetizables; no hay datos publicados sobre tasas de validez.
- Longitud de contexto no disponible; se desconoce el limite practico de generacion de moleculas largas.
- Idiomas soportados no disponibles; el modelo esta orientado a notacion SMILES, no a lenguaje natural.
- Licencia Apache 2.0 permite uso comercial, pero el repo de 9,5 GB puede contener artefactos no cubiertos o no documentados que conviene auditar.
- Modelo con muy baja adopcion (10 descargas, 0 likes) y sin benchmarks publicados: no hay evidencia externa de rendimiento en produccion.
- Dependencia de codigo externo (`src.utils.runtime`, `load_novomolgen`) no incluido en la informacion proporcionada; su disponibilidad y mantenimiento no estan verificados.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_6a525b2c
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
