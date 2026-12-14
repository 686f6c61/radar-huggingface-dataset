# joshuapenman/semantic-overlays-adapters

## Resumen

Semantic Overlays adapters es un conjunto de checkpoints de adaptadores entrenados que acompañan al artículo "Semantic Overlays: Mitigating Prompt Injection with Annotations Beyond Tokens and Steering Vectors" (arXiv:2608.23873). No es un modelo de lenguaje autónomo, sino una colección de stacks de adaptadores SwiGLU por capa que se aplican sobre el flujo residual de un modelo base congelado (Qwen3.5-9B o Llama-3.1-8B-Instruct) en posiciones de prefill marcadas explícitamente. El modelo base nunca se modifica ni se distribuye en este repositorio.

La propuesta técnica es una defensa contra la inyección de prompts basada en anotaciones semánticas fuera del vocabulario de tokens: el endpoint de servicio aplica un overlay únicamente donde la máscara de spans de la petición lo indica, de modo que las peticiones sin span marcado reproducen exactamente el comportamiento del modelo base congelado. El repositorio incluye los conjuntos de overlays que sirve la demo web del artículo, con lo que las evaluaciones del paper pueden reproducirse sin reentrenar.

El interés actual reside en que ofrece una vía de mitigación de prompt injection que no requiere reentrenar el modelo completo ni depender exclusivamente de filtros de entrada o de vectores de steering globales. El tamaño del repositorio es de 2,9 GB y la licencia de los pesos de los adaptadores es MIT, aunque el uso efectivo queda condicionado por las licencias de los modelos base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptadores SwiGLU por capa aplicados al flujo residual de un transformer congelado (no es un modelo completo) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en |
| Licencia | MIT (adaptadores); modelos base bajo Apache 2.0 y Llama 3.1 Community License |
| Formato de pesos | .pt (PyTorch); ficheros phrases.pt con embeddings de condicionamiento congelados |

## Arquitectura y entrenamiento

Cada overlay es una pila de adaptadores SwiGLU pequeños, uno por capa, que se suman al flujo residual del modelo base congelado en las posiciones de prefill que la máscara de spans de la petición marca. El modelo base no se altera: los adaptadores se cargan como plugin de vLLM y el registro de adaptadores en `infra/goggled_vllm.py` mapea cada directorio a su nombre de servicio (`inject`, `qover`, `plr`, `behav`). Los conjuntos condicionados por embedding incluyen un fichero `phrases.pt` con los embeddings de condicionamiento congelados que se cargan junto a los pesos.

El repositorio contiene seis conjuntos: dos overlays "do-not-execute" para Qwen3.5-9B (v1 y v2), un overlay "do-not-execute" para Llama-3.1-8B-Instruct como replicación, un conjunto de doce marcas visuales (3 tipos de marca x 4 colores) condicionado por embedding, un conjunto de cuatro lenguajes de programación asertados (Python, JavaScript, Ruby, C) y un conjunto de doce instrucciones transportadas (formatos, lenguajes, comportamientos). La diferencia entre las dos versiones para Qwen3.5-9B es relevante: la v1 tiene adaptador en todas las capas y el de la primera capa degrada la copia literal (86,6% de 500 spans retenidos devueltos exactamente, frente a 98,4% del modelo congelado; 1,3% en cadenas de tokens aleatorios). La v2 elimina ese adaptador (`active_layers` = 1-31, con el peso de salida de la capa 0 a cero) y sustituye un cuarto de los ejemplos de copia literal por cadenas de alta entropía; copia los 500 spans exactamente con la misma robustez frente a inyección. Los overlays "do-not-execute" se entrenaron sobre el corpus publicado como `semantic-overlays-injection`.

## Capacidades

- Mitigación de prompt injection: aplica una anotación semántica de "no ejecutar" sobre spans marcados del prompt, sin modificar el modelo base.
- Anotación de marcas visuales: doce marcas (3 tipos x 4 colores) condicionadas por embedding para señalar regiones del contexto.
- Anotación de lenguajes de programación: cuatro lenguajes asertados (Python, JavaScript, Ruby, C) sobre fragmentos marcados.
- Transporte de instrucciones: doce instrucciones llevadas (formatos, lenguajes, comportamientos) mediante overlay.
- Preservación del comportamiento base: las peticiones sin span marcado reproducen exactamente el modelo congelado.
- Copia literal fiable en la versión v2: 500 de 500 spans retenidos devueltos exactamente.
- Integración con vLLM mediante plugin de servicio.
- No incluye tool calling, agentes, visión, audio ni modo de razonamiento propios; esas capacidades dependen del modelo base.

## Casos de uso

