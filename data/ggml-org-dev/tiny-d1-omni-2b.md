# ggml-org-dev/tiny-d1-Omni-2B

## Resumen

`tiny-d1-Omni-2B` es una copia modificada, deliberadamente dañada y reducida del modelo multimodal `LiquidAI/d1-Omni-2B` de Liquid AI, publicada por la organización `ggml-org-dev` con el único propósito de probar software. No es un modelo utilizable: sus autores advierten explícitamente de que su salida es incoherente (gibberish) y de que no debe emplearse para ninguna otra finalidad que no sea la validación de código.

La relevancia de esta ficha es, por tanto, instrumental. El modelo conserva la arquitectura, el tokenizer, la plantilla de chat y la calibración del `d1-Omni-2B` original, de modo que ejercita exactamente las mismas rutas de código que el modelo real dentro de llama.cpp: el tipo de decisión `lfm3-d1-omni`, con atención no causal, preguntas empaquetadas y entrada de imagen y audio. Al mismo tiempo, su tamaño reducido (14.767.744 parámetros reales según safetensors, frente a los 2B nominales del modelo base) lo hace apto para integración continua.

El modelo se distribuye en formato safetensors con código personalizado, un repositorio de apenas 0,2 GB, y una versión GGUF publicada por separado. La licencia es la LFM Open License v1.0, heredada del modelo original de Liquid AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención no causal (tipo de decisión `lfm3-d1-omni` en llama.cpp); incluye modelo de texto, encoder de audio, depthformer y encoder de visión |
| Parametros totales | 14.767.744 (según safetensors); el modelo base nominal es de 2B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la información proporcionada; existe versión GGUF publicada aparte |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (repo principal); GGUF en repositorio separado |

Detalles de la arquitectura recortada respecto al original:

| Componente | Cambio aplicado |
|---|---|
| Modelo de texto | 4 de 24 capas (0, 2, 3, 4); hidden 2048 → 64; heads 16 → 2; KV heads 4 → 1; FFN 7680 → 128 |
| Encoder de audio | 3 de 17 capas (0, 2, 3); hidden 768 → 192; heads 8 → 2; KV heads 4 → 1; FFN 1792 → 256; downsampler 256 → 32 |
| Depthformer | 1 de 3 capas; hidden 1024 → 128; heads 32 → 4; KV heads 8 → 1; FFN 2816 → 256 |
| Encoder de visión | 2 de 14 capas (0, 2); hidden 1024 → 128; heads 16 → 2; KV heads 8 → 1; FFN 2560 → 128; proyector 4096 → 128 |

## Arquitectura y entrenamiento

El modelo es una versión recortada (sliced) del `d1-Omni-2B` de Liquid AI, obtenida mediante el script `slice_d1omni.py`, que sigue la skill `slice-model` de llama.cpp. No se ha entrenado ni ajustado: se han eliminado capas y reducido dimensiones de los cuatro componentes del modelo original (texto, audio, depthformer y visión) para conservar únicamente la topología suficiente que permita ejecutar las rutas de código del modelo real.

La arquitectura resultante mantiene las características estructurales del original: atención no causal, soporte de preguntas empaquetadas y entradas multimodales de imagen y audio. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO, ya que el modelo no fue entrenado y la model card no documenta los detalles del modelo base. El código Python del repositorio original no se incluye en esta copia.

## Capacidades

- Ejecución de las mismas rutas de código que el modelo real en llama.cpp (tipo de decisión `lfm3-d1-omni`).
- Procesamiento de entrada de texto con la plantilla de chat del modelo original.
- Procesamiento de entrada de imagen a través del encoder de visión recortado.
- Procesamiento de entrada de audio a través del encoder de audio recortado.
- Atención no causal y manejo de preguntas empaquetadas, tal como implementa el modelo base.
- No genera salida coherente: su salida es gibberish por diseño.
- No debe usarse para tool calling, razonamiento, agentes ni ninguna tarea de producción.

## Casos de uso

