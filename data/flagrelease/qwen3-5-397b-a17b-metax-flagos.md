# FlagRelease/Qwen3.5-397B-A17B-metax-FlagOS

## Resumen

Qwen3.5-397B-A17B-metax-FlagOS es la adaptación de día 0 de Qwen3.5-397B-A17B, un modelo multimodal de lenguaje y visión de gran escala desarrollado por Alibaba Cloud (Qwen) y portado a aceleradores MetaX C550 por la comunidad Zhongzhi FlagOS. El objetivo de esta variante es ofrecer un paquete listo para desplegar sobre hardware MetaX mediante la pila de software unificada FlagOS (FlagTree, FlagGems y plugin FL), de modo que los desarrolladores obtengan inferencia funcional sin tener que adaptar manualmente el modelo a cada chip.

El modelo base combina una arquitectura híbrida de Gated Delta Networks con un Mixture-of-Experts disperso: 397.000 millones de parámetros totales y 17.000 millones activos por token, según la nomenclatura A17B. Incorpora fusión temprana de tokens multimodales (visión y texto) y declara soporte de 201 idiomas y dialectos, aunque los metadatos del Hub solo etiquetan chino e inglés. Se publica bajo licencia Apache 2.0 con pesos en safetensors, con un repositorio de 806,8 GB.

Su relevancia actual reside en dos frentes: por un lado, demuestra que un MoE de casi 400.000 millones de parámetros puede servirse en 16 aceleradores MetaX C550 con vLLM 0.32.0 y paralelismo tensorial de 16; por otro, valida la promesa de "desarrollar una vez, ejecutar en cualquier acelerador" de FlagOS frente a la implementación nativa en NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated Delta Networks + Mixture-of-Experts disperso; multimodal con fusión temprana de tokens de visión y texto |
| Parametros totales | 403.397.928.944 (según metadatos del Hub); 397B en la denominación del modelo |
| Parametros activos | 17B (denominación A17B) |
| Longitud de contexto | 40.960 tokens en la configuración de referencia (`--max-model-len 40960`) |
| Tipos de cuantizacion | BF16 en la referencia publicada; no se documentan otras cuantizaciones |
| Idiomas soportados | 201 idiomas y dialectos según la model card; metadatos del Hub: zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tipo de modelo `qwen3_5_moe`) |

## Arquitectura y entrenamiento

La model card describe una arquitectura híbrida en la que las Gated Delta Networks (una familia de mecanismos de atención lineal con estado recurrente) se combinan con capas de Mixture-of-Experts disperso. Esto permite activar solo unos 17.000 millones de parámetros por token de un total cercano a 400.000 millones, lo que reduce el coste computacional por token y la latencia frente a un modelo denso equivalente. El modelo es multimodal nativo: la fusión temprana de tokens de visión y texto en el entrenamiento produce, según el autor, paridad con Qwen3 en razonamiento, código, agentes y comprensión visual, y supera a los Qwen3-VL en esos mismos benchmarks.

El entrenamiento incluyó escalado de aprendizaje por refuerzo en entornos con millones de agentes y distribuciones de tareas progresivamente más complejas, junto con una infraestructura de RL asíncrona para orquestar scaffolds de agentes a gran escala. El autor afirma una eficiencia de entrenamiento multimodal cercana al 100 % respecto al entrenamiento solo de texto. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas concretas de RLHF o DPO.

La variante Metax-FlagOS no modifica los pesos: es un port de despliegue que sustituye el stack de inferencia nativo por FlagOS (FlagTree 0.7.0+metax3.6, FlagGems 0.0+g19fb17a14 y plugin-FL 0.5.0-dev) sobre vLLM 0.32.0, con validación de consistencia frente a la pila nativa de NVIDIA.

## Capacidades

