# keptn/lingsante-3.1-air-vl-ktq

## Resumen

LingSante-3.1-air-VL KTQ-v1 es una cuantización de precisión mixta (formato KTQ-v1, "Knapsack Trellis Quant") del modelo multimodal inclusionAI/LingSante-3.1-air-VL, publicada por el usuario keptn. No es un modelo entrenado desde cero, sino una conversión de pesos pensada para ejecutarse en GPUs AMD RDNA 4 (Radeon AI PRO R9700 de 32 GiB) mediante el runtime Radiance y el plugin radiance-ktq. El modelo base es un MoE multimodal con arquitectura BailingMoeV3 de 42 capas (35 de atención lineal KDA y 7 de MLA con KV comprimida), 512 expertos enrutados con top-8 activos y una ventana de contexto nativa de 131.072 tokens.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue en hardware AMD para un modelo multimodal de visión y vídeo con contexto muy largo, algo poco habitual en el ecosistema. Los contenedores `.rad` incluyen el codificador de visión y vídeo completo en BF16 (`qwen3_moe_vit`, 333 tensores) y tres variantes de cuantización con distintos compromisos de tamaño y fidelidad, verificadas frente a referencias BF16 de Hugging Face con métricas de divergencia KL.

Es importante señalar que el autor etiqueta el modelo como "medical" y lo calibra con un corpus clínico, pero advierte explícitamente de que no es un dispositivo médico ni está validado clínicamente, y que no debe usarse para diagnóstico, tratamiento o decisiones de salud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BailingMoeV3 (MoE multimodal): 42 capas (35 KDA de atención lineal + 7 MLA con KV comprimida), 512 expertos enrutados, top-8 activos |
| Parametros totales | no disponible |
| Parametros activos | 8 de 512 expertos enrutados por token (cifra absoluta no disponible) |
| Longitud de contexto | 131.072 tokens nativa (soportada en VRAM en las tres variantes) |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant) con receta mixta; bpw de expertos enrutados: 5,0979 (m510), 4,5531 (m455), no disponible para m381; rangos K: K4.25..K5.5 (m510), K3.5..K5.5 (m455), no disponible (m381); encoder de visión/vídeo en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (Radiance), tres ficheros: m381 (58,16 GiB), m455 (68,61 GiB), m510 (76,27 GiB); repo de 218,0 GB |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura BailingMoeV3, un transformer MoE híbrido con 42 capas: 35 capas utilizan KDA (atención lineal) y solo 7 usan MLA con caché KV comprimida. El resultado es un coste de memoria por token de atención de 7,875 KiB por token en BF16, lo que permite mantener 131.072 tokens de contexto en VRAM. Cada capa dispone de 512 expertos enrutados con activación top-8, más expertos compartidos (`K6.0`) y un tronco denso. La rama multimodal es un codificador `qwen3_moe_vit` de 333 tensores en BF16 con `mrope_section=[8, 12, 12]`, `image_token_id=157157` y `video_token_id=156909`, que ocupa 828,68 MiB y puede fijarse en RAM del host.

La cuantización KTQ-v1 asigna presupuestos de precisión de forma continua y no uniforme (960 unidades) mediante un criterio de Pareto ajustado a los techos reales de VRAM del servidor, con calibración sobre un corpus MoE enriquecido con contenido clínico y hessianas ponderadas por router (`H_down`). El autor no proporciona datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO); esa información no está disponible en el material consultado. Sí se documentan optimizaciones de ejecución: proyecciones `attn_fg` fusionadas de KDA, marcado de activaciones `a8g128` y decodificación especulativa N-gram=4 verificada con paridad exacta en modo greedy (2,24x de aceleración en `code_edit`).

## Capacidades

