# ggml-org-dev/tiny-clef-omni-for-testing

## Resumen

tiny-clef-omni-for-testing es una copia modificada y deliberadamente "danada" de Cloudflare/clef-omni, publicada por ggml-org-dev con el unico proposito de servir como modelo de pruebas en integracion continua (CI) para el soporte de la arquitectura clef-omni en llama.cpp. No es un modelo usable: sus salidas son gibberish por diseno, y la propia model card advierte explicitamente de que no debe emplearse para ningun otro fin. Su interes es, por tanto, instrumental: permite ejercitar las mismas rutas de codigo que el modelo real (tipo de decision `clef-omni`, thinker Qwen3-Omni MoE, cabeza de decision conjunta con capas de routing y joint, entrada de imagen con deepstack merger y entrada de audio) con un coste computacional minimo.

El modelo conserva la arquitectura, el tokenizer, la plantilla de chat y el diseno de la cabeza de decision conjunta del original, pero con dimensiones drasticamente reducidas: 11.792.656 parametros totales segun los safetensors, frente a los miles de millones del clef-omni completo. Se ha obtenido recortando (slicing) los pesos del modelo base mediante el script `slice_clef_omni.py`, derivado a su vez del usado para tiny-clef-for-testing.

Es relevante ahora unicamente en el contexto del desarrollo de llama.cpp y de herramientas que necesiten validar el pipeline de inferencia multimodal (texto, vision y audio de entrada) sin descargar ni ejecutar el modelo completo. No aporta capacidades de generacion utiles ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (thinker Qwen3-Omni MoE + encoder de vision + encoder de audio + cabeza de decision conjunta) |
| Parametros totales | 11.792.656 |
| Parametros activos | no disponible (top-k 2 sobre 4 expertos por capa MoE, calculo exacto no publicado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (existe version GGUF publicada por el mismo autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal) y GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo replica la topologia de clef-omni: un modelo de texto tipo Qwen3-Omni MoE (denominado thinker) con capas MoE, un encoder de vision con deepstack mergers, un encoder de audio y una cabeza de decision conjunta (`joint_head.safetensors`) con capas de routing y joint. En esta copia de pruebas el thinker conserva 2 de las 48 capas MoE, con hidden size reducido de 2048 a 32, 2 cabezas de atencion (frente a 32), 1 cabeza KV (frente a 4, manteniendo la dimension de cabeza para las secciones de M-RoPE), 4 expertos (frente a 128), top-k 2 (frente a 8) y FFN de experto de 64 (frente a 768). El encoder de vision mantiene 2 de 27 bloques (0 y 8), con hidden size 144, 2 cabezas, FFN 288, salida 32 y 1 de 3 deepstack mergers. El encoder de audio conserva 2 de 32 capas, hidden size 128, 2 cabezas, FFN 256, canales de convolucion 32 y salida 32. La cabeza conjunta mantiene las 2 capas de routing y las 4 capas joint, con anchura 32, 2 cabezas, FFN 64 y hidden de entrada 32. Se han eliminado el talker y el code2wav (`enable_audio_output` es false), y no se incluye el codigo Python original (`joint_schema_model.py`).

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO: el modelo no se ha entrenado, sino recortado a partir de los pesos de Cloudflare/clef-omni. La innovacion tecnica relevante no esta en el modelo en si, sino en su funcion como fixture de pruebas: al conservar tokenizer, plantilla de chat y layout de la cabeza de decision, ejercita exactamente los mismos caminos de codigo que el modelo real en llama.cpp.

## Capacidades

- No genera texto util: sus salidas son gibberish por diseno, segun advierte el autor.
- Conserva las rutas de inferencia de texto del thinker Qwen3-Omni MoE, incluyendo atencion con M-RoPE.
- Soporta entrada de imagen a traves del encoder de vision con deepstack merger.
- Soporta entrada de audio a traves del encoder de audio.
- Incluye la cabeza de decision conjunta con routing y capas joint, lo que permite probar el tipo de decision `clef-omni` en llama.cpp.
- No dispone de salida de audio (talker y code2wav eliminados).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues mas alla de lo que herede estructuralmente del modelo base.

## Casos de uso

- Pruebas de integracion en llama.cpp: ejecutar el pipeline completo del tipo de decision `clef-omni` en CI sin necesidad de descargar el modelo completo, verificando que la carga de pesos, el tokenizer y la plantilla de chat funcionan.
- Validacion del encoder de vision: comprobar que el preprocesado de imagenes, el deepstack merger y la fusion de embeddings visuales con el texto producen formas y tipos correctos en cada version del runtime.
- Validacion del encoder de audio: verificar la ruta de entrada de audio (convoluciones, proyeccion y salida de 32 dimensiones) en pruebas automatizadas de regresion.
- Pruebas de la cabeza de decision conjunta: ejercitar las capas de routing y joint y el esquema de decision sin el coste de un modelo grande, detectando roturas en el layout de tensores.
- Desarrollo de conversores a GGUF: usar el modelo como caso de prueba para el script de conversion y para validar la equivalencia entre safetensors y GGUF.
- Pruebas de humo en entornos con recursos limitados: al tener unos 11,8 millones de parametros, cabe en cualquier maquina de CI, incluidas instancias sin GPU, y permite ejecutar tests end-to-end en segundos.
- Verificacion de compatibilidad de tokenizer y chat template: comparar que el tokenizer y la plantilla se comportan igual que en el modelo original antes de desplegar cambios en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la salida del modelo es gibberish, por lo que cualquier metrica de calidad carece de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (11,8 millones de parametros, aproximadamente 47 MB de pesos) y del orden de decenas de MB en cuantizaciones de 4 u 8 bits; el repo principal ocupa 0.0 GB.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente, e incluso CPU sola.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: llama.cpp (soporte nativo del tipo `clef-omni`), y la version GGUF publicada en ggml-org-dev/tiny-clef-omni-for-testing-GGUF. No se documenta soporte en vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles; al tratarse de un modelo de pruebas, no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-clef-omni-for-testing | 11,8 M | no disponible | Pruebas de CI de la arquitectura clef-omni | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Cloudflare/clef-omni | no disponible en la informacion | no disponible | Modelo multimodal real del que deriva | Apache 2.0 | Hugging Face |
| ggml-org-dev/tiny-clef-for-testing | no disponible en la informacion | no disponible | Pruebas de CI de la variante sin audio | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo no apto para uso real: el autor advierte que es una copia modificada y danada, y que su salida es gibberish.
- No debe usarse en produccion, investigacion ni evaluacion de calidad; solo para probar software.
- Al estar recortado, no reproduce el comportamiento numerico del modelo original: solo la estructura y los caminos de codigo.
- Sin salida de audio: el talker y el code2wav han sido eliminados.
- No incluye el codigo Python del repositorio original (`joint_schema_model.py`), por lo que ciertas rutas de referencia no estan disponibles.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma mas alla de la ausencia de capacidades reales de generacion.
- Licencia Apache 2.0 heredada del modelo base, que permite uso comercial del codigo y los pesos, aunque el uso comercial de este fixture carece de sentido practico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ggml-org-dev/tiny-clef-omni-for-testing
- Version GGUF: https://huggingface.co/ggml-org-dev/tiny-clef-omni-for-testing-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clef-omni
- Modelo de pruebas precedente: https://huggingface.co/ggml-org-dev/tiny-clef-for-testing
- Script de recorte: slice_clef_omni.py (incluido en el repositorio del modelo)
