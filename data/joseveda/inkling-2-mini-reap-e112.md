# joseveda/Inkling-2-Mini-REAP-E112

## Resumen

Inkling-2-Mini-REAP-E112 es una variante podada por expertos del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario joseveda. Se trata de un transformer de tipo mezcla de expertos (MoE) con capacidades de imagen-a-texto, del que se han eliminado 16 de los 128 expertos enrutados de cada capa MoE (se conservan 112, manteniendo 8 activos por token). La selección de expertos se realizó mediante saliencia REAP (Lasby et al. 2025) sin reentrenamiento ni recuantización: los códigos y escalas NVFP4/MXFP8 de cada experto conservado son copias bit-exactas del original, y solo se recortan las filas y sesgos del router.

El modelo resuelve un problema práctico de despliegue: el checkpoint completo apenas cabe en un Mac de 24 GB, dejando margen para solo 25-30k tokens de contexto. Con la poda del 12,5 % de los expertos, el mismo equipo planifica 94k tokens de contexto y ejecuta prompts de 50k tokens, manteniendo una concordancia top-1 del 92-95 % con el modelo sin podar. El checkpoint resultante ocupa 17,6 GB en el formato oficial (frente a 19,5 GB del original) y 14,27 GB en el pack MTPLX para Apple Silicon.

Es relevante ahora porque demuestra una vía de compresión post-entrenamiento que preserva la fidelidad de pesos y permite ejecutar modelos MoE multimodales de 23.330 millones de parámetros en hardware de consumo, con licencia Apache 2.0 y compatibilidad con el ecosistema estándar (transformers, vLLM, SGLang) además de runtimes específicos para Apple Silicon (MTPLX, oMLX).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con torre de visión y cabecera MTP DSpark; arquitectura `inkling2_loop` |
| Parametros totales | 23.330.113.064 |
| Parametros activos | 8 expertos enrutados por token (de 112 conservados; originalmente 128) |
| Longitud de contexto | 94.208 tokens planificados (50k+ ejecutables en Mac de 24 GB) |
| Tipos de cuantizacion | NVFP4 y MXFP8 (pesos originales bit-exactos); 8-bit (tag modelopt); oQ4e para oMLX |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato oficial transformers/vLLM/SGLang); pack MTPLX para Apple Silicon |

## Arquitectura y entrenamiento

El modelo es un transformer MoE multimodal derivado de thinkingmachines/Inkling-2-Mini, con 128 expertos enrutados por capa en el original, de los que se activan 8 por token. Incluye una torre de visión para entrada de imagen, una cabecera de borrador MTP (multi-token prediction) denominada DSpark y un tokenizador y plantilla de chat sin modificar respecto al modelo base. La variante E112 conserva 112 expertos por capa, seleccionados mediante saliencia REAP según el orden almacenado en `expert_order.json`.

No hubo reentrenamiento ni recuantización: los códigos y escalas NVFP4/MXFP8 de cada experto conservado son copias bit-exactas del checkpoint original, y solo se recortan las filas y sesgos del router para reflejar el nuevo recuento (`text_config.n_routed_experts` pasa de 128 a 112). El checkpoint mantiene la arquitectura y el layout de ficheros originales, por lo que se carga con el mismo código que el modelo base. La innovación técnica principal es la poda de expertos post-entrenamiento con preservación de fidelidad numérica, que permite reducir tamaño y ampliar contexto efectivo sin degradar significativamente la distribución de salida (KL de 0,032 en código y 0,022 en prosa frente al modelo sin podar).

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (hasta 94k tokens planificados).
- Comprensión de imágenes y respuesta en texto (pipeline image-text-to-text).
- Razonamiento con modo de pensamiento activado por defecto, desactivable mediante `enable_thinking: false` en la plantilla de chat.
- Predicción multi-token (MTP) mediante cabecera DSpark, que acelera la decodificación con borradores especulativos.
- Capacidades multilingües: no disponible (los idiomas no están declarados en la información proporcionada).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada, aunque el contexto largo y el modo thinking lo hacen viable.
- Compatibilidad con APIs OpenAI-compatible a través de MTPLX y oMLX.

## Casos de uso

- Asistente de código en Mac de 24 GB: con 50k+ tokens de contexto ejecutables y concordancia top-1 del 91,8 % en código, permite cargar repositorios medianos completos en el prompt y mantener conversaciones de refactorización sin salir del equipo local.
- Análisis de documentos largos con imágenes: la combinación de torre de visión y contexto de 94k tokens permite procesar informes escaneados, capturas o diagramas junto con texto extenso en una sola pasada.
- Agente local con API OpenAI-compatible: el servidor MTPLX expone `http://127.0.0.1:8000/v1`, lo que permite integrar el modelo en clientes como Cline o pi configurando la ventana de contexto en 94.208 tokens o menos.
- Procesamiento de imágenes en pipelines de accesibilidad: descripción automática de figuras, gráficos y capturas para generar texto alternativo, aprovechando la entrada image-text-to-text.
- Chat multi-turno con memoria extendida: atención al cliente o asistencia técnica donde el historial completo de la conversación (hasta 50k tokens reales) cabe en contexto sin truncamiento.
- Evaluación comparativa de poda de expertos: el checkpoint sirve como referencia reproducible para estudiar el impacto de REAP en calidad (KL 0,032/0,022) y en huella de memoria, junto con las variantes E96 y configuraciones personalizadas con `truncate_official.py`.
- Despliegue en clúster con vLLM/SGLang: en GPUs A100 80 GB el modelo oficial se descomprime a BF16 (~49 GB) y el podado requiere aproximadamente el 90 % de esa memoria, habilitando inferencia en una sola GPU.

