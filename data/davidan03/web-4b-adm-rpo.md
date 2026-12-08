# davidan03/Web-4B-ADM-RPO

## Resumen

Web-4B-ADM-RPO es un modelo de decisión de acciones (action decision model, ADM) para agentes web, desarrollado por davidan03 en el marco del proyecto Action Decision Models del RAIVNLab (Universidad de Washington). Se construye a partir de OpenWebRL-4B-SFT, un modelo multimodal de 4.437.815.808 parámetros basado en la arquitectura Qwen3-VL, y se especializa en elegir la siguiente acción a ejecutar sobre un navegador a partir de una captura de pantalla y el historial de interacción.

La innovación principal es el método de entrenamiento: RPO (step-level DPO con un término auxiliar de SFT) sobre pares de preferencia etiquetados por el propio ADM SelectionARM, recogidos en estados visitados durante la ejecución real de tareas (roll-in on-policy). Esto permite mejorar la política de un agente web sin necesidad de un profesor de mayor tamaño ni de recompensas externas densas.

El modelo es relevante porque demuestra que el ajuste fino por preferencias a nivel de paso, aplicado a un modelo de 4B, supera a un profesor SFT de 235B en tres benchmarks de navegación web (WebVoyager, Online-Mind2Web y DeepShop), con una media global de 45,1 frente a 39,4 del modelo base. La licencia Apache-2.0 facilita su uso comercial e integración en pipelines de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (image-text-to-text), ajustado con LoRA y fusionado |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en entrenamiento y evaluación) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el adaptador LoRA permite servir base + adapter) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, dos shards), más adaptador LoRA separado en `adapter/` |

## Arquitectura y entrenamiento

El modelo parte de OpenWebRL-4B-SFT, un transformer multimodal de tipo Qwen3-VL que recibe una captura de pantalla (viewport de 1280x1000) y el contexto textual de la tarea, y produce como salida la siguiente acción del agente (clic, escritura, scroll, navegación, etc.). Sobre esta base se aplica un ajuste con LoRA de rango 16, alpha 32 y dropout 0,05, que posteriormente se fusiona en los pesos completos en bf16.

El objetivo de entrenamiento es RPO: DPO con beta 0,1 calculado sobre la suma de log-probabilidades de la respuesta, más la NLL media por token de la respuesta elegida como término auxiliar de SFT con peso 1,0. Los pares de preferencia (5.206 de entrenamiento y 442 de validación) se generan con dos pasadas de recolección (semillas 42 y 43) del actor OpenWebRL-4B-SFT junto con el ADM SelectionARM sobre 1.978 tareas: en cada estado el actor propone candidatos, el ADM elige uno, se ejecuta, y se conserva como elegido el del ADM y como rechazado un candidato hermano, solo en episodios juzgados exitosos. El entrenamiento usa 32 pares por actualización (2 GPU x 16 de acumulación de gradiente), learning rate 5e-5 con 512 ejemplos de warmup y decaimiento coseno a la mitad, 2 épocas (326 actualizaciones) y máximo de 32.768 tokens.

## Capacidades

- Decisión de acciones para agentes web: selecciona la siguiente acción (clic, entrada de texto, scroll, navegación) a partir de una captura de pantalla y el estado de la tarea.
- Comprensión de imágenes: procesa capturas de pantalla de páginas web para localizar elementos y evaluar el estado de la interfaz.
- Razonamiento multi-paso: mantiene el contexto de la tarea a lo largo de hasta 30 pasos de interacción con 32.768 tokens de contexto.
- Generación de texto conversacional en el bucle del agente (pipeline `image-text-to-text`).
- Integración con el ecosistema transformers y endpoints compatibles.
- Capacidad de servir como base + adaptador LoRA o como pesos fusionados.
- Modo de deliberación antes de actuar (el modelo dedica tokens a razonar antes de emitir la acción, lo que en ocasiones agota el límite de 1.024 tokens por paso).

## Casos de uso

- Automatización de tareas de navegación web: el modelo puede ejecutar flujos como búsquedas, reservas o consultas en portales, eligiendo en cada paso la acción más probable a partir de la captura de pantalla y el historial, gracias a su ventana de 32.768 tokens y a su entrenamiento específico en estados reales de navegación.
- Evaluación y mejora de agentes existentes: sirve como ADM (selector de acciones) acoplado a un actor de mayor tamaño, filtrando y ordenando los candidatos que propone el actor, tal como se usó para generar los pares de preferencia.
- Testing de regresión de interfaces web: un agente basado en este modelo puede recorrer flujos críticos de una aplicación y detectar roturas, ya que interpreta visualmente el estado de la página.
- Extracción de información de portales: combinado con un ejecutor, permite navegar hasta una página concreta y leer su contenido para tareas de scraping estructurado.
- Investigación en aprendizaje por preferencias para agentes: el repositorio incluye la receta completa (configuración, métricas por actualización, trainer y scripts de Slurm), lo que facilita reproducir y extender el método RPO.
- Asistencia a usuarios en tareas web repetitivas: como capa de decisión en un asistente que automatiza formularios, comparación de precios o seguimiento de pedidos.
- Prototipado en local: al ser un modelo de 4B en bf16, puede servirse en una GPU de gama alta de consumo con cuantización, lo que permite experimentar con agentes web sin infraestructura de centro de datos.

