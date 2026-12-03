# mradermacher/Lumine2-EN-GGUF

## Resumen

Lumine2-EN es un modelo multimodal de tipo agente generalista orientado a la interacción con entornos de juego mediante teclado y ratón, desarrollado por LumineResearch. El modelo base (LumineResearch/Lumine2-EN) se distribuye bajo licencia Apache 2.0 y esta pensado para tareas de agente en tiempo real: percepción visual de la pantalla, razonamiento sobre el estado del juego y emisión de acciones de teclado y ratón. Esta ficha describe la versión cuantizada en GGUF publicada por mradermacher, que facilita su despliegue en entornos con recursos limitados mediante llama.cpp y ecosistemas compatibles.

El modelo cuenta con aproximadamente 9.197 millones de parámetros (9,2 B) según los pesos en safetensors, y soporta los idiomas inglés y chino. Su enfoque es claramente de agente multimodal: combina comprensión de imágenes con generación de texto y acciones estructuradas, lo que lo sitúa en la categoría de modelos generalistas para automatización de tareas interactivas.

La relevancia de esta ficha radica en que la versión GGUF permite ejecutar un agente multimodal de casi 9 B en hardware de consumo, con múltiples niveles de cuantización (desde Q2_K de 4,1 GB hasta f16 de 18,5 GB) y un módulo multimodal (mmproj) separado. El repositorio acumula 1.563 descargas desde su publicación en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal de agente; detalles no publicados en la informacion disponible) |
| Parametros totales | 9.197.093.888 (9,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (version cuantizada); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de detalles arquitectonicos publicados en la informacion proporcionada (tipo de transformer, atencion, número de capas, etc.). Los tags del repositorio indican que es un modelo multimodal (multimodal), orientado a agentes (game-agent, generalist-agent) y con soporte de teclado y ratón (keyboard-and-mouse), además de "real-time". La presencia de un fichero mmproj separado confirma la integración de un codificador visual para procesar imágenes de entrada.

En cuanto al entrenamiento, la model card referencia el dataset LumineResearch/Lumine2-data, pero no se especifican el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas concretas como decodificación especulativa o atención lineal. Toda esta información debe considerarse no disponible.

## Capacidades

- Generación de texto y razonamiento multimodal: procesa imágenes (capturas de pantalla) junto con instrucciones de texto para decidir acciones.
- Control de agente en entornos de juego: emisión de acciones de teclado y ratón, con etiquetas de tipo game-agent y keyboard-and-mouse.
- Agente generalista: los tags generalist-agent sugieren uso más allá de un juego concreto.
- Operación en tiempo real: el tag real-time indica orientación a bucles de decisión de baja latencia.
- Multilingüe limitado: inglés y chino.
- Conversacional: tag conversational en el repositorio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Automatización de pruebas de videojuegos: el modelo puede actuar como agente que interpreta capturas de pantalla y emite entradas de teclado y ratón para recorrer flujos de juego de forma automatizada, reduciendo el trabajo manual en QA.
- Bots de asistencia en juegos: integrado en un bucle de percepción-acción, puede guiar a un jugador novato respondiendo a lo que ocurre en pantalla, aprovechando su naturaleza multimodal y conversacional.
- Agentes de escritorio generalistas: aunque entrenado para juegos, su etiqueta generalist-agent permite prototipar agentes que interactúan con interfaces gráficas mediante eventos de teclado y ratón.
- Investigación en agentes multimodales: sirve como base para experimentos de razonamiento visual y planificación de acciones en entornos interactivos, con cuantizaciones ligeras para iterar rápido.
- Despliegue en hardware de consumo: gracias a las cuantizaciones Q4_K_M (5,9 GB) o Q5_K_M (6,8 GB), puede ejecutarse en GPUs de gama media para demos y prototipos locales.
- Evaluación comparativa de agentes: útil como referencia en benchmarks de agentes de juego y control de interfaz, dado su tamaño manejable y licencia permisiva.
- Educación y divulgación: permite mostrar en talleres cómo un modelo multimodal traduce píxeles en acciones, con requisitos de hardware asequibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~4,1 GB
  - Q3_K_M: ~4,9 GB
  - IQ4_XS: ~5,5 GB
  - Q4_K_M: ~5,9 GB
  - Q5_K_M: ~6,8 GB
  - Q6_K: ~7,7 GB
  - Q8_0: ~9,9 GB
  - f16: ~18,5 GB
- Módulo multimodal (mmproj): ~0,7 GB (Q8_0) o ~1,0 GB (f16), adicional a los pesos del modelo.
- GPU recomendadas: para cuantizaciones Q4/Q5, GPUs de consumo con 8-12 GB de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070). Para Q8_0 o f16, GPUs de 16-24 GB (RTX 4090, A100 40 GB, H100).
- Cabe en GPU de consumo: sí, en cuantizaciones Q2_K a Q5_K_M con GPUs de 6-12 GB; Q6_K y Q8_0 requieren 8-12 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el repositorio indica endpoints_compatible. Para el modelo base en safetensors, transformers y, presumiblemente, vLLM/TGI (no confirmado en la información).
- Latencia y throughput: no disponibles. Al ser un agente en tiempo real, se espera baja latencia, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. A continuación se ofrece una comparación cualitativa basada únicamente en datos conocidos de esta ficha; los datos de los competidores no están verificados en esta fuente y deben contrastarse.

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Lumine2-EN (esta ficha) | 9,2 B | no disponible | Agente multimodal de juego (teclado/ratón) | Apache 2.0 |
| Alternativas de agente multimodal de tamaño similar | no disponible | no disponible | no disponible | no disponible |

No disponible para una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- No se han publicado benchmarks, por lo que el rendimiento real en tareas de agente es incierto.
- Riesgo de alucinación y de acciones erróneas en entornos interactivos: un agente que emite eventos de teclado y ratón puede provocar efectos no deseados si se despliega sin supervisión.
- Sesgos: no documentados; al entrenarse con datos de juego, puede heredar sesgos de esos entornos y de los idiomas de entrenamiento.
- Longitud de contexto no disponible: no se puede garantizar el manejo de historiales largos de interacción.
- Licencia Apache 2.0 permisiva para uso comercial, pero conviene revisar la licencia del modelo base y del dataset LumineResearch/Lumine2-data por posibles restricciones adicionales.
- La cuantización introduce pérdida de calidad; las versiones Q2_K y Q3_K_M están marcadas como de menor calidad por el autor.
- El módulo mmproj es imprescindible para las capacidades multimodales; sin él, el modelo solo procesa texto.
- Fecha de creación del repositorio (diciembre de 2026) y escasa madurez del ecosistema: verificar compatibilidad con las versiones actuales de llama.cpp/Ollama.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Lumine2-EN-GGUF
- Modelo base: https://huggingface.co/LumineResearch/Lumine2-EN
- Cuantizaciones weighted/imatrix: https://huggingface.co/mradermacher/Lumine2-EN-i1-GGUF
- Dataset: https://huggingface.co/datasets/LumineResearch/Lumine2-data
- Página de descargas del autor: https://hf.tst.eu/model#Lumine2-EN-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Gráfico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
