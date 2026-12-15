# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_6b9d6c29

## Resumen

NovoMolGen es un checkpoint de lenguaje químico preentrenado por bisectgroup, construido sobre la arquitectura Qwen3 y especializado en generación de moléculas representadas como cadenas SMILES. El modelo tiene 4.755.840 parámetros totales y un tamaño de repositorio de 0,2 GB, lo que lo sitúa en la categoría de modelos muy pequeños orientados a dominios científicos específicos.

La característica técnica más destacable es que se entrenó bajo parameterización de actualización máxima (muP) con ancho base `d_base = 384`. Para este checkpoint, con `d_model = 192`, la multiplicación del readout de logits es `logit_mult = 384 / 192 = 2`. Esto implica que no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de muP, ya que la temperatura efectiva de los logits sería incorrecta.

El modelo se distribuye bajo licencia Apache 2.0, en formato safetensors, y es compatible con text-generation-inference y endpoints. Está pensado para tareas de generación molecular en pipelines de química computacional, no como un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Qwen3, con parameterización muP |
| Parametros totales | 4.755.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (dominio químico, cadenas SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only con mecanismos de atención estándar, adaptado aquí a un dominio químico mediante representación SMILES. El entrenamiento se realizó bajo parameterización de actualización máxima (muP), una técnica que permite transferir hiperparámetros óptimos entre anchos de modelo; en concreto, el checkpoint se entrenó con ancho base `d_base = 384` y se instancia con `d_model = 192`, lo que exige aplicar un multiplicador de readout de `logit_mult = 384 / 192 = 2` sobre los logits brutos.

El nombre del checkpoint (`smiles_atomwise_6b9d6c29`) sugiere un entrenamiento atom-wise sobre cadenas SMILES, aunque no se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto especializado en química: produce cadenas SMILES válidas como representación de moléculas.
- Generación molecular condicionada por prefijo o prompt químico.
- Modelado de lenguaje sobre vocabulario químico (tokens atómicos y de enlace).
- Compatible con `text-generation-inference` y endpoints de Hugging Face.
- Capacidad de tool calling: no disponible.
- Razonamiento multi-paso o modo agente: no disponible.
- Capacidades multilingües: no disponible (dominio SMILES).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Generación de librerías de moléculas candidatas: el modelo puede muestrear cadenas SMILES a partir de un prompt químico para alimentar cribados virtuales en descubrimiento de fármacos, aprovechando su especialización atómica en el vocabulario SMILES.
- Filtrado y priorización de compuestos: integrado en un pipeline de quimioinformática, el modelo puede puntuar o completar fragmentos moleculares para priorizar candidatos antes de simulaciones de docking.
- Aumento de datos para modelos predictivos de propiedades: se pueden generar variantes SMILES sintéticas para entrenar modelos downstream de predicción de solubilidad, toxicidad o afinidad.
- Exploración de espacio químico: muestreo controlado por temperatura para explorar regiones del espacio químico no cubiertas por bases de datos existentes.
- Prototipado de pipelines de generación molecular: su tamaño reducido (4,7 M de parámetros) permite experimentar rápidamente con decodificación y escalado muP en entornos de desarrollo.
- Educación e investigación en modelos de lenguaje científicos: útil como caso de estudio de parameterización muP aplicada a dominios especializados, con un coste computacional mínimo.
- Integración en servicios de generación con TGI: al ser compatible con text-generation-inference y endpoints, puede desplegarse como microservicio de generación molecular dentro de una plataforma química.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (4,7 M de parámetros, ~19 MB de pesos), y del orden de decenas de MB en fp16/bf16. El repositorio completo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; también funciona en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en GPUs de datacenter (A100, H100) con un uso de memoria despreciable.
- Opciones de despliegue: `transformers` con `load_novomolgen` (obligatorio para aplicar el multiplicador muP), `text-generation-inference` y endpoints de Hugging Face. No se documenta soporte para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo se espera una latencia muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen (este checkpoint) | 4,76 M | no disponible | Apache 2.0 | Hugging Face |
| Modelos de generación SMILES comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- **Escalado muP obligatorio**: no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar `logit_mult = 384 / 192 = 2`; de lo contrario, la temperatura efectiva de los logits será incorrecta. Es imprescindible cargar mediante `load_novomolgen`.
- Sesgos conocidos: no disponible; al ser un modelo de dominio químico entrenado sobre un dataset no documentado, puede reflejar sesgos del corpus SMILES utilizado.
- Riesgo de alucinación: puede generar cadenas SMILES sintácticamente inválidas o químicamente inestables; se recomienda validación con RDKit u otra herramienta quimioinformática antes de usar las moléculas generadas.
- Limitaciones de contexto o idioma: no se documenta la longitud de contexto; el modelo está especializado en SMILES y no debe usarse para texto general.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios.
- Caveats para producción: el modelo es muy pequeño (4,7 M de parámetros), por lo que su calidad en generación molecular será limitada en comparación con modelos químicos de mayor escala; el código de carga (`src.utils.runtime`) no forma parte del repositorio estándar de transformers y debe obtenerse del proyecto NovoMolGen.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_6b9d6c29
- Repositorio del proyecto NovoMolGen: no disponible
- Paper: no disponible
- Blog o demo: no disponible
