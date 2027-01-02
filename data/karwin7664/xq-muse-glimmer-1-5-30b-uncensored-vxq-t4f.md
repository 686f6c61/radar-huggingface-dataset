# karwin7664/XQ-Muse-Glimmer-1.5-30B-Uncensored-VXQ-T4F

## Resumen

XQ-Muse-Glimmer-1.5-30B-Uncensored-VXQ-T4F es un checkpoint cuantizado GGUF v3 del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicado por el usuario karwin7664 (entorno CUDAXceed/XQ). Se trata de una cuantizacion de arquitectura densa, calibrada con el esquema uniforme VXQ_T4F (4,125 bits por peso, GPTAQ + LA-4), orientada a ejecutar un modelo de aproximadamente 27,85 mil millones de parametros dentro de una unica GPU con 16 GB de VRAM.

El modelo base es un LLM de proposito general, denso y sin censura (uncensored), de 30B de parametros nominales, con soporte para ingles, coreano, chino y japones. Resuelve el problema de desplegar modelos de 30B en hardware de gama alta pero no de centro de datos, manteniendo una calidad cercana al original gracias a la cuantizacion de 4 bits calibr Ada.

El checkpoint usa la libreria cudaxceed (fork de inferencia especializado por arquitectura GPU) y el repo pesa 15,1 GB, con el fichero principal de 14,078 GiB. La licencia Apache-2.0 del modelo base se conserva en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (dense) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VXQ_T4F (4,125 bpw, GPTAQ + LA-4); token_embd en Q8_0 |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 (libreria cudaxceed / XQ v4.0) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de ~27,85B de parametros. La cuantizacion VXQ_T4F es un esquema uniforme de 4,125 bits por peso con calibracion arquitectura-especifica, que emplea GPTAQ y LA-4 para minimizar perdida de calidad respecto al modelo base. El token embedding (`token_embd.weight`) se mantiene en Q8_0 (~1,33 GiB) y se resuelve por gather O(1) desde RAM del host, sin ocupar VRAM.

No se han publicado en la informacion disponible detalles sobre el dataset de entrenamiento, numero de tokens, composicion, ni si se uso RLHF/DPO. Tampoco se documentan innovaciones tecnicas adicionales del modelo base. El repo incluye una fila de compatibilidad con numerosos forks de CUDAXceed por arquitectura GPU (Volta, Turing, Ampere, Ada, Hopper, Blackwell), lo que indica que la cuantizacion esta orientada a ejecucion nativa en Tensor Cores de distintas generaciones.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline text-generation, tag conversational).
- Modelo denso sin censura ("uncensored"), sin filtros de contenido alineados por seguridad.
- Soporte multilingue: ingles, coreano, chino y japones.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision, audio o thinking mode: no disponible.
- Compatible con endpoints (tag endpoints_compatible).

## Casos de uso

- Atencion al cliente automatizada multilingue: el modelo puede gestionar conversaciones en ingles, coreano, chino y japones con generacion conversacional nativa; adecuado para desplegar en una unica GPU de 16 GB.
- Generacion de codigo en produccion: al no estar restringido por filtros de seguridad, puede integrarse en pipelines internos de CI/CD cuando se requiere flexibilidad de contenido; no hay datos de benchmarks de codigo.
- Prototipado en hardware de gama alta: cabe integramente en una V100 de 16 GB, lo que permite ejecutar un 30B localmente sin infraestructura de centro de datos.
- Investigacion sobre alineacion y censura: al ser una variante uncensored, es util para comparar comportamientos frente a versiones alineadas en estudios de seguridad.
- Despliegue en entornos controlados (on-premise) con GPU Ampere/Ada: los forks de CUDAXceed (AmpereXceed, AdaXceed, etc.) permiten ejecucion nativa por arquitectura.
- Generacion de contenido creativo sin restricciones: para aplicaciones donde se necesita texto libre y no se requiere filtrado estricto.
- (Nota: no hay datos de contexto, tool calling ni agentes, por lo que no se recomienda para casos que dependan de ventanas largas o uso de herramientas.)

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~14,078 GiB para el checkpoint principal, con token_embd en RAM del host (~1,33 GiB), cabe en una GPU de 16 GB.
- GPU recomendadas: NVIDIA V100 de 16 GB (objetivo principal segun el autor); tambien compatible con familias Ampere, Ada, Hopper y Blackwell mediante los forks de CUDAXceed.
- Cabe en consumer GPU: si, en modelos con >=16 GB de VRAM (por ejemplo, RTX 4090 / RTX 50 con 16 GB o mas), aunque la informacion se centra en V100.
- Opciones de despliegue: motor CUDAXceed y forks (VoltaXceed-Dense, TuringXceed-Dense, AmpereXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed-Dense); no se citan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XQ-Muse-Glimmer-1.5-30B-Uncensored-VXQ-T4F | ~27,85B | no disponible | VXQ_T4F 4,125 bpw | Apache-2.0 | HF (0 descargas) |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (base) | ~27,85B | no disponible | pesos completos | Apache-2.0 | HF |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen en la informacion disponible otros modelos comparables con datos verificables.

## Limitaciones y advertencias

- Riesgo de alucinacion: no hay datos de benchmarks ni evaluaciones de calidad; un modelo de 4,125 bpw puede perder precision frente al original.
- Modelo uncensored: no aplica filtros de seguridad, por lo que puede generar contenido inapropiado en produccion sin moderacion aguas arriba.
- Longitud de contexto no disponible: no se puede confirmar soporte para ventanas largas.
- Idiomas: solo en, ko, zh, ja; no hay soporte confirmado de espanol.
- Licencia Apache-2.0 permite uso comercial, pero el repo tiene 0 descargas y 0 likes, lo que indica escasa validacion comunitaria.
- Compatibilidad: el formato GGUF v3 y la libreria cudaxceed no son estandar; requiere forks especificos por arquitectura GPU.
- No hay detalles de dataset de entrenamiento ni de la procedencia de la articulacion uncensored del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/XQ-Muse-Glimmer-1.5-30B-Uncensored-VXQ-T4F
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Forks por arquitectura: https://github.com/wjsghk7664/VoltaXceed-Dense, https://github.com/wjsghk7664/TuringXceed-Dense, https://github.com/wjsghk7664/AmpereXceed-Dense, https://github.com/wjsghk7664/AdaXceed-Dense, https://github.com/wjsghk7664/HopperXceed-Dense, https://github.com/wjsghk7664/BlackwellXceed-Dense
- Cuantizador XQ/VTQ: https://github.com/wjsghk7664/XQ
- Simulador GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Sponsor: https://github.com/sponsors/wjsghk7664
