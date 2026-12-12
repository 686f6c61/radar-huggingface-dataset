# namuguru/namu-1b-skew

## Resumen

Namu-1b-skew es un modelo de lenguaje de aproximadamente 1.009 millones de parametros (1B), desarrollado por el usuario namuguru y publicado en Hugging Face bajo acceso restringido. Se trata de un modelo de arquitectura Llama entrenado desde cero (pretraining) sobre el dataset `namuguru/canopy`, y su interes principal no reside en su rendimiento final sino en su naturaleza experimental: el repositorio incluye checkpoints intermedios y registros de TensorBoard orientados al estudio de la dinamica de entrenamiento (training dynamics).

El modelo se presenta con la etiqueta `skew`, que sugiere una variante o configuracion especifica dentro de una familia de experimentos de namuguru. El repositorio es inusualmente grande (4068,3 GB), lo que indica que contiene numerosos checkpoints intermedios y artefactos de entrenamiento, no solo los pesos finales. Esto lo convierte en un recurso pensado para investigadores que quieran analizar la evolucion del entrenamiento, no para despliegue en produccion.

La relevancia de esta ficha es, por tanto, acotada: se trata de un modelo de 1B parametros, solo en ingles, con licencia "other" y acceso gated, sin pipeline declarado ni benchmarks publicados. Cualquier evaluacion practica debe hacerse con cautela y verificando las condiciones de acceso en el repositorio original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only) |
| Parametros totales | 1.009.659.904 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors |
| Acceso | restringido (gated) |
| Tamano del repositorio | 4068,3 GB |
| Dataset de entrenamiento | namuguru/canopy |
| Fecha de creacion | 2026-12-09 |
| Ultima actualizacion | 2026-12-12 |

## Arquitectura y entrenamiento

La arquitectura declarada es Llama, es decir, un transformer decoder-only con atencion causal, aunque no se especifican en la informacion disponible detalles como el numero de capas, dimensiones ocultas, numero de cabezas de atencion ni la longitud de contexto nativa. El modelo se ha entrenado desde cero mediante pretraining sobre el dataset `namuguru/canopy`, cuyo contenido, tamano en tokens y composicion no estan documentados en la informacion proporcionada.

El aspecto diferencial del repositorio es su orientacion al analisis de la dinamica de entrenamiento: incluye integracion con TensorBoard, checkpoints intermedios y la etiqueta `training-dynamics`. No hay evidencia en la informacion disponible de que se haya aplicado RLHF, DPO ni ninguna fase de alineacion posterior al pretraining. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles: al ser un modelo de pretraining sin alineacion documentada, su capacidad principal es la continuacion de texto.
- Estudio de dinamica de entrenamiento: el repositorio incluye checkpoints intermedios y logs de TensorBoard utiles para investigar la evolucion de las representaciones y la perdida durante el entrenamiento.
- Idiomas: unicamente ingles segun los metadatos; no se declara soporte multilingue.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; no se documenta ninguna capacidad de este tipo.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.
- Instruccion y chat: no se documenta ningun ajuste de instrucciones; no debe asumirse comportamiento conversacional alineado.

## Casos de uso

- Investigacion sobre dinamica de entrenamiento: el uso mas realista es analizar los checkpoints intermedios y los logs de TensorBoard para estudiar como evoluciona la perdida, la norma de los gradientes o las representaciones a lo largo del pretraining de un modelo de 1B parametros.
- Reproduccion de experimentos academicos: al estar entrenado sobre un dataset identificado (`namuguru/canopy`), sirve como referencia para replicar o comparar curvas de entrenamiento con otras configuraciones de la misma familia.
- Estudio de sesgos y comportamiento de modelos base: permite analizar como un modelo sin alineacion responde a prompts diversos, util para investigacion sobre seguridad y sesgos en modelos de pretraining.
- Fine-tuning experimental en ingles: dado su tamano de 1B parametros, puede servir como base para ajustes supervisados en tareas de dominio especifico en ingles, siempre que se respeten las condiciones de la licencia "other".
- Docencia y formacion: util como ejemplo didactico de un pipeline completo de pretraining con checkpoints y metricas registradas.
- Pruebas de infraestructura de entrenamiento: el gran tamano del repositorio y la presencia de multiples checkpoints permiten probar flujos de descarga, almacenamiento y evaluacion de artefactos de entrenamiento a escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 2 GB solo para pesos (1B parametros x 2 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1 GB para pesos; en 4 bits, alrededor de 0,5 GB, aunque no se confirma que existan pesos cuantizados publicados.
- GPU consumer: cabe holgadamente en GPUs consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090), siempre que se disponga de acceso al repositorio.
- GPU de datacenter: A100, H100 o L40S son mas que suficientes para inferencia; para reentrenamiento desde cero de 1B parametros se recomienda al menos una GPU con 40-80 GB o configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp, Ollama, vLLM y TGI son compatibles en teoria con arquitectura Llama, aunque no se confirma que existan pesos GGUF publicados.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Almacenamiento: el repositorio completo ocupa 4068,3 GB, por lo que descargar todos los checkpoints requiere un volumen de almacenamiento considerable; conviene descargar solo los archivos necesarios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| namu-1b-skew | 1,01B | no disponible | other | gated | Enfocado a training dynamics, solo ingles |
| TinyLlama-1.1B | 1,1B | 2048 | Apache 2.0 | abierto | Modelo base y chat ampliamente usado |
| Llama 3.2 1B | 1,24B | 128k | Llama 3.2 Community | abierto con condiciones | Alineado para instrucciones, multilingue |
| Qwen2.5-1.5B | 1,54B | 32k | Apache 2.0 | abierto | Multilingue, buen rendimiento en codigo |

La comparacion es orientativa: namu-1b-skew no declara benchmarks ni contexto, por lo que no puede establecerse una equivalencia de rendimiento con estas alternativas.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face; no es de uso inmediato.
- Licencia "other": las condiciones exactas no estan detalladas en la informacion disponible; es imprescindible revisar el texto de la licencia antes de cualquier uso comercial.
- Solo ingles: no se declara soporte para castellano ni otros idiomas.
- Sin alineacion documentada: al ser un modelo de pretraining, es probable que genere contenido sesgado, toxico o incoherente sin ajuste adicional.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano y sin fases de alineacion.
- Contexto desconocido: no se especifica la longitud de contexto, lo que limita el diseno de aplicaciones que dependan de ventanas largas.
- Sin benchmarks: no hay evidencia publica de su rendimiento en tareas estandar, por lo que no debe asumirse calidad comparable a modelos de referencia.
- Tamano del repositorio: 4068,3 GB complican la descarga y el almacenamiento; conviene planificar que artefactos se necesitan.
- Sin pipeline declarado: no se garantiza compatibilidad directa con `transformers` para tareas especificas sin configuracion manual.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/namu-1b-skew
- Dataset de entrenamiento: https://huggingface.co/datasets/namuguru/canopy
