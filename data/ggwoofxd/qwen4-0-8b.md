# GGWoofXD/Qwen4-0.8B

## Resumen

Qwen4-0.8B WSP es un modelo de chat de 0,8 mil millones de parametros derivado de Qwen3.5-0.8B, publicado por el usuario GGWoofXD en Hugging Face. Se distribuye como un unico archivo GGUF ya fusionado (sin adaptador LoRA separado) y combina el comportamiento original de Weight-Space Programming (WSP) del modelo base con un ajuste fino mediante LoRA orientado a estilos de respuesta y conocimiento de tareas.

El modelo esta pensado para inferencia local en equipos con 8 GB de VRAM, con pipeline declarado `image-text-to-text` y soporte unicamente de ingles. Su propuesta principal es conservar el comportamiento anti-bucle de WSP en las capas 15 y 19 mientras se anaden patrones de respuesta mas concisos, planificacion de tareas mas estructurada y conocimiento adicional procedente del dataset de destilacion `ortexvortex/Qwen4Max-Hy4Flash-Distill`.

Es relevante como ejemplo de experimentacion abierta con tecnicas de edicion de pesos (weight-space programming) sobre modelos pequenos, aunque su tamano de 752 millones de parametros limita seriamente el razonamiento complejo y la fiabilidad en generacion de codigo. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 17 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-0.8B (detalles internos no disponibles) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3.5-0.8B, un transformer de 0,8B parametros, y se ha modificado en dos fases segun la model card: por un lado, se conserva el comportamiento de Weight-Space Programming (WSP) del modelo base en las capas 15 y 19, descrito como comportamiento anti-bucle; por otro, se aplica un ajuste fino con LoRA sobre el dataset `ortexvortex/Qwen4Max-Hy4Flash-Distill` para incorporar nuevos estilos de respuesta, conocimiento de tareas y patrones de razonamiento.

Los pesos LoRA se han fusionado en el modelo base, de modo que la distribucion es un unico GGUF autonomo sin adaptadores separados. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas adicionales mas alla de la integracion de WSP. El modelo base declarado es `RikiyaT/Qwen3.5-0.8B-weight-space-programming`.

## Capacidades

- Generacion de texto conversacional en ingles.
- Planificacion de tareas mas estructurada y organizacion de pasos de implementacion, segun los cambios observados por el autor.
- Respuestas mas concisas y con formato distinto respecto al modelo base.
- Comportamiento anti-bucle heredado de Weight-Space Programming en las capas 15 y 19.
- Pipeline declarado `image-text-to-text`, aunque la model card no detalla capacidades de vision concretas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el autor advierte de que el modelo tiene dificultades con el razonamiento complejo.
- Capacidades multilingues: limitadas al ingles.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Chat local en equipos de consumo: el modelo esta disenado para ejecutarse en sistemas con 8 GB de VRAM mediante LM Studio o llama.cpp, lo que permite prototipar asistentes conversacionales en ingles sin infraestructura en la nube.
- Asistencia a tareas de planificacion sencilla: el ajuste fino mejora la organizacion de pasos de implementacion, por lo que puede emplearse para descomponer tareas acotadas en listas de acciones.
- Experimentacion en investigacion sobre edicion de pesos: al conservar WSP en capas concretas (15 y 19), sirve como caso de estudio reproducible para analizar tecnicas de weight-space programming y su efecto anti-bucle.
- Generacion de borradores de codigo en entornos de prueba: el autor indica que puede producir codigo roto, por lo que su uso realista se limita a borradores o ejemplos que un desarrollador revisa y corrige.
- Educacion y demostraciones de modelos pequenos: util para mostrar en talleres las limitaciones y el comportamiento de un modelo de 0,8B frente a alternativas mayores.
- Evaluacion comparativa de cuantizaciones GGUF: al distribuirse en GGUF, permite medir el impacto de distintas cuantizaciones en calidad y latencia sobre un mismo modelo fusionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor indica que esta disenado para funcionar comodamente en sistemas con 8 GB de GPU VRAM; el requisito real depende de la cuantizacion, la longitud de contexto y la configuracion de KV-cache.
- GPU recomendadas: no se especifican modelos concretos; por el perfil de 0,8B en GGUF, encaja en GPU de consumo con 8 GB o mas (por ejemplo, gama RTX xx60/xx70), aunque el autor no lo confirma.
- GPU de consumo: si cabe en GPU de consumo, segun la propia model card (8 GB de VRAM).
- Opciones de despliegue: LM Studio y llama.cpp (sujeto a compatibilidad de arquitectura y GGUF); no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-0.8B WSP | 752.393.024 | no disponible | Apache 2.0 | GGUF | Fusionado con LoRA, WSP en capas 15 y 19, solo ingles |
| Qwen3.5-0.8B (base) | no disponible | no disponible | no disponible | no disponible | Modelo base declarado del que deriva |
| RikiyaT/Qwen3.5-0.8B-weight-space-programming | no disponible | no disponible | no disponible | no disponible | Base directa con comportamiento WSP original |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a filiacion y formato.

## Limitaciones y advertencias

- El tamano de 0,8B parametros limita la capacidad de razonamiento complejo.
- La generacion de codigo no garantiza implementaciones funcionales; el autor advierte de que puede producir codigo roto.
- El ajuste fino no elimina alucinaciones ni errores logicos.
- El rendimiento depende de los ajustes de inferencia y de la cuantizacion empleada.
- El modelo solo declara soporte de ingles.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales ni obligaciones de atribucion especificas en la informacion disponible.
- El repositorio no tiene descargas ni likes, por lo que no existe validacion comunitaria del comportamiento declarado.
- El pipeline `image-text-to-text` no viene acompanado de documentacion sobre capacidades de vision, lo que genera incertidumbre sobre ese uso.
- La longitud de contexto no esta documentada, lo que dificulta planificar despliegues con ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/GGWoofXD/Qwen4-0.8B
- Modelo base: https://huggingface.co/RikiyaT/Qwen3.5-0.8B-weight-space-programming
- Dataset de destilacion: https://huggingface.co/datasets/ortexvortex/Qwen4Max-Hy4Flash-Distill