- Generación de texto y razonamiento multi-paso, con resultados declarados de 93,33 en AIME.
- Comprensión visual y respuesta a consultas sobre imágenes, con entrada de imagen en base64 vía API compatible con OpenAI.
- Generación y razonamiento sobre código, según la model card, con paridad o mejora frente a Qwen3 en benchmarks de código.
- Capacidades de agente y orquestación multi-paso, respaldadas por el entrenamiento en entornos de millones de agentes.
- Soporte multilingüe declarado de 201 idiomas y dialectos, con matiz cultural y regional.
- Servido mediante API compatible con OpenAI (`/v1/chat/completions`) con plantilla de chat propia (`chat_template.jinja`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Atención al cliente multimodal: el modelo puede recibir texto e imágenes en la misma conversación (por ejemplo, capturas de un pedido o de un error) y responder con hasta 40.960 tokens de contexto, suficiente para hilos largos con historial e imágenes adjuntas.
- Análisis documental con OCR visual: subir facturas, formularios o capturas y extraer campos estructurados; la fusión temprana de tokens de visión evita depender de un pipeline OCR separado.
- Asistentes de código en producción: integración en IDE o en pipelines de CI/CD mediante la API compatible con OpenAI, aprovechando el rendimiento declarado en razonamiento y código para revisión de cambios y generación de pruebas.
- Agentes autónomos de múltiples pasos: el entrenamiento con RL en entornos de millones de agentes lo hace adecuado para flujos donde el modelo debe planificar, ejecutar acciones y corregir errores a lo largo de varias iteraciones.
- Razonamiento matemático y científico: con 93,33 en AIME, es utilizable en tutoría, verificación de demostraciones o generación de problemas con solución razonada.
- Despliegue soberano sobre aceleradores no NVIDIA: organizaciones con clústeres MetaX C550 que necesiten un modelo frontera multimodal sin depender de GPU NVIDIA, usando la imagen de contenedor FlagOS y el script de arranque de vLLM incluidos.
- Evaluación comparativa de stacks de inferencia: el par de resultados frente a la pila nativa de NVIDIA permite medir el coste de portabilidad de FlagOS en benchmarks públicos como MMBench y MMStar.

## Benchmarks y rendimiento

| Metrica | Qwen3.5-397B-A17B-Nvidia-Origin | Qwen3.5-397B-A17B-Metax-FlagOS |
|---|---:|---:|
| MMBench_en | 91,6 | 90,8 |
| MMStar | 73,33 | 73,33 |
| ERQA | no disponible | 67,79 |
| AIME | no disponible | 93,33 |

La línea base de NVIDIA procede de FlagEval (id 4043). No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de texto para esta variante.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en BF16 y ~403.000 millones de parámetros, el peso del modelo ronda los 800 GB, lo que exige al menos 806,8 GB de almacenamiento y reparto entre varios aceleradores; la referencia usa 16 MetaX C550 en dos nodos con `--tensor-parallel-size 16` y `--gpu-memory-utilization 0.92`.
- GPU recomendadas: MetaX C550 (16 unidades, configuración validada). No se documenta soporte validado en A100, H100 ni RTX 4090 para esta variante concreta.
- GPU de consumo: no cabe en ninguna GPU de consumo; el tamaño del repositorio (806,8 GB) y el paralelismo requerido lo descartan.
- Opciones de despliegue: vLLM 0.32.0 con plugin FL dentro de la imagen `harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:qwen3.5-397b-a17b-metax-20261216`; backend de ejecutor distribuido `mp` con dos nodos (`--nnodes 2`, rango de nodo 0 y 1). No se documentan llama.cpp, Ollama ni TGI para esta variante.
- Parámetros de servicio de referencia: `--max-model-len 40960`, `--block-size 512`, `--max-num-seqs 32`, `--enforce-eager`, puerto 8020.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-397B-A17B-metax-FlagOS | ~403B / 17B | 40.960 tokens (config. de referencia) | Apache 2.0 | Hugging Face y ModelScope (FlagRelease) | Port a MetaX C550 con FlagOS |
| Qwen3.5-397B-A17B-Nvidia-Origin | ~397B / 17B | no disponible | Apache 2.0 | Pila nativa NVIDIA | Línea base de comparación en FlagEval |
| Qwen3-VL | no disponible | no disponible | no disponible | Qwen | La model card indica que Qwen3.5 supera a Qwen3-VL en razonamiento, código, agentes y visión |
| Qwen3 | no disponible | no disponible | no disponible | Qwen | Paridad cross-generacional declarada por el autor |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes (por ejemplo, modelos MoE de tamaño comparable) en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; un modelo entrenado con datos web multilingües de 201 idiomas es susceptible de sesgos culturales y regionales no auditados aquí.
- Riesgo de alucinación: no se han publicado tasas de alucinación ni evaluaciones de fidelidad; en tareas de visión y agente conviene validar las salidas.
- Contexto: la ventana operativa documentada es de 40.960 tokens en la configuración de referencia; no se indica si el modelo soporta contextos mayores con otra configuración.
- Idiomas: aunque la model card declara 201 idiomas, los metadatos del Hub solo etiquetan chino e inglés; el rendimiento en castellano no está verificado.
- Licencia: Apache 2.0 permite uso comercial, pero la imagen de contenedor FlagOS y los componentes FlagTree/FlagGems/plugin-FL tienen sus propias condiciones que deben revisarse antes de producción.
- Hardware: la variante está validada exclusivamente sobre MetaX C550; no hay garantía de funcionamiento en otras GPU sin adaptación.
- Madurez del port: el repositorio tiene 23 descargas y 0 likes en el momento de la consulta, y el plugin FL está en versión `0.5.0-dev`, lo que sugiere un estado temprano de validación.
- Tool calling, function calling y modo de razonamiento extendido no están documentados en la información disponible; no deben asumirse en producción.
- El modelo base se lanzó el 16 de febrero de 2026 y esta variante se creó el 19 de febrero de 2026; el ecosistema de herramientas alrededor del port es aún incipiente.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Qwen3.5-397B-A17B-metax-FlagOS
- FlagEval (línea base NVIDIA): https://flageval.baai.ac.cn/#/eval/detail?id=4043
- AnythingLLM: https://anythingllm.com/
- Imagen de contenedor FlagOS: harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:qwen3.5-397b-a17b-metax-20261216
- ModelScope: repositorio FlagRelease (referenciado en la model card; URL exacta no disponible)
