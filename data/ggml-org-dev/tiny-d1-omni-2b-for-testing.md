# ggml-org-dev/tiny-d1-Omni-2B-for-testing

## Resumen

`tiny-d1-Omni-2B-for-testing` es una copia reducida y deliberadamente degradada del modelo multimodal `LiquidAI/d1-Omni-2B` de Liquid AI, publicada por el equipo de ggml-org-dev. No es un modelo utilizable en produccion: su propia model card advierte que la salida es incoherente (gibberish) y que solo existe para probar software. Conserva la arquitectura, el tokenizer, la plantilla de chat y la calibracion del modelo original, de modo que ejercita exactamente las mismas rutas de codigo en llama.cpp (tipo de decision `lfm3-d1-omni`: atencion no causal, preguntas empaquetadas, entrada de imagen y audio), pero con un tamano lo bastante pequeno para integrarse en un pipeline de integracion continua (CI).

La relevancia es por tanto de ingenieria, no de investigacion: sirve como fixture de pruebas para validar la implementacion de la arquitectura LFM3 Omni en llama.cpp y en el ecosistema GGUF sin necesidad de descargar ni ejecutar el modelo completo de 2B parametros. El repositorio pesa 0,2 GB y contiene 14.767.744 parametros reales en safetensors, resultado de recortar capas y dimensiones de cada submodulo (texto, encoder de audio, depthformer y encoder de vision).

Conviene subrayar que el nombre comercial hace referencia a "2B", pero este artefacto no tiene ese tamano: es un esqueleto funcional. Cualquier evaluacion de calidad, capacidades o benchmarks sobre este checkpoint carece de sentido; para eso debe usarse el modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 Omni (transformer multimodal con atencion no causal, encoder de audio, encoder de vision y depthformer) |
| Parametros totales | 14.767.744 (segun safetensors del checkpoint recortado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en esta ficha; existe version GGUF en repo separado |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0, license: other) |
| Formato de pesos | safetensors (y GGUF en repositorio aparte) |

## Arquitectura y entrenamiento

El checkpoint deriva de `LiquidAI/d1-Omni-2B` y mantiene su topologia multimodal: un modelo de texto con atencion no causal, un encoder de audio, un depthformer y un encoder de vision con proyector. Sobre esa base, el script `slice_d1omni.py` (que sigue la skill `slice-model` de llama.cpp) recorta cada componente:

- Modelo de texto: 4 de 24 capas (0, 2, 3, 4), hidden size 2048 -> 64, 16 -> 2 cabezas, 4 -> 1 KV heads, FFN 7680 -> 128.
- Encoder de audio: 3 de 17 capas (0, 2, 3), hidden size 768 -> 192, 8 -> 2 cabezas, 4 -> 1 KV heads, FFN 1792 -> 256, canales del downsampler 256 -> 32.
- Depthformer: 1 de 3 capas, hidden size 1024 -> 128, 32 -> 4 cabezas, 8 -> 1 KV heads, FFN 2816 -> 256.
- Encoder de vision: 2 de 14 capas (0, 2), hidden size 1024 -> 128, 16 -> 2 cabezas, 8 -> 1 KV heads, FFN 2560 -> 128, proyector 4096 -> 128.

No se ha realizado ningun entrenamiento ni ajuste adicional: los pesos son un subconjunto de los originales. La model card no aporta datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) del modelo base. Tampoco se incluye el codigo Python del repositorio original.

## Capacidades

- No ofrece capacidades funcionales reales: la model card declara explicitamente que la salida es incoherente y que no debe usarse para otro fin que no sea probar software.
- Conserva el tokenizer, la plantilla de chat y la calibracion del modelo original, lo que permite validar el parseo de prompts y la serializacion de conversaciones.
- Ejercita las rutas de entrada multimodal de llama.cpp: imagen y audio, con atencion no causal y preguntas empaquetadas.
- Permite probar el tipo de decision `lfm3-d1-omni` en la implementacion de llama.cpp.
- No es apto para generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni uso multilingue en produccion.
- No dispone de modo thinking ni de capacidades especiales utilizables.