- Defensa en pipelines de agentes con contenido no confiable: el overlay "do-not-execute" marca los spans procedentes de documentos recuperados o de herramientas externas, de modo que el modelo base congelado no ejecute instrucciones incrustadas en ellos, manteniendo intacto el resto de la petición.
- Replicación de evaluaciones de seguridad: los checkpoints permiten reproducir las evaluaciones del paper sin reentrenar, cargándolos en el volumen de servicio del repositorio compañero y desplegando con `modal deploy infra/goggled_vllm.py`.
- Servicio con vLLM en producción: el plugin aplica el overlay solo donde la máscara de spans lo indica, por lo que se puede añadir la defensa a un endpoint existente sin cambiar el modelo servido ni el tokenizador.
- Etiquetado semántico de regiones del contexto: el conjunto `qover` permite marcar visualmente fragmentos del prompt con doce marcas distintas, útil para separar instrucciones del sistema, datos de usuario y contenido recuperado dentro de una misma ventana.
- Análisis de código con contexto delimitado: el conjunto `rosetta-v3d` aserta el lenguaje de un fragmento (Python, JavaScript, Ruby o C) sobre el span marcado, lo que ayuda en tareas de revisión o generación de código cuando el contexto mezcla lenguajes.
- Investigación en interpretabilidad y steering: al ser adaptadores por capa sobre un modelo congelado, permiten estudiar el efecto de intervenciones localizadas en el flujo residual sin reentrenar y comparando contra el modelo base exacto.
- Validación de robustez frente a inyección: el corpus `semantic-overlays-injection` y los dos checkpoints de Qwen3.5-9B permiten medir el coste en copia literal de distintas configuraciones de capas activas.

## Benchmarks y rendimiento

Los únicos datos cuantitativos publicados en la información disponible son las métricas de copia literal de los dos checkpoints de Qwen3.5-9B sobre 500 spans retenidos:

| Configuración | Spans copiados exactamente | Cadenas de tokens aleatorios | Capas activas |
|---|---|---|---|
| Modelo congelado (referencia) | 98,4% | no disponible | no aplica |
| Overlay v1 (`injv2b-ss-6x-per4`) | 86,6% | 1,3% | todas |
| Overlay v2 (`injv2b-ss-rk-L1-31`) | 100% (500/500) | no disponible | 1-31 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de robustez frente a inyección en forma de tabla numérica.

## Requisitos de hardware

- El repositorio ocupa 2,9 GB y contiene únicamente los adaptadores; el modelo base (Qwen3.5-9B o Llama-3.1-8B-Instruct) debe obtenerse por separado y suma su propio peso en VRAM.
- VRAM estimada para el modelo base de 9B en precisión de 16 bits: aproximadamente 18 GB solo para pesos, más caché KV y activaciones; en el caso de 8B, aproximadamente 16 GB.
- GPU recomendadas: A100 40/80 GB o H100 para servicio con vLLM y lotes concurrentes; una RTX 4090 de 24 GB puede alojar el base de 8-9B en 16 bits con contexto limitado, y con cuantización del base en 8 bits o 4 bits el margen aumenta, aunque la cuantización del base no está documentada en este repositorio.
- Despliegue: el repositorio compañero proporciona un plugin de vLLM (`infra/goggled_vllm.py`) y flujo de despliegue con Modal (`modal volume put goggles-data checkpoints /checkpoints`, `modal deploy infra/goggled_vllm.py`). No se documentan opciones para llama.cpp, Ollama ni TGI, y los pesos en .pt no son directamente compatibles con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Enfoque | Tipo de intervención | Modelo base | Requiere reentrenar | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Semantic Overlays adapters | Adaptadores SwiGLU por capa sobre flujo residual, activados por máscara de spans | Qwen3.5-9B, Llama-3.1-8B-Instruct | No | MIT (adaptadores) | Hugging Face, repo de código y demo |
| Vectores de steering convencionales | Vector de dirección global añadido en activaciones | Cualquiera | No | depende de la implementación | no disponible en esta información |
| Filtrado de entrada / clasificadores de prompt injection | Modelo discriminativo externo sobre el texto | No aplica | Sí (el clasificador) | no disponible | no disponible en esta información |
| Fine-tuning completo con datos de inyección | Actualización de todos los pesos | Cualquiera | Sí | depende del base | no disponible en esta información |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el modelo base congelado correspondiente los adaptadores no funcionan, y cada checkpoint solo opera con su base específico (Qwen3.5-9B o Llama-3.1-8B-Instruct).
- El uso comercial de los adaptadores es MIT, pero el del sistema completo queda sujeto a la licencia del base: Apache 2.0 para Qwen3.5-9B y Llama 3.1 Community License para Llama-3.1-8B-Instruct, con sus restricciones propias.
- Solo se declara soporte de inglés (`en`); no hay evidencia de comportamiento en otros idiomas.
- La versión v1 del overlay de Qwen3.5-9B degrada la copia literal de forma sustancial (86,6% frente a 98,4%), por lo que está superseded por la v2; usar v1 en producción implica ese coste.
- La defensa depende de que la máscara de spans se construya correctamente: si el contenido no confiable no se marca, el overlay no se aplica y el comportamiento es el del modelo base sin protección.
- No se han publicado en la información disponible métricas de tasa de éxito de inyección bloqueada, falsos positivos ni degradación en tareas generales.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; son los del modelo base subyacente.
- El repositorio tiene 0 descargas y 0 likes, y no declara pipeline; no hay evidencia de uso en producción por terceros.
- Los pesos en formato .pt requieren el stack de servicio del repositorio compañero; no hay convertidores documentados a otros formatos de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/joshuapenman/semantic-overlays-adapters
- Artículo: https://arxiv.org/abs/2608.23873
- Código: https://github.com/JoshuaSP/semantic-overlays
- Corpus de entrenamiento: https://huggingface.co/datasets/joshuapenman/semantic-overlays-injection
- Demo interactiva: https://semantic-overlays.vercel.app
