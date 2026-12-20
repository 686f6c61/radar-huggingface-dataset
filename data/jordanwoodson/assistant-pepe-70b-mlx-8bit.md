# jordanwoodson/Assistant-Pepe-70B-mlx-8bit

## Resumen

Assistant-Pepe-70B-mlx-8bit es una cuantizacion en formato Apple MLX a 8 bits del modelo Assistant_Pepe_70B, desarrollado por SicariusSicariiStuff y derivado a su vez de meta-llama/Llama-3.1-70B-Instruct. La conversion la firma el usuario jordanwoodson con `mlx-lm` 0.32.2 y `mlx` 0.33.0, y esta pensada para ejecutar el modelo en equipos Apple Silicon con memoria unificada, no en GPUs convencionales.

El modelo conserva la arquitectura Llama 3.1 de 70B parametros, con cuantizacion afina de 8 bits (`group_size=64`, `mode=affine`, ~8,50 bits por peso) que ocupa 74,96 GB repartidos en 15 shards. La ficha tecnica del modelo base no esta incluida en la informacion proporcionada, por lo que los datos de entrenamiento, capacidades especificas y benchmarks no estan disponibles.

Su relevancia reside en ofrecer una via de despliegue local de un modelo de 70B en hardware Apple con 96-128 GB de memoria unificada, manteniendo la configuracion RoPE original (`rope_theta=500000.0`, factor 8.0) gracias a un parche de compatibilidad con Transformers v5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (`model_type: llama`), transformer denso |
| Parametros totales | 70B (segun el nombre del modelo base; no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1-70B-Instruct soporta hasta 128K tokens) |
| Tipos de cuantizacion | 8 bits, `group_size=64`, `mode=affine`, ~8,50 bpw; existe tambien una version 4 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 |
| Formato de pesos | safetensors en formato MLX, 15 shards, 74,96 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso de tipo Llama, cuantizado a 8 bits en formato MLX. La conversion se realizo con `mlx-lm` 0.32.2 sobre `mlx` 0.33.0 a partir de SicariusSicariiStuff/Assistant_Pepe_70B, cuyo upstream es meta-llama/Llama-3.1-70B-Instruct. La cuantizacion usa `group_size=64` y `mode=affine`, con un peso medio de ~8,50 bits por parametro.

Como innovacion tecnica del proceso de conversion, la model card documenta un parche de compatibilidad con Transformers v5: los campos `rope_theta` y `rope_scaling` se elevaron al nivel superior de `config.json` manteniendo `rope_parameters` intacto, para que `mlx-lm` aplique las frecuencias RoPE exactas (`rope_theta=500000.0`, `rope_scaling` tipo llama3 con factor 8.0) en lugar de recurrir a los valores por defecto. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Conversaciones multi-turno mediante plantilla de chat (`apply_chat_template`).
- Capacidades especificas del ajuste Assistant_Pepe_70B: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Asistente conversacional local en Mac: ejecutar el modelo con `mlx-lm` en un equipo Apple Silicon con 96-128 GB de memoria unificada para mantener conversaciones multi-turno sin depender de la nube, usando la plantilla de chat incluida en el tokenizer.
- Prototipado de aplicaciones de IA en Apple Silicon: integrar el modelo via la API de Python de `mlx-lm` (`load` y `generate`) para experimentar con un modelo de 70B en local antes de decidir un despliegue en servidor.
- Evaluacion de cuantizacion: comparar la calidad de la version 8 bits con la version 4 bits del mismo autor (`jordanwoodson/Assistant-Pepe-70B-mlx-4bit`) para medir la perdida de calidad frente al ahorro de memoria.
- Generacion de texto en entornos sin GPU NVIDIA: aprovechar MLX para inferencia en hardware Apple donde no hay soporte de CUDA ni de vLLM.
- Investigacion sobre ajustes derivados de Llama 3.1: estudiar el comportamiento del ajuste Assistant_Pepe_70B en tareas conversacionales, siempre que se consulte la model card original para conocer sus capacidades reales.
- Despliegue en estaciones de trabajo con memoria unificada alta: servir el modelo en una maquina Apple con 128 GB para tareas de generacion de texto por lotes en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria recomendada por el autor: 96-128 GB o mas de memoria unificada (Apple Silicon).
- Tamano de pesos: 74,96 GB en 15 shards, por lo que no cabe en GPUs de consumo con 24 GB ni en la mayoria de configuraciones de 48-80 GB sin descarga parcial.
- GPU recomendadas: no aplica directamente; el formato MLX esta orientado a Apple Silicon (M-series con memoria unificada alta). No hay datos de despliegue en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no, con 8 bits y 74,96 GB de pesos.
- Opciones de despliegue: `mlx-lm` (CLI con `python -m mlx_lm generate` y API de Python). No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jordanwoodson/Assistant-Pepe-70B-mlx-8bit | 70B (no verificado) | no disponible | MLX safetensors 8 bits, 74,96 GB | llama3.1 | Hugging Face, 16 descargas |
| jordanwoodson/Assistant-Pepe-70B-mlx-4bit | 70B (no verificado) | no disponible | MLX safetensors 4 bits | llama3.1 | Hugging Face (enlazado en la model card) |
| SicariusSicariiStuff/Assistant_Pepe_70B | 70B (no verificado) | no disponible | safetensors original | llama3.1 | Hugging Face (modelo base) |
| meta-llama/Llama-3.1-70B-Instruct | 70B | 128K tokens | safetensors | llama3.1 | Hugging Face (upstream) |

## Limitaciones y advertencias

- La model card de este repositorio solo documenta la conversion a MLX; las capacidades, sesgos y limitaciones reales dependen del ajuste Assistant_Pepe_70B de SicariusSicariiStuff, cuya documentacion no esta incluida en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un riesgo inherente a los modelos de lenguaje de 70B.
- La cuantizacion a 8 bits introduce una perdida de precision respecto al modelo original en safetensors; no se han publicado evaluaciones de esa perdida.
- Restricciones de licencia: licencia `llama3.1`, que impone condiciones de uso (politica de uso aceptable de Llama 3.1) y requiere cumplir sus terminos para uso comercial.
- El formato MLX limita el despliegue a ecosistema Apple; no es directamente compatible con vLLM, TGI ni llama.cpp.
- El repositorio tiene 16 descargas y 0 likes, por lo que no hay evidencia comunitaria de validacion del proceso de conversion.
- La longitud de contexto no se indica en la informacion proporcionada; no debe asumirse sin consultar la configuracion del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/jordanwoodson/Assistant-Pepe-70B-mlx-8bit
- Modelo base: https://huggingface.co/SicariusSicariiStuff/Assistant_Pepe_70B
- Upstream: https://huggingface.co/meta-llama/Llama-3.1-70B-Instruct
- Version 4 bits: https://huggingface.co/jordanwoodson/Assistant-Pepe-70B-mlx-4bit
- Repositorio MLX LM: https://github.com/ml-explore/mlx-lm
