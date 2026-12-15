# bisectgroup/NovoMolGen_qwen3_32m_smiles_gpe_1d7183af

## Resumen

NovoMolGen es un modelo de lenguaje químico preentrenado de la familia Qwen3, publicado por bisectgroup, especializado en generación de moléculas representadas como cadenas SMILES. Con 32,26 millones de parámetros y una arquitectura transformer de tipo decoder-only, está pensado como modelo base para tareas de diseño molecular computacional, no como un asistente generalista.

El checkpoint se ha entrenado bajo parameterización de actualización máxima (muP) con anchura base `d_base = 384`, lo que permite transferir hiperparámetros de entrenamiento entre distintos tamaños de la misma familia sin reajustar la temperatura efectiva de los logits. Esta característica lo hace relevante para equipos que quieran escalar el modelo o compararlo con variantes de mayor anchura dentro del mismo ecosistema.

El modelo se distribuye en formato safetensors bajo licencia Apache 2.0, es compatible con text-generation-inference y con la librería transformers, y su tamaño reducido (0,4 GB de repositorio) permite ejecutarlo en hardware modesto, incluidas GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 32.260.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio químico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en configuración decoder-only, con una anchura de modelo `d_model = 384` y 32,26 millones de parámetros totales. Se ha entrenado bajo parameterización muP (maximal-update parameterization) con anchura base `d_base = 384`, lo que implica que la escala del readout de logits debe multiplicarse por `384 / d_model`. Para este checkpoint concreto, `d_model = 384`, por lo que el multiplicador de logits es 1.

La model card advierte explícitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de readout muP, ya que en anchuras distintas de 384 la temperatura efectiva de los logits sería incorrecta. El cargador recomendado es `load_novomolgen`, que instala automáticamente el hook de escalado. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de cadenas SMILES válidas para representar moléculas.
- Modelado de lenguaje químico de dominio específico (checkpoint preentrenado de NovoMolGen).
- Compatibilidad con transformers y text-generation-inference.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- Soporte de muP para escalado de hiperparámetros entre anchuras.
- No se ha documentado soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Generación de librerías virtuales de moléculas: el modelo puede muestrear cientos o miles de cadenas SMILES como punto de partida para cribado virtual, aprovechando su entrenamiento específico en lenguaje químico.
- Filtrado previo en pipelines de descubrimiento de fármacos: generar candidatos y pasarlos a validadores de validez SMILES y reglas de Lipinski antes de simulaciones más costosas.
- Aumento de datos para modelos predictivos de propiedades: producir moléculas sintéticas que amplíen datasets pequeños de actividad o solubilidad.
- Experimentos de escalado muP: servir como punto de partida de 32M para comparar con variantes de mayor anchura bajo la misma parameterización, sin reajustar hiperparámetros.
- Prototipado en entornos con recursos limitados: al ocupar 0,4 GB en safetensors, permite iterar en GPU de consumo o incluso en CPU para validaciones rápidas de formato SMILES.
- Investigación en modelos de lenguaje de dominio: base para fine-tuning supervisado en tareas químicas específicas (predicción de propiedades, retrosíntesis, generación condicionada).
- Docencia y demostraciones: ejemplo compacto de modelo de lenguaje especializado con parameterización muP y flujo de carga personalizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 130 MB de pesos (32,26M × 4 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 65 MB de pesos.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- GPU recomendadas: no se requiere hardware de datacenter; A100/H100 no son necesarios para inferencia.
- Opciones de despliegue: transformers (con `load_novomolgen` para aplicar el escalado muP), text-generation-inference (tag `text-generation-inference`), endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen qwen3 32m (este) | 32,26M | no disponible | Apache 2.0 | Hugging Face |
| Modelos SMILES de dominio (p. ej. ChemGPT, MolGPT) | no disponible | no disponible | variable | no disponible en la información |
| Qwen3 base de tamano similar | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de generar SMILES sintácticamente inválidos o químicamente inestables; se recomienda validación con RDKit u herramientas equivalentes.
- La model card advierte de que no se debe muestrear con `AutoModelForCausalLM` sin aplicar el multiplicador muP (`384 / d_model`), lo que puede producir temperaturas efectivas incorrectas en anchuras distintas de 384.
- No hay información sobre sesgos, idiomas soportados ni composición del dataset de entrenamiento.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar avisos de terceros si se deriva de Qwen3.
- Modelo de dominio químico: no es adecuado como asistente conversacional general ni para tareas fuera de generación molecular.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un modelo recién publicado y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_gpe_1d7183af
- Repositorio de código referenciado en la model card (`src.utils.runtime`, `load_novomolgen`): no disponible como URL en la información proporcionada.
- Paper, blog o demo: no disponibles en la información proporcionada.
