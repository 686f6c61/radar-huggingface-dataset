# aesoteric/DeepSeek-V4.1-Flash-1214-Basalt-STQ

## Resumen

DeepSeek-V4.1-Flash-1214-Basalt-STQ es un empaquetado cuantizado en formato `.basalt` v2 (librería `basalt`) del modelo MoE DeepSeek-V4.1-Flash-1214, publicado por el usuario `aesoteric`. El paquete ocupa 407,03 GB (379,08 GiB) en disco y combina expertos enrutados cuantizados a 2,724 bpw de media mediante trellis STQ `pair1`, una tabla Engram en MXFP8 nativo sin pérdida y un tronco denso en Q8_0 con routers en BF16.

El modelo mantiene los pesos base 100 % sin modificar en disco y ofrece la opción de aplicar en tiempo de ejecución una edición de abliteración mediante `--proj-edit` del motor `aesoteric-labs/basalt`, lo que permite alternar entre comportamiento estándar y sin censura con un solo flag. Incorpora además capacidades de visión (`image-text-to-text`), tool calling en paralelo, decodificación especulativa DSpark y una ventana de contexto de 1 048 576 tokens (1M) según la documentación del autor.

Es relevante porque permite servir localmente un modelo de esta escala en GPU NVIDIA Ampere, Hopper y Blackwell con un formato de cuantización mixta de precisión extremadamente baja, evitando el ruido de doble cuantización y manteniendo los componentes críticos (Engram, routers, normas, proyector de visión) en precisiones altas o sin pérdida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con tabla Engram y decodificación especulativa DSpark; proyector de visión |
| Parámetros totales | No disponible (el paquete contiene 40 × 384 = 15.360 expertos enrutados) |
| Parámetros activos | No disponible |
| Longitud de contexto | 1 048 576 tokens (1M), según la documentación del autor |
| Tipos de cuantización | STQ `pair1` trellis dinámico a 2,724 bpw de media (10.869 expertos a 2,5 bpw, 2.098 a 3,0 bpw y 2.393 a 3,5 bpw); MXFP8 nativo sin pérdida para Engram; Q8_0 para tronco denso y drafter DSpark; BF16 para routers y proyector de visión; F32 para normas y gates |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.basalt` v2 (paquete único de 407.031.028.871 bytes); edición opcional en `.npz` (abliteration-edit.npz, 41.780 bytes) |

## Arquitectura y entrenamiento

El paquete deriva del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` y se ha construido encadenando las revisiones `beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw` y `mixture88/DeepSeek-V4.1-Flash-1214-STQ-2.5-Basalt`. La composición del pack separa los componentes por representación: los 15.360 expertos enrutados se repesaron con `stq_pack.py` de `aesoteric-labs/basalt` tras una calibración sobre 906.240 tokens del corpus `6pCorpus-1m` con hessianos por capa (biyección de router con `min_cos=0.999990` y `max_bias=0.00e+00`); la tabla Engram (188,83 GiB) se almacena en MXFP8 nativo (`F8_E4M3_RAW`) y se transmite desde NVMe con `--ple-io direct`; el tronco denso, routers, normas, drafter DSpark, proyector de visión y tokenizador se mantienen bit a bit idénticos a la revisión `mixture88`.

La innovación diferencial es la edición de proyección en tiempo de ejecución: el archivo `abliteration-edit.npz` (edit de subespacio de rechazo de rango 2 procedente de `Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated`) se aplica en FP32 exacta en tiempo de carga mediante `--proj-edit`, sin mutar el paquete en disco y sin introducir ruido de doble cuantización. También admite ediciones en `.safetensors` como `edit.safetensors` de `OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored`. No se dispone de información sobre la composición del dataset de preentrenamiento, número total de tokens ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en un modelo de tipo MoE de gran escala con contexto de hasta 1 048 576 tokens.
- Comprensión de imágenes: pipeline `image-text-to-text` con proyector de visión en BF16 (0,91 GiB).
- Tool calling en paralelo, con plantilla de chat dedicada incluida en el pack.
- Soporte para agentes y razonamiento multi-paso mediante la plantilla de tool calling en paralelo.
- Decodificación especulativa DSpark integrada (drafter de 7,43 GiB en Q8_0) para acelerar la inferencia.
- Modo sin censura opcional por abliteración aplicada en tiempo de ejecución (no altera los pesos en disco; se activa o desactiva con `--proj-edit`).
- Compatible con las familias de GPU NVIDIA Ampere (`sm_86`), Hopper (`sm_90a`) y Blackwell (`sm_100a`, `sm_120`, `sm_121`).
- API gestionada alternativa (`DeepSeek-V4.1-Flash-1214-aeso`) en `aesoteric.ai`, compatible con OpenAI y Anthropic SDK.

## Casos de uso

