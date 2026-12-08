# bascilly-pebble/Pebble-50M-beta

## Resumen

Pebble-50M-beta es un modelo de generacion de texto de pequeno tamano (61,9 millones de parametros reales, pese a la denominacion "50M") desarrollado por bascilly AI y distribuido a traves de la sub-organizacion bascilly-pebble en Hugging Face. Se trata de un espejo oficial del modelo original publicado en `bascilly-experimental/Pebble-50M-beta`, con pesos, arquitectura y entrenamiento atribuidos integramente a bascilly AI.

Su principal singularidad es la arquitectura hibrida: combina capas de Mamba2 (modelo de espacio de estados) con capas de atencion en una proporcion 3:1, es decir, tres bloques Mamba2 por cada bloque de atencion. Esta eleccion busca reducir el coste computacional y de memoria asociado a la atencion cuadratica clasica, manteniendo capacidad de modelado secuencial, algo relevante para despliegues con recursos limitados.

El modelo esta orientado a generacion de texto en ingles y se publica bajo licencia Apache 2.0, lo que facilita su uso comercial y su experimentacion. Por su tamano reducido y su naturaleza de version "beta", esta pensado mas como pieza de investigacion y prototipado que como modelo de produccion a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba2 + Attention (proporcion 3:1) |
| Parametros totales | 61.917.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

La arquitectura es un hibrido entre Mamba2 y atencion transformer, con una relacion de tres capas Mamba2 por cada capa de atencion. Mamba2 es un modelo de espacio de estados selectivo que procesa secuencias con coste lineal respecto a la longitud de entrada, lo que en teoria permite manejar contextos largos con menor presion de memoria que un transformer puro. La intercalacion con capas de atencion busca recuperar la capacidad de recuperacion exacta de informacion a larga distancia que los SSM puros pueden perder.

El repositorio emplea `custom_code`, lo que implica que la carga del modelo requiere confiar en codigo de modelado especifico del autor (`trust_remote_code=True`) y no unicamente en la implementacion estandar de transformers. No se dispone de informacion publica sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron fases de RLHF, DPO o ajuste supervisado. Tampoco se detallan innovaciones adicionales como decodificacion especulativa o variantes de atencion lineal mas alla del propio diseno hibrido.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Modelado de secuencias con coste lineal por capa Mamba2, potencialmente ventajoso en secuencias largas.
- Capacidad de recuperacion de informacion mediante las capas de atencion intercaladas.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Experimentacion en investigacion sobre arquitecturas hibridas: el modelo sirve como banco de pruebas para comparar Mamba2 + attention frente a transformers puros en tareas de modelado de lenguaje a pequena escala.
- Prototipado rapido de pipelines de generacion de texto: su tamano (0,2 GB de repo) permite iterar en local sin infraestructura dedicada.
- Fine-tuning ligero en dominios acotados: con 61,9 M de parametros, es viable ajustarlo en una sola GPU consumer para tareas de clasificacion o generacion de dominio especifico en ingles.
- Educacion y docencia: util para explicar el funcionamiento de modelos de espacio de estados y arquitecturas hibridas con un coste computacional minimo.
- Pruebas de integracion de `custom_code` en transformers: permite validar flujos de carga con `trust_remote_code` antes de escalar a modelos mayores de la misma familia.
- Generacion de texto de bajo coste en entornos embebidos o CPU: el reducido numero de parametros hace posible la inferencia sin GPU, aunque el rendimiento cualitativo sera limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 250 MB solo para pesos (61,9 M x 4 bytes), mas overhead de activaciones y cache.
- VRAM estimada en fp16/bf16: aproximadamente 125 MB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobradamente suficiente; tambien cabe en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM disponible.
- Opciones de despliegue: al requerir `custom_code`, la via principal es transformers con `trust_remote_code=True`; la compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta confirmada en la informacion disponible y probablemente requiera portar la implementacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pebble-50M-beta | 61,9 M | no disponible | Hibrida Mamba2 + attention (3:1) | Apache 2.0 | Hugging Face |
| Modelos tipo GPT-2 small | ~124 M | 1024 | Transformer | MIT | Amplia |
| Modelos tipo Pythia-70M | ~70 M | 2048 | Transformer | Apache 2.0 | Amplia |

La comparacion con alternativas de la misma escala es aproximada: no se dispone de datos de rendimiento de Pebble-50M-beta que permitan una confrontacion cuantitativa con GPT-2 small o Pythia-70M. La diferencia principal radica en la arquitectura hibrida y en la necesidad de `custom_code` para su carga.

## Limitaciones y advertencias

- Modelo en version beta: no debe asumirse estabilidad ni calidad de produccion.
- Solo soporta ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo elevado de alucinacion y de incoherencia en generaciones largas por su reducido tamano.
- Sesgos desconocidos: no se documenta la composicion del dataset de entrenamiento, por lo que no pueden evaluarse sesgos de forma fiable.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar el codigo antes de desplegarlo.
- Longitud de contexto no documentada: planificar el uso con cautela y validar empiricamente.
- Aunque la licencia Apache 2.0 permite uso comercial, la falta de benchmarks y de documentacion de entrenamiento desaconseja su uso en produccion sin evaluacion previa.
- Compatibilidad con motores de inferencia optimizados (vLLM, llama.cpp) no confirmada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bascilly-pebble/Pebble-50M-beta
- Modelo original: https://huggingface.co/bascilly-experimental/Pebble-50M-beta
- Organizacion bascilly AI: https://huggingface.co/bascilly-ai