## Benchmarks y rendimiento

Evaluación del 2026-11-08 con el protocolo de Zixian Ma (temperatura 1,0, top-p 0,9, 1.024 tokens nuevos por paso, 30 pasos, contexto de 32.768 tokens, una captura por paso, viewport 1280x1000). Jueces: GPT-5.6 Terra (Online-Mind2Web) y GPT-4o (WebVoyager, DeepShop). El éxito global cuenta los episodios inválidos como fallos.

| Sistema | WebVoyager | Online-Mind2Web | DeepShop | Media global | Media solo válidos |
|---|---|---|---|---|---|
| OpenWebRL-4B-SFT (base) | 41,5 | 30,7 | 46,0 | 39,4 | 42,4 |
| Teacher SFT (rollouts de 235B) | 43,7 | 33,3 | 41,3 | 39,4 | 42,1 |
| Web-4B-ADM-RPO | 46,1 | 39,3 | 50,0 | 45,1 | 49,9 |

Agregado sobre las 1.045 tareas: 44,69% de éxito global, +5,6 puntos sobre el modelo base (IC 95% [+2,7, +8,6]) y +4,3 sobre el teacher SFT ([+1,2, +7,4]), con bootstrap pareado por tarea.

## Requisitos de hardware

- VRAM estimada: en bf16, los 4.437.815.808 parámetros ocupan aproximadamente 8,9 GB de pesos, por lo que se necesitan en torno a 10-12 GB de VRAM para inferencia con overhead de activaciones. Con cuantización a 8 bits bajaría a unos 5-6 GB y a 4 bits a unos 3-4 GB, aunque el autor no publica pesos cuantizados.
- GPU recomendadas: H200 (usadas en el entrenamiento, 2 GPU), H100, A100 80 GB para servir con contexto completo de 32.768 tokens y lotes grandes.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 y en RTX 3090/4080 con cuantización; el contexto largo de 32.768 tokens incrementa el uso de memoria por la caché KV.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles; vLLM, TGI y llama.cpp/Ollama no están confirmados por el autor para esta arquitectura Qwen3-VL.
- Latencia y throughput: no disponible. El autor solo reporta que el modelo alcanza el límite de 1.024 tokens por paso en aproximadamente el 12% de los episodios (frente al 1% del base), principalmente al deliberar antes de actuar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media en los 3 benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Web-4B-ADM-RPO | 4,44B | 32.768 | 45,1 | Apache-2.0 | Hugging Face |
| OpenWebRL-4B-SFT (base) | 4,44B | 32.768 | 39,4 | no disponible en la información | Hugging Face |
| Teacher SFT (rollouts de 235B) | no disponible (profesor de 235B) | no disponible | 39,4 | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoría (agentes web multimodales de 4B) en la información proporcionada.

## Limitaciones y advertencias

- Una sola ejecución de evaluación por benchmark: el propio autor indica que ejecuciones del mismo checkpoint varían en torno a 1-2 puntos agregados.
- La evaluación del 2026-11-08 se vio afectada por una caída de Wolfram Alpha y por límites de tasa de GitHub en WebVoyager, lo que afectó por igual a todos los sistemas.
- El modelo agota el límite de 1.024 tokens por paso en aproximadamente el 12% de los episodios (frente al 1% del base), sobre todo al deliberar antes de actuar; esto puede penalizar la tasa de éxito en producción.
- Riesgo de alucinación en la interpretación de capturas de pantalla y en la selección de acciones, especialmente en páginas con estados poco representados en el entrenamiento.
- Los pares de entrenamiento solo provienen de episodios juzgados exitosos, lo que puede sesgar la política hacia estados favorables y reducir la cobertura de recuperación ante errores.
- Idiomas soportados no declarados: aunque hereda el multilingüismo de Qwen3-VL, no hay confirmación del autor.
- Sin datos publicados de cuantización ni de compatibilidad con motores de inferencia distintos de transformers.
- El entrenamiento se realizó con rutas y scripts específicos del clúster del autor (Slurm, 2x H200); la reproducibilidad requiere adaptar las rutas.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las obligaciones de atribución de los datos y del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidan03/Web-4B-ADM-RPO
- Modelo base: https://huggingface.co/OpenWebRL/OpenWebRL-4B-SFT
- Dataset de pares de entrenamiento: https://huggingface.co/datasets/davidan03/openwebrl-arm-onpolicy-pairs
- Dataset de mejora de política offline: https://huggingface.co/datasets/davidan03/adm-offline-policy-improvement
- Paper (Action Decision Models for Computer Use): https://github.com/RAIVNLab/action-decision-models
- Código del proyecto: https://github.com/RAIVNLab/action-decision-models
- Repositorio OpenWebRL (rama dan_dpo_b05): https://github.com/davidan03/OpenWebRL/tree/dan_dpo_b05/scripts
- Protocolo de evaluación: https://github.com/zixianma/OpenWebRL/blob/arm/openwebrl/docs/EVAL.md
- Colección Action Decision Models: https://huggingface.co/collections/zixianma/action-decision-models-6b131876ae64dcd96c2f4982
