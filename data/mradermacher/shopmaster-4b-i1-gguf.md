# mradermacher/ShopMaster-4B-i1-GGUF

## Resumen

ShopMaster-4B-i1-GGUF es la versión cuantizada del modelo ShopMaster-4B, desarrollado originalmente por HOWILLMAKEIT y empaquetado en formato GGUF por mradermacher. Se trata de un modelo especializado en tareas de agente de compras (shopping-agent), entrenado mediante aprendizaje por refuerzo con los algoritmos GiGPO y DAPO sobre el entorno ShopSimulator. Con 4.326.350.848 parámetros, está construido sobre la familia arquitectónica qwen3_5, lo que lo sitúa en la gama de modelos compactos de 4B orientados a despliegue eficiente.

El modelo resuelve el problema de automatizar interacciones de compra multi-turno que requieren razonamiento, uso de herramientas (tool calling) y toma de decisiones secuenciales dentro de un simulador de tienda. Su relevancia radica en que aplica técnicas de RL modernas (GiGPO, DAPO) a un dominio concreto de agentes, en lugar de un ajuste supervisado genérico, y se distribuye con licencia Apache 2.0, lo que facilita su uso comercial.

Esta ficha se centra en la variante GGUF publicada por mradermacher, que ofrece un conjunto amplio de cuantizaciones (desde i1-Q2_K hasta i1-Q6_K) generadas con imatrix, pensadas para inferencia local en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo base declara soporte para chino e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basada en la familia qwen3_5 (según tags del autor) |
| Parámetros totales | 4.326.350.848 (aproximadamente 4,3B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-Q4_0, i1-IQ4_XS, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (además de imatrix) |
| Idiomas soportados | chino (zh) e inglés (en) según la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base ShopMaster-4B se entrenó mediante aprendizaje por refuerzo, según indican los tags `reinforcement-learning`, `gigpo` y `dapo`. GiGPO y DAPO son algoritmos de optimización de política para RL; DAPO se asocia habitualmente a entrenamiento de razonamiento con verificación, y GiGPO a optimización de grupos. El entorno de entrenamiento es ShopSimulator, un simulador de tienda que plantea tareas de compra con interacción multi-turno y uso de herramientas. La arquitectura subyacente corresponde a la familia qwen3_5, si bien la model card no detalla número de capas, dimensión oculta, mecanismo de atención ni composición exacta del dataset de entrenamiento.

La variante publicada por mradermacher no reentrena el modelo: aplica cuantización GGUF con pesos imatrix (quantize_version 2, output_tensor_quantised 1, convert_type hf). La model card menciona que se trata de un "vision model" y que los ficheros mmproj, si existen, se alojan en el repositorio estático hermano (ShopMaster-4B-GGUF); no obstante, no se confirma en la información disponible que el modelo base incluya torre de visión ni que esta variante i1 incluya proyección multimodal.

## Capacidades

- Generación de texto conversacional orientada a tareas de compra y atención en tienda.
- Uso de herramientas (tool calling), según el tag `tool-calling` y el entrenamiento en ShopSimulator.
- Razonamiento multi-turno y toma de decisiones secuenciales propias de un agente de compras.
- Entrenamiento con RL (GiGPO, DAPO) orientado a maximizar recompensas en el entorno de simulación.
- Soporte multilingüe limitado a chino e inglés según la model card.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Posible soporte de visión según la nota de mradermacher, aunque no confirmado para esta variante; consultar el repositorio estático para mmproj.

## Casos de uso

- Automatización de atención al cliente en comercio electrónico: el modelo puede gestionar conversaciones multi-turno de consulta de producto y resolución de dudas, aprovechando su entrenamiento específico en dominio de compras.
- Agente de recomendación de productos: dado un conjunto de preferencias del usuario, el modelo razona y selecciona artículos mediante llamadas a herramientas que consultan un catálogo.
- Asistente de cesta y checkout: integrado en un flujo de compra, el modelo puede invocar funciones para añadir productos, consultar stock o calcular totales dentro de un pipeline de e-commerce.
- Simulación y evaluación de agentes: útil como baseline en entornos tipo ShopSimulator para comparar políticas de RL o probar nuevas recompensas antes de desplegar en producción.
- Despliegue local en hardware de consumo: gracias a las cuantizaciones i1-Q4_K_M (2,9 GB) e i1-Q5_K_M (3,3 GB), puede ejecutarse en portátiles y estaciones con GPU modesta mediante llama.cpp u Ollama para prototipado offline.
- Investigación en RL aplicado a agentes: el modelo sirve como punto de partida para estudiar el efecto de GiGPO y DAPO en tareas de decisión secuencial con herramientas, al estar disponible en formato abierto y licencia permisiva.
- Pruebas de integración de tool calling en pipelines de CI: su tamaño compacto permite incluirlo en tests automatizados de agentes sin requerir GPUs de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB (i1-Q2_K) hasta 3,7 GB (i1-Q6_K) solo para los pesos; añadir overhead de contexto KV (típicamente 0,5-2 GB según longitud de contexto y backend).
- GPU recomendadas: cualquier GPU consumer con 6-8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) para cuantizaciones Q4/Q5/Q6; en datacenter, A100/H100 no son necesarias por el tamaño del modelo, pero permiten mayor throughput en batch.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs con 6 GB o más, e incluso en CPU con cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone del repo original.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| ShopMaster-4B (este, vía GGUF de mradermacher) | ~4,3B | no disponible | Agente de compras con RL (GiGPO/DAPO) | Apache 2.0 | GGUF, safetensors (base) |
| Qwen2.5-3B-Instruct | ~3B | 32K (típico en la familia) | Instrucción general | Apache 2.0 | safetensors, GGUF |
| Llama-3.2-3B-Instruct | ~3,2B | 128K (según model card de Meta) | Instrucción general | Llama 3.2 Community License | safetensors, GGUF |
| Phi-3.5-mini-instruct | ~3,8B | 128K | Instrucción general y razonamiento | MIT | safetensors, GGUF |