## Benchmarks y rendimiento

Los datos disponibles son métricas de fidelidad y de despliegue en MacBook Air M4 de 24 GB, no benchmarks estándar (MMLU, HumanEval, GSM8K).

| Metrica | Sin podar (MTPLX Bare Speed) | E112 (este) | E96 |
|---|---|---|---|
| Tamano del checkpoint (formato oficial) | 19,5 GB | 17,6 GB | 15,6 GB |
| Pesos del pack MTPLX | 16,0 GB | 14,27 GB | 12,55 GB |
| Contexto ejecutable en 24 GB | ~25-30k | 50k+ (94k planificados) | 50k+ (135k planificados) |
| KL frente a sin podar (codigo / prosa) | 0 | 0,032 / 0,022 | 0,092 / 0,058 |
| Concordancia top-1 (codigo / prosa) | 100 % | 91,8 % / 95,2 % | 86,9 % / 92,3 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en Mac de 24 GB el pack MTPLX ocupa 14,27 GB de pesos y se sirve con `--memory-limit 19.5G`; el checkpoint oficial en BF16 tras descomprimir NVFP4 ronda los 44 GB (90 % de los ~49 GB del modelo completo en A100 80 GB).
- GPU recomendadas: A100 80 GB para el checkpoint oficial en transformers (probado con transformers 5.24); vLLM y SGLang no han sido probados con el recuento podado de 112 expertos.
- Consumer GPU: encaja en MacBook Air M4 de 24 GB mediante MTPLX u oMLX; los Mac de 16 GB no lo soportan; los de 32 GB o más pueden ejecutar el modelo sin podar.
- Opciones de despliegue: MTPLX 2.13.2 (Apple Silicon, servidor OpenAI-compatible), oMLX 0.8.4 (prefill más rápido, requiere `--memory-guard-gb 18.5`), transformers, vLLM y SGLang (estos dos últimos sin probar).
- Ajustes obligatorios en Mac: `sudo sysctl iogpu.wired_limit_mb=20480` para asignar 20 GB de GPU, `MTPLX_SYSTEM_MEMORY_ABORT_FLOOR_BYTES=402653184` para reducir el margen de seguridad, `--depth 1` para un token borrador DSpark por paso (la configuración más rápida en M4) y cierre de otros servidores de modelos.
- Latencia y throughput: no disponible en la información proporcionada más allá de la configuración recomendada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Expertos activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-REAP-E112 (este) | 23,33 B | 8 de 112 | 94.208 planificados | Apache 2.0 | Hugging Face (28 descargas) |
| Inkling-2-Mini (base) | no disponible | 8 de 128 | ~25-30k en 24 GB | Apache 2.0 | Hugging Face (thinkingmachines) |
| Inkling-2-Mini-REAP-E96 | no disponible | 8 de 96 | 135k planificados | Apache 2.0 | Hugging Face (joseveda) |

No se dispone de datos de benchmarks estandar para comparar rendimiento con alternativas de la misma categoría; la comparación se limita a tamaño, contexto efectivo y licencia.

## Limitaciones y advertencias

- La poda introduce divergencia respecto al modelo original: KL de 0,032 en código y 0,022 en prosa, con concordancia top-1 del 91,8 % y 95,2 % respectivamente. No es equivalente bit a bit al modelo sin podar.
- vLLM y SGLang no han sido probados con 112 expertos; si sus kernels fused-MoE asumen 128 expertos, pueden fallar y requieren discusión con el autor.
- En Mac, MTPLX `forge` rechaza pesos modificados por verificación SHA-256; es necesario usar `forge_pack.py`, que elimina solo esa comprobación manteniendo el resto de validaciones estructurales.
- El modelo no cabe en Mac de 16 GB; en 24 GB requiere ajustes de memoria del sistema y cerrar otros servidores de modelos.
- El modo thinking está activado por defecto, lo que incrementa latencia y consumo de tokens en llamadas rápidas si no se desactiva.
- La ventana de contexto del cliente debe fijarse en 94.208 tokens o menos; de lo contrario el servidor rechaza prompts largos.
- Los idiomas soportados no están declarados, por lo que no se puede garantizar cobertura multilingüe.
- No hay información sobre sesgos, riesgo de alucinación específico ni evaluación de seguridad del checkpoint podado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento originales no se detallan en la información disponible.
- El repositorio tiene 28 descargas y 0 likes, lo que indica validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joseveda/Inkling-2-Mini-REAP-E112
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pack MTPLX para Apple Silicon: https://huggingface.co/joseveda/Inkling-2-Mini-REAP-E112-MTPLX
- Variante de contexto largo E96: https://huggingface.co/joseveda/Inkling-2-Mini-REAP-E96
- Repositorio MTPLX: https://github.com/youssofal/mtplx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Referencia REAP (Lasby et al. 2025): no disponible como enlace en la información proporcionada
- Quantización oMLX de referencia: https://huggingface.co/mlx-community/Inkling-2-Mini-oQ4e-mtp
