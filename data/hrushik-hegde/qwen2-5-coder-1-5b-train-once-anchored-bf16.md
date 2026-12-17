# Hrushik-Hegde/qwen2.5-coder-1.5b-train-once-anchored-bf16

## Resumen

`Hrushik-Hegde/qwen2.5-coder-1.5b-train-once-anchored-bf16` es un ajuste fino del modelo base Qwen2.5-Coder-1.5B de Alibaba Cloud, desarrollado por Hrushik Hegde como backbone del sistema de salida temprana (early exit) descrito en el trabajo *GREEN-CODE Revisited: Replication and Negative Results for Energy-Aware Early Exit in Code Completion*. El modelo incorpora un delta LoRA "anchored train-once" ya fusionado en los pesos y almacenado en bfloat16.

Su relevancia es fundamentalmente de investigacion: sirve como pieza central reproducible para evaluar tecnicas de eficiencia energetica en autocompletado de codigo, con tensores byte a byte identicos a los que genera el codigo de evaluacion a partir del modelo base mas el delta LoRA publicado. No es un modelo generalista nuevo, sino un artefacto de replicacion orientado a experimentos de early exit.

Con 1.543.714.304 parametros (aproximadamente 1,5 mil millones), arquitectura Qwen2 y licencia Apache 2.0, el modelo hereda las capacidades de generacion de codigo de Qwen2.5-Coder-1.5B, pero su uso completo requiere componentes adicionales (adaptadores por salida, cabeza de decision de rango 512 y controlador) disponibles en el paquete de replicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 3,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-Coder-1.5B`, un transformer decoder-only de la familia Qwen2 especializado en codigo. Sobre esa base se aplico un ajuste fino con LoRA bajo el esquema "anchored train-once", cuyo delta se fusiono posteriormente en los pesos y se almaceno en bfloat16. Los tensores resultantes son byte a byte identicos a los que produce el codigo de evaluacion al combinar el modelo base con el delta LoRA liberado.

La innovacion tecnica principal no reside en el entrenamiento en si, sino en el sistema de early exit que este backbone alimenta: la inferencia puede abandonar capas intermedias mediante adaptadores especificos por salida, una cabeza de decision de rango 512 y un controlador que decide cuando terminar el calculo. Estos componentes no estan incluidos en el repositorio del modelo, sino en el paquete de replicacion asociado. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto y autocompletado de codigo, heredadas de Qwen2.5-Coder-1.5B.
- Soporte de early exit mediante componentes externos (adaptadores por salida, cabeza de decision y controlador) para reducir coste energetico en inferencia.
- Compatibilidad con `transformers` y con `text-generation-inference` (tag `endpoints_compatible`).
- Capacidad conversacional segun los tags del repositorio.
- Uso como backbone de investigacion para experimentos de eficiencia energetica en code completion.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Replicacion de experimentos de early exit: el modelo permite reproducir exactamente los resultados del trabajo GREEN-CODE Revisited cargando los pesos publicados y los componentes del paquete de replicacion.
- Investigacion en eficiencia energetica de LLM: sirve como punto de partida para medir ahorro de computo al truncar capas en tareas de autocompletado de codigo.
- Autocompletado de codigo en entornos con restricciones de energia: integrado con el controlador de early exit, puede reducir el consumo en inferencia respecto a ejecutar todas las capas.
- Evaluacion comparativa de tecnicas de salida temprana: al ser un artefacto reproducible byte a byte, facilita comparaciones controladas frente a otros esquemas de early exit.
- Base para nuevos ajustes LoRA: al estar en bf16 y con licencia Apache 2.0, puede reutilizarse como punto de partida para experimentos propios de fine-tuning.
- Docencia y formacion: ejemplo practico de como fusionar un delta LoRA en un modelo base y publicar pesos reproducibles para investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y cache KV (el repo ocupa 3,1 GB).
- Cabe en GPU de consumo: cualquier GPU con 8 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) puede ejecutarlo en bf16 o fp16.
- GPU de datacenter: A100, H100 y similares son compatibles pero sobredimensionadas para un modelo de 1,5B.
- Opciones de despliegue: `transformers` (soporte oficial), `text-generation-inference` (tag `endpoints_compatible`); llama.cpp, Ollama o vLLM no estan documentados en la informacion disponible, aunque el formato safetensors es convertible.
- Nota de carga: el autor recomienda cargar en fp32 y convertir a bf16, ya que cargar directamente en bf16 no convierte el buffer rotatorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Hrushik-Hegde/qwen2.5-coder-1.5b-train-once-anchored-bf16 | 1,54B | no disponible | Apache 2.0 | Ajuste LoRA fusionado para early exit |
| Qwen/Qwen2.5-Coder-1.5B | 1,54B | no disponible | Apache 2.0 | Modelo base original de Alibaba Cloud |
| Qwen2.5-Coder-7B | 7B | no disponible | Apache 2.0 | Version mayor de la misma familia |

El modelo aqui descrito es funcionalmente equivalente al base Qwen2.5-Coder-1.5B salvo por el delta LoRA fusionado, que solo aporta valor dentro del sistema de early exit. La comparativa con modelos de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigacion: sin los adaptadores por salida, la cabeza de decision y el controlador del paquete de replicacion, no ofrece la funcionalidad de early exit.
- Los tensores son byte a byte identicos al backbone construido desde el modelo base mas el delta LoRA; no debe esperarse una mejora de calidad general respecto a Qwen2.5-Coder-1.5B.
- Riesgo de alucinacion y sesgos: heredados del modelo base; no se documentan analisis especificos.
- Carga en bf16 directa puede producir resultados incorrectos por el buffer rotatorio; seguir el procedimiento fp32 y conversion del autor.
- Longitud de contexto e idiomas soportados no estan documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse los avisos de terceros en `NOTICE.md`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hrushik-Hegde/qwen2.5-coder-1.5b-train-once-anchored-bf16
- Codigo del proyecto GREEN-CODE Revisited: https://github.com/Hrushik007/GREEN-CODE-Revisited
- Paquete de replicacion (datos, salidas, adaptadores, cabezas de decision, controladores): https://huggingface.co/datasets/Hrushik-Hegde/GREEN-CODE-Revisited-data
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