Nota: los datos de contexto y licencia de los modelos comparables corresponden a sus model cards públicas habituales; los de ShopMaster-4B no están disponibles en la información proporcionada. La comparación de rendimiento no puede establecerse sin benchmarks publicados.

## Limitaciones y advertencias

- No se han publicado benchmarks que permitan validar su rendimiento frente a modelos generalistas de tamaño similar.
- El entrenamiento está focalizado en el dominio de compras y en el simulador ShopSimulator; el rendimiento fuera de ese dominio puede degradarse notablemente.
- Idiomas soportados limitados a chino e inglés según la model card; no se garantiza un comportamiento correcto en castellano.
- Riesgo de alucinación inherente a modelos de 4B, especialmente en tool calling y en la invención de parámetros de funciones.
- La nota de mradermacher sobre visión (mmproj) no está confirmada para esta variante; verificar antes de asumir capacidades multimodales.
- Las cuantizaciones bajas (i1-Q2_K, i1-IQ3_XXS) pueden degradar la calidad del razonamiento y del tool calling; para producción se recomienda i1-Q4_K_M o superior.
- Aunque la licencia es Apache 2.0, conviene revisar los términos del modelo base y del dataset de entrenamiento (ShopSimulator) para uso comercial.
- No se dispone de información sobre longitud de contexto efectiva, lo que impide garantizar conversaciones largas o historiales extensos.

## Enlaces

- Repositorio GGUF (esta variante): https://huggingface.co/mradermacher/ShopMaster-4B-i1-GGUF
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/ShopMaster-4B-GGUF
- Modelo base: https://huggingface.co/HOWILLMAKEIT/ShopMaster-4B
- Página de descargas del autor: https://hf.tst.eu/model#ShopMaster-4B-i1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
