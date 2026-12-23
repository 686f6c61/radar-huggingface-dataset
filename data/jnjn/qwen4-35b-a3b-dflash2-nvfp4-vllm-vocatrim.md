# jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim

## Resumen

DFlash2DraftModelVocaTrimJ es un modelo borrador (*draft*) de decodificación especulativa para el modelo objetivo Qwen4-35B-A3B. Lo publica el usuario jnjn como adaptación local del checkpoint original de RadixArk, orientada a servir con vLLM sobre NVIDIA DGX Spark (GB10, SM121a) en lugar de SGLang. Propone tokens en paralelo que el modelo objetivo verifica, reduciendo la latencia de generación sin alterar la distribución de salida.

La arquitectura consta de 5 capas causales GQA con 395.158.784 parámetros, cuantizadas en NVFP4 (W4A16, group_size 16) mediante TensorRT ModelOpt, y un vocabulario recortado a 98.304 entradas de las 248.320 del modelo objetivo, con un tensor `d2t` que remapea los ids. La versión actual (v0.4, 11 de diciembre de 2026) re-cuantiza el `lm_head` a NVFP4 W4A16, reduciendo el archivo de borrador de 665 MiB a 575 MiB.

Su relevancia radica en que permite decodificación especulativa con vLLM sobre hardware GB10 sin parchear el paquete vLLM, mediante el plugin `qwen4-dflash-plugin`, y mantiene consistencia byte a byte entre el `lm_head` del borrador y el del modelo objetivo en las 98.304 filas mapeadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModelVocaTrimJ (5 capas causales GQA, borrador de decodificación especulativa) |
| Parametros totales | 395.158.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (FP4 E2M1, group_size 16, escalas de grupo FP8-E4M3 y escala global FP32); lm_head en NVFP4 W4A16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 2,0 GB; archivo de borrador de 575 MiB) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa de tipo DFlash2, compuesto por 5 capas transformer causales con atención GQA. No es un modelo autónomo: depende del modelo objetivo Qwen4-35B-A3B, que aporta embeddings, cabeza de salida, tokenizador y plantilla de chat. El borrador captura estados ocultos intermedios del objetivo en las capas `target_layer_ids` [19, 23, 27, 31, 35] mediante *hyper-connection hidden-state taps* (estados auxiliares Eagle3) y propone múltiples tokens en paralelo para su verificación.

La innovación principal es el recorte de vocabulario: `draft_vocab_size` = 98.304 frente a los 248.320 del objetivo, conservando los tokens BPE base [0, 98028) y el rango especial final [248044, 248320), y descartando el bloque intermedio [98028, 248044). Un tensor `d2t` (int64, longitud 98.304, estrictamente creciente, rango [0, 248319]) remapea los ids del borrador al vocabulario completo. Las capas del borrador están cuantizadas en NVFP4 W4A16 con group_size 16; el `lm_head` se re-cuantizó en v0.4 desde la fuente BF16 a NVFP4 W4A16 y es byte-idéntico al `lm_head` NVFP4 del modelo objetivo en las 98.304 filas mapeadas. No se dispone de datos sobre el entrenamiento del borrador (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de tokens en paralelo para decodificación especulativa verificada por el modelo objetivo.
- Remapeo de vocabulario recortado (`d2t`) para mantener consistencia de logits con el objetivo.
- Integración con vLLM mediante el plugin `qwen4-dflash-plugin`, sin modificar el paquete vLLM.
- Captura de estados ocultos auxiliares (Eagle3) en las capas 19, 23, 27, 31 y 35 del objetivo.
- Compatibilidad con el método `dflash` y la opción `aux_hidden_state` (`hc_mix`) en versiones recientes de vLLM (dev617+).
- No es un modelo de chat ni de generación autónoma: no tiene capacidades propias de razonamiento, código, visión ni tool calling.

## Casos de uso

- Aceleración de inferencia en producción con vLLM: servir Qwen4-35B-A3B con este borrador reduce la latencia por token al proponer varios tokens en paralelo que el objetivo verifica en un solo paso.
- Despliegue en NVIDIA DGX Spark (GB10, SM121a): el borrador está adaptado específicamente a este hardware y a la pila vLLM, permitiendo decodificación especulativa en un equipo de escritorio de gama alta.
- Reducción de huella de memoria en serving: el vocabulario recortado y la cuantización NVFP4 del borrador (575 MiB) liberan memoria frente a un borrador BF16 de vocabulario completo.
- Integración en pipelines existentes de vLLM: el plugin se instala con `pip install -e plugin/` y no requiere parchear `site-packages`, lo que facilita su incorporación a entornos ya desplegados.
- Evaluación de decodificación especulativa: sirve como caso de estudio reproducible para medir tasas de aceptación y aceleración con el método DFlash2 sobre Qwen4-35B-A3B.
- Actualización de versiones de vLLM: el plugin es adaptativo al contenido y sobrevive a actualizaciones (verificado de dev284 a dev617), útil en entornos con actualizaciones frecuentes del motor de serving.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El borrador ocupa 575 MiB en disco (602.897.092 bytes) y requiere además el modelo objetivo Qwen4-35B-A3B en NVFP4, que domina el consumo de VRAM.
- Hardware de referencia: NVIDIA DGX Spark (GB10, SM121a); el checkpoint está construido y verificado para esta plataforma.
- No se dispone de estimaciones de VRAM para inferencia ni de datos de latencia o throughput.
- Opciones de despliegue: vLLM con el plugin `qwen4-dflash-plugin` y `--hf-overrides '{"aux_hidden_state": "hc_mix"}'` en versiones dev617+; el checkpoint original upstream está pensado para SGLang.
- No se indica compatibilidad con llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFlash2DraftModelVocaTrimJ (este) | Borrador especulativo DFlash2 | 395.158.784 | no disponible | no disponible | Hugging Face (jnjn) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Borrador especulativo DFlash2 (BF16, upstream) | no disponible | no disponible | no disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | Modelo objetivo cuantizado NVFP4 | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar rendimiento, contexto o licencia entre estas variantes.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el modelo objetivo Qwen4-35B-A3B no puede generar texto.
- Requiere instalar el plugin `qwen4-dflash-plugin`; sin él vLLM no reconoce la arquitectura `DFlash2DraftModelVocaTrimJ`.
- En vLLM dev617+ es obligatorio pasar `--hf-overrides '{"aux_hidden_state": "hc_mix"}'`, ya que el `config.json` no incluye ese campo y vLLM rechaza el arranque.
- Licencia no disponible: no puede asumirse uso comercial sin verificar los términos del modelo base y del checkpoint upstream.
- Idiomas soportados no disponibles; dependen del modelo objetivo y del tokenizador.
- El recorte de vocabulario descarta 150.016 ids intermedios; cualquier uso que dependa de esos tokens debe pasar por el remapeo `d2t`.
- Checkpoint modificado localmente respecto al upstream BF16; no es equivalente al original y está orientado a vLLM sobre GB10, no a SGLang.
- Riesgo de alucinación y sesgos: no evaluables a partir de la información disponible, al ser un componente de decodificación especulativa.

## Enlaces

- Hugging Face: https://huggingface.co/jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim
- Repositorio con plugin y recetas: https://github.com/sunshinejnjn/qwen4-sm121a-native
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint upstream citado: RadixArk/Qwen4-35B-A3B-Dflash2 (referenciado en la model card)
- Build NVFP4 del objetivo citado: RadixArk/Qwen4-35B-A3B-NVFP4 (referenciado en la model card)
- SGLang: https://github.com/sgl-project/sglang
