# DeepNeuralNotWork/Qwen2.5-0.5B-Instruct-Broken-q0f16-MLC

## Resumen

Qwen2.5-0.5B-Instruct-Broken-q0f16-MLC es una version deliberadamente perturbada del modelo Qwen2.5-0.5B-Instruct de Alibaba Qwen, publicada por el usuario DeepNeuralNotWork. El autor describe el proceso como un "network-bending": una perturbacion LoRA aplicada a todas las proyecciones de atencion y MLP, evolucionada y horneada en los pesos finales. Las capas de salida y los embeddings permanecen intactos, de modo que el modelo conserva el layout de pesos atados del original y puede ejecutarse con la libreria preconstruida de WebLLM para Qwen2.5-0.5B-Instruct en formato q0f16.

El proposito declarado es generar salidas anomalas o degradadas de forma intencionada. No se trata de un modelo para produccion ni de una mejora del original: es un artefacto de experimentacion sobre el que el autor advierte explicitamente que debe esperarse un comportamiento extrano. El repositorio ocupa 1,0 GB y esta empaquetado para MLC-LLM y WebLLM, lo que permite ejecutarlo en el navegador mediante WebGPU.

La relevancia de esta ficha es acotada: sirve como caso de estudio de perturbacion de pesos y de despliegue de modelos en el navegador, pero no debe confundirse con el modelo base Qwen2.5-0.5B-Instruct, que si es un modelo instructivo funcional. Cualquier evaluacion de capacidades debe remitirse al modelo original, no a esta variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), pesos perturbados con LoRA horneada en proyecciones de atencion y MLP |
| Parametros totales | 0,5 mil millones (heredados del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta 32 768 tokens, dato no confirmado para esta variante) |
| Tipos de cuantizacion | q0f16 (sin cuantizacion, float16) segun el nombre y la model card |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLC-LLM (artefacto compilado para WebLLM, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-0.5B-Instruct: un transformer decoder-only con atencion causal, normalizacion RMSNorm, activacion SwiGLU y embeddings atados a la capa de salida. Sobre esa base, el autor aplica una perturbacion LoRA a cada proyeccion de atencion y de MLP, la evoluciona y la integra en los pesos finales. El fichero `stemma2a_bake.json` del repositorio registra los detalles de lo horneado, aunque su contenido no se detalla en la informacion disponible.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens, el proceso de optimizacion ni si se aplico RLHF o DPO en esta variante. La unica innovacion tecnica documentada es el propio mecanismo de "bending" y el empaquetado en formato MLC q0f16 para ejecucion en navegador con WebGPU a traves de WebLLM. No se mencionan tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto: tecnicamente puede generar texto, pero el autor advierte de salidas extranas y degradadas.
- Razonamiento, codigo y matematicas: no evaluadas y previsiblemente deterioradas respecto al modelo base por la perturbacion.
- Tool calling / function calling: no documentado para esta variante.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: ejecucion en navegador mediante WebLLM y WebGPU; no se declaran modos de pensamiento, vision ni audio.
- Capacidad experimental: servir como banco de pruebas de perturbacion de pesos y de despliegue MLC/WebLLM.

## Casos de uso

- Investigacion sobre robustez: estudiar como una perturbacion LoRA horneada en todas las proyecciones afecta a la coherencia de las salidas, comparando con el modelo base en las mismas prompts.
- Pruebas de despliegue en navegador: validar la integracion de un artefacto MLC q0f16 con WebLLM y WebGPU usando el ejemplo de codigo de la model card, sin depender de servidores.
- Demostraciones educativas: ilustrar el efecto de alterar pesos de atencion y MLP en un modelo pequeno de 0,5 mil millones de parametros.
- Generacion de texto degenerado controlado: producir salidas anomalas para tests de sistemas de filtrado, moderacion o deteccion de calidad.
- Benchmarking de pipelines MLC: medir tiempos de carga y ejecucion de un artefacto de 1,0 GB en distintos navegadores y GPUs integradas.
- Pruebas de regresion de herramientas: verificar que una aplicacion que consume modelos WebLLM maneja correctamente respuestas de baja calidad o incoherentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por el tamano del repositorio (1,0 GB en q0f16) se puede inferir un requisito de memoria en torno a 1 GB para los pesos, sin contar overhead del runtime.
- GPU recomendadas: no especificadas por el autor; el destino principal es la ejecucion en navegador con WebGPU, por lo que depende de la GPU del cliente.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con soporte WebGPU y al menos 2 GB de memoria disponible, aunque no hay datos oficiales.
- Opciones de despliegue: WebLLM (via MLC-LLM) en navegador; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-Broken-q0f16-MLC | 0,5 mil millones | no disponible | Perturbado intencionadamente | Apache 2.0 | MLC q0f16 |
| Qwen2.5-0.5B-Instruct (original) | 0,5 mil millones | 32 768 tokens | Funcional | Apache 2.0 | safetensors, GGUF, MLC |
| Qwen2.5-1.5B-Instruct | 1,5 mil millones | 32 768 tokens | Funcional | Apache 2.0 | safetensors, GGUF, MLC |

La comparativa relevante es contra el modelo base, del que esta variante hereda tamano y licencia pero no el comportamiento. No se dispone de datos de rendimiento de la variante perturbada para comparar metricas.

## Limitaciones y advertencias

- El autor advierte explicitamente de salidas extranas y degradadas: no es apto para uso en produccion.
- Riesgo elevado de alucinacion y de respuestas incoherentes por la perturbacion de pesos.
- No hay informacion sobre sesgos especificos de esta variante; los del modelo base no se han evaluado aqui.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- Licencia Apache 2.0 heredada del modelo base, lo que permite uso comercial del artefacto, pero su calidad degradada lo desaconseja.
- El formato MLC q0f16 esta pensado para WebLLM; no es directamente compatible con stacks de inferencia habituales como vLLM o llama.cpp.
- El repositorio tiene muy pocas descargas (21) y cero likes, sin validacion externa de la comunidad.
- La fecha de creacion indicada (2026-11-30) es posterior a la fecha actual, lo que sugiere un posible error en los metadatos del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DeepNeuralNotWork/Qwen2.5-0.5B-Instruct-Broken-q0f16-MLC
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- WebLLM: https://github.com/mlc-ai/web-llm
- MLC-LLM: https://github.com/mlc-ai/mlc-llm
