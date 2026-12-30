# FlagRelease/Qwen3.6-35B-A3B-nomtp-hygon-FlagOS

## Resumen

Qwen3.6-35B-A3B-nomtp-hygon-FlagOS es la variante de despliegue del modelo Qwen3.6-35B-A3B adaptada por la comunidad Zhongzhi FlagOS para aceleradores Hygon (DCU BW1000, arquitectura tipo ROCm/HIP). El modelo base es un MoE disperso completamente abierto, con 35.000 millones de parámetros totales y 3.000 millones activos por token, orientado a programación agéntica y razonamiento multimodal. Según la model card, supera a su predecesor Qwen3.5-35B-A3B y compite con modelos densos como Qwen3.5-27B y Gemma4-31B.

La relevancia de esta entrada concreta reside en que FlagOS, pila de software de sistemas completamente abierta, permite ejecutar el modelo sobre chips no NVIDIA con una imagen de contenedor lista para usar probada el día 0. El repositorio incluye scripts de inferencia preconfigurados con vLLM 0.32.0, FlagTree, FlagGems y el plugin vllm-plugin-fl, lo que reduce el coste de portabilidad. La adaptación está validada mediante benchmarks comparativos frente a la pila nativa de NVIDIA.

Con una licencia Apache 2.0, pesos en safetensors y una ventana de contexto configurada de hasta 262.144 tokens en el servidor de ejemplo, el modelo se posiciona como una opción abierta para cargas de trabajo agénticas y multimodales sobre hardware alternativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso (tipo Qwen3.5 MoE, `qwen3_5_moe`) |
| Parametros totales | 35.951.822.704 (35,9B) |
| Parametros activos | ~3B (según model card) |
| Longitud de contexto | 262.144 tokens configurados en el servidor vLLM de ejemplo |
| Tipos de cuantizacion | BF16 nativo del paquete; el repositorio no lista otros formatos |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es una arquitectura transformer con mezcla de expertos (MoE) de tipo disperso: 35.000 millones de parámetros totales de los que aproximadamente 3.000 millones están activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño. La model card no detalla la composición del dataset ni el número de tokens de entrenamiento, ni indica si hubo etapas de RLHF o DPO; tampoco describe innovaciones técnicas concretas como decodificación especulativa o atención lineal. Tampoco se documenta el procedimiento de entrenamiento Multimodal más allá de mencionar «capacidades de percepción y razonamiento multimodal».

La contribución específica de esta entrada es la adaptación a chips Hygon mediante FlagOS: los operadores se ejecutan через FlagGems en lugar de la pila CUDA, el compilador unificado FlagTree (0.7.0+hcu3.6) y el plugin `vllm-plugin-fl` sustituyen la ruta nativa, y el servidor vLLM se lanza con tensor-parallel de 4 sobre 4 DCU BW1000. El despliegue incluye una configuración de compilación con `cudagraph_mode` PIECEWISE, longitudes de captura hasta 32 y opciones de fusión desactivadas. La model card menciona además validación de consistencia frente a la pila original de NVIDIA mediante benchmarks públicos.

## Capacidades

- Generación de texto en chino e inglés.
- Razonamiento y matemáticas, con parser de razonamiento `qwen3` configurado en vLLM (etiquetas think).
- Capacidades de programación agéntica destacadas según la model card, comparables a modelos de mayor tamaño.
- Percepción y razonamiento multimodal: la guía de invocación incluye ejemplos con entrada de imagen (`image_url` en base64).
- Razonamiento en varios pasos y modo de razonamiento (reasoning parser activado en el servidor).
- Integración con clientes tipo AnythingLLM y API compatible con OpenAI (`/v1/chat/completions`).
- El soporte de tool calling y function calling no se detalla en la documentación disponible.

## Casos de uso

- Programación agéntica y asistencia a desarrolladores: el modelo está orientado a tareas de codificación en varios pasos; su tamaño activo de ~3B permite latencia baja en servidores compartidos, y el parser de razonamiento facilita separar el proceso interno de la respuesta final.
- Análisis de documentos e imágenes en atención al cliente: la entrada multimodal junto a una ventana de hasta 262.144 tokens permite procesar tickets, capturas y conversaciones largas en un único contexto.
- Pipelines de automatización con agentes en producción: la API compatible con OpenAI y el despliegue en contenedor permiten sustituir el backend de modelos en sistemas existentes sin cambiar el código cliente.
- Despliegue sobre hardware alternativo a NVIDIA: organizaciones con aceleradores Hygon (DCU BW1000) pueden ejecutar un MoE de 35B sin reescribir la pila, usando la imagen FlagOS-Hygon y la configuración de tensor-parallel 4.
- Evaluación comparativa y auditoría de software: la model card publica comparativas con la pila nativa de NVIDIA, útil para equipos que validan la consistencia numérica tras portar un modelo a otra plataforma.
- Aplicaciones multilingües chino-inglés: traducción, resumen y generación de contenido en ambos idiomas dentro de una misma conversación multi-turno.
- Prototipado rápido con AnythingLLM: la guía incluye los pasos de configuración para conectar el modelo a un cliente de escritorio con interfaz gráfica.

