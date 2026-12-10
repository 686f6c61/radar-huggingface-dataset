# mmalicki/olmicro-275m-memory-gdn2-long

## Resumen

OLMicro-275m-memory-gdn2-long es un modelo de lenguaje de tipo base, experimental y de pequeno tamano (278 millones de parametros), desarrollado por el usuario mmalicki y publicado bajo licencia Apache 2.0. Se trata de una continuacion de entrenamiento del modelo mmalicki/olmicro-275m-memory-rl-continuation, orientada a explorar mecanismos de memoria de estado recurrente en arquitecturas hibridas con atencion lineal. El modelo no es un asistente conversacional al uso, sino una pieza de investigacion sobre gestion de contexto largo mediante estado recurrente.

La innovacion principal reside en que solo la capa de indice 5 (zero-indexed) utiliza GDN2 (Gated Delta Net version 2), mientras que el resto de capas mantienen GDN1. El estado recurrente tiene dimensiones 8 x 128 x 256 en BF16, lo que equivale a 512 KiB por estado. Esto lo convierte en un caso de estudio sobre como un unico estado compacto puede retener informacion a lo largo de secuencias largas sin recurrir a una ventana de atencion clasica extensa.

Es relevante ahora porque explora una via alternativa al contexto largo basada en estado recurrente (lineal en coste) en lugar de atencion cuadratica, un area activa de investigacion. No obstante, se trata de un modelo experimental sin benchmarks oficiales publicados y con cero descargas en el momento de la consulta, por lo que debe evaluarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal GDN1/GDN2 (Gated Delta Net), estado recurrente unico |
| Parametros totales | 278.105.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con curriculum de contexto largo; posiciones de la etapa 4: 60.000.362) |
| Tipos de cuantizacion | no disponible (pesos en BF16; safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de transformer hibrido con atencion lineal basada en Gated Delta Net. La particularidad de esta version es que solo la capa 5 (indice cero) usa GDN2, mientras que las demas capas conservan GDN1. El estado recurrente se almacena como 8 x 128 x 256 en BF16 (512 KiB), lo que implica un mecanismo de memoria de estado unico y compacto. Los pesos se obtuvieron convirtiendo el checkpoint 277a38dbb81eac08e5b0d92abdc49fdb4229682e mediante la expansion de las puertas escalares.

El entrenamiento consistio en una continuacion sobre el modelo base mmalicki/olmicro-275m-memory-rl-continuation, con un curriculum de contexto largo. La etapa 4 proceso 60.000.362 posiciones, y el total de posiciones de continuacion asciende a 177.291.714. El autor indica explicitamente que el entrenamiento y la evaluacion son experimentales y que no se trata de puntuaciones oficiales de benchmarks. No se detalla la composicion del dataset ni si hubo RLHF o DPO en esta fase.

## Capacidades

- Generacion de texto autoregresiva como modelo base (no ajustado para instrucciones).
- Procesamiento de contexto largo mediante estado recurrente compacto, con coste lineal en lugar de atencion cuadratica.
- Memoria de estado unico de 512 KiB por secuencia, orientada a retener informacion a lo largo de secuencias extensas.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre atencion lineal y estado recurrente: el modelo sirve como banco de pruebas para comparar GDN1 frente a GDN2 en una sola capa y medir el impacto en la retencion de informacion a lo largo de secuencias largas.
- Experimentos de contexto largo con presupuesto de memoria fijo: al mantener un estado de 512 KiB, permite estudiar como decae la informacion en funcion de la distancia dentro de la secuencia sin que crezca el uso de memoria.
- Generacion de texto base para fine-tuning posterior: al ser un modelo base de 278M, puede servir como punto de partida para ajustes supervisados en dominios concretos con recursos limitados.
- Reproduccion de resultados experimentales: con las versiones FLA 0.5.2 y Transformers 5.15.1 indicadas por el autor, permite reproducir el curriculum de contexto largo descrito.
- Evaluacion de mecanismos de puertas escalares expandidas: util para estudiar el efecto de convertir puertas escalares en puertas vectoriales sobre la dinamica del estado.
- Prototipado en entornos con GPU de gama consumer: su tamano reducido permite iterar rapidamente en experimentos de arquitectura sin grandes infraestructuras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el entrenamiento y la evaluacion son experimentales y que no constituyen puntuaciones oficiales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en BF16 para los pesos (278M parametros), mas el estado recurrente de 512 KiB por secuencia y las activaciones.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU para pruebas.
- Opciones de despliegue: al requerir codigo personalizado (custom_code), FLA 0.5.2 y Transformers 5.15.1, el despliegue esta limitado a la pila de Transformers con el script infer.py del autor; no se garantiza compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mmalicki/olmicro-275m-memory-gdn2-long | 278M | no disponible (curriculum largo) | Hibrida GDN1/GDN2 | Apache 2.0 | Hugging Face |
| mmalicki/olmicro-275m-memory-rl-continuation | ~278M (base) | no disponible | Hibrida GDN1 | no disponible | Hugging Face |
| Modelos base de ~300M (p. ej. familia SmolLM) | ~135M-360M | 2k-8k tipico | Transformer denso | variable | Hugging Face |

La comparacion con modelos densos de tamano similar es limitada porque este modelo prioriza el estado recurrente sobre la ventana de atencion clasica; no se dispone de datos de rendimiento comparables.

## Limitaciones y advertencias

- Modelo experimental: el autor advierte que el entrenamiento y la evaluacion no son oficiales y no deben interpretarse como resultados de benchmark.
- Modelo base, no ajustado para instrucciones: no es adecuado para uso conversacional directo sin fine-tuning.
- Idiomas soportados no declarados: no hay garantia de calidad multilingue.
- Requiere versiones concretas de software (FLA 0.5.2 y Transformers 5.15.1) y codigo personalizado, lo que complica su integracion en produccion.
- Riesgo de alucinacion inherente a un modelo base de 278M sin alineamiento.
- Sin datos publicados sobre sesgos; se recomienda evaluacion propia antes de cualquier uso.
- Licencia Apache 2.0 permite uso comercial, pero la falta de benchmarks y la naturaleza experimental desaconsejan su uso en produccion sin validacion exhaustiva.
- Cero descargas y cero likes en el momento de la consulta: ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mmalicki/olmicro-275m-memory-gdn2-long
- Modelo base: https://huggingface.co/mmalicki/olmicro-275m-memory-rl-continuation
