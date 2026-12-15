# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_44b7326f

## Resumen
NovoMolGen_qwen3_32m_smiles_atomwise_44b7326f es un checkpoint preentrenado de un modelo de lenguaje químico de la familia NovoMolGen, desarrollado por bisectgroup y construido sobre la arquitectura Qwen3. Con 31.928.064 parámetros (~32 M) y una anchura de modelo (`d_model`) de 384, está especializado en la generación de moléculas representadas en formato SMILES y en tareas de química computacional.

El modelo se ha entrenado bajo parameterización de actualización máxima (muP) con anchura base `d_base = 384`, lo que permite escalar hiperparámetros de forma consistente entre distintos tamaños de la familia. Resuelve el problema de generar representaciones moleculares válidas y coherentes dentro de un pipeline de descubrimiento de fármacos o diseño molecular asistido por IA.

Es relevante porque los modelos de lenguaje especializados en química de tamaño reducido (~32 M) permiten inferencia muy económica en GPU de consumo o incluso CPU, manteniendo la compatibilidad con el ecosistema `transformers` y con TGI. El checkpoint se publica bajo licencia Apache 2.0, lo que facilita su uso comercial e integración en herramientas de quimioinformática.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM) |
| Parametros totales | 31.928.064 (~32 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/otros no publicadas) |
| Idiomas soportados | no disponible (dominio químico, SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Qwen3 de transformer causal para generación de texto, con `d_model = 384` y ~32 millones de parámetros totales. Está entrenado bajo parameterización muP (`maximal-update parameterization`) con anchura base `d_base = 384`, lo que implica que la lectura de logits debe escalarse como `logits = raw_logits * (384.0 / d_model)`. Para este checkpoint concreto, `logit_mult = 384 / 384 = 1`, por lo que no hay reescalado efectivo en inferencia, pero el autor advierte que debe cargarse mediante `load_novomolgen` (que instala el hook de escalado de lectura muP) para mantener la coherencia con el resto de la familia y evitar temperaturas efectivas incorrectas en anchuras distintas.

El dominio de entrenamiento es químico y molecular, con representación de moléculas en SMILES y un enfoque "atomwise" indicado en el nombre del checkpoint. No se proporcionan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO. La librería declarada es `transformers`, y el modelo es compatible con `text-generation-inference` y endpoints.

## Capacidades
- Generación de texto especializada en representaciones moleculares SMILES.
- Generación de moléculas válidas en formato SMILES para tareas de diseño molecular.
- Modelado de lenguaje causal sobre secuencias químicas (enfoque atomwise).
- Compatible con la librería `transformers` y con `text-generation-inference`.
- Soporte de carga mediante la utilidad `load_novomolgen` con escalado muP de lectura.
- Capacidades multilingües: no disponible (dominio químico).
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso o modo agente: no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso
- Generación de bibliotecas de moléculas candidatas: el modelo puede muestrear SMILES válidos para construir librerías virtuales que se filtran posteriormente con descriptores fisicoquímicos o docking, aprovechando su tamaño reducido para generar grandes volúmenes en GPU de consumo.
- Filtrado y priorización en pipelines de descubrimiento de fármacos: se integra como generador previo a etapas de scoring (QSAR, ADMET) dentro de un flujo de quimioinformática, generando candidatos que luego se evalúan con RDKit.
- Aumento de datos para entrenamiento de modelos predictivos: puede generar variantes moleculares sintéticas para ampliar datasets de propiedades químicas en modelos downstream de regresión o clasificación.
- Exploración de espacio químico en investigación académica: al ser un modelo de ~32 M bajo Apache 2.0, es adecuado para experimentos reproducibles en entornos con recursos limitados, incluyendo ejecución en CPU o GPU modesta.
- Integración en servicios de generación vía TGI: al ser compatible con `text-generation-inference` y endpoints, puede desplegarse como microservicio interno que reciba prompts y devuelva SMILES generados.
- Prototipado de asistentes de quimioinformática: puede servir como componente generativo en herramientas que sugieran estructuras a partir de descripciones textuales o condiciones de reacción, siempre con validación posterior mediante herramientas de química.
- Benchmarking y estudios de escalado muP: al formar parte de una familia con distintos tamaños y anchuras, es útil para validar el comportamiento de transferencia de hiperparámetros bajo muP en dominios científicos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: ~128 MB solo para pesos (32 M × 4 bytes), más overhead de activaciones y KV cache; en la práctica cabe holgadamente en cualquier GPU.
- VRAM estimada en fp16/bf16: ~64 MB para pesos, más overhead; apto para GPU de consumo muy modestas e incluso CPU.
- GPU recomendadas: no se especifican en la información; por tamaño, cualquier GPU consumer (GTX 16xx, RTX 20xx/30xx/40xx) o incluso CPU es suficiente. GPU de datacenter (A100, H100) resultan sobredimensionadas para inferencia individual, aunque pueden usarse para generación masiva en batch.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos ~1 GB de VRAM libre, y previsiblemente en CPU.
- Opciones de despliegue: `transformers` (carga mediante `load_novomolgen`), `text-generation-inference` (TGI) y endpoints compatibles. No se indica soporte explícito para llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone en la información proporcionada de datos de rendimiento ni de modelos comparables de la misma familia o dominio. Como referencia estructural, el checkpoint pertenece a la familia NovoMolGen basada en Qwen3, con anchura base `d_base = 384` y parameterización muP; no se han facilitado cifras de benchmarks ni comparativas con alternativas de generación molecular (por ejemplo, otros modelos químicos de tamaño similar), por lo que la comparativa cuantitativa se considera no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_32m_smiles_atomwise_44b7326f | ~32 M | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Riesgo de generar SMILES sintácticamente inválidos o químicamente inestables; se recomienda validación con RDKit u otras herramientas antes de cualquier uso downstream.
- Sesgos de dominio: entrenado específicamente en química molecular (SMILES, enfoque atomwise); su comportamiento fuera de ese dominio no está caracterizado.
- Limitaciones de contexto: la longitud de contexto no está documentada, por lo que no se debe asumir una ventana amplia en producción.
- Restricción técnica importante: no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de lectura muP (`logit_mult = 384 / d_model`); para este checkpoint `logit_mult = 1`, pero debe cargarse vía `load_novomolgen` para mantener coherencia con la familia.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; revisar obligaciones de la licencia en producto.
- No se han publicado benchmarks ni evaluaciones de seguridad, toxicidad o robustez; el modelo no está alineado explícitamente con RLHF/DPO según la información disponible.
- Checkpoint con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.
- Idiomas soportados no documentados; no asumir capacidades multilingües.

## Enlaces
- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_44b7326f
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