- Generación de texto e inferencia multimodal de imagen a texto (pipeline `image-text-to-text`).
- Comprensión de vídeo multifotograma mediante el codificador de visión y vídeo en BF16.
- Procesamiento de contexto largo: hasta 131.072 tokens nativos, con espacio en VRAM para hasta 8 sesiones completas de esa longitud en la variante m510 sobre 4x32 GB.
- Razonamiento y generación de código, con soporte verificado de decodificación especulativa N-gram=4 en tareas de edición de código.
- Modo de decodificación especulativa para acelerar la generación con paridad exacta frente a greedy.
- Capacidades multilingües: no disponible.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Perfilada para casos de calibración clínica, aunque sin validación clínica (véase limitaciones).

## Casos de uso

- Análisis de documentación clínica con imágenes: el modelo acepta texto e imagen y mantiene hasta 131.072 tokens de contexto, lo que permite procesar informes extensos con figuras o radiografías adjuntas en una sola conversación. Uso exclusivamente como apoyo a desarrolladores, nunca en decisiones clínicas.
- Procesamiento de vídeo en pipelines de inspección: el codificador `qwen3_moe_vit` en BF16 admite vídeo multifotograma; puede usarse para describir o clasificar secuencias cortas en entornos de laboratorio o demostraciones técnicas.
- Despliegue en infraestructura AMD: el formato `.rad` y el runtime Radiance permiten servir el modelo en GPUs RDNA 4 (R9700 de 32 GiB), una alternativa a CUDA sin recompilar el modelo. La variante m381 cabe en 2x32 GB con contexto completo y 0 B de offload de expertos.
- Generación y edición de código en pipelines de desarrollo: el modo de decodificación especulativa N-gram=4 ofrece 2,24x de aceleración en `code_edit` con paridad exacta, útil en integraciones con herramientas de revisión automática.
- Comparación de variantes de cuantización para investigación: el autor publica métricas de KL frente a referencias BF16 sobre dos evaluaciones (`med_eval_v1` y `eval160`), lo que permite elegir el punto de compromiso calidad/VRAM antes de invertir en hardware.
- Sesiones concurrentes de contexto largo: con la variante m510 en TP4 se soportan 8 sesiones simultáneas de 131.072 tokens íntegramente en VRAM, adecuado para servicios de documentación o análisis de repositorios extensos.
- Híbrido con offload: la lógica de la receta permite ejecutar variantes mayores en configuraciones de 2x32 GB con offload parcial, útil para experimentos con presupuesto de VRAM limitado.

## Benchmarks y rendimiento

Los datos disponibles son métricas de fidelidad de la cuantización frente a las referencias BF16 de Hugging Face (KL top-512) y medidas de decodificación. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Variante | Tamano | `med_eval_v1` KL (Top-1) | `eval160` KL (Top-1) | Decodificacion (300 W) |
|---|---:|---:|---:|---:|
| m381 | 58,16 GiB | 0,05669 (91,75 %) | 0,05483 (92,56 %) | 122,9 t/s (TP2) |
| m455 | 68,61 GiB | 0,04092 (93,06 %) | 0,03752 (94,05 %) | TP4, no medido |
| m510 | 76,27 GiB | 0,03522 (93,65 %) | 0,03106 (94,71 %) | TP4, no medido |

Otros datos de rendimiento publicados: 5.975 t/s de prefill a 64k y 122,9 t/s de decodificación combinada a 300 W sobre 2x R9700. Aceleración de 2,24x en `code_edit` con especulación N-gram=4 verificada.

## Requisitos de hardware