- Integración continua de llama.cpp: el modelo permite ejecutar en CI las rutas de código del tipo `lfm3-d1-omni` con un peso de 0,2 GB, validando que la inferencia de texto, imagen y audio no rompe compilaciones ni tests.
- Pruebas de regresión de tokenizer y plantilla de chat: al conservar el tokenizer y la chat template del `d1-Omni-2B`, sirve para verificar que los cambios en el pipeline de preprocesado siguen produciendo las mismas secuencias de tokens.
- Validación de la ruta de atención no causal: permite comprobar en un entorno ligero que la implementación de atención no causal y de preguntas empaquetadas funciona correctamente.
- Pruebas de carga de modelos multimodales: útil para verificar que el cargador de safetensors y GGUF maneja correctamente los cuatro componentes (texto, audio, depthformer, visión) y sus proyectores.
- Verificación de la conversión a GGUF: la existencia de una versión GGUF separada permite probar el pipeline de conversión y cuantización sobre una arquitectura representativa sin manejar pesos de 2B.
- Tests de integración de extremo a extremo en frameworks de serving: sirve para comprobar que un servidor (por ejemplo, basado en llama.cpp) arranca, acepta peticiones multimodales y devuelve respuestas, sin coste de cómputo relevante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El modelo no está pensado para evaluación de calidad, ya que su salida es deliberadamente incoherente.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en el repo safetensors (0,2 GB de pesos); la versión GGUF puede ser aún menor según la cuantización.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en tarjetas de gama baja e incluso puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM, y también en CPU.
- Opciones de despliegue: llama.cpp (soporte nativo del tipo `lfm3-d1-omni`), y la versión GGUF publicada en `ggml-org-dev/tiny-d1-Omni-2B-for-testing-GGUF`.
- Latencia y throughput: no disponibles; al tratarse de un modelo de 14,7M de parámetros, la latencia será muy baja, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Proposito |
|---|---|---|---|---|---|
| tiny-d1-Omni-2B (este) | 14,7M (recortado de 2B) | no disponible | texto, imagen, audio | LFM Open License v1.0 | Pruebas de software en CI |
| LiquidAI/d1-Omni-2B | 2B (nominal) | no disponible | texto, imagen, audio | LFM Open License v1.0 | Modelo multimodal real |
| Otros modelos tiny de prueba de ggml-org-dev | no disponible | no disponible | no disponible | no disponible | Pruebas de software |

La comparativa relevante es con el modelo base: este tiny conserva la arquitectura y las rutas de código del `d1-Omni-2B`, pero sustituye los pesos por versiones recortadas y no funcionales. No se dispone de datos de benchmarks para comparar rendimiento.

## Limitaciones y advertencias

- La salida del modelo es gibberish por diseño; no es apto para ninguna tarea de producción, investigación o evaluación de calidad.
- No debe usarse para generar contenido, razonar, responder preguntas ni atender usuarios.
- Los sesgos del modelo base no son evaluables en esta copia, ya que no produce texto coherente; aun así, hereda la licencia y las restricciones del `d1-Omni-2B`.
- La licencia LFM Open License v1.0 impone restricciones de uso comercial que deben consultarse en el archivo LICENSE del repositorio antes de cualquier uso derivado.
- El código Python del repositorio original no se incluye, por lo que no es posible reproducir el pipeline de preprocesado desde esta copia.
- No se dispone de información sobre longitud de contexto, idiomas soportados ni cuantizaciones disponibles más allá de la existencia de una versión GGUF.
- El modelo está etiquetado como `testing` y su uso previsto es exclusivamente la validación de software.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ggml-org-dev/tiny-d1-Omni-2B
- Versión GGUF: https://huggingface.co/ggml-org-dev/tiny-d1-Omni-2B-for-testing-GGUF
- Modelo base: https://huggingface.co/LiquidAI/d1-Omni-2B
- Script de recorte: `slice_d1omni.py` (incluido en el repositorio)
- Licencia: archivo `LICENSE` del repositorio (LFM Open License v1.0)
