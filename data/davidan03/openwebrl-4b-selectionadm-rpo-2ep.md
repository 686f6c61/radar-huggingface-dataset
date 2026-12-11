# davidan03/openwebrl-4b-selectionadm-rpo-2ep

## Resumen

OpenWebRL-4B-ADM-RPO es un modelo de decisión de acciones (action decision model, ADM) para agentes web construido sobre OpenWebRL/OpenWebRL-4B-SFT, un actor de 4.437.815.808 parámetros (aproximadamente 4,4B) con arquitectura multimodal Qwen3-VL. Lo desarrolla davidan03 como parte del trabajo *Action Decision Models for Computer Use* (arXiv:2612.11711), y su función es seleccionar la siguiente acción de un agente que opera un navegador a partir de una observación visual de la página y del historial de interacción.

El modelo se obtiene aplicando RPO (una variante de DPO a nivel de paso con un término adicional de máxima verosimilitud sobre la respuesta elegida) sobre pares de preferencia etiquetados por un ADM. El resultado es un reemplazo directo del modelo SFT: misma arquitectura, mismo tokenizador y mismo formato de acción, por lo que puede sustituirse sin cambios en el pipeline.

Su relevancia radica en que aborda el problema del *credit assignment* en agentes de computer use: en lugar de entrenar con recompensas a nivel de episodio, aprende a preferir la acción correcta en cada estado concreto. Con licencia Apache 2.0 y pesos en safetensors, es desplegable con transformers y compatible con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), vision-lenguaje para image-text-to-text |
| Parametros totales | 4.437.815.808 (aproximadamente 4,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos fusionados en bf16) + adaptador LoRA en `adapter/` |
| Tamano del repositorio | 9,0 GB |
| Modelo base | OpenWebRL/OpenWebRL-4B-SFT |
| Pipeline | image-text-to-text |
| Dataset de entrenamiento | davidan03/ADM-Web-Preference-Data (`selection_adm_pairs/`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del actor SFT-4B, basada en Qwen3-VL: un transformer multimodal que procesa capturas de pantalla junto con instrucciones textuales y emite acciones en un formato predefinido. No se trata de un modelo de propósito general, sino de un actor especializado en computer use cuya salida es una decisión de acción (clic, escritura, navegación, etc.) sobre el estado actual de la página.

El entrenamiento parte de 5.206 pares de preferencia a nivel de paso extraídos de episodios exitosos de SFT-4B. Para cada estado, un ADM elige entre los candidatos generados por el actor: la elección del ADM es la respuesta `chosen` y otro candidato en el mismo estado es la `rejected`. Sobre estos pares se aplica RPO, que combina DPO con beta 0,1 y un término de log-verosimilitud negativa de la respuesta elegida con peso 1,0. El ajuste se realiza con LoRA de rango 16, tasa de aprendizaje 5e-5, 2 épocas (326 actualizaciones) y 32 pares por actualización. La innovación principal es el uso del ADM como etiquetador de preferencias para obtener señal densa a nivel de acción, en lugar de depender únicamente de recompensas de episodio.

## Capacidades

- Decisión de acciones para agentes web: selecciona la siguiente acción a ejecutar sobre una página a partir de una captura y del contexto de la tarea.
- Comprensión de imágenes de interfaz: procesa capturas de pantalla como entrada (pipeline image-text-to-text).
- Razonamiento multi-paso: mantiene el historial de interacción para decidir acciones coherentes en secuencias largas.
- Formato de acción compatible con el actor SFT-4B, lo que permite sustitución directa en pipelines existentes.
- Generación de texto conversacional asociada a la decisión de acción.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte explícito de tool calling o function calling: no disponible en la información proporcionada.
- Capacidades de audio o modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de tareas web repetitivas: el modelo decide clics, entradas de texto y navegación en flujos como rellenar formularios o gestionar pedidos, usando la captura de pantalla como observación directa.
- Agentes de navegación autónoma: integrado como política de acción en un bucle de agente (observar, decidir, ejecutar) para tareas de investigación o extracción de datos en sitios web.
- Evaluación y selección de acciones en pipelines de RL: al ser un ADM entrenado con preferencias a nivel de paso, sirve para puntuar o filtrar candidatos generados por otros actores web.
- Testing de aplicaciones web: un agente basado en este modelo puede recorrer interfaces y validar flujos de usuario de forma automática.
- Sustitución directa en despliegues existentes de OpenWebRL-4B-SFT: al compartir arquitectura, tokenizador y formato de acción, se puede intercambiar sin reescribir la integración.
- Asistencia a operadores humanos en tareas de back-office: el modelo propone la siguiente acción sobre la interfaz y el operador la confirma, reduciendo el tiempo de resolución.
- Investigación en credit assignment para agentes: sirve como referencia reproducible para comparar RPO a nivel de paso frente a entrenamiento con recompensa de episodio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9 GB solo para pesos, más memoria para el procesador de imágenes y el contexto; en la práctica, se recomienda al menos 16-24 GB de VRAM en bf16.
- Cuantización: no se han publicado versiones GGUF ni cuantizaciones oficiales; habría que generarlas a partir de los pesos safetensors.
- GPU recomendadas: A100 o H100 para despliegue en producción con concurrencia; RTX 4090 (24 GB) para inferencia en bf16 de una sola instancia.
- GPU de consumo: cabe en tarjetas con 24 GB o más en bf16; en tarjetas de 16 GB requeriría cuantización, no disponible oficialmente.
- Opciones de despliegue: transformers (librería indicada en la model card); vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenWebRL-4B-ADM-RPO (este) | 4,4B | no disponible | RPO (DPO a nivel de paso + NLL) sobre SFT-4B | Apache 2.0 | Hugging Face |
| OpenWebRL-4B-SFT | 4,4B | no disponible | SFT sobre actor web | no disponible en la información | Hugging Face |
| ADM de referencia del paper | no disponible | no disponible | Action decision model | no disponible | Colección del proyecto |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo especializado en computer use y decisión de acciones; no está pensado como modelo de propósito general para texto o código.
- El entrenamiento se basa en pares de preferencia etiquetados por un ADM, por lo que hereda los sesgos y errores de ese etiquetador.
- Riesgo de alucinación de acciones: puede seleccionar elementos de interfaz inexistentes o mal identificados en capturas ambiguas.
- La longitud de contexto y los idiomas soportados no están documentados, lo que dificulta planificar despliegues con requisitos estrictos.
- No se han publicado benchmarks, por lo que no hay evidencia pública de mejora frente al modelo SFT en tareas downstream.
- El repositorio incluye pesos fusionados en bf16 y un adaptador LoRA; el uso del adaptador requiere cargar el modelo base OpenWebRL/OpenWebRL-4B-SFT.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de preferencias.
- El número de descargas (65) y de likes (1) es bajo, lo que sugiere poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidan03/openwebrl-4b-selectionadm-rpo-2ep
- Modelo base: https://huggingface.co/OpenWebRL/OpenWebRL-4B-SFT
- Dataset de preferencias: https://huggingface.co/datasets/davidan03/ADM-Web-Preference-Data
- Paper: https://arxiv.org/abs/2612.11711
- Código: https://github.com/RAIVNLab/action-decision-models
- Colección del proyecto: https://huggingface.co/collections/zixianma/action-decision-models-6b131876ae64dcd96c2f4982
