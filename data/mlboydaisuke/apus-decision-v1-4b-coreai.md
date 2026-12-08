# mlboydaisuke/APUS-Decision-v1-4B-CoreAI

## Resumen

APUS-Decision-v1-4B-CoreAI es un modelo de decisión derivado de Qwen3.5-4B, publicado por el usuario mlboydaisuke como bundle exportado para Core AI, el runtime de ML on-device de Apple que sucede a Core ML en iOS 27 y macOS 27. El modelo resuelve un problema muy concreto: dada una situación (estado compartido), unas instrucciones y un conjunto de entre 2 y 16 criterios ordenados, devuelve una distribución de probabilidad sobre esos criterios leyendo los logits de los tokens correspondientes a las letras A–P. No es un modelo conversacional general, sino un clasificador de decisión con contrato de prompt estricto.

El origen es un fine-tune de Qwen3.5-4B (checkpoint-5949 fusionado en BF16) publicado como apus-ailab/APUS-OpenJev-v1-4B. Este bundle concreto exporta la ruta de texto de 32 capas mediante el exportador estándar de Qwen3.5-4B con cuantización `int8hu --head-sym` y una ventana de contexto limitada a 4.096 tokens, frente a los 8.192 que admite el modelo fuente. El resultado es un artefacto `.aimodel` pensado para ejecutarse en GPU o Neural Engine de Apple Silicon.