## Benchmarks y rendimiento

La model card publica una tabla comparativa entre la pila nativa de NVIDIA y la pila FlagOS sobre Hygon:

| Metrica | NVIDIA Origin | Hygon FlagOS |
|---|---:|---:|
| MMBench_EN | 91,6 | 91,1 |
| MMStar | 78,93 | 77,87 |
| GPQA_Diamond | no disponible | 82,1 |
| ERQA | no disponible | 57,14 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Referencia de despliegue documentada: 4 x Hygon DCU BW1000 con tensor-parallel-size 4 y BF16.
- VRAM estimada: con BF16 y ~35,9B parámetros, el peso del modelo ronda los 72 GB, repartidos entre las 4 aceleradores (unos 18 GB por dispositivo), lo que cuadra con el tamaño del repositorio (71,9 GB). El servidor de ejemplo usa `--gpu-memory-utilization 0.9`.
- No cabe en una GPU consumer de gama alta en BF16; haría falta cuantización (no documentada en el repositorio) o reparto en varias GPU.
- Opciones de despliegue: vLLM 0.32.0 con el plugin `vllm-plugin-fl`, imagen Docker `harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:qwen3.6-35b-a3b-nomtp-hygon-20261220`, y un script alternativo con `--enforce-eager` para evitar el grafo compilado.
- Otros frameworks (llama.cpp, Ollama, TGI) no se documentan en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-nomtp-Hygon-FlagOS | 35,9B totales / ~3B activos | 262.144 (config. de servidor) | MMBench_EN 91,1; MMStar 77,87; GPQA_Diamond 82,1 | Apache 2.0 | Hugging Face y ModelScope |
| Qwen3.5-35B-A3B (predecesor) | 35B / ~3B activos | no disponible | Inferior según model card | no disponible | no disponible |
| Qwen3.5-27B (denso) | 27B | no disponible | Comparable según model card | no disponible | no disponible |
| Gemma4-31B (denso) | 31B | no disponible | Comparable según model card | no disponible | no disponible |

Los datos de los modelos alternativos provienen únicamente de la comparación cualitativa de la model card; no se han publicado tablas comparativas detalladas en la información disponible.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos; el modelo está entrenado principalmente en chino e inglés, lo que puede degradar el rendimiento en otros idiomas no listados.
- Riesgo de alucinación: como en cualquier LLM, no se reportan tasas específicas; en tareas factuales y multimodal se recomienda validación humana.
- Idiomas: solo se declaran chino e inglés; el castellano no aparece en la lista de idiomas soportados.
- Licencia: Apache 2.0 permite uso comercial, pero debe conservarse la atribución correspondiente; la model card no incluye restricciones adicionales explícitas.
- El paquete está pensado para Hygon DCU BW1000; no se garantiza su funcionamiento directo sobre otras arquitecturas sin adaptación.
- La configuración de compilación desactiva fusiones (`fuse_norm_quant`, `fuse_act_quant`, `fuse_attn_quant`) y existe una alternativa `--enforce-eager`; en producción conviene validar el rendimiento real sobre la pila compilada.
- La documentación no cubre tool calling, function calling ni cuantización posterior, y el pipeline de la ficha de Hugging Face no está definido.
- Confiando en la model card, las diferencias de rendimiento entre la pila FlagOS y NVIDIA son pequeñas pero no nulas (hasta ~1 punto en MMStar).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FlagRelease/Qwen3.6-35B-A3B-nomtp-hygon-FlagOS
- Baseline FlagEval (NVIDIA): https://flageval.baai.ac.cn/#/eval/detail?id=3903
- Imagen Docker FlagOS-Hygon: harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:qwen3.6-35b-a3b-nomtp-hygon-20261220
- Descarga vía ModelScope: `modelscope download --model FlagRelease/Qwen3.6-35B-A3B-nomtp-hygon-FlagOS`
- Cliente AnythingLLM (referenciado): https://anythingllm.com/
