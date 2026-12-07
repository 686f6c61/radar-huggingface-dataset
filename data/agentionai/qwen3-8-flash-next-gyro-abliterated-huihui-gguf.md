# agentionai/Qwen3.8-Flash-Next-Gyro-abliterated-Huihui-GGUF

## Resumen
Qwen3.8-Flash-Next-Gyro-abliterated-Huihui-GGUF es una cuantizacion en formato GGUF del modelo huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated, que a su vez es una version "abliterated" del Qwen3.8-Flash-Next. La ablacion (eliminacion de la direccion de rechazo de los pesos) es obra de huihui-ai; el trabajo de cuantizacion y empaquetado corre a cargo de agentionai bajo la denominacion comercial "Gyro". El modelo base es un transformer de tipo mezcla de expertos (MoE) con 125.743.653.760 parametros totales y capacidades multimodales (pipeline image-text-to-text).

El interes de esta publicacion radica en que comprime un MoE de 125B en tres tamanos (Gyro-S, Gyro-M y Gyro-L) pensados para ejecutarse en una sola GPU de 32 GB, 48 GB o 64 GB de memoria unificada respectivamente, manteniendo contexto de hasta 64k tokens. Emplea tipos de cuantizacion propietarios basados en trellis (TQK6/TQK7, TQ2_T, TQP5-7) que no cargan en llama.cpp upstream y requieren runtimes especificos (Strata, strix-llama.cpp o el fork de agentionai).

La relevancia actual es doble: por un lado demuestra que es viable servir un MoE de gran tamano en hardware de consumo o de gama profesional con perdida de calidad medida (divergencia KL entre 0.164 y 0.397 frente al original); por otro, la abliteracion elimina la mayor parte de los rechazos del modelo, lo que lo hace inadecuado para despliegues sin filtros externos de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal (linear-attention) y atencion completa; multimodal (image-text-to-text) |
| Parametros totales | 125.743.653.760 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 64k tokens (segun la model card) |
| Tipos de cuantizacion | TQK6/TQK7 (Gyro-S), TQ2_T (Gyro-M), TQP5-7 (Gyro-L); sufijos de archivo TQ1_0, TQ2_0, TQ3_0 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (con proyector de vision mmproj-F16 y draft MTP separados) |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos con atencion hibrida: combina capas de atencion completa con capas de atencion lineal, e incorpora expertos compartidos y expertos enrutados. La publicacion incluye un proyector de vision (mmproj-F16.gguf) para entrada de imagenes y un modelo draft para decodificacion especulativa (mtp-Qwen3.8-Flash-Next-draft.gguf), lo que sugiere soporte de decodificacion especulativa multi-token en el runtime.

Sobre el entrenamiento del modelo original no se aporta informacion en la documentacion disponible: no se indica numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Respecto a la abliteracion, la model card detalla que solo se modifican los tensores que escriben en el residual stream: en Gyro-S y Gyro-M (huihui-ai v1) son 144 de 1.224 tensores (salidas de atencion y atencion lineal, y proyecciones down de expertos compartidos y enrutados); en Gyro-L (huihui-ai v2) son 96 tensores (salidas de atencion y atencion lineal, y proyecciones down de expertos compartidos), quedando los expertos enrutados identicos al modelo sin ablacionar.

## Capacidades
- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text, requiere mmproj-F16.gguf).
- Generacion de codigo: la model card afirma que la abliteracion degrada poco el rendimiento en texto tecnico y codigo (divergencia KL inferior a 0.005 respecto a los ficheros Gyro no abliterados en S y M).
- Decodificacion especulativa mediante modelo draft MTP.
- Contexto largo de hasta 64k tokens.
- Al eliminar la direccion de rechazo, responde a peticiones que el modelo original rechazaria (comportamiento "uncensored").
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso
- Servicio local de un MoE de 125B en una GPU de 32 GB: con el fichero Gyro-S (28,8 GiB a 64k de contexto) se puede desplegar el modelo completo en tarjetas como la RTX 5090 o profesionales de 32 GB, algo inviable con los pesos en precision completa.
- Estaciones de trabajo con memoria unificada de 64 GB: el fichero Gyro-L (50,21 GiB de pesos) esta pensado para equipos tipo Strix Halo, permitiendo ejecutar la variante de mayor calidad sin GPU dedicada de gran VRAM.
- Investigacion sobre alineacion y seguridad: la abliteracion documentada tensor a tensor permite estudiar como se distribuye la direccion de rechazo en un MoE de gran escala y medir su impacto con divergencia KL.
- Analisis de documentos tecnicos con imagenes: el pipeline image-text-to-text y el contexto de 64k permiten procesar manuales, diagramas o capturas junto con texto largo en una sola pasada.
- Generacion de codigo en pipelines internos: la model card reporta que la abliteracion apenas afecta a texto tecnico y codigo, por lo que es utilizable como asistente de programacion en entornos controlados donde no se desea filtrado de respuestas.
- Evaluacion comparativa de cuantizaciones: los tres tamanos con KLD medido (0.397, 0.295 y 0.164) permiten estudiar el compromiso entre memoria, velocidad y fidelidad al modelo original en cargas reales.
- Despliegue en hardware AMD: los runtimes soportados (Strata con RX 7000/9000/R9700, strix-llama.cpp con Vulkan/HIP) habilitan inferencia en GPUs AMD, no solo NVIDIA.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta metricas de fidelidad de la cuantizacion y de memoria:

| Metrica | Gyro-S (TQ1_0) | Gyro-M (TQ2_0) | Gyro-L (TQ3_0) |
|---|---|---|---|
| Memoria GPU a 64k contexto | 28,8 GiB | ~37 GiB | 50,21 GiB (pesos) |
| Divergencia KL vs modelo original | 0,397 | 0,295 | 0,164 |
| Hardware objetivo | 32 GB | 48 GB (2x24 GB o 64 GB unificada) | 64 GB unificada (Strix Halo) |

## Requisitos de hardware
- VRAM estimada: 28,8 GiB para Gyro-S a 64k de contexto; aproximadamente 37 GiB para Gyro-M; 50,21 GiB solo de pesos para Gyro-L.
- GPU recomendadas: tarjetas de 32 GB para Gyro-S; 2x24 GB o equipos con 64 GB de memoria unificada para Gyro-M; Strix Halo (memoria unificada de 64 GB) para Gyro-L. La model card no cita modelos concretos de NVIDIA ni de AMD mas alla de las familias RX 7000, RX 9000 y R9700.
- Cabe en GPU de consumo: si, en el caso de Gyro-S en tarjetas de 32 GB; Gyro-M y Gyro-L requieren configuraciones multi-GPU o memoria unificada.
- Opciones de despliegue: llama.cpp upstream no carga estos ficheros todavia. Se requiere Strata 0.2.0 o superior (NVIDIA y AMD), halo-box/strix-llama.cpp master (AMD Strix Halo, con CPU, Vulkan y HIP) o agentionai/llama.cpp (CPU, Vulkan, CUDA). Gyro-L necesita ademas los tipos pair-trellis de agentionai/llama.cpp o de la rama Strata de agentionai. Se ofrece un contenedor Docker con el fork de llama.cpp precompilado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Gyro-abliterated (esta ficha) | 125,7B (MoE) | 64k | GGUF trellis | qwen-community-1.0 | Abliterado; requiere runtimes propios |
| Qwen3.8-Flash-Next-Gyro (sin abliterar) | 125,7B (MoE) | 64k | GGUF trellis | qwen-community-1.0 | Misma codificacion, con rechazos intactos; KLD de referencia |
| huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated | 125,7B (MoE) | no disponible | safetensors | no disponible | Pesos completos abliterados; sin cuantizar |
| Qwen3.8-Flash-Next (original) | 125,7B (MoE) | no disponible | no disponible | qwen-community-1.0 | Modelo base sin ablacionar |

## Limitaciones y advertencias
- La abliteracion elimina la mayor parte de los rechazos del modelo; la propia model card incluye un aviso de uso. No es apto para aplicaciones de cara al publico sin un filtro de seguridad externo.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero es un riesgo inherente a los modelos generativos de esta escala.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera de los idiomas principales del modelo base.
- La licencia qwen-community-1.0 impone condiciones adicionales al uso comercial; conviene revisar el texto completo antes de desplegar en produccion.
- Los ficheros no cargan en llama.cpp upstream: la compatibilidad esta limitada a los runtimes indicados (Strata, strix-llama.cpp, agentionai/llama.cpp), lo que reduce la portabilidad y complica el mantenimiento.
- La perdida de calidad por cuantizacion es medible: KLD de 0,397 en Gyro-S frente al original, la mas alta de las tres variantes.
- El repositorio ocupa 536,7 GB, por lo que la descarga selectiva de un unico fichero es imprescindible.
- No hay datos publicados sobre soporte de tool calling, capacidades de agente ni benchmarks estandar, lo que dificulta comparar su rendimiento real con alternativas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/agentionai/Qwen3.8-Flash-Next-Gyro-abliterated-Huihui-GGUF
- Modelo base abliterado (huihui-ai v1): https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated
- Modelo base abliterado v2 (GGUF): https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2-GGUF
- Gyro card (guia completa, sin abliterar): https://huggingface.co/agentionai/Qwen3.8-Flash-Next-Gyro-GGUF
- Web de agentionai: https://www.agention.ai/
- Agente de codigo Marshall: https://marshall.agention.ai
- Runtime Strata: https://github.com/Niko1221/Strata
- llama.cpp para Strix Halo: https://github.com/halo-box/strix-llama.cpp
- Fork de llama.cpp de agentionai: https://gitlab.com/agentionai-group/llama.cpp
- Rama Strata de agentionai: https://gitlab.com/agentionai-group/strata/-/tree/main