## Casos de uso

- Pruebas de integracion continua en llama.cpp: ejecutar el modelo en cada PR para comprobar que las rutas de codigo de la arquitectura LFM3 Omni siguen funcionando, con un coste de descarga y computo minimo (0,2 GB).
- Validacion de la carga de safetensors y de la conversion a GGUF: sirve para verificar que el pipeline de conversion maneja correctamente las dimensiones recortadas de cada submodulo.
- Pruebas de regresion del tokenizer y de la plantilla de chat: al conservarlos identicos al modelo original, permite detectar roturas en el formateo de prompts sin depender del modelo completo.
- Verificacion del pipeline multimodal de entrada: comprobar que las rutas de imagen y audio (encoder de vision, encoder de audio, downsampler y proyector) se ejecutan y producen tensores con las formas esperadas.
- Pruebas de humo del tipo de decision `lfm3-d1-omni`: validar en CI que la atencion no causal y el empaquetado de preguntas se comportan segun lo esperado.
- Desarrollo de herramientas de inspeccion de modelos: al ser pequeno, permite depurar visualizadores de arquitectura, herramientas de slicing o scripts de analisis de pesos con iteraciones rapidas.
- Docencia y demostraciones de arquitecturas multimodales: ilustrar la estructura de un modelo Omni con todas sus piezas presentes pero a escala reducida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte que la salida es incoherente, por lo que cualquier metrica de calidad seria invalida.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en el checkpoint safetensors (0,2 GB de pesos); la version GGUF puede ser aun menor segun cuantizacion.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo esta pensado para ejecutarse en CPU en entornos de CI.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU sin aceleracion.
- Opciones de despliegue: llama.cpp (ruta principal, con el tipo de decision `lfm3-d1-omni`), y la version GGUF publicada en `ggml-org-dev/tiny-d1-Omni-2B-for-testing-GGUF`.
- Latencia y throughput: no disponibles; al ser un modelo de pruebas, no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-d1-Omni-2B-for-testing | 14.767.744 | no disponible | Fixture de pruebas para llama.cpp | LFM Open License v1.0 | Hugging Face (safetensors y GGUF) |
| LiquidAI/d1-Omni-2B (base) | no disponible en esta ficha (nominal 2B) | no disponible | Modelo multimodal funcional | LFM Open License v1.0 | Hugging Face |
| Otros fixtures de prueba de ggml-org-dev | no disponible | no disponible | Pruebas de CI de otras arquitecturas | no disponible | Hugging Face |

La comparacion relevante es contra el modelo base: mismo codigo de inferencia, mismas rutas multimodales, pero con calidad de salida nula y un tamano tres ordenes de magnitud menor en numero de parametros.

## Limitaciones y advertencias

- La salida es incoherente por diseno; el modelo no debe usarse para generar contenido, tomar decisiones ni alimentar aplicaciones.
- Es una copia modificada y danada del modelo original; no representa el rendimiento ni las capacidades de `LiquidAI/d1-Omni-2B`.
- No se han publicado datos sobre sesgos, alucinacion o comportamiento multilingue, y carecen de sentido en este artefacto.
- La licencia es la LFM Open License v1.0 (license: other), heredada del modelo base; deben revisarse sus terminos para cualquier uso, incluido el comercial, aunque en la practica el modelo no es apto para produccion.
- El repositorio no incluye el codigo Python del proyecto original, solo los pesos recortados y el script de slicing.
- No debe confundirse con el modelo de 2B: el nombre puede inducir a error sobre su tamano y utilidad real.
- Uso recomendado exclusivamente en entornos de prueba y CI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ggml-org-dev/tiny-d1-Omni-2B-for-testing
- Version GGUF: https://huggingface.co/ggml-org-dev/tiny-d1-Omni-2B-for-testing-GGUF
- Modelo base: https://huggingface.co/LiquidAI/d1-Omni-2B
- Script de slicing: slice_d1omni.py (incluido en el repositorio)
- Licencia: LICENSE (incluido en el repositorio)
