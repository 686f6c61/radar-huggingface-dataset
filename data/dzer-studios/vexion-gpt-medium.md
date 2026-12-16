# DZER-Studios/Vexion-gpt-medium

## Resumen

Vexion-gpt-medium es un modelo de lenguaje de arquitectura transformer densa desarrollado por DZER-Studios, entrenado desde cero en PyTorch sin frameworks de terceros pesados. Con 345 millones de parametros, esta disenado para generacion de texto en ruso y forma parte de la familia Vexion-WPE, que incluye una version base de 117M y esta variante medium de 345M. El objetivo del proyecto es comprender en profundidad la arquitectura transformer, optimizar el uso de memoria y los procesos de preentrenamiento.

El modelo emplea una arquitectura GPT clasica sin MoE ni RoPE, con atencion causal y funciones de activacion GELU/SiLU, e integra Flash Attention para reducir el consumo de VRAM durante el entrenamiento. Se entreno sobre el dataset CulturaX con 39.000 millones de tokens y una longitud de contexto de 1024 tokens, alcanzando una perdida de validacion de 2,53 tras 382.500 pasos de entrenamiento.

Es relevante como ejemplo de proyecto de investigacion independiente que documenta el proceso completo de entrenamiento de un LLM desde cero en hardware de consumo (RTX 3060 Ti de 8 GB o RTX 4060 Ti de 16 GB), con licencia Apache 2.0 y pesos en formato safetensors compatibles con Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (GPT clasica, sin MoE ni RoPE) |
| Parametros totales | 345.303.040 (345M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code, PyTorch) |

## Arquitectura y entrenamiento

Vexion-gpt-medium es un transformer denso de tipo GPT con atencion causal y funciones de activacion GELU/SiLU. No utiliza Mixture of Experts ni codificacion posicional rotatoria (RoPE); el autor lo describe como una arquitectura "matematicamente pura" sin anadidos. Integra Flash Attention con kernels fusionados para reducir el consumo de VRAM, lo que permite entrenar con tamanos de batch mayores en GPUs de consumo. La configuracion sigue el estandar de Hugging Face mediante `config.json` (hidden_size, num_hidden_layers, etc.), desacoplando la arquitectura de datos hardcodeados. El optimizador utilizado es Adaw, que almacena valores en formato de 32 bits para lograr menor perdida y mayor calidad.

El entrenamiento se realizo sobre el dataset CulturaX (uonlp/CulturaX) con 39.000 millones de tokens, durante 382.500 pasos y 570 horas totales en una unica GPU (RTX 3060 Ti de 8 GB o RTX 4060 Ti de 16 GB). La configuracion de entrenamiento fue batch_size 12 con accumulate_steps 8 a contexto 256, y batch_size 8 con accumulate_steps 32 a contexto 1024. La perdida de entrenamiento final fue 2,58 y la de validacion 2,53. El vocabulario tiene 40.960 tokens. El autor menciona planes para una version con YaRN que soporte 16.384 tokens de contexto, aunque no esta disponible en esta version.

## Capacidades

- Generacion de texto en ruso, unico idioma soportado.
- Modelo base de preentrenamiento, no ajustado para instrucciones ni dialogos.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agentes ni razonamiento multi-paso documentadas.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al ruso (segun la etiqueta de idioma del Hub).
- Entrenado con Flash Attention para eficiencia en memoria durante inferencia y entrenamiento.

## Casos de uso

- Completado de texto en ruso: el modelo puede utilizarse como base para generar continuaciones de texto en ruso en aplicaciones de escritura asistida, aprovechando su entrenamiento sobre CulturaX con 39.000 millones de tokens.
- Fine-tuning para tareas especificas en ruso: al ser un modelo base con licencia Apache 2.0, puede ajustarse para clasificacion, resumen o generacion de texto en dominios concretos con datasets en ruso.
- Prototipado de pipelines de generacion de texto: su tamano de 345M parametros permite ejecutarlo en GPUs de consumo (RTX 3060 Ti, RTX 4060 Ti) para experimentar con inferencia y despliegue antes de escalar a modelos mayores.
- Investigacion sobre arquitecturas transformer: el codigo custom y la documentacion del proceso de entrenamiento lo hacen util para estudiar el diseno de transformers densos sin RoPE ni MoE y comparar dinamicas de entrenamiento.
- Generacion de texto en entornos con recursos limitados: con 1,4 GB de repositorio y pesos safetensors, puede desplegarse en equipos con VRAM moderada para tareas de generacion offline.
- Base para modelos de dialogo futuros: el autor menciona planes de liberar modelos de dialogo derivados de esta familia, por lo que este modelo puede servir como punto de partida para experimentos de ajuste conversacional en ruso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento:

| Metrica | Valor |
|---|---|
| Train_Loss | 2,58 |
| Val_Loss | 2,53 |
| Total_Steps | 382.500 |
| Tokens de preentrenamiento | 39.000 millones |
| Tiempo total de entrenamiento | 570 horas |
| Vocab_Size | 40.960 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 345M parametros en precision completa (fp32) serian aproximadamente 1,4 GB de pesos, y en fp16 aproximadamente 0,7 GB, mas overhead de activaciones y cache KV.
- GPU recomendadas: el autor indica que el entrenamiento se realizo en una RTX 3060 Ti de 8 GB o una RTX 4060 Ti de 16 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: si, en RTX 3060 Ti, RTX 4060 Ti y similares con 8 GB o mas.
- Opciones de despliegue: no se documentan opciones especificas (vLLM, llama.cpp, Ollama, TGI); al usar custom_code y safetensors, el despliegue requerira cargar el codigo personalizado del repositorio con PyTorch/Transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vexion-gpt-medium | 345M | 1024 | Ruso | Apache 2.0 | Hugging Face (custom_code) |
| Vexion-gpt-wpe | 117M | 1024 | Ruso | Apache 2.0 | Hugging Face (misma familia) |
| GPT-2 medium | 355M | 1024 | Ingles | MIT | Hugging Face |

La comparativa con GPT-2 medium es la mas cercana en tamano (355M frente a 345M) y contexto (1024 tokens), aunque GPT-2 esta orientado al ingles y Vexion-gpt-medium al ruso. No se dispone de datos de benchmarks para comparar rendimiento entre ambos.

## Limitaciones y advertencias

- Modelo base de preentrenamiento: no esta ajustado para instrucciones, dialogos ni tareas de seguimiento de comandos; su uso directo producira continuaciones de texto, no respuestas.
- Sesgos conocidos: no documentados, pero al entrenarse sobre CulturaX (corpus web) es probable que herede sesgos del contenido web en ruso.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje de 345M parametros entrenado solo con objetivo de modelado de lenguaje.
- Limitaciones de contexto: ventana de 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas. El autor menciona una futura version con YaRN a 16.384 tokens, no disponible en esta version.
- Limitaciones de idioma: solo ruso; no se garantiza rendimiento en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo requiere cargar codigo personalizado (custom_code) del repositorio, lo que implica revisar y confiar en la implementacion del autor.
- Caveat de produccion: el autor indica que la calidad del texto de la version Medium "sera media" y que el entrenamiento se interrumpio antes de lo previsto por limitaciones de tiempo y recursos; no se recomienda para produccion sin evaluacion previa.
- Requiere `trust_remote_code` al cargar con Transformers, lo que implica ejecutar codigo del autor.

## Enlaces

- Hugging Face: https://huggingface.co/DZER-Studios/Vexion-gpt-medium
- Dataset CulturaX: https://huggingface.co/datasets/uonlp/CulturaX
