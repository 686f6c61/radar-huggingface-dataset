# davidan03/Web-4B-ADM-RPO

## Resumen

Web-4B-ADM-RPO es un modelo de decisión de acciones (action decision model, ADM) para agentes web, desarrollado por davidan03 en el marco del trabajo académico *Action Decision Models for Computer Use*. Parte del modelo base OpenWebRL-4B-SFT, un actor web de 4.400 millones de parámetros construido sobre la arquitectura Qwen3-VL, y lo refina mediante RPO (una variante de DPO a nivel de paso con un término adicional de verosimilitud supervisada) sobre pares de preferencia etiquetados por un ADM.

El modelo resuelve el problema de seleccionar la mejor acción siguiente en un entorno web interactivo: dado un estado (captura de pantalla más historial), elige entre múltiples candidatos generados por el actor SFT. La innovación clave es que las preferencias no provienen de anotadores humanos, sino de un ADM que actúa como juez automático, lo que permite generar datos de preferencia a escala a partir de episodios exitosos.

Es relevante porque es un reemplazo directo del modelo SFT: misma arquitectura, mismo tokenizador y mismo formato de acción, lo que facilita su integración en pipelines de agentes web existentes. Con 4.437.815.808 parámetros reales en safetensors y un repositorio de 9 GB en bf16, está pensado para despliegues de investigación en automatización de navegadores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (image-text-to-text) |
| Parámetros totales | 4.437.815.808 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la model card; al ser safetensors bf16 se puede cuantizar a GGUF/AWQ con herramientas estándar |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16), más un adaptador LoRA en `adapter/` |
| Modelo base | OpenWebRL/OpenWebRL-4B-SFT |
| Pipeline | image-text-to-text |
| Dataset de entrenamiento | davidan03/ADM-Web-Preference-Data (5.206 pares a nivel de paso) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-VL del actor OpenWebRL-4B-SFT: un transformer multimodal que procesa capturas de pantalla junto con texto (historial de acciones, instrucciones) y emite acciones en un formato estructurado propio del agente web. No es un modelo MoE; los 4.438 millones de parámetros están todos activos en cada inferencia. El tokenizador y el procesador son idénticos a los del modelo base, lo que garantiza compatibilidad total con el pipeline original.

El entrenamiento consiste en RPO: DPO con beta 0.1 más el log-likelihood negativo (NLL) de la respuesta elegida con peso 1.0, aplicado sobre 5.206 pares a nivel de paso extraídos de episodios exitosos del SFT-4B. En cada estado, un ADM selecciona la mejor acción entre los candidatos del actor (etiqueta `chosen`) y otra acción candidata del mismo estado se marca como `rejected`. Se usó LoRA de rango 16, learning rate 5e-5, 2 épocas (326 actualizaciones) y 32 pares por actualización. El repositorio incluye tanto los pesos fusionados en bf16 como el adaptador LoRA aislado para aplicarlo sobre el modelo base.

## Capacidades

- Selección de acciones web: dado un estado visual (captura de pantalla) y el historial, elige la acción más adecuada entre candidatos.
- Comprensión de imágenes: procesa capturas de pantalla de interfaces web como entrada multimodal.
- Razonamiento multi-paso: diseñado para tareas de computer use con secuencias de acciones encadenadas.
- Formato de acción estructurado compatible con el actor SFT-4B.
- Modo conversacional: la model card lo etiqueta como `conversational`.
- Compatibilidad con endpoints: etiqueta `endpoints_compatible` en Hugging Face.
- No se documentan capacidades de tool calling genérico, audio ni modo thinking explícito.

## Casos de uso

- Automatización de navegación web: el modelo decide la siguiente acción (clic, escritura, scroll) en un navegador controlado por un agente, usando capturas de pantalla como estado.
- Rellenado de formularios: selecciona el campo correcto y la acción de entrada de texto en flujos multi-paso, aprovechando su entrenamiento sobre episodios exitosos reales.
- Evaluación de agentes web: al ser un ADM, puede usarse como juez para puntuar y seleccionar entre acciones candidatas de otros actores.
- Sustitución directa en pipelines existentes: al compartir arquitectura, tokenizador y formato de acción con OpenWebRL-4B-SFT, se puede intercambiar sin cambios de código.
- Investigación en aprendizaje por preferencias: sirve como referencia para estudiar RPO frente a DPO clásico en entornos de agentes.
- Pruebas de regresión en agentes de computer use: su tamaño de 4B permite desplegarlo en una sola GPU para validar comportamientos antes de pasar a modelos mayores.
- Generación de datos de preferencia: combinado con un actor, puede etiquetar pares de acciones para entrenar modelos posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: en bf16, los pesos ocupan aproximadamente 8,9 GB, por lo que se necesitan unos 10-12 GB de VRAM para inferencia con overhead.
- Cuantización: en 8 bits cabría en torno a 5-6 GB; en 4 bits, alrededor de 3-4 GB (estimación, no confirmada por el autor).
- GPU recomendadas: A100, H100 o L40S para producción; RTX 4090 (24 GB) para desarrollo e inferencia en bf16.
- GPU de consumo: cabe en RTX 4090, RTX 3090 y, con cuantización, en GPUs de 8 GB como la RTX 3070.
- Despliegue: transformers (librería declarada), vLLM y TGI para servir; llama.cpp/Ollama solo si se generan pesos GGUF, no incluidos en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Web-4B-ADM-RPO | 4.438 M | no disponible | apache-2.0 | ADM con RPO sobre SFT-4B |
| OpenWebRL-4B-SFT | 4B (aprox.) | no disponible | no disponible | Actor base sin refinamiento por preferencias |
| Modelos de computer use de propósito general | variable | variable | variable | No se dispone de datos comparables en la información proporcionada |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no documentados por el autor; al entrenarse sobre episodios exitosos de un actor concreto, puede heredar sus sesgos de comportamiento.
- Alucinación: riesgo de seleccionar acciones plausibles pero incorrectas en estados no vistos durante el entrenamiento.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no se especifican en la model card.
- Licencia: apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base OpenWebRL-4B-SFT y del dataset de preferencias.
- Producción: es un modelo de investigación (65 descargas, 1 like) sin validación externa publicada; requiere evaluación propia antes de desplegarlo.
- Dependencia del entorno: su rendimiento está ligado al formato de acción y al pipeline del actor SFT-4B; fuera de ese ecosistema puede degradarse.

## Enlaces

- Hugging Face: https://huggingface.co/davidan03/Web-4B-ADM-RPO
- Modelo base: https://huggingface.co/OpenWebRL/OpenWebRL-4B-SFT
- Dataset: https://huggingface.co/datasets/davidan03/ADM-Web-Preference-Data
- Paper: https://arxiv.org/abs/2612.11711
- Código: https://github.com/RAIVNLab/action-decision-models
- Colección: https://huggingface.co/collections/zixianma/action-decision-models-6b131876ae64dcd96c2f4982
