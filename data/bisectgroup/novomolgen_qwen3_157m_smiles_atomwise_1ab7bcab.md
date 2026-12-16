# bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_1ab7bcab

## Resumen

NovoMolGen_qwen3_157m_smiles_atomwise_1ab7bcab es un checkpoint de lenguaje químico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup y construido sobre la arquitectura Qwen3. Con 158.240.256 parámetros totales y una anchura de modelo (`d_model`) de 768, el modelo está especializado en generación de moléculas representadas como cadenas SMILES mediante un enfoque atomwise. Se distribuye en formato safetensors bajo licencia Apache 2.0 y es compatible con la librería transformers.

El aspecto más relevante de este checkpoint es que se ha entrenado bajo maximal-update parameterization (muP) con anchura base `d_base = 384`. Esto implica que la lectura final de logits debe escalarse por `logit_mult = 384 / d_model = 0.5`; de lo contrario, la temperatura efectiva durante el muestreo será incorrecta. El autor advierte explícitamente de que no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar ese multiplicador, y recomienda cargar el modelo mediante `load_novomolgen`, que instala automáticamente el hook de escalado de la readout.

El modelo está orientado a aplicaciones de química computacional y descubrimiento de fármacos, donde la generación controlada de moléculas válidas es una tarea central. Su tamaño compacto (157M) lo hace adecuado para despliegue en hardware modesto y para experimentación rápida, aunque la información pública disponible sobre el checkpoint es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer causal, `d_model = 768`) |
| Parametros totales | 158.240.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio químico, no multilingüe general) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tarea | text-generation (generación de SMILES) |
| Parametrizacion | muP con `d_base = 384`, `logit_mult = 0.5` |
| Tamano del repo | 0.6 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal decoder-only, con una anchura de modelo de 768 dimensiones y 158.240.256 parámetros. Está adaptado al dominio químico mediante un enfoque atomwise sobre representaciones SMILES, lo que implica que la tokenización y el objetivo de entrenamiento están orientados a la generación de moléculas válidas a nivel de átomo.

El entrenamiento se realizó bajo maximal-update parameterization (muP) con anchura base `d_base = 384`. Esta parametrización permite transferir hiperparámetros óptimos entre distintos anchos de modelo, pero exige escalar la readout de logits por `384 / d_model`. Para este checkpoint, con `d_model = 768`, el multiplicador es 0.5. El autor no proporciona en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto especializada en cadenas SMILES para representación de moléculas.
- Generación de moléculas bajo un enfoque atomwise, orientado a la validez química de la salida.
- Modelo de dominio químico: no está pensado para conversación general ni para tareas fuera del ámbito molecular.
- Compatibilidad con la librería transformers y con text-generation-inference (según los tags del Hub).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles; el modelo opera sobre el alfabeto SMILES, no sobre lenguaje natural multilingüe.

## Casos de uso

- Generación de librerías moleculares para cribado virtual: el modelo puede muestrear un gran número de cadenas SMILES candidatas que después se filtran por propiedades fisicoquímicas y se evalúan in silico, acelerando la exploración del espacio químico.
- Diseño de novo de moléculas en descubrimiento de fármacos: partiendo de un prompt o prefijo SMILES, el modelo completa estructuras que pueden servir como puntos de partida para optimización posterior.
- Aumento de datos para modelos de química: generar moléculas sintéticas válidas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (ADMET, solubilidad, toxicidad).
- Exploración de análogos estructurales: dado un esqueleto o fragmento SMILES, generar variantes que mantengan el núcleo farmacóforo y exploren modificaciones periféricas.
- Integración en pipelines de quimioinformática: al cargarse con `load_novomolgen` y respetar el escalado muP, puede insertarse en flujos automáticos de generación y validación con RDKit u otras herramientas.
- Prototipado e investigación académica: su tamaño de 157M parámetros permite experimentar con fine-tuning y análisis de representaciones en hardware de gama media, útil para estudiar tokenización atomwise y parametrización muP en modelos químicos.
- Generación condicionada en entornos de bajo recurso: el checkpoint cabe en GPUs de consumo, lo que facilita su uso en laboratorios con recursos limitados para tareas de generación molecular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 0.63 GB solo de pesos, más overhead de activaciones y KV cache; en la práctica, alrededor de 1-2 GB.
- En fp16/bf16: aproximadamente 0.32 GB de pesos; el modelo cabe holgadamente en cualquier GPU consumer.
- En cuantización de 8 bits: aproximadamente 0.16 GB de pesos.
- En cuantización de 4 bits: aproximadamente 0.08 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está claramente sobredimensionado para GPUs de gama alta.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para inferencia con latencia moderada.
- Opciones de despliegue: transformers (carga mediante `load_novomolgen`), text-generation-inference (según tags), endpoints compatibles. No se documenta soporte explícito para llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_157m_smiles_atomwise_1ab7bcab | 158M | no disponible | Generación molecular (SMILES, atomwise) | Apache 2.0 | Hugging Face (bisectgroup) |
| Modelos químicos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos sobre modelos comparables de la misma categoría (modelos de lenguaje químico para generación de SMILES) que permitan una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- El muestreo directo con `AutoModelForCausalLM` sin aplicar el multiplicador muP (`logit_mult = 0.5` para `d_model = 768`) produce logits con temperatura efectiva incorrecta; es obligatorio usar `load_novomolgen` o aplicar el escalado manualmente.
- El modelo está especializado en química molecular; no es adecuado para tareas generales de lenguaje natural, razonamiento o código.
- No se documentan datos sobre sesgos, tasas de alucinación ni validez química de las moléculas generadas; en producción debe validarse cada SMILES con herramientas quimioinformáticas (por ejemplo, RDKit) antes de su uso.
- La información sobre longitud de contexto, idiomas y cuantizaciones no está disponible, lo que dificulta planificar despliegues con requisitos estrictos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad o seguridad de las moléculas generadas.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una validación comunitaria muy limitada; conviene tratarlo como modelo experimental.
- No se documenta si el modelo ha pasado por procesos de alineación (RLHF/DPO) ni filtros de seguridad para moléculas peligrosas; en aplicaciones sensibles debe añadirse una capa de filtrado propia.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_1ab7bcab
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
