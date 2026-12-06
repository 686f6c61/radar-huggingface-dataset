# ggml-org-dev/tiny-d1-2B-for-testing

## Resumen

tiny-d1-2B-for-testing es un modelo derivado de LiquidAI/d1-2B creado por ggml-org-dev con un proposito exclusivamente de pruebas de software. No es un modelo funcional: la propia model card lo describe como una "copia modificada y danada" cuyo output es gibberish (texto sin sentido). Su razon de ser es servir como fixture ligero en integracion continua para validar las rutas de codigo que llama.cpp dedica al tipo de decision `lfm3-d1` del modelo original.

El modelo conserva la arquitectura, el tokenizer, la plantilla de chat y la calibracion del d1-2B original, de modo que ejercita exactamente los mismos caminos de codigo que el modelo real (atencion no causal, preguntas empaquetadas, entrada de imagen), pero con un tamano lo bastante reducido para ejecutarse en pipelines de CI. El repositorio ocupa 0,1 GB y los pesos en safetensors suman 9.180.288 parametros reales, muy por debajo de los 2B nominales del modelo base.

La relevancia es, por tanto, instrumental: permite a los desarrolladores de llama.cpp y de herramientas compatibles verificar la carga, el parseo de la plantilla y el flujo multimodal sin descargar ni ejecutar el modelo completo. No debe emplearse para inferencia real, generacion de contenido ni evaluacion de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision), tipo `lfm3_vl`, atencion no causal |
| Parametros totales | 9.180.288 (segun safetensors; el modelo base nominal es de 2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (existe version GGUF en repo aparte) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (repo principal); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo es un recorte estructural del d1-2B de Liquid AI. En la parte de texto se conservan 4 de las 24 capas originales (indices 0, 2, 3 y 4), con hidden size reducido de 2048 a 64, cabezas de atencion de 16 a 2, cabezas KV de 4 a 1 y FFN de 7680 a 256, manteniendo head_dim en 128. En el codificador de vision se conservan 2 de las 14 capas (0 y 2), con hidden size de 1024 a 128, cabezas de 16 a 2, cabezas KV de 8 a 1, FFN de 2560 a 256 y proyector de 4096 a 256.

El recorte se realizo con el script `slice_d1.py`, que sigue la skill `slice-model` de llama.cpp. No se ha entrenado ni ajustado el modelo: los pesos son un subconjunto de los originales, lo que explica que la salida sea incoherente. Se preservan deliberadamente el tokenizer, la plantilla de chat y la calibracion para que el comportamiento del codigo de carga e inferencia sea identico al del modelo real. El codigo Python del repositorio original no se incluye.

## Capacidades

- Carga y ejecucion en llama.cpp bajo el tipo de decision `lfm3-d1`, incluyendo atencion no causal y preguntas empaquetadas.
- Entrada de imagen a traves del codificador de vision recortado, suficiente para validar el flujo multimodal.
- Parseo de la plantilla de chat del d1-2B original.
- Generacion de texto: tecnicamente posible pero sin sentido (gibberish), no apta para uso real.
- Tool calling, agentes, razonamiento multi-step y capacidades multilingues: no disponibles como capacidades funcionales en este modelo.
- Modo thinking: no disponible.

## Casos de uso

- Integracion continua de llama.cpp: ejecutar tests automatizados que verifiquen la carga de pesos safetensors y GGUF del tipo `lfm3-d1` sin necesidad de descargar el modelo de 2B completo.
- Validacion del pipeline multimodal: comprobar que la ruta de procesamiento de imagen y el proyector se ejecutan correctamente con un codificador de vision recortado.
- Pruebas de plantilla de chat: verificar que el parseo de la chat template del d1-2B produce los tokens esperados en cada turno.
- Desarrollo de herramientas de conversion: validar scripts de conversion a GGUF y de cuantizacion sobre un artefacto pequeno antes de aplicarlos al modelo real.
- Tests de regresion de atencion no causal: comprobar que los cambios en el kernel de atencion no rompen el comportamiento esperado del tipo `lfm3-d1`.
- Pruebas de memoria y latencia en entornos con recursos limitados: al ocupar 0,1 GB, permite ejecutar suites de tests en runners de CI sin GPU dedicada.
- Verificacion de empaquetado de preguntas: validar la logica de packed questions con un modelo que reproduce la misma estructura de tensores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo no es funcional y su salida es incoherente, por lo que cualquier metrica de calidad carece de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquiera de los formatos disponibles, dado el tamano del repo (0,1 GB).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: llama.cpp (soporte nativo del tipo `lfm3-d1`), y la version GGUF del repositorio hermano.
- Latencia y throughput: no disponibles; al ser un modelo de pruebas, no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-d1-2B-for-testing | 9,18 M | no disponible | Pruebas de software (CI) | LFM Open License v1.0 | Hugging Face |
| LiquidAI/d1-2B | 2B (nominal) | no disponible | Modelo multimodal funcional | LFM Open License v1.0 | Hugging Face |
| Otros fixtures de CI para llama.cpp | no disponible | no disponible | Pruebas de software | no disponible | no disponible |

La comparativa directa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el unico comparable claro es el modelo base del que deriva.

## Limitaciones y advertencias

- El modelo produce gibberish de forma deliberada; no debe usarse para generacion, evaluacion ni produccion.
- Es una copia "danada" del d1-2B: los pesos no han sido entrenados ni ajustados, solo recortados.
- No se incluye el codigo Python del repositorio original, lo que limita su uso fuera de llama.cpp.
- La licencia LFM Open License v1.0 impone restricciones que deben revisarse antes de cualquier redistribucion, incluso con fines de prueba.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto; no aplica evaluarlos en un modelo no funcional.
- El nombre incluye "2B" por herencia del modelo base, pero el recuento real de parametros es de 9,18 millones; no confundir con un modelo de 2B.
- Riesgo de confusion en pipelines: si se despliega por error en lugar del d1-2B real, producira salidas sin sentido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ggml-org-dev/tiny-d1-2B-for-testing
- Version GGUF: https://huggingface.co/ggml-org-dev/tiny-d1-2B-for-testing-GGUF
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Script de recorte: slice_d1.py (incluido en el repositorio)
- Licencia: LICENSE (incluido en el repositorio)
