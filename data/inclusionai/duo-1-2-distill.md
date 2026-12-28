# inclusionAI/Duo-1.2-distill

## Resumen

Duo-1.2-distill es la variante destilada en cuatro pasos del modelo de mundo multimodal Duo 1.2, desarrollado por inclusionAI (equipo de Ant Group). Se trata de un world model de interacción audio-visual en tiempo real, capaz de generar vídeo y audio de forma acoplada y recíproca, orientado a aplicaciones de interacción full-duplex donde el modelo reacciona de forma continua a estímulos del usuario.

El paquete publicado en este repositorio no es un modelo autocontenido: contiene únicamente los pesos de "Realization" destilados en formato PyTorch Distributed Checkpoint (DCP), y depende obligatoriamente del paquete `inclusionAI/Duo-1.2-causal-base`, que aporta el componente Intent v2.1.3, los códecs, los modelos de voz y el backbone compartido de Realization. El repositorio ocupa 2,8 GB.

La relevancia de esta release radica en la destilación a cuatro pasos con sampler Euler y flow shift 5.0, que reduce el coste de inferencia frente al modelo base y facilita despliegues de baja latencia en entornos de streaming audio-visual. Los pesos se inicializaron a partir de MiniMax H3 y fueron entrenados posteriormente por el equipo de Duo bajo la licencia comunitaria MiniMax H3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model multimodal audio-visual de interaccion full-duplex (detalles de arquitectura interna no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license (etiqueta `license: other`) |
| Formato de pesos | PyTorch Distributed Checkpoint (DCP) |
| Version | Duo 1.2 |
| Variante | Four-step distilled Realization |
| Dependencia base | inclusionAI/Duo-1.2-causal-base |
| Sampler por defecto | Euler, 4 pasos, flow shift 5.0 |
| Libreria | duo-world-model |
| Tamano del repositorio | 2,8 GB |

## Arquitectura y entrenamiento

El modelo se presenta como un world model recíproco para interacción full-duplex: genera simultáneamente audio y vídeo y responde de forma continua a la entrada del usuario, en lugar de operar como un generador texto-a-vídeo convencional. La arquitectura interna concreta (tipo de backbone, mecanismo de atención, número de capas) no está detallada en la información disponible.

El entrenamiento de esta variante consiste en una destilación a cuatro pasos del modelo Duo 1.2 completo, con un sampler Euler y un flow shift de 5.0 por defecto, lo que sugiere un modelo de difusión o flow matching destilado para reducir el número de pasos de muestreo. Los pesos se inicializaron desde MiniMax H3 y se entrenaron posteriormente por el equipo de Duo. No se dispone de datos sobre el número de tokens, la composición del dataset ni sobre si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de vídeo condicionada por contexto multimodal.
- Generación de audio acoplada a la generación de vídeo.
- Interacción full-duplex: el modelo puede reaccionar de forma continua a estímulos del usuario en lugar de responder por turnos.
- Comportamiento de world model: modela la evolución recíproca de audio y vídeo en una escena interactiva.
- Integración con el componente Intent v2.1.3, suministrado por el paquete `Duo-1.2-causal-base`.
- Inferencia destilada en cuatro pasos, pensada para despliegues de baja latencia.
- Soporte de tool calling, agentes, razonamiento multi-paso, matemáticas, código y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Avatares conversacionales en tiempo real: el modelo puede generar vídeo y voz de forma acoplada y reaccionar de manera continua a la entrada del usuario, lo que es adecuado para agentes virtuales que deben mantener una interacción full-duplex en lugar de una conversación por turnos.
- Streaming interactivo de bajo coste: la destilación a cuatro pasos con sampler Euler reduce el número de pasos de muestreo frente al modelo base, lo que permite plantear despliegues con menor latencia por frame en pipelines de generación audio-visual.
- Prototipado de escenas interactivas para investigación: el world model recíproco permite estudiar cómo evoluciona conjuntamente el audio y el vídeo ante cambios en la entrada, útil en laboratorios de modelos generativos multimodales.
- Demos de interacción audio-visual en navegador o cliente ligero: al depender de un paquete base separado, la arquitectura de dos directorios facilita servir el backbone compartido y superponer los pesos destilados según la carga esperada.
- Evaluación comparativa de destilación: al publicarse como overlay sobre `Duo-1.2-causal-base`, permite medir el impacto de la destilación a cuatro pasos frente al modelo no destilado en tareas de generación audio-visual.
- Integración en runtimes de inferencia: el repositorio está pensado para vLLM-Omni mediante los parámetros `--model-root` y `--realization-dcp`, lo que permite incorporarlo a infraestructuras de servicio existentes basadas en ese runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio de pesos ocupa 2,8 GB, pero el modelo requiere además el paquete `Duo-1.2-causal-base`, cuyo tamaño no se indica en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM-Omni, con preparación del runtime mediante `--model-root weights/Duo-1.2-causal-base` y `--realization-dcp weights/Duo-1.2-distill`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; la destilación a cuatro pasos sugiere una reducción del coste de muestreo, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La única referencia explícita es el propio modelo base `inclusionAI/Duo-1.2-causal-base`, del que esta variante es una destilación a cuatro pasos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Duo-1.2-distill | no disponible | no disponible | no disponible | minimax-h3-community-license | Hugging Face, requiere Duo-1.2-causal-base |
| Duo-1.2-causal-base | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face, paquete base obligatorio |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Este repositorio no es autocontenido: sin el paquete `inclusionAI/Duo-1.2-causal-base` no se dispone de Intent, códecs, modelos de voz ni backbone de Realization.
- Los pesos se inicializaron desde MiniMax H3 y están sujetos a la licencia comunitaria MiniMax H3; deben revisarse `LICENSE` y `NOTICE` antes de cualquier uso comercial.
- No se especifican idiomas soportados, por lo que no puede asumirse cobertura multilingüe.
- No se especifican parámetros totales, longitud de contexto ni requisitos de hardware, lo que impide dimensionar un despliegue en producción sin consultar el repositorio base y el runtime.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una release muy reciente y sin validación comunitaria extensa.
- No hay benchmarks publicados que permitan evaluar la calidad de la destilación frente al modelo base.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/Duo-1.2-distill
- Paquete base: https://huggingface.co/inclusionAI/Duo-1.2-causal-base
- Coleccion de modelos: https://huggingface.co/collections/inclusionAI/duo-v1
- Pagina del proyecto: https://duo-v1.github.io/
- Codigo: https://github.com/inclusionAI/Duo
- Informe tecnico: https://github.com/inclusionAI/Duo/blob/main/assets/Duo_Technical_Report.pdf
