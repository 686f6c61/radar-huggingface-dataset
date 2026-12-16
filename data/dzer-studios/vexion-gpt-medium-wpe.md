# DZER-Studios/Vexion-gpt-medium-wpe

## Resumen

Vexion-gpt-medium-wpe es un modelo de lenguaje denso de 345 millones de parametros desarrollado por DZER-Studios, entrenado desde cero en PyTorch con una arquitectura GPT clasica (sin MoE ni RoPE). Forma parte de la familia Vexion-WPE, una linea de modelos base de escala creciente (117M y 345M) orientada a experimentacion con arquitecturas Transformer puras y optimizacion de memoria en GPU de consumo.

El modelo se entrena sobre el dataset CulturaX en ruso, con un vocabulario de 40.960 tokens y una ventana de contexto de 1.024 tokens. La model card reporta 39.000 millones de tokens de preentrenamiento, una loss de entrenamiento de 2,58 y una loss de validacion de 2,53 tras 382.500 pasos, con un tiempo total de 570 horas sobre una unica GPU RTX 3060 Ti de 8 GB o RTX 4060 Ti de 16 GB.

Es relevante como ejemplo de proyecto independiente de preentrenamiento desde cero en hardware de consumo, con integracion de Flash Attention, un DataLoader propio para streaming de datos binarios y configuracion compatible con Hugging Face. No es un modelo instructivo ni conversacional: es un modelo base de generacion de texto en ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (GPT clasico, sin MoE ni RoPE) |
| Parametros totales | 345.303.040 (~345M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion GGUF/4-bit no documentada) |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch, requiere custom_code) |

## Arquitectura y entrenamiento

Arquitectura Transformer decoder-only densa con atencion causal clasica y funciones de activacion GELU/SiLU. No emplea Mixture of Experts ni Rotary Position Embeddings (RoPE). Integra Flash Attention mediante kernels fusionados para reducir el consumo de VRAM durante el entrenamiento. La configuracion sigue el estandar de Hugging Face (`config.json` con `hidden_size`, `num_hidden_layers`, etc.) y el vocabulario tiene 40.960 tokens.

El preentrenamiento se realizo sobre CulturaX (dataset multilingue de Common Crawl, en este caso en ruso) con 39.000 millones de tokens, 382.500 pasos y 570 horas de computo en una unica RTX 3060 Ti de 8 GB o RTX 4060 Ti de 16 GB. Se uso el optimizador Adaw con almacenamiento en 32 bits. Los hiperparametros reportados son batch_size 12 con accumulate_steps 8 a contexto 256, y batch_size 8 con accumulate_steps 32 a contexto 1.024. No se documenta RLHF, DPO ni ajuste instructivo: es un modelo base.

## Capacidades

- Generacion de texto autoregresiva en ruso.
- Modelo base de preentrenamiento: no esta ajustado para instrucciones ni dialogos.
- Razonamiento, codigo, matematicas y vision: no documentados ni esperables en un modelo base de 345M.
- Tool calling / function calling: no soportado.
- Soporte de agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingues: limitadas al ruso segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Experimentacion e investigacion en arquitecturas Transformer: el modelo sirve como referencia reproducible de preentrenamiento desde cero en hardware de consumo, con configuracion HF estandar y codigo propio.
- Fine-tuning en ruso para tareas especificas: al ser un modelo base de 345M con licencia Apache 2.0, puede ajustarse para clasificacion, resumen o generacion de dominio en ruso con recursos modestos.
- Generacion de texto en entornos con VRAM limitada: con 345M de parametros cabe en GPU de consumo de 8 GB o menos, incluso en cuantizacion de 4 bits, para prototipos de generacion de texto en ruso.
- Estudio de dinamicas de entrenamiento: la model card publica curvas de loss y metricas por paso, utiles para comparar tecnicas de optimizacion (Adaw, Flash Attention, DataLoader binario).
- Base para modelos derivados de la familia Vexion: el proyecto planea versiones NANO, XL y dialogicas, por lo que este modelo puede servir como punto de partida o comparacion interna.
- Evaluacion de tokenizadores y vocabularios rusos: el vocabulario de 40.960 tokens sobre CulturaX permite analizar cobertura y eficiencia en ruso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento:

| Metrica | Valor |
|---|---|
| Train_Loss | 2,58 |
| Val_Loss | 2,53 |
| Total_Steps | 382.500 |
| Tokens de preentrenamiento | 39.000 millones |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 700 MB para los pesos (345M x 2 bytes) mas overhead de activaciones y cache KV; en la practica, menos de 2 GB.
- En cuantizacion de 4 bits: aproximadamente 200-300 MB de pesos, aunque no hay cuantizaciones oficiales documentadas.
- GPU recomendadas: cualquier GPU con 4 GB o mas; el propio autor entreno en RTX 3060 Ti 8 GB y RTX 4060 Ti 16 GB.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4090, e incluso GPUs integradas con suficiente memoria.
- Opciones de despliegue: al requerir `custom_code` y `trust_remote_code`, la integracion con vLLM, TGI o llama.cpp no esta documentada; la via directa es PyTorch con `transformers` y `trust_remote_code=True`. No hay GGUF publicado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| Vexion-gpt-medium-wpe | 345M | 1.024 | Ruso | Apache 2.0 | Modelo base, sin benchmarks publicados |
| Vexion-gpt-wpe | 117M | 1.024 | Ruso | Apache 2.0 | Version menor de la misma familia |
| GPT-2 medium | 355M | 1.024 | Ingles | MIT | Referencia clasica de tamano similar; no ruso |
| RuGPT-3 Small | 125M | 2.048 | Ruso | Apache 2.0 | Alternativa rusa de Sber; tamano menor |

La comparativa con modelos rusos de mayor escala (por ejemplo, los de la familia RuGPT-3) no es directa por diferencias de tamano y de datos de entrenamiento. No hay benchmarks publicados que permitan comparar calidad de generacion.

## Limitaciones y advertencias

- Es un modelo base sin ajuste instructivo: no sigue instrucciones ni mantiene dialogos de forma fiable.
- Ventana de contexto de solo 1.024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Entrenado exclusivamente en ruso; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion y de generar contenido sesgado propio de un modelo base entrenado sobre Common Crawl (CulturaX).
- Requiere `trust_remote_code=True` por el uso de `custom_code`, lo que implica ejecutar codigo del autor; revisar el codigo antes de desplegar en produccion.
- No hay cuantizaciones oficiales ni integracion documentada con servidores de inferencia estandar (vLLM, TGI, llama.cpp).
- La model card indica que el entrenamiento del modelo Medium se interrumpio antes de lo previsto por limitaciones de tiempo, por lo que la calidad puede ser inferior a la esperada para su escala.
- Licencia Apache 2.0 permite uso comercial, pero sin garantias del autor.

## Enlaces

- Hugging Face: https://huggingface.co/DZER-Studios/Vexion-gpt-medium-wpe
- Dataset CulturaX: https://huggingface.co/datasets/uonlp/CulturaX
