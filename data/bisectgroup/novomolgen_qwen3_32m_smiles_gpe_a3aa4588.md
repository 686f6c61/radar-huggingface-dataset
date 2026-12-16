# bisectgroup/NovoMolGen_qwen3_32m_smiles_gpe_a3aa4588

## Resumen

NovoMolGen (checkpoint `NovoMolGen_qwen3_32m_smiles_gpe_a3aa4588`) es un modelo de lenguaje químico preentrenado de tipo causal, desarrollado por bisectgroup, orientado a la generación de moléculas representadas en formato SMILES. Está construido sobre la arquitectura `qwen3` de tipo transformer decoder-only y cuenta con 32.260.992 parámetros totales, lo que lo sitúa en la categoría de modelos compactos (~32M) aptos para inferencia en GPU de consumo.

El modelo se entrena bajo maximal-update parameterization (muP) con ancho base `d_base = 384`, un esquema que permite transferir hiperparámetros entre distintos anchos de modelo. Para este checkpoint concreto (`d_model = 384`), el multiplicador de readout muP es `logit_mult = 384 / 384 = 1`, por lo que no se aplica escalado efectivo en los logits. Su relevancia radica en ser un modelo especializado de dominio (química) con licencia Apache 2.0, lo que facilita su integración en pipelines de descubrimiento de fármacos y materiales.

El repositorio ocupa 1,5 GB y se distribuye en formato safetensors compatible con `transformers`, con soporte declarado para text-generation-inference y endpoints compatibles. No se especifican idiomas naturales soportados; el dominio principal es el lenguaje químico (SMILES).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (familia qwen3) |
| Parametros totales | 32.260.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: SMILES químico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal decoder-only de la familia `qwen3`, con 32,26 millones de parámetros y un ancho de modelo `d_model = 384`. El entrenamiento se realiza bajo maximal-update parameterization (muP) con ancho base `d_base = 384`, lo que implica que los logits deben escalarse como `logits = raw_logits * (384.0 / d_model)`. Para este checkpoint, el factor es 1,0, de modo que la inferencia directa con `AutoModelForCausalLM` no introduce distorsión en la temperatura efectiva; sin embargo, la model card advierte explícitamente de que otros checkpoints con `d_model != 384` requieren aplicar el multiplicador muP, y recomienda cargar siempre mediante `load_novomolgen`, que instala el hook de escalado de readout automáticamente.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El modelo se presenta como un checkpoint preentrenado de lenguaje químico para generación molecular, sin detalles adicionales sobre innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en dominio químico, específicamente cadenas SMILES que representan moléculas.
- Generación molecular condicionada (el sufijo `gpe` sugiere generación guiada por propiedades o prompts, aunque no se detalla en la información disponible).
- Modelado de lenguaje causal autoregresivo sobre secuencias SMILES.
- Compatibilidad con la librería `transformers` y con text-generation-inference / endpoints compatibles.
- Soporte de carga mediante la utilidad `load_novomolgen` del repositorio del autor, que aplica el escalado muP de readout.
- Capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio o multilingüismo natural: no disponibles en la información proporcionada.

## Casos de uso

- Generación de moléculas candidatas en descubrimiento de fármacos: el modelo puede muestrear SMILES válidos como punto de partida para cribado virtual, aprovechando su especialización en lenguaje químico y su tamaño compacto para generar grandes lotes en una sola GPU.
- Aumento de datos para modelos predictivos de propiedades: se pueden generar miles de SMILES sintéticos para entrenar o aumentar datasets de modelos de QSAR/QSPR, reduciendo la dependencia de bases de datos experimentales limitadas.
- Exploración de espacio químico en pipelines de diseño generativo: integrado como módulo de propuesta dentro de bucles de optimización (por ejemplo, optimización bayesiana o algoritmos genéticos) que filtran las moléculas generadas por propiedades calculadas.
- Fine-tuning específico de dominio: al ser un modelo de 32M parámetros con licencia Apache 2.0, es viable reentrenarlo o ajustarlo con datos propietarios de una organización (por ejemplo, SMILES de una librería interna) en hardware modesto.
- Prototipado rápido en investigación académica: su tamaño permite experimentar con arquitecturas muP, comparar anchos de modelo y validar hipótesis sobre generación molecular sin requerir clústeres de gran escala.
- Servicio de generación molecular en producción ligera: desplegado con TGI o endpoints compatibles, puede servir solicitudes de generación de SMILES con baja latencia en GPUs de consumo o incluso CPU, integrándose en APIs de quimioinformática.
- Educación y demostraciones de modelos de lenguaje de dominio: útil como ejemplo didáctico de especialización de un transformer pequeño en un lenguaje formal (SMILES) y de los efectos de muP en el escalado de logits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 130 MB solo para pesos (32,26M × 4 bytes), más overhead de activaciones y contexto; en la práctica, menos de 1 GB.
- VRAM estimada en fp16/bf16: aproximadamente 65 MB para pesos, más overhead; cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en cuantización de 8 bits: aproximadamente 33 MB para pesos; en 4 bits, aproximadamente 16 MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobrada; también es viable en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en todas las gamas actuales, e incluso en GPUs integradas con suficiente memoria.
- Opciones de despliegue: `transformers` (carga mediante `load_novomolgen`), text-generation-inference (declarado en tags), endpoints compatibles. No se confirma soporte de llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles; por el tamaño (32M) se espera una latencia muy baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen qwen3 32m smiles gpe | 32,26M | no disponible | SMILES / química | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas de generación molecular de ~30M | no disponible | no disponible | química | no disponible | no disponible |
| Alternativas de generación molecular de mayor tamaño | no disponible | no disponible | química | no disponible | no disponible |

No se dispone de información sobre modelos comparables concretos en la documentación proporcionada; la comparativa detallada con alternativas de la misma categoría queda como no disponible.

## Limitaciones y advertencias

- Riesgo de generar SMILES sintácticamente inválidos o químicamente inestables; se recomienda validación con herramientas de quimioinformática (RDKit u similares) antes de su uso en producción.
- La model card advierte de que no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador muP de readout en checkpoints con `d_model != 384`; para este checkpoint el factor es 1, pero se recomienda usar `load_novomolgen` para garantizar consistencia.
- No hay información sobre sesgos, composición del dataset de entrenamiento ni cobertura del espacio químico, por lo que puede haber sesgo hacia las clases de moléculas presentes en los datos de entrenamiento.
- No se especifican idiomas naturales soportados; el modelo está orientado a SMILES y no debe asumirse capacidad multilingüe conversacional.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero se debe conservar el aviso de licencia.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria; conviene evaluar su calidad empíricamente antes de adoptarlo.
- No se dispone de datos de benchmarks, por lo que el rendimiento real en tareas de generación molecular no está verificado públicamente.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_gpe_a3aa4588
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