- Diseñado para AMD RDNA 4, específicamente Radeon AI PRO R9700 de 32 GiB, sobre el runtime Radiance con el plugin radiance-ktq (versión `ktq-2.9.0-r0.6.10` o superior).
- VRAM por tarjeta: m381 usa 2x32 GB en TP2 con 0 B de offload de expertos; m455 requiere 16,90 GiB/tarjeta en TP4; m510 requiere 18,81 GiB/tarjeta en TP4.
- RAM del host: 191,88 MiB por rango para `token_embd` más 828,68 MiB para el codificador de visión/vídeo (colocado en RAM fijada con `vision-tower-placement: ram`).
- No corresponde a GPUs de consumo (RTX 4090, etc.): el formato `.rad` y el runtime son específicos de AMD RDNA 4; no hay soporte documentado en CUDA.
- Opciones de despliegue: Radiance con plugin radiance-ktq; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Configuración recomendada: `max-num-batched-tokens: 2048`, `spec-ngram: 4` con `draft-window: adaptive`, y kernels `libr4d_bailing,libr4d,libavx,ktqi,spechub`.
- Latencia y throughput: 122,9 t/s de decodificación combinada en 2x R9700 a 300 W (m381, TP2); 5.975 t/s de prefill a 64k. El resto de variantes no están medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Notas |
|---|---|---|---|---|---|
| LingSante-3.1-air-VL KTQ-v1 (m381) | 8/512 expertos activos (absolutos no disponibles) | 131.072 | MIT | 2x R9700 (TP2) | Cuantización KTQ-v1, 58,16 GiB, 122,9 t/s |
| LingSante-3.1-air-VL KTQ-v1 (m510) | 8/512 expertos activos (absolutos no disponibles) | 131.072 | MIT | 4x R9700 (TP4) | Cuantización KTQ-v1, 76,27 GiB, mayor fidelidad |
| inclusionAI/LingSante-3.1-air-VL (BF16) | no disponible | 131.072 | no disponible | Requiere VRAM muy superior | Modelo base de referencia |
| Otras cuantizaciones del mismo base | no disponible | no disponible | MIT | no disponible | No detectadas en la información |

No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada; la comparativa se limita a las variantes del propio modelo y al original BF16.

## Limitaciones y advertencias

- No es un dispositivo médico ni está validado clínicamente. El autor prohíbe explícitamente su uso para diagnosticar, tratar, curar, prevenir, triar o prescribir, y para guiar cualquier decisión clínica o de salud.
- Los modelos de lenguaje alucinan: pueden generar citas fabricadas, dosis incorrectas o contraindicaciones omitidas; la cuantización añade error de aproximación frente a BF16. Verificar siempre contra fuentes autorizadas.
- Provisto "tal cual", sin garantía de ningún tipo; el usuario asume todo el riesgo.
- Licencia MIT para el repositorio, aunque no se detalla la licencia del modelo base `inclusionAI/LingSante-3.1-air-VL`, dato que no está disponible.
- Idiomas soportados no disponibles; puede degradarse en idiomas no documentados, incluido el español.
- Dependencia de hardware y software muy específicos (AMD RDNA 4, Radiance, plugin radiance-ktq, kernel `libr4d_bailing`), lo que limita la portabilidad y la reproducibilidad fuera de ese entorno.
- Contexto nativo de 131.072 tokens, pero las variantes m455 y m510 no tienen mediciones de throughput publicadas; el rendimiento en TP4 es una incógnita practice.
- El número absoluto de parámetros totales y activos no está publicado, lo que dificulta comparaciones cuantitativas con otros modelos.

## Enlaces

- Repositorio principal: https://huggingface.co/keptn/lingsante-3.1-air-vl-ktq
- Modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-air-VL
- Fichero m381: https://huggingface.co/keptn/lingsante-3.1-air-vl-ktq/blob/main/ling-3.1-air-vl-ktq-v1-m381.rad
- Fichero m455: https://huggingface.co/keptn/lingsante-3.1-air-vl-ktq/blob/main/ling-3.1-air-vl-ktq-v1-m455.rad
- Fichero m510: https://huggingface.co/keptn/lingsante-3.1-air-vl-ktq/blob/main/ling-3.1-air-vl-ktq-v1-m510.rad
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
- Releases del plugin: https://codeberg.org/keptn42/radiance-ktq/releases
- Configuración YAML de ejemplo (TP2): https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/ling-air-vl-tp2.yaml
- Receta m510: recipes/ling-3.1-air-vl-ktq-v1-m510.recipe (ruta relativa dentro del repositorio de Hugging Face)