Su relevancia es doble: por un lado, demuestra un patrón de uso de LLM como cabecera de decisión (system-one, respuesta única de un token) en lugar de generación libre; por otro, ejemplifica el flujo de exportación de modelos PyTorch a Core AI para inferencia local en dispositivos Apple. La licencia Apache-2.0 y el reducido tamaño (4B parámetros, repo de 5,8 GB) lo hacen accesible para prototipado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), ruta de texto de 32 capas |
| Parametros totales | 4B (aproximado, derivado de Qwen3.5-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens en este bundle; el modelo fuente admite hasta 8.192 |
| Tipos de cuantizacion | int8hu con cabecera simétrica (`--head-sym`) en el bundle Core AI; pesos fuente en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | bundle `.aimodel` para Core AI (exportado con `coreai.llm.export`); fuente en BF16 safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only Qwen3.5 de 4B parámetros con 32 capas en la ruta de texto, fine-tuneado a partir de Qwen3.5-4B hasta el checkpoint-5949 y fusionado en BF16. Sobre esa base se ha realizado un ajuste orientado a selección de decisión: el modelo conserva la cabeza LM completa del vocabulario y se explota la distribución de los logits de las letras A–P (ids 32–47 en este tokenizador) como salida de probabilidad sobre los criterios. No se documenta el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica principal no está en el entrenamiento sino en el contrato de inferencia y el empaquetado. El prompt se compila como un único mensaje de usuario con la plantilla de chat fuente, `add_generation_prompt=True` y `enable_thinking=False`, de modo que el modelo no genera texto sino que se lee el logit del último token compilado. La respuesta se obtiene con `softmax(logits[0, -1, label_ids])` a temperatura 1 y se mapea a los ids de los criterios. El bundle se exporta con el exportador sin modificar de Qwen3.5-4B y cuantización int8 con cabecera simétrica, ejecutándose en GPU o Neural Engine mediante Core AI. El autor reporta 160/160 de acuerdo de decisión antes y después de la fusión BF16, aunque la puerta original de delta de probabilidad ≤0,05 no se cumplió (máximo |Δp| de 0,061457 a 32 capas y 0,092269 a 16 capas).

## Capacidades

- Selección de decisión entre 2 y 16 criterios ordenados, devolviendo una distribución de probabilidad sobre las etiquetas A–P.
- Tres primitivas de decisión: `choice` (elección entre criterios), `noul` y `score_level`.
- Enrutamiento de flujos de trabajo (workflow routing) a partir de un estado e instrucciones.
- Juicio de proposiciones (proposition judgments), evaluado en paneles con BoolQ y MNLI.
- Selección de acciones de navegador (browser-action selection) con estados JSON serializados como texto.
- Procesamiento de estados estructurados en JSON siempre que se serialicen como texto.
- Soporte multilingüe limitado a inglés y chino.
- No soporta tool calling, function calling ni razonamiento multi-paso autónomo: es un clasificador de un solo paso.
- No soporta visión, audio ni placeholders multimodales (el autor los rechaza explícitamente).
- Modo thinking desactivado por contrato (`enable_thinking=False`); el prefijo de pensamiento cerrado forma parte del prompt compilado.

## Casos de uso

- Selección de siguiente acción en agentes de navegador: dado el estado de la página (campo de búsqueda vacío, controles visibles, indicador de carga) y una lista de acciones candidatas, el modelo devuelve la acción más probable. Es adecuado porque el contrato de prompt está diseñado exactamente para este escenario y el fixture de ejemplo lo ilustra.
- Enrutamiento de tickets y flujos de soporte: con un estado textual del caso y criterios de derivación (facturación, técnico, cancelación), el modelo produce una distribución que permite umbralizar la asignación automática.
- Clasificación de intenciones en asistentes de voz o chat: las primitivas `choice` y `score_level` permiten mapear una utterance a una intención o a un nivel de severidad con probabilidad calibrada.
- Verificación de proposiciones en pipelines de RAG: usar la primitiva de juicio para comprobar si una afirmación se sigue de un contexto, con la distribución sobre criterios como señal de confianza.
- Decisión on-device en apps de iOS y macOS: al ser un bundle Core AI de 4B en int8, puede ejecutarse localmente en GPU o Neural Engine sin enviar el estado a la nube, lo que resulta útil para decisiones de UI sensibles a la privacidad.
- Enrutamiento de herramientas en un orquestador: dado el estado de la conversación y una lista de herramientas descritas como criterios, seleccionar cuál invocar antes de ejecutar el LLM generativo principal, reduciendo coste y latencia.
- Control de calidad en formularios: decidir si un formulario está listo para envío, qué campo falta o si conviene guardar borrador, usando los criterios como opciones mutuamente excluyentes.
- Evaluación de paneles de decisión internos: el panel Frozen80 (Browser, HelpSteer3, BoolQ, MNLI y decisiones de atributos) sirve como referencia para comparar variantes del modelo en desarrollo.

## Benchmarks y rendimiento

Los únicos datos publicados son mediciones del autor sobre su panel de desarrollo Frozen80, que no es un benchmark ciego ni una tasa de éxito de navegación.

| Evaluacion | Resultado | Condiciones |
|---|---|---|
| Frozen80 development panel | 66/80 (82,50%) | Profundidad completa (32 capas) |
| Merged evaluation | 61/80 | 16 capas |
| Acuerdo de decisión antes/después de fusión BF16 | 160/160 | Medición del autor |
| Máximo delta de probabilidad | 0,061457 (32 capas) / 0,092269 (16 capas) | Puerta ≤0,05 no superada |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el bundle int8 de 4B ocupa aproximadamente 4–5 GB de pesos; el repo completo pesa 5,8 GB. En BF16 la huella sería de unos 8 GB.
- GPU recomendadas: el destino principal es Apple Silicon (GPU o Neural Engine mediante Core AI), con el ejemplo de referencia de un M4 Max. Para el modelo fuente en BF16, una RTX 4090 (24 GB) o A100/H100 son suficientes.
- Cabe en GPU de consumo: sí, tanto en tarjetas de 8–12 GB con cuantización como en Mac con memoria unificada de 16 GB o más.
- Opciones de despliegue: Core AI con bundles `.aimodel` (vía `coreai-torch` y `coreai.llm.export`) es la ruta documentada. Para el modelo fuente Qwen3.5-4B pueden usarse vLLM, llama.cpp, Ollama o TGI, aunque no se documentan en esta ficha.
- Latencia y throughput: el autor cita 94 tok/s para Qwen3-8B 4-bit en GPU de M4 Max con Core AI, frente a 90 tok/s de MLX bajo el mismo protocolo. No se aportan cifras específicas para este bundle de 4B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| APUS-Decision-v1-4B-CoreAI | 4B | 4.096 | Clasificador de decisión A–P, bundle Core AI | Apache-2.0 | Hugging Face |
| apus-ailab/APUS-OpenJev-v1-4B | 4B | 8.192 | Modelo fuente de decisión, BF16 | no disponible en la información | Hugging Face |
| Qwen/Qwen3.5-4B | 4B | no disponible | LLM generativo general | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas variantes más allá del panel Frozen80 del autor.

## Limitaciones y advertencias

- El panel Frozen80 es una evaluación de ingeniería reutilizada, no un benchmark ciego; la cifra de 82,50% no debe interpretarse como tasa de éxito en navegación real.
- La puerta de estabilidad de probabilidad ≤0,05 falló tras la fusión BF16, con desviaciones de hasta 0,092269 a 16 capas; conviene validar la calibración antes de producción.
- El contexto está recortado a 4.096 tokens en este bundle, la mitad del máximo del modelo fuente; prompts más largos se rechazan.
- Solo admite inglés y chino; no hay soporte documentado de castellano.
- No acepta placeholders multimodales ni entradas de imagen, audio o vídeo.
- El contrato de prompt es rígido: requiere un único mensaje de usuario, `enable_thinking=False`, `add_special_tokens=False` y un máximo de 16 criterios; desviarse de él invalida la lectura de logits.
- El modelo no genera texto libre ni razona en varios pasos; usarlo como chatbot produciría salidas sin sentido.
- Riesgo de sesgo y alucinación inherente al fine-tune de Qwen3.5, no evaluado en la información disponible.
- Aunque la licencia es Apache-2.0, el modelo fuente y los datos de entrenamiento pueden imponer condiciones adicionales no documentadas aquí.
- El ecosistema Core AI requiere iOS 27 o macOS 27; en versiones anteriores no es desplegable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/APUS-Decision-v1-4B-CoreAI
- Modelo fuente: https://huggingface.co/apus-ailab/APUS-OpenJev-v1-4B/tree/65797c526c27c4d24f564333779162cd4a64328e
- Model card del fuente: https://huggingface.co/apus-ailab/APUS-OpenJev-v1-4B/blob/65797c526c27c4d24f564333779162cd4a64328e/README.md
- Evaluación fusionada: https://huggingface.co/apus-ailab/APUS-OpenJev-v1-4B/blob/65797c526c27c4d24f564333779162cd4a64328e/merged-evaluation.json
- Benchmark Apple Silicon LLM: https://github.com/john-rocky/apple-silicon-llm-bench
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
