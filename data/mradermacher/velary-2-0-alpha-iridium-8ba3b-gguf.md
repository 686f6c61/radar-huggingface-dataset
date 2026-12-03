# mradermacher/Velary-2.0-alpha-Iridium-8BA3B-GGUF

## Resumen

Velary-2.0-alpha-Iridium-8BA3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por AuroraSystem, distribuido en formato GGUF por mradermacher. El nombre indica una arquitectura con aproximadamente 8.000 millones de parametros totales y unos 3.000 millones de parametros activos por token (sufijo "8BA3B"), construida sobre la familia LFM2 de Liquid AI, segun los tags de la model card. Es un modelo bilingue ingles-ruso orientado a conversacion y razonamiento, en fase alpha.

La relevancia de esta ficha reside en que se trata de una cuantizacion estatica del modelo original, publicada el 30 de noviembre de 2026, que permite ejecutar un MoE de ~8,5 mil millones de parametros en hardware de consumo gracias a sus variantes de 2 a 8 bits. El repositorio acumula 2.725 descargas, lo que indica un interes moderado pero real por parte de la comunidad.

El modelo se distribuye bajo licencia lfm1.0 (etiquetada como "other" en Hugging Face), lo que impone condiciones especificas para uso comercial que deben revisarse antes de cualquier despliegue en produccion. No se dispone de informacion publica sobre la composicion del dataset de entrenamiento ni sobre resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en LFM2 (Liquid AI) |
| Parametros totales | 8.467.856.832 (~8,5 mil millones) |
| Parametros activos | ~3 mil millones (segun nomenclatura 8BA3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en), ruso (ru) |
| Licencia | lfm1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors |

## Arquitectura y entrenamiento

La model card identifica el modelo como una implementacion MoE de la familia LFM2 de Liquid AI, con etiquetas que apuntan a "liquid", "moe", "reasoning" y "alpha". La nomenclatura 8BA3B sugiere 8.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, un patron habitual en arquitecturas MoE que reduce el coste computacional de inferencia manteniendo la capacidad del modelo. El recuento real de parametros en safetensors es de 8.467.856.832.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). La model card del repositorio GGUF es una plantilla generica de mradermacher centrada en las cuantizaciones, sin detalles tecnicos del modelo original. El estado "alpha" indica que se trata de una version preliminar sujeta a cambios.

## Capacidades

- Generacion de texto conversacional en ingles y ruso.
- Razonamiento (etiqueta "reasoning" en la model card; se desconoce si emplea etiquetas think).
- Capacidades bilingues limitadas a en y ru.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponibles.
- Modo thinking explicito: no confirmado.

## Casos de uso

- Asistente conversacional bilingue ingles-ruso: el modelo puede gestionar dialogos multi-turno en ambos idiomas, adecuado para productos dirigidos a usuarios rusohablantes o para traduccion asistida entre en y ru.
- Despliegue en hardware de consumo: con cuantizaciones Q4_K_M (5,3 GB) o Q5_K_M (6,1 GB) puede ejecutarse en GPUs de consumo con 8-12 GB de VRAM, lo que lo hace viable para prototipos locales y estaciones de trabajo sin aceleradores dedicados.
- Procesamiento de texto en el borde (edge): la variante Q2_K (3,3 GB) permite inferencia en equipos con recursos limitados, util para aplicaciones de escritorio o integraciones embebidas.
- Razonamiento asistido en ruso: para tareas de analisis, resumen o generacion de explicaciones en ruso donde se requiera un modelo ligero y local.
- Chatbot de soporte interno: al ser un modelo pequeno y cuantizable, puede desplegarse en servidores modestos para atencion interna en empresas con plantilla bilingue en/ru.
- Experimentacion e investigacion: como modelo alpha, sirve para estudiar el comportamiento de arquitecturas MoE LFM2 cuantizadas y comparar calidad entre niveles de cuantizacion (Q2_K frente a Q8_0).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano de archivo como referencia aproximada; la VRAM real depende del contexto y del backend):
  - Q2_K: ~3,3 GB
  - Q3_K_M: ~4,2 GB
  - IQ4_XS: ~4,7 GB
  - Q4_K_M: ~5,3 GB
  - Q5_K_M: ~6,1 GB
  - Q6_K: ~7,1 GB
  - Q8_0: ~9,1 GB
  - f16: ~17,0 GB
- GPUs recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones Q4-Q8; A100/H100 para f16 o despliegues de alta concurrencia.
- Cabe en GPU de consumo: si, desde Q2_K en adelante; Q4_K_M y Q5_K_M son las opciones recomendadas por el autor de la cuantizacion por equilibrio calidad/velocidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, transformers con backend adecuado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Velary-2.0-alpha-Iridium-8BA3B | ~8,5 B totales / ~3 B activos (MoE) | no disponible | lfm1.0 | GGUF, safetensors |
| Modelos LFM2 de Liquid AI (referencia de familia) | variable | no disponible | lfm1.0 | safetensors, GGUF |
| Otros MoE ligeros bilingues | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de modelos directamente equivalentes en la informacion proporcionada. La comparativa se limita a la familia LFM2 como referencia arquitectonica.

## Limitaciones y advertencias

- Estado alpha: el modelo es una version preliminar, sin garantias de estabilidad ni de calidad final; puede contener comportamientos no pulidos.
- Idiomas limitados a ingles y ruso; no se declara soporte de castellano ni de otros idiomas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, es susceptible de producir contenido incorrecto.
- Sesgos: no documentados en la model card.
- Licencia lfm1.0: impone condiciones especificas para uso comercial; es imprescindible revisar el enlace de licencia antes de desplegar en produccion.
- Longitud de contexto desconocida: limita la planificacion de aplicaciones que requieran ventanas largas.
- Sin benchmarks publicados: no es posible evaluar su calidad frente a alternativas con datos objetivos.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; el propio autor advierte de "lower quality" en Q3_K_M.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Velary-2.0-alpha-Iridium-8BA3B-GGUF
- Modelo base: https://huggingface.co/AuroraSystem/Velary-2.0-alpha-Iridium-8BA3B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Velary-2.0-alpha-Iridium-8BA3B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Velary-2.0-alpha-Iridium-8BA3B-GGUF
- Licencia LFM: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B/blob/main/LICENSE
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