- Análisis de documentos extensos: con 1M tokens de contexto se pueden procesar manuales técnicos, contratos o bases de código completos en una sola pasada sin fragmentación mediante RAG.
- Atención al cliente con historial largo: conversaciones multi-turno en las que se retiene el contexto completo de la interacción y se combinan con tool calling para consultar sistemas internos.
- Agentes de automatización: el modelo encadena llamadas a herramientas en paralelo (búsqueda, ejecución de código, APIs) dentro de flujos de varios pasos, adecuado para orquestadores tipo Claude Code o Codex.
- Asistencia sobre imágenes y texto combinados: diagnóstico de capturas de pantalla, interpretación de diagramas o extracción estructurada de datos a partir de documentación visual, gracias al proyector de visión en BF16.
- Despliegue local en clúster con GPUs Hopper/Blackwell: entornos con requisitos de privacidad o sin conectividad externa que necesiten servir el modelo dentro de la propia infraestructura con `aesoteric-labs/basalt`.
- Experimentación en investigación con ediciones de comportamiento: el mecanismo `--proj-edit` permite evaluar el efecto de ediciones de subespacio (abliteración, ediciones de estilo) sin reconstruir el pack cuantizado, útil para estudios de alineamiento o seguridad.
- Evaluación de cuantizaciones de precisión ultra baja: el formato STQ `pair1` a 2,724 bpw sirve como referencia reproducible para medir la degradación de calidad frente a precisiones superiores.
- Generación de código asistida por herramientas: pipelines de CI/CD que invocan el modelo con tool calling para revisar diffs, ejecutar pruebas o proponer parches dentro de un agente controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el pack pesa 379,08 GiB (407,03 GB); con la tabla Engram (188,83 GiB) transmitida desde NVMe mediante `--ple-io direct`, el resto de componentes (expertos enrutados 173,02 GiB, tronco denso 8,86 GiB, DSpark 7,43 GiB, proyector de visión 0,91 GiB) suman aproximadamente 190 GiB residentes, por lo que se requiere un clúster multi-GPU con memoria agregada en ese rango.
- GPU recomendadas: NVIDIA Ampere (`sm_86`), Hopper (`sm_90a`) y Blackwell (`sm_100a`, `sm_120`, `sm_121`). No cabe en GPUs de consumo individuales como RTX 4090 (24 GB) por la escala del modelo.
- Almacenamiento: al menos 407 GB libres para el paquete `.basalt`, más espacio para el archivo `abliteration-edit.npz` (41.780 bytes). Se recomienda NVMe para la lectura directa de la tabla Engram.
- Opciones de despliegue: motor `aesoteric-labs/basalt` (commit `6b11f3d` o superior) con `--proj-edit` opcional y `--ple-io direct`. Alternativa gestionada vía API en `aesoteric.ai` (endpoints compatibles con OpenAI y Anthropic).
- Latencia y throughput estimados: no disponibles. La documentación menciona decodificación especulativa DSpark y contexto de 1M, pero no publica cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Formato / cuantización | Tamaño en disco | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `aesoteric/DeepSeek-V4.1-Flash-1214-Basalt-STQ` (este) | `.basalt` v2, STQ `pair1` 2,724 bpw + MXFP8 Engram; edición abliteración opcional en runtime | 407,03 GB (379,08 GiB) | 1 048 576 tokens | MIT | Hugging Face + API gestionada |
| `beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw` | STQ 2,7 bpw (base de este pack) | No disponible | No disponible | No disponible | Hugging Face |
| `mixture88/DeepSeek-V4.1-Flash-1214-STQ-2.5-Basalt` | `.basalt`, STQ 2,5 bpw (fuente del tronco, Engram y drafter) | No disponible | No disponible | No disponible | Hugging Face |
| `Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated` | Edición de abliteración (origen de `abliteration-edit.npz`) | No disponible | No disponible | MIT | Hugging Face |
| `OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored` | Edición en `.safetensors` compatible con `--proj-edit` | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,724 bpw de media es extremadamente agresiva para los expertos enrutados; aunque el autor reporta calibración con 906.240 tokens y fidelidad del router (`min_cos=0.999990`), no se han publicado benchmarks que cuantifiquen la pérdida de calidad frente al modelo base.
- La opción `--proj-edit` con el archivo de abliteración elimina mecanismos de rechazo del modelo; en entornos de producción esto implica ausencia de salvaguardas de contenido, con el riesgo legal y reputacional que conlleva. Es responsabilidad del operador decidir si lo activa.
- Riesgo de alucinación no evaluado en la información disponible; se recomienda validación en tareas sensibles antes de desplegar.
- No se han publicado idiomas soportados; aunque el modelo base es de DeepSeek, la cobertura multilingüe no está verificada en esta ficha.
- El tamaño del pack (407 GB) y la necesidad de infraestructura multi-GPU limitan su despliegue a clústeres con hardware Hopper o Blackwell; no es viable en equipos de consumo.
- La versión del motor `aesoteric-labs/basalt` debe ser el commit `6b11f3d` o posterior; versiones anteriores pueden no soportar `--proj-edit` o el formato `.basalt` v2.
- La licencia MIT del pack cubre el empaquetado, pero conviene verificar la licencia del modelo base y de los componentes derivados antes de uso comercial.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/aesoteric/DeepSeek-V4.1-Flash-1214-Basalt-STQ
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Fuente STQ 2,7 bpw: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw
- Fuente Basalt 2,5 bpw: https://huggingface.co/mixture88/DeepSeek-V4.1-Flash-1214-STQ-2.5-Basalt
- Origen de la edición de abliteración: https://huggingface.co/Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated
- Edición alternativa en safetensors: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Motor de inferencia `basalt`: https://github.com/aesoteric-labs/basalt
- Pull request de `--proj-edit`: https://github.com/aesoteric-labs/basalt/pull/12
- API gestionada: https://aesoteric.ai
- Claves API: https://app.aesoteric.ai/keys
- Documentación de la API: https://docs.aesoteric.ai
