# mradermacher/ShopMaster-4B-GGUF

## Resumen

ShopMaster-4B es un modelo de lenguaje especializado en agentes de compra (shopping agents) desarrollado por HOWILLMAKEIT y cuantizado en formato GGUF por mradermacher. Con 4.326.350.848 parámetros totales (aproximadamente 4,3 mil millones), está construido sobre la arquitectura Qwen3.5 y ha sido afinado mediante aprendizaje por refuerzo (reinforcement learning) con las técnicas GIGPO y DAPO sobre un entorno denominado ShopSimulator. Su propósito es gestionar interacciones de comercio electrónico que requieren llamadas a herramientas (tool calling) y razonamiento multi-paso.

El modelo resuelve el problema de automatizar tareas de compra conversacional: búsqueda de productos, comparación de opciones, gestión de carritos y ejecución de acciones estructuradas dentro de un flujo de comercio. A diferencia de un modelo generalista, ShopMaster-4B ha sido entrenado específicamente para interpretar intenciones de compra y traducirlas en llamadas a funciones concretas, lo que lo hace relevante para equipos que construyen asistentes de e-commerce y agentes transaccionales.

Esta ficha documenta la versión cuantizada GGUF publicada por mradermacher, que incluye múltiples niveles de cuantización (desde Q2_K hasta f16) y suplementos multimodales (mmproj). La licencia Apache 2.0 facilita su uso comercial, y su tamaño compacto permite desplegarlo en hardware de consumo. La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es limitada, por lo que varios apartados indican "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5 (tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 4.326.350.848 (~4,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

ShopMaster-4B se basa en la familia arquitectonica Qwen3.5, según la etiqueta `qwen3_5` de la model card. No se dispone de detalles sobre el número de capas, dimensión de embeddings, mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa. El modelo tiene 4,3 mil millones de parámetros, un tamaño que lo sitúa en la gama compacta y permite inferencia en GPUs de consumo.

El entrenamiento se realizó mediante aprendizaje por refuerzo, según indican las etiquetas `reinforcement-learning`, `gigpo` y `dapo`. GIGPO y DAPO son variantes de optimización de política (policy optimization) orientadas a mejorar el razonamiento y la estabilidad del entrenamiento con RL. El entorno de entrenamiento es ShopSimulator, un simulador de compras que probablemente proporciona recompensas basadas en la correctitud de las acciones del agente (búsquedas, selecciones, transacciones). No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional en chino e inglés, orientada a dominios de comercio electrónico.
- Tool calling / function calling: el modelo está entrenado para emitir llamadas estructuradas a herramientas, capacidad central de su diseño como agente de compras.
- Razonamiento multi-paso y comportamiento de agente: las etiquetas `shopping-agent` y el entrenamiento con RL sugieren capacidad para planificar secuencias de acciones dentro de un flujo de compra.
- Soporte multimodal: la presencia de ficheros `mmproj` (suplementos multimodales) en el repositorio GGUF indica que el modelo base puede procesar entradas de imagen además de texto, aunque no se detalla el alcance de esta capacidad.
- Interacción conversacional multi-turno compatible con endpoints (tag `endpoints_compatible`).
- Capacidades generales de razonamiento, código o matemáticas: no disponible en la información proporcionada.

## Casos de uso

- Asistente de compras conversacional: el modelo puede gestionar diálogos multi-turno donde el usuario describe necesidades y el agente busca, filtra y compara productos mediante llamadas a herramientas de catálogo.
- Automatización de atención al cliente en e-commerce: integrado en un chatbot, puede interpretar consultas sobre pedidos, disponibilidad y devoluciones, y ejecutar acciones estructuradas contra el backend de la tienda.
- Agente de comparación de precios: entrenado en un simulador de compras, puede razonar sobre múltiples opciones y emitir llamadas a funciones que consulten precios y disponibilidad en distintas fuentes.
- Gestión de carrito y checkout asistido: el modelo puede encadenar pasos (añadir al carrito, aplicar cupones, confirmar) mediante tool calling, reduciendo la fricción en el proceso de compra.
- Integración en pipelines de agentes con frameworks de orquestación: al ser compatible con endpoints y formato GGUF, puede desplegarse detrás de servidores de inferencia y conectarse a sistemas de agentes que requieran function calling.
- Prototipado rápido en hardware de consumo: su tamaño de 4,3 B y las cuantizaciones Q4 permiten ejecutarlo localmente para validar flujos de agente de compras antes de escalar a producción.
- Investigación en RL para agentes: sirve como caso de estudio de aplicación de GIGPO y DAPO a un dominio transaccional concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~2,1 GB; Q3_K_S ~2,2 GB; Q3_K_M ~2,5 GB; IQ4_XS ~2,7 GB; Q4_K_S ~2,7 GB; Q4_K_M ~2,9 GB; Q5_K_M ~3,3 GB; Q6_K ~3,7 GB; Q8_0 ~4,7 GB; f16 ~8,8 GB. Los suplementos mmproj añaden 0,5 GB (Q8_0) u 0,8 GB (f16) si se usa la parte multimodal.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060/4060 o superiores para Q4_K_M con contexto amplio; RTX 4090, A100 o H100 para f16 y despliegues de alta concurrencia.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 6-8 GB de VRAM para cuantizaciones Q4-Q5; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF (p. ej. llama-cpp-python), y el modelo base en transformers/vLLM/TGI si se usa la versión sin cuantizar.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Se indica "no disponible" para una comparación cuantitativa rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ShopMaster-4B | ~4,3 B | no disponible | Apache 2.0 | GGUF / safetensors | Agente de compras con RL (GIGPO/DAPO) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se han identificado comparables directos en la información disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al estar entrenado en un simulador de compras, puede heredar sesgos del catálogo y de las políticas de recompensa del entorno ShopSimulator.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar llamadas a herramientas inexistentes o parámetros incorrectos; en un contexto transaccional esto puede provocar acciones erróneas, por lo que se recomienda validación y confirmación humana en operaciones críticas.
- Limitaciones de contexto e idioma: solo se declaran chino e inglés; el rendimiento en castellano no está garantizado. La longitud de contexto no se especifica, lo que impide planificar conversaciones largas con seguridad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribución; verificar la licencia del modelo base original (HOWILLMAKEIT/ShopMaster-4B) por si añade condiciones.
- Caveats para producción: el modelo está especializado en un dominio estrecho (compras); su uso fuera de ese ámbito puede degradar la calidad. La información sobre datos de entrenamiento y evaluación es escasa, lo que dificulta auditar su fiabilidad. Las cuantizaciones Q2 y Q3 pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ShopMaster-4B-GGUF
- Modelo base: https://huggingface.co/HOWILLMAKEIT/ShopMaster-4B
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/ShopMaster-4B-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#ShopMaster-4B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Comparativa de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
