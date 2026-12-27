# FlagRelease/MiniCPM5-15B-A2.5B-BF16-zhenwu-FlagOS

## Resumen

MiniCPM5-15B-A2.5B es un modelo base de tipo agente nativo para entornos de borde (smartphones y PCs) desarrollado por ModelBest y distribuido en esta variante por el consorcio FlagOS a través de FlagRelease. Se trata de un modelo MoE disperso con 15B de parámetros totales y 2,5B activados, pensado para razonamiento avanzado y capacidades generales de agente con inferencia local y uso de herramientas.

La variante publicada en esta ficha corresponde a la adaptación Day 0 de Zhongzhi FlagOS sobre la pila unificada multimotor FlagOS, con soporte declarado para 10 plataformas de aceleradores: T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlun, Metax, Moore Threads, Iluvatar, Mac (M5) y CIX P1. Esto la convierte en una opción relevante para desarrolladores que necesitan desplegar el modelo fuera de ecosistemas NVIDIA, tanto en centros de datos como en dispositivos ARM de borde.

Según datos publicados por ModelBest, el modelo obtiene 11 puntos en el Artificial Analysis Intelligence Index (primer puesto declarado entre modelos de menos de 20B) y, con un enfoque de test-time scaling "generate-verify-refine", alcanzó 123/126 puntos en la final del CMO 2026 con reconocimiento de medalla de oro. Los pesos se distribuyen en BF16 con licencia Apache 2.0 y contexto declarado de 32.768 tokens en el servicio de ejemplo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso (tipo `minicpm5_moe`, código personalizado) |
| Parametros totales | 15B |
| Parametros activos | 2,5B |
| Longitud de contexto | 32.768 tokens (valor de `--max-model-len` en el ejemplo de despliegue; no se publica el máximo de entrenamiento) |
| Tipos de cuantizacion | BF16 (esta variante); W4A8 disponible en otras variantes del autor para Mac (M5) y CIX P1 |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 30,0 GB (pesos citados en la guía: 28 GiB) |
| Descargas / likes | 28 descargas, 0 likes |
| Fecha de creacion / actualizacion | 26-11-2026 / 24-12-2026 |

Nota: el recuento de parámetros empleado por la plataforma está sin verificar; los tamaños de 15B/2,5B proceden de la model card del autor.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) dispersa con 15B de parámetros totales y 2,5B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. La implementación requiere código personalizado (`custom_code` y `trust-remote-code` en el servicio vLLM), y la variante distribuida aquí es BF16 nativa para aceleradores compatibles con la pila FlagOS. No se detalla en la información disponible el número de expertos, el ratio de enrutamiento ni la profundidad de la red.

La model card no documenta el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se cita un enfoque de test-time scaling "generate-verify-refine" usado para las pruebas de competición matemática, y una evaluación de consistencia entre la pila FlagOS (Zhenwu) y la pila nativa NVIDIA sobre benchmarks públicos (Math_500, MMLU y GPQA Diamond). El nombre del checkpoint de origen (`opd`, `mopd`, con 23 canales y proceso de destilación) sugiere fases de post-entrenamiento por destilación, aunque la ficha del autor no lo confirma explícitamente.

## Capacidades

- Generación de texto y razonamiento en chino e inglés.
- Alto rendimiento declarado en matemáticas: 97,2–97,4 en Math_500 y resultados de medalla de oro en CMO 2026 (123/126) con decodificación especulativa test-time ("generate-verify-refine").
- Razonamiento científico: 83,84 en GPQA Diamond en la variante FlagOS.
- Capacidades de agente nativo de borde: llamada a herramientas, ejecución de tareas multi-paso, análisis de documentos y desarrollo de código en inferencia local.
- Integración declarada con frameworks de agente como Codex y Claude Code.
- Servicio compatible con API OpenAI (`/v1/chat/completions`) a través de vLLM con plugin FlagOS.
- Integración documentada con AnythingLLM como interfaz de chat.
- Soporte multiacelerador mediante FlagOS: 10 plataformas declaradas, con paquetes BF16 para ocho plataformas de IA y W4A8 para CPU en Mac (M5) y CIX P1.

## Casos de uso

- Agentes de programación en local: el modelo puede conectarse a frameworks tipo Codex o Claude Code y resolver tareas multi-paso de edición de código en la máquina del desarrollador, sin depender de servicios en la nube, gracias a su diseño de borde y a los 15B totales con solo 2,5B activos.
- Asistentes en PC y smartphones: despliegue embebido en aplicaciones de escritorio o móvil (contexto de 32.768 tokens) para resúmenes, redacción y respuesta a preguntas con datos locales, opción ofrecida de forma explícita por el autor.
- Análisis de documentos con herramienta: flujos de agentes que leen ficheros, extraen datos y llaman a herramientas para generar informes, con un servidor vLLM expuesto en la API OpenAI que se integra en pipelines existentes.
- Tareas matemáticas y de razonamiento en producción educativa: corrección de ejercicios o generación de soluciones detalladas, aprovechando los resultados reportados en Math_500 (97,4) y GPQA Diamond (83,84).
- Despliegue en hardware no NVIDIA: instalaciones en aceleradores Huawei Ascend, Hygon, Kunlun, Metax, Moore Threads, Iluvatar, T-Head o CIX P1 mediante la pila FlagOS, útil en entornos con restricciones de suministro o soberanía tecnológica.
- Chatbot corporativo con AnythingLLM: conexión directa del endpoint vLLM del modelo como backend LLM en una instancia de AnythingLLM para preguntas sobre base documental propia.
- Validación de portabilidad de modelos: uso del contenedor Zhenwu para reproducir evaluaciones en distintos chips y comparar frente a la pila nativa (comparativa Math_500, MMLU y GPQA Diamond incluida en la model card).

