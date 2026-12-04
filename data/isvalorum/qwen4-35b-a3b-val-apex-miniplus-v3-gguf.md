# IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF

## Resumen

Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF es una cuantizacion GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario independiente IsValorum bajo la serie "APEX Quantization". No se trata de un modelo entrenado desde cero, sino de una conversion a formato llama.cpp pensada para inferencia local, con una asignacion de precision por tensor (quantization map) auditada y documentada. El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales de imagen-texto, y la cuantizacion conserva el proyector de vision (`mmproj`) y un modulo de prediccion multi-token (`mtp`).

El paquete incluye tres artefactos: los pesos principales cuantizados (24,90 GiB segun la model card), el proyector de vision `mmproj-Qwen4-35B-A3B-Q8_0.gguf` (585,74 MiB) y el modulo `mtp-Qwen4-35B-A3B-Q4_0.gguf` (1,12 GiB). La relevancia de esta publicacion es practica: permite ejecutar un modelo MoE multimodal de gran tamano en hardware de consumo o en estaciones de trabajo con VRAM limitada, manteniendo capas sensibles (parametros de estado recurrente SSM, atencion) en precisiones mas altas que el resto.

La ficha se basa exclusivamente en los metadatos de Hugging Face y en la model card proporcionada. El autor no publica resultados de benchmarks, composicion del dataset de entrenamiento ni detalles sobre el proceso de cuantizacion mas alla del mapa de tensores. El numero de parametros reportado en safetensors (55.518.065.792) no coincide con la denominacion "35B-A3B" del nombre, lo que conviene tener en cuenta al planificar el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con componentes SSM/recurrentes (según nombres de tensores `ssm_*` y `ple_*`), multimodal imagen-texto |
| Parametros totales | 55.518.065.792 (dato de safetensors del modelo base); el nombre comercial indica 35B |
| Parametros activos | 3B (según la denominacion "A3B"; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con mezcla por tensor: Q4_K, Q5_K, Q6_K, Q4_0, Q8_0, BF16, F16, F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos principales + `mmproj` + `mtp` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con rutas recurrentes: el mapa de tensores auditado revela 30 capas con parametros `ssm_a`, `ssm_beta_alpha`, `ssm_conv1d` y `attn_qkv_gate`, ademas de parametros `ple_conv1d`, `ple_key` y `ple_value` en la capa 1. Esto sugiere una arquitectura hibrida que combina atencion con mecanismos de estado (SSM) y algun tipo de embedding posicional o de capa (PLE). La presencia de `attn_qkv_gate` en 30 capas y proyecciones de atencion separadas (`attn_q`, `attn_k`, `attn_v`, `attn_output`) en capas alternas (bloques 3 a 39 cada 4) indica un patron de atencion no uniforme entre capas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card no documenta el proceso de entrenamiento del modelo base, solo el de cuantizacion. La innovacion tecnica destacable de esta publicacion es el mapa de cuantizacion quirurgica: los parametros de estado recurrente (`ssm_a`, `ssm_conv1d`) se mantienen en F32, los `ssm_beta_alpha` y `ple_*` en BF16, la proyeccion de salida en Q6_K y las proyecciones de atencion alternan Q5_K y Q6_K, mientras que las proyecciones `attn_qkv_gate` bajan a Q4_K. El modulo `mtp` (multi-token prediction) se incluye como artefacto separado en Q4_0/Q6_K/BF16/F32, lo que sugiere soporte de decodificacion especulativa o prediccion multi-token en llama.cpp.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), gracias al proyector de vision `mmproj` incluido.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen4, no documentadas explicitamente en la model card.
- Prediccion multi-token mediante el modulo `mtp`, orientada a acelerar la decodificacion.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su despliegue en infraestructuras tipo Hugging Face Inference Endpoints o servidores compatibles con la API de OpenAI.
- Soporte de tool calling y agentes: no documentado en la model card; el ecosistema V-Agent del autor integra servidores MCP, pero no se confirma que el modelo en si soporte function calling de forma nativa.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistencia conversacional local con privacidad: al ejecutarse en llama.cpp sobre hardware propio, el modelo permite desplegar un chatbot multi-turno sin enviar datos a la nube, adecuado para entornos con requisitos de confidencialidad.
- Analisis de documentos con imagenes: la inclusion del proyector de vision permite procesar capturas, diagramas o formularios escaneados junto con texto, por ejemplo para extraer datos de facturas o tickets en un pipeline local.
- Prototipado de agentes de escritorio: el autor distribuye V-Agent, un agente de Windows que integra llama.cpp y servidores MCP; este GGUF es el modelo de referencia para probar flujos de agente con herramientas locales (ficheros, busqueda web, navegador).
- Inferencia en estaciones de trabajo con VRAM limitada: con 24,90 GiB de pesos principales mas 1,12 GiB de `mtp` y 0,59 GiB de `mmproj`, el modelo cabe en GPUs de 32 GB o en configuraciones multi-GPU de consumo, lo que permite experimentar con un MoE grande sin clúster dedicado.
- Generacion de codigo en entornos air-gapped: al ser un GGUF ejecutable con llama.cpp, puede integrarse en pipelines de CI/CD o asistentes de IDE que no tienen acceso a internet, siempre que se valide su calidad en la tarea concreta.
- Investigacion sobre cuantizacion: el mapa de tensores auditado y el desglose por capas lo convierten en un caso de estudio util para analizar el impacto de precisiones mixtas en modelos MoE hibridos con componentes SSM.
- Despliegue en endpoints compatibles: el tag `endpoints_compatible` permite servirlo detras de una API compatible con OpenAI para aplicaciones que ya consumen ese formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 24,90 GiB para los pesos principales, mas 1,12 GiB del modulo `mtp` y 0,59 GiB del proyector de vision, lo que suma en torno a 26,6 GiB solo en pesos. Hay que anadir el espacio para el contexto KV y buffers de llama.cpp, por lo que conviene reservar 28-32 GiB de VRAM para uso comodo.
- GPU recomendadas: A100 40 GB, H100, L40S 48 GB, RTX A6000 48 GB. En GPUs de consumo, una RTX 4090 (24 GB) queda justa y probablemente requiera offload parcial a CPU o reducir el contexto; configuraciones multi-GPU (2x RTX 3090/4090) son mas realistas.
- Cabe en consumer GPU: parcialmente. Una sola RTX 4090 de 24 GB no alberga los 26,6 GiB de pesos mas contexto; se necesita offload a RAM o dos GPUs.
- Opciones de despliegue: llama.cpp (CUDA, Vulkan, CPU segun la model card), V-Agent (agente de escritorio del autor con motores llama.cpp, Strata/PolyStrata y Strata Rust), y cualquier servidor compatible con GGUF y la API de OpenAI.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con 3B de parametros activos (segun denominacion), el throughput por token deberia ser bajo en comparacion con modelos densos del mismo tamano total, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3 (este) | 55,5B totales / 3B activos (segun nombre) | no disponible | Apache 2.0 | GGUF | Cuantizacion mixta auditada, incluye vision y mtp |
| Qwen4-35B-A3B-APEX-I-NanoPlus-V3 (mismo autor) | mismo base | no disponible | Apache 2.0 | GGUF | Variante de menor huella (22,13 GiB) |
| Qwen/Qwen4-35B-A3B (modelo base) | 55,5B totales | no disponible | Apache 2.0 | safetensors | Pesos originales sin cuantizar |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de precision respecto al modelo base; el impacto real en calidad no esta medido ni documentado por el autor.
- El numero de parametros de safetensors (55,5B) no coincide con la denominacion "35B-A3B"; conviene verificar el tamano real antes de planificar el despliegue.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base ni de la cuantizacion.
- No se documentan los idiomas soportados; el rendimiento en castellano no esta verificado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen puede tener terminos adicionales que conviene revisar en su repositorio original.
- El autor es un cuantizador independiente, no el equipo de Qwen; la publicacion tiene 0 descargas y 5 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente nula.
- El modulo `mtp` y el proyector `mmproj` son artefactos separados; un despliegue que solo cargue los pesos principales perdera las capacidades multimodales y de prediccion multi-token.
- No hay garantias de soporte a largo plazo ni de actualizaciones por parte del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NanoPlus: https://huggingface.co/IsValorum/Qwen4-35B-A3B-APEX-I-NanoPlus-V3-GGUF
- V-Agent (agente de escritorio del autor): https://github.com/IsValorum/V-Agent
- Releases de V-Agent: https://github.com/IsValorum/V-Agent/releases/latest
- Arquitectura de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/docs/ARCHITECTURE.md
- Licencia de V-Agent: https://github.com/IsValorum/V-Agent/blob/main/LICENSE
- Apoyo al autor (Ko-fi): https://ko-fi.com/isvalorum
