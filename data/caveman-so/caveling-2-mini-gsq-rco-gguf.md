# caveman-so/caveling-2-mini-GSQ-RCO-GGUF

## Resumen

Caveling-2-mini-GSQ-RCO-GGUF es una cuantizacion GGUF del modelo multimodal Caveling-2-mini, publicada por el usuario caveman-so. El modelo base es un transformer de tipo Mixture of Experts (MoE) con capacidad image-text-to-text, derivado a su vez del modelo Inkling-2-Mini de ISTA-DASLab mediante la tecnica GSQ-RCO (mixed-precision quantization). Con 26.070.385.152 parametros totales y un repositorio de 44 GB, esta pensado para su uso con llama.cpp y despliegues locales.

La relevancia de esta publicacion radica en su enfoque en eficiencia de razonamiento (reasoning-efficiency) y en el uso de cuantizacion de precision mixta con imatrix, lo que permite ejecutar un modelo MoE multimodal de ~26B parametros en hardware mas modesto que el modelo original. La licencia Apache 2.0 facilita su adopcion tanto en investigacion como en productos comerciales.

El modelo solo declara soporte para ingles y esta etiquetado como compatible con endpoints, lo que sugiere su uso en servicios de inferencia estandar. No se dispone de informacion detallada sobre la longitud de contexto, la composicion del dataset de entrenamiento ni los resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal image-text-to-text |
| Parametros totales | 26.070.385.152 (~26B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con precision mixta (GSQ-RCO, imatrix) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de tipo Mixture of Experts con capacidad multimodal image-text-to-text, segun la etiqueta de pipeline y los tags del repositorio. La cuantizacion GSQ-RCO (mixed-precision) con imatrix indica que distintas capas o expertos se cuantizan con precisiones diferentes para preservar la calidad del modelo original mientras se reduce el tamano. El modelo base es caveling-2-mini, a su vez cuantizado desde ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Los tags mencionan "reasoning-efficiency" y "inkling-2-mini", lo que sugiere un diseno orientado a reducir el coste computacional del razonamiento, pero no se detallan las innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento multimodal image-text-to-text (entrada de imagenes junto con texto).
- Razonamiento de multiples pasos (tag "reasoning-efficiency").
- Arquitectura MoE que activa solo una fraccion de los parametros por token, reduciendo el coste de inferencia.
- Compatibilidad con llama.cpp y endpoints estandar de inferencia.
- Soporte de cuantizacion de precision mixta para despliegue eficiente.
- Capacidades de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes: no disponible en la informacion.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Procesamiento de documentos con imagenes: el modelo puede extraer y razonar sobre texto contenido en capturas, diagramas o formularios, gracias a su pipeline image-text-to-text, integrándose en flujos de digitalizacion de archivos.
- Asistentes conversacionales en ingles: su naturaleza conversacional y su ventana de contexto (no especificada) permiten gestionar dialogos multi-turno en atencion al cliente o soporte tecnico.
- Analisis de imagenes tecnicas: interpretacion de esquemas, graficos o capturas de pantalla para generar descripciones o responder preguntas sobre el contenido visual.
- Despliegue local en estaciones de trabajo: al estar en formato GGUF y usar cuantizacion mixta, puede ejecutarse con llama.cpp en hardware de gama alta sin GPU dedicada de datacenter.
- Prototipado rapido de aplicaciones multimodales: la licencia Apache 2.0 y el formato GGUF facilitan la experimentacion en entornos de investigacion y desarrollo.
- Inferencia en entornos con restricciones de memoria: la cuantizacion GSQ-RCO con imatrix reduce el footprint respecto al modelo en precision completa, permitiendo servir el modelo en GPUs de menor VRAM.
- Generacion de descripciones de imagenes para accesibilidad: el modelo puede producir texto alternativo o descripciones detalladas de contenido visual en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 44 GB en formato GGUF con cuantizacion mixta; se requiere al menos esa cantidad de memoria (RAM o VRAM) para cargar los pesos completos, aunque variantes de menor cuantizacion podrian reducir el requisito.
- GPU recomendadas: no disponible en la informacion. Por el tamano del modelo (~26B parametros, 44 GB en GGUF), se necesitarian GPUs con 48 GB o mas de VRAM (A100 80GB, H100, A6000) para carga completa en GPU.
- Cabe en consumer GPU: improbable en GPUs de 24 GB (RTX 4090) para el conjunto completo de pesos; seria necesario usar cuantizaciones mas agresivas o descarga parcial a RAM/CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), y potencialmente otros runners compatibles con GGUF. Compatible con endpoints segun los tags.
- Latencia y throughput estimados: no disponible en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Caveling-2-mini-GSQ-RCO-GGUF | ~26B (MoE) | no disponible | Apache 2.0 | GGUF | Multimodal, cuantizacion mixta |
| ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | GGUF | Modelo base de la cuantizacion |
| caveling-2-mini | no disponible | no disponible | no disponible | no disponible | Modelo base original |

No se dispone de informacion suficiente sobre modelos alternativos de la misma categoria para establecer una comparativa detallada de rendimiento.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- No se dispone de informacion sobre sesgos conocidos del modelo.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de fiabilidad.
- La cuantizacion de precision mixta puede introducir degradacion de calidad respecto al modelo en precision completa, especialmente en tareas de razonamiento complejo.
- El repositorio tiene 44 GB, lo que requiere almacenamiento y memoria considerables.
- No se dispone de informacion sobre la longitud de contexto, lo que limita la planificacion de cargas de trabajo con documentos largos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base original (Inkling-2-Mini) por si impone restricciones adicionales.
- No se dispone de informacion sobre tool calling ni soporte de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/caveman-so/caveling-2-mini-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/caveman-so/caveling-2-mini
- Modelo base cuantizado: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Paper referenciado (arxiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper referenciado (arxiv:2605.00649): https://arxiv.org/abs/2605.00649