## Benchmarks y rendimiento

| Metrica | MiniCPM5-15B-A2.5B-Nvidia-Origin | MiniCPM5-15B-A2.5B-Zhenwu-FlagOS |
|---|---:|---:|
| Math_500 | 97,2 | 97,4 |
| MMLU | 90,77 | 88,33 |
| GPQA_Diamond | no disponible | 83,84 |

Datos adicionales declarados por el autor, sin tabla pública en la información disponible: Artificial Analysis Intelligence Index de 11 (primer puesto entre modelos de menos de 20B), 123/126 en la final del CMO 2026 (medalla de oro oficial) y 32 puntos en autoevaluación de IMO 2026 (umbral de oro de 29). La evaluación de referencia NVIDIA procede de FlagEval (enlace en la sección de enlaces).

## Requisitos de hardware

- VRAM estimada: los pesos BF16 ocupan 28 GiB (30 GB de repositorio); con overhead de KV cache y activaciones en vLLM, la referencia del autor se ejecuta en una tarjeta T-Head PPU-ZW810E de 96 GB, con `--gpu-memory-utilization 0.9` y tensor-parallel 1.
- GPU recomendadas: cualquier acelerador soportado por FlagOS con al menos 32–40 GB para BF16 (T-Head PPU 96 GB, NVIDIA A100/H100, Ascend, Hygon, Kunlun, Metax, Moore Threads, Iluvatar). Para GPUs de consumo no hay datos publicados; con BF16 no cabe en tarjetas de 24 GB, y no se ha publicado variante GGUF ni cuantización de 4 bits para este repositorio.
- Despliegue de borde: variantes W4A8 para CPU de Mac (M5) y CIX P1, con consumo de memoria inferior (no cuantificado en la información).
- Opciones de despliegue: vLLM 0.24.0 con plugin FlagOS (`plugin-FL day0-minicpm5-15b-a2.5b-zhenwu`), contenedor Docker `minicpm5-15b-a2.5b-zhenwu-20261125`, FlagTree 0.6.2a1 / FlagGems 5.5.0, y descarga vía ModelScope. No se documenta soporte de llama.cpp, Ollama ni TGI para esta variante.
- Entorno de referencia: Linux x86_64, Python 3.10, torch 2.10.0+cu130, disco de 100 GB o más.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (esta variante) | 15B totales / 2,5B activos | 32.768 tokens (configuración de servicio) | AA-Index 11; Math_500 97,4; MMLU 88,33; GPQA-D 83,84 (FlagOS); medalla oro CMO 2026 | Apache 2.0 | Hugging Face (FlagRelease) y ModelScope |
| MiniCPM5-15B-A2.5B-Nvidia-Origin | 15B / 2,5B | no disponible | Math_500 97,2; MMLU 90,77 | Apache 2.0 (según el modelo base) | No disponible en la información |
| Otros modelos MoE de menos de 20B | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor solo compara su variante contra la variante nativa NVIDIA del mismo modelo; no se proporcionan listas públicas que permitan contrastar con modelos de terceros en la información disponible.

## Limitaciones y advertencias

- Idiomas: soporte declarado únicamente de chino e inglés; el rendimiento en castellano u otros idiomas no está evaluado ni documentado.
- Contexto: la ventana de 32.768 tokens aparece como parámetro de servicio de vLLM, no como máximo de entrenamiento; secuencias más largas no están garantizadas.
- Riesgo de alucinación: no hay tasas de alucinación publicadas; el uso en producción como asesor factual debe acompañarse de verificación (el autor reconoce que sus resultados de competición se obtienen con escalado en tiempo de prueba, lo que implica un coste de inferencia mayor que una generación simple).
- Sobreajuste a evaluación: los resultados destacados (CMO 2026, AA-Index, IMO 2026 en autoevaluación) proceden del propio fabricante; el dato de MMLU de la variante FlagOS (88,33) es ~2,4 puntos inferior al de la referencia NVIDIA (90,77), por lo que conviene revalidar en el caso de uso propio.
- Licencia Apache 2.0: permite uso comercial sin restricción de atribución fuerte, pero al ser un modelo de código personalizado conviene revisar las dependencias del checkpoint y el contenedor para cumplir con la licencia en entornos redistribuidos.
- Requisitos de ejecución: el despliegue de referencia depende de la pila FlagOS (FlagTree fijado en 3.6.0 sin actualizar) y de `--enforce-eager` en vLLM; no se publican instrucciones de despliegue con llama.cpp, Ollama ni cuantizaciones GGUF en este repositorio.
- Poca adopción pública: 28 descargas y 0 likes en la fecha indicada; ausencia de pipeline declarada, lo que puede limitar la comunidad de soporte.
- Sin variante W4A8 en este repositorio: las variantes cuantizadas a 4 bits solo están anunciadas para Mac (M5) y CIX P1 fuera de este paquete.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/MiniCPM5-15B-A2.5B-BF16-zhenwu-FlagOS
- Evaluación de referencia FlagEval (baseline NVIDIA): https://flageval.baai.ac.cn/#/eval/detail?id=3887
- AnythingLLM: https://anythingllm.com/
- ModelScope (descarga citada en la model card): `modelscope download --model FlagRelease/MiniCPM5-15B-A2.5B-BF16-zhenwu-FlagOS`
- Imagen Docker: `harbor.baai.ac.cn/flagrelease-public/hy4-flash-pp001-gems0.0-tree0.6.2-cxnone-plugin0.0.0-vllm0.24.0-cp312-pt210-hggc130-x64-2.1.1-rbd225:minicpm5-15b-a2.5b-zhenwu-20261125`
- Repositorio del modelo base de ModelBest: no disponible en la información proporcionada.
