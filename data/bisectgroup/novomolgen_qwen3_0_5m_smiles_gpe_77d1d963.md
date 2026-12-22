# bisectgroup/NovoMolGen_qwen3_0_5m_smiles_gpe_77d1d963

## Resumen

NovoMolGen (`qwen3`) es un checkpoint de modelo de lenguaje químico preentrenado, publicado por bisectgroup, orientado a la generación de moléculas representadas en formato SMILES. El modelo emplea una arquitectura transformer de tipo Qwen3 con 528.512 parámetros totales y una anchura de modelo (`d_model`) de 64, lo que lo sitúa en la categoría de modelos extremadamente pequeños, diseñados para tareas especializadas de química computacional más que para propósito general.

Su relevancia técnica radica en que ha sido entrenado bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que exige aplicar un multiplicador de lectura (`logit_mult = 384 / 64 = 6`) para obtener una temperatura efectiva correcta al muestrear. El modelo se distribuye en formato safetensors bajo licencia Apache 2.0 y es compatible con la librería `transformers` y con text-generation-inference, aunque su uso correcto requiere cargarlo mediante la utilidad `load_novomolgen` del repositorio del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM) |
| Parametros totales | 528.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only con atención causal, configurado con una anchura de modelo (`d_model`) de 64 y 528.512 parámetros totales. El entrenamiento se realizó bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, una técnica que permite transferir hiperparámetros óptimos entre distintos anchos de modelo. Como consecuencia, la lectura de logits debe escalarse con `logit_mult = 384 / d_model = 6` para este checkpoint; de lo contrario, la temperatura efectiva del muestreo sería incorrecta.

La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo está especializado en generación de moléculas en notación SMILES, lo que sugiere un corpus de entrenamiento centrado en cadenas SMILES y datos químicos, aunque esta composición no se detalla en la información disponible.

## Capacidades

- Generación de texto especializada en notación SMILES para moléculas químicas.
- Generación de moléculas válidas en formato SMILES (tarea principal declarada en los tags: `molecular-generation`).
- Compatibilidad con la librería `transformers` y con text-generation-inference.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Generación de moléculas candidatas en descubrimiento de fármacos: el modelo puede muestrear cadenas SMILES como punto de partida para cribado virtual, aprovechando su especialización química y su reducido coste computacional.
- Aumento de datos para modelos de química: al ser un modelo de 528.512 parámetros, puede generar grandes volúmenes de SMILES sintéticos para ampliar datasets de entrenamiento de modelos mayores.
- Prototipado rápido de pipelines de generación molecular: su tamaño mínimo permite ejecutarlo en CPU o en GPU de gama baja, facilitando experimentos iterativos antes de escalar a modelos mayores.
- Integración en entornos de investigación con recursos limitados: adecuado para laboratorios académicos que necesitan un generador SMILES ligero sin infraestructura de GPU dedicada.
- Evaluación de técnicas muP: el checkpoint sirve como caso de estudio para validar la correcta aplicación del multiplicador de lectura `logit_mult = 384 / d_model` en modelos de anchura reducida.
- Generación condicionada en pipelines de diseño molecular: puede integrarse como componente generativo en flujos que combinen filtros de propiedades químicas (validez, solubilidad, toxicidad) con muestreo del modelo.
- Benchmarking de modelos químicos pequeños: útil como línea base para comparar modelos de generación molecular de distinto tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (528.512 parámetros en fp32 ocupan aproximadamente 2 MB de pesos); el consumo real vendrá dominado por el contexto y el framework.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en RTX 4090, A100, H100 y en GPUs de gama baja como RTX 3060.
- Cabe en consumer GPU: sí, en cualquier GPU consumer, e incluso en CPU.
- Opciones de despliegue: `transformers` (con la utilidad `load_novomolgen` del repositorio del autor para aplicar el escalado muP), text-generation-inference; llama.cpp, Ollama y vLLM no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia estructural, el checkpoint pertenece a la familia NovoMolGen (variantes `qwen3`) del mismo autor, pero no se detallan sus especificaciones ni resultados.

## Limitaciones y advertencias

- El muestreo directo con `AutoModelForCausalLM` sin aplicar el multiplicador muP (`logit_mult = 6`) produce logits con temperatura efectiva incorrecta; es obligatorio cargar el modelo mediante `load_novomolgen` para instalar el hook de escalado.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de 528.512 parámetros, la generación de SMILES puede producir cadenas inválidas o químicamente implausibles, por lo que se recomienda validación con herramientas de quimioinformática.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están declarados.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft; no obstante, el modelo no incluye garantías.
- Caveats para producción: el modelo tiene 12 descargas y 0 likes en el Hub, sin benchmarks publicados; su madurez y robustez en producción no están validadas. El tamaño del repo se reporta como 0.0 GB, lo que puede indicar metadatos incompletos.
- La model card no documenta el dataset de entrenamiento ni el proceso de evaluación, lo que limita la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_smiles_gpe_77d1d963
- Repositorio del autor (referenciado en la model card mediante `src.utils.runtime`): no disponible como URL directa en la información proporcionada.
- Paper, blog, demo o repositorio adicionales: no disponibles en la información proporcionada.
