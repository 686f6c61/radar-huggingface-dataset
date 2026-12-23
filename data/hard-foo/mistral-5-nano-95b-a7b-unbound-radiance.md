# hard-foo/Mistral-5-Nano-95B-A7B-Unbound-radiance

## Resumen

`hard-foo/Mistral-5-Nano-95B-A7B-Unbound-radiance` es una conversión de formato del modelo `nokeepai/Mistral-5-Nano-95B-A7B-Unbound`, un ajuste fino sin censura de `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Se trata de un modelo de mezcla de expertos (MoE) de 95.000 millones de parámetros totales con unos 7.000 millones activos por token, 512 expertos enrutados, una torre de visión Pixtral y un borrador MTP (multi-token prediction) integrado para decodificación especulativa.

El repositorio no contiene pesos en safetensors, GGUF ni formatos compatibles con vLLM: distribuye dos contenedores `.rad` propietarios que solo funcionan con el motor de inferencia **radiance** (arquitectura `mistrallarge5`), orientado a GPUs AMD RDNA4 (gfx1201) con expertos en streaming desde memoria host fijada. El modelo base está disponible bajo la licencia `mistral-5-ecosystem-open-weight-license`.

Es relevante ahora porque muestra una ruta de despliegue de un MoE de 95B en una única GPU de consumo profesional de 32 GB mediante cuantización IQ8R del tronco y streaming de expertos, algo poco habitual en el ecosistema CUDA-centric. No obstante, no hay mediciones publicadas de calidad para estos archivos concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts con atención lineal dispersa, torre de visión Pixtral y borrador MTP (arquitectura `mistrallarge5` en radiance) |
| Parametros totales | 95B (aprox.) |
| Parametros activos | Aprox. 7B por token (MoE, 512 expertos enrutados, 28 capas MoE en el tronco + 1 capa MTP) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP4 en expertos (copiados sin cambios del release), BF16 en routers, normas, embedding y torre de visión; variante IQ8R int8 en 152 capas lineales del tronco y en la cabeza LM (escala BF16 por 128 entradas, rotación Hadamard, sin calibración) |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiquetada como `other`) |
| Formato de pesos | Contenedores `.rad` propietarios de radiance (no safetensors, no GGUF, no vLLM) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con atención lineal dispersa y un indexador de atención, más una torre de visión Pixtral de 30 capas. Incluye 28 capas MoE en el tronco y una capa MTP adicional, cada una con 512 expertos enrutados. Los expertos se almacenan en MXFP4 tal como se publicaron en el release original; el resto de componentes (routers, normas, embedding, torre de visión) permanecen en BF16. El tokenizador es Mistral Tekken v15 con 262.144 tokens.

Esta conversión no reentrena nada: es un cambio de formato. La variante `native` es sin pérdida (BF16 en el tronco y cabeza LM, expertos MXFP4 intactos). La variante `iq8r-head` cuantiza a int8 152 capas lineales grandes del tronco (proyecciones de entrada/salida de atención lineal, QKV y salida de atención dispersa, proyección de query del indexador, FFN densas, proyección latente de entrada y proyección up del experto compartido) y el tronco del borrador MTP, con códigos en -127..127, escala BF16 por cada 128 entradas, rotación Hadamard previa y búsqueda de escala sin datos de calibración. La cabeza LM es int8 con escala BF16 por 128 entradas sin rotar, compartida con la cabeza MTP. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`low`, `high`, `max`; por defecto `high`; no existe nivel "off").
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante la torre de visión Pixtral.
- Decodificación especulativa nativa con el borrador MTP (2 tokens especulativos en la configuración de ejemplo; las posiciones posteriores del borrador aceptan por debajo de 0,3).
- Soporte de plantilla de chat compatible con OpenAI `/v1/chat/completions`, con etiquetas `[SYSTEM_PROMPT]`, `[AVAILABLE_TOOLS]`, `[MODEL_SETTINGS]`, `[INST]` y `[THINK]` (etiquetas think).
- Capacidades multilingües declaradas (inglés y multilingüe).
- Contexto de hasta 1.048.576 tokens.
- El modelo base es un ajuste fino sin censura que responde a peticiones dañinas, peligrosas o ilegales que el modelo original rechaza.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 1.048.576 tokens, manteniendo el historial completo sin truncar.
- Procesamiento de documentos extensos con imágenes: al combinar la torre de visión Pixtral con el contexto de 1M tokens, permite analizar informes, facturas o contratos escaneados junto con su texto asociado en una sola pasada.
- Generación de código en pipelines internos: el soporte de plantilla con `[AVAILABLE_TOOLS]` y modo de razonamiento configurable permite integrarlo en flujos de asistencia a desarrolladores, siempre con una capa de moderación propia.
- Investigación en seguridad y alineamiento: al ser un modelo sin guardarraíles, resulta útil para estudiar comportamiento de modelos sin censura, jailbreaks y eficacia de filtros externos en entornos aislados.
- Despliegue en hardware AMD: es uno de los pocos MoE de 95B con una ruta de ejecución documentada para una Radeon AI PRO R9700 de 32 GB mediante streaming de expertos desde memoria host fijada.
- Evaluación de cuantización: la pareja `native` / `iq8r-head` permite comparar el efecto de la cuantización int8 del tronco en un MoE grande, aunque el autor advierte que esa comparación aún no se ha medido.
- Asistentes con razonamiento de esfuerzo variable: el mapeo `reasoning-effort-map: medium=high,xhigh=max` permite traducir los niveles de la API de OpenAI a los niveles del modelo en aplicaciones que ya usan esa interfaz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se han medido perplejidad, divergencia KL, puntuaciones de benchmarks ni velocidad de decodificación y prefill para estos archivos, y que las cifras del modelo base son del autor de ese modelo y no se repiten aquí.

## Requisitos de hardware

- VRAM: el archivo `native` ocupa 58,80 GiB y el `iq8r-head` unos 59,5 GB. Los expertos solos suman aproximadamente 46 GiB, por lo que no caben en una tarjeta de 32 GB.
- GPU objetivo: una AMD Radeon AI PRO R9700 de 32 GB (gfx1201, RDNA4) con expertos en streaming desde un pool de memoria host fijada.
- Memoria host: se necesitan unos 36 GiB de memoria fijada más margen; el pool debe configurarse explícitamente (`host-pool-mib: 36864`, rango 32-40 GiB), ya que en modo automático queda demasiado pequeño.
- Interconexión: se recomienda PCIe x8 Gen5 o superior para el streaming de expertos.
- Alternativa sin streaming: dos tarjetas con `tp: 2`.
- Torre de visión: unos 3 GiB; puede moverse a RAM con `vision-tower-placement: ram`.
- Despliegue: exclusivamente mediante el motor radiance (`radiance --config mistral.yaml`). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Configuración de ejemplo: `max-num-seqs: 2`, `max-model-len: 262144`, `max-num-batched-tokens: 8192`, `prefill-span: 4`, `num-speculative-tokens: 2`.
- Latencia y throughput: no disponibles; no se han medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| `hard-foo/Mistral-5-Nano-95B-A7B-Unbound-radiance` | 95B totales / ~7B activos | 1.048.576 | `.rad` (solo radiance) | `mistral-5-ecosystem-open-weight-license` | Conversión sin cambios de pesos; calidad de `iq8r-head` sin medir |
| `nokeepai/Mistral-5-Nano-95B-A7B-Unbound` | 95B totales / ~7B activos | 1.048.576 (según el release) | Safetensors (checkpoint base) | `mistral-5-ecosystem-open-weight-license` | Modelo base sin censura; benchmarks propios del autor, no repetidos aquí |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 95B totales / ~7B activos | no disponible | Safetensors | licencia del ecosistema Mistral 5 | Modelo original con guardarraíles; rechaza peticiones dañinas |

No se dispone de comparaciones de rendimiento numéricas entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo base sigue instrucciones dañinas: según su model card, responde a peticiones peligrosas o ilegales que el modelo original rechaza y no tiene guardarraíles. No debe exponerse a usuarios finales sin una capa de moderación propia.
- La variante `iq8r-head` no ha sido evaluada frente a `native`: no hay perplejidad, divergencia KL ni benchmarks. Su calidad debe considerarse no verificada.
- La documentación de radiance sobre esta arquitectura indica que la paridad completa con una referencia de PyTorch seguía en progreso.
- Los archivos solo se ejecutan en radiance; no hay soporte para vLLM, llama.cpp, Ollama, TGI ni GGUF. Esto limita la portabilidad y el ecosistema de herramientas disponible.
- La caché KV permanece en BF16: la caché de atención dispersa ignora `kv-cache-dtype` por el momento, lo que aumenta el consumo de memoria con contextos largos.
- El modelo no tiene nivel de razonamiento "off"; los valores admitidos son `low`, `high` y `max`.
- Los valores de muestreo incluidos son los recomendados por Mistral para el modelo original; la recomendación del modelo Unbound no se consultó.
- Riesgo de alucinación y sesgos: no hay información específica publicada en la documentación proporcionada.
- Restricciones de licencia: `mistral-5-ecosystem-open-weight-license` (etiquetada como `other`); deben revisarse los términos del archivo `LICENSE.md` antes de cualquier uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no existe validación comunitaria de estos archivos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hard-foo/Mistral-5-Nano-95B-A7B-Unbound-radiance
- Modelo base (Unbound): https://huggingface.co/nokeepai/Mistral-5-Nano-95B-A7B-Unbound
- Modelo original (NemoChonk): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
