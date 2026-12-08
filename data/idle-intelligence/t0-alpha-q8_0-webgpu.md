# idle-intelligence/t0-alpha-q8_0-webgpu

## Resumen

t0-alpha-q8_0-webgpu es una versión cuantizada en Q8_0 del modelo fundacional de series temporales t0-alpha, desarrollado originalmente por The Forecasting Company y reempaquetado por idle-intelligence para su ejecución íntegra en navegador mediante WebAssembly y WebGPU. El modelo resuelve el problema de la previsión probabilística multi-horizonte de series temporales, devolviendo cinco niveles de cuantil (0.1, 0.25, 0.5, 0.75 y 0.9) en lugar de una única predicción puntual, lo que permite construir intervalos de incertidumbre sin infraestructura de servidor.

La arquitectura es un transformer de parches (patch transformer) de aproximadamente 102 millones de parámetros, con atención temporal y de grupo, 24 bloques y dimensión de embedding de 512. Las series se trocean en parches de 32 pasos con vectores de 96 dimensiones, que alimentan un decodificador de cuantiles de 32 pasos y un despliegue autorregresivo para horizontes más largos.

Su relevancia actual radica en que demuestra que un modelo fundacional de forecasting puede ejecutarse en el cliente con latencias de decenas de milisegundos: 34,5 ms por señal individual en un Apple M2 con contexto de 512, sin coste de servidor y con una degradación de calidad mínima frente a la referencia F32 (+0,04 % de MASE y +0,02 % de CRPS en GIFT-Eval).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Patch transformer con atencion temporal y de grupo, 24 bloques, embed 512 |
| Parametros totales | 101.641.541 (~102M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 pasos en el ejemplo de uso; el modelo trocea en parches de 32 con vectores de 96 dimensiones y despliegue autorregresivo para horizontes mayores |
| Tipos de cuantizacion | Q8_0 (bloques de 32 valores con escala fp16); normas, embeddings, sesgos y cabeza de cuantiles en f16 |
| Idiomas soportados | no disponible (modelo numerico de series temporales, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`t0-alpha-q8_0.gguf`, 108,9 MB) + `config.json` |
| Niveles de cuantil | 5 (0.1, 0.25, 0.5, 0.75, 0.9) |
| Modelo base | theforecastingcompany/t0-alpha |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo base t0-alpha es un transformer de parches para series temporales descrito en el articulo arXiv:2609.24559. Cada serie se segmenta en parches de 32 pasos temporales, cada uno representado por un vector de 96 dimensiones, que atraviesan 24 bloques transformer con atención temporal y de grupo sobre un embedding de 512. La salida pasa por un decodificador de cuantiles de 32 pasos que emite cinco niveles (0.1, 0.25, 0.5, 0.75, 0.9), y el despliegue autorregresivo permite extender el horizonte más allá de los 32 pasos nativos.

Esta revisión concreta no reentrena el modelo: parte de los pesos F32 en safetensors del modelo original y aplica cuantización solo de pesos con bloques GGUF Q8_0 estándar (32 valores por bloque, escala fp16) en disposición compatible con ggml. Los pesos se desquantizan en la GPU dentro del producto matricial WGSL, con cómputo en F32. Se cuantizan `attention.wQKV.weight`, `attention.wO.weight`, `mlp.0.weight` y `mlp.2.weight` de cada capa; el resto se conserva en f16. El empaquetador propio de t0-web realiza la exportación, y la ruta F32 coincide con la referencia de PyTorch con un error máximo absoluto de 1,2e-6. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Previsión probabilística de series temporales multi-horizonte con cinco cuantiles por paso.
- Previsión puntual (cuantil 0.5) y construcción de intervalos de incertidumbre (0.1-0.9).
- Despliegue autorregresivo para horizontes superiores a los 32 pasos del decodificador.
- Ejecución íntegra en navegador: WebGPU cuando está disponible (Chrome o Edge 113+ sobre HTTPS) y respaldo en CPU vía WebAssembly con el backend ndarray de Burn.
- API JavaScript mínima (`initBackend`, `T0Wasm.load`, `model.forecast(context, 32)`).
- Procesamiento por lotes de señales (medido en 11,2 ms/señal en lote de 24 sobre Apple M2).
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües: es un modelo numérico especializado en forecasting.

## Casos de uso

- Previsión de demanda en el navegador: un panel de analítica puede cargar el GGUF (109 MB, cacheado tras la primera carga) y calcular previsiones con intervalos de confianza en el cliente, sin enviar series históricas a un servidor.
- Herramientas de planificación financiera interactivas: el modelo devuelve cuantiles 0.1-0.9, lo que permite mostrar escenarios pesimista, central y optimista de ingresos o tráfico con una sola llamada de 34,5 ms.
- Cuadros de mando de operaciones con datos sensibles: al ejecutarse en WebGPU local, las series no salen del dispositivo del usuario, lo que facilita el cumplimiento de requisitos de privacidad.
- Previsión de métricas de producto en aplicaciones web: integración vía API JS para proyectar retención, conversión o uso de recursos a partir de las últimas 512 observaciones.
- Procesamiento por lotes de muchas señales (por ejemplo, sensores IoT o SKUs): el modo lote de 24 señales a 11,2 ms/señal permite refrescar cientos de series en pocos segundos en hardware de consumo.
- Prototipado e investigación de forecasting: el formato GGUF y el motor t0-web en Rust/WASM facilitan experimentar con el modelo sin montar un stack de Python ni GPUs dedicadas.
- Aplicaciones offline o de borde: tras la primera descarga y caché del navegador, el modelo funciona sin conexión al servidor de origen.

## Benchmarks y rendimiento

GIFT-Eval completo (97 configuraciones, normalizado a Seasonal Naive), datos declarados por el autor:

| Variante | MASE | CRPS |
|---|---|---|
| Model card publicada de t0-alpha (F32) | 0.7240 | 0.4941 |
| Control F32 propio | 0.7255 | 0.4942 |
| Esta Q8_0 | 0.7258 | 0.4943 |
| Export Q4_0 (mismo protocolo) | 0.7334 | 0.4973 |

Deriva frente a la referencia F32 propia (54 casos sintéticos):

| Cuantizacion | Deriva media peor % | Deriva puntual peor % |
|---|---|---|
| Esta Q8_0 | 0.53 | 1.78 |

Latencia en navegador (Chromium headless, Apple M2, señal única, contexto 512):

| Variante | Caliente ms | Lote-24 ms/señal |
|---|---|---|
| Export ONNX WebGPU oficial | 64.0 | 8.87 |
| Este archivo (Q8_0 en WebGPU) | 34.5 | 11.2 |

En una ventana de `us_births`, la desviación máxima frente a la referencia F32 es del 0,20 % del rango de la serie para este Q8_0, frente al 0,79 % del export INT8 ONNX oficial, con tamaño similar (109 MB). Las cifras de latencia se midieron contra la revisión 1c18a3e2 del export ONNX, antes de su reexportación del 2026-10-18.

## Requisitos de hardware

- Descarga inicial de ~109 MB (108,9 MB el GGUF), cacheada por el navegador tras la primera carga.
- WebGPU: Chrome o Edge 113 o superior, sobre HTTPS; sin WebGPU, el modelo cae a CPU vía WebAssembly.
- VRAM estimada: no disponible de forma explícita; el archivo pesa 108,9 MB y el cómputo se hace en F32 tras desquantizar, por lo que el consumo de memoria es del orden de cientos de MB, apto para GPUs integradas y de consumo.
- GPUs recomendadas: cualquier GPU con soporte WebGPU; las medidas de referencia se tomaron en un Apple M2.
- Cabe en GPU de consumo: sí, por tamaño y por el objetivo de diseño (navegador).
- Opciones de despliegue: motor t0-web (Rust/WASM con kernels WGSL propios y backend ndarray de Burn en CPU). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, al no ser un modelo de lenguaje.
- Latencia: 34,5 ms por llamada de previsión en señal única (M2, caliente); 11,2 ms/señal en lote de 24; round trip completo del demo ~40 ms en el mismo M2. Throughput en lote inferior al export ONNX oficial (11,2 frente a 8,87 ms/señal).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MASE (GIFT-Eval) | CRPS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| t0-alpha-q8_0-webgpu (este) | ~102M | 512 en ejemplo, autorregresivo | 0.7258 | 0.4943 | Apache-2.0 | GGUF para navegador |
| t0-alpha F32 (original) | ~102M | no disponible | 0.7240 | 0.4941 | Apache-2.0 | safetensors/PyTorch |
| t0-alpha ONNX INT8 oficial | ~102M | no disponible | no disponible | no disponible | Apache-2.0 | ONNX para WebGPU |
| Export Q4_0 de idle-intelligence | ~102M | 512 en ejemplo | 0.7334 | 0.4973 | Apache-2.0 | GGUF para navegador |

No se dispone de datos en la información proporcionada para comparar con otros modelos fundacionales de series temporales de la misma categoría.

## Limitaciones y advertencias

- Es un port independiente de idle-intelligence, no afiliado ni respaldado por The Forecasting Company; los valores de previsión pueden diferir ligeramente de la implementación original en PyTorch por la cuantización.
- La cuantización Q8_0 introduce una deriva medible: +0,04 % de MASE y +0,02 % de CRPS frente al control F32, con derivas de hasta 0,53 % media y 1,78 % puntual en casos sintéticos.
- El throughput en lote es peor que el del export ONNX oficial (11,2 frente a 8,87 ms/señal), aunque la latencia de llamada individual es mejor.
- Requiere WebGPU para el rendimiento medido; sin él, la inferencia cae a CPU WebAssembly con latencias no documentadas.
- Solo se han publicado métricas sobre GIFT-Eval y casos sintéticos; no hay datos de rendimiento en dominios concretos de producción.
- No hay información sobre sesgos del modelo base ni sobre su comportamiento en series con regímenes anómalos; la evaluación se limita al protocolo GIFT-Eval.
- El contexto de ejemplo es de 512 pasos; el comportamiento con historiales más largos depende del despliegue autorregresivo y no está cuantificado en la información disponible.
- Licencia Apache-2.0, que permite uso comercial; deben conservarse los archivos LICENSE y NOTICE del repositorio.
- El modelo base t0-alpha podría tener sus propias condiciones; conviene revisar su model card antes de un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/idle-intelligence/t0-alpha-q8_0-webgpu
- Modelo base: https://huggingface.co/theforecastingcompany/t0-alpha
- Demo en navegador: https://idle-intelligence.github.io/t0-web/web/
- Motor t0-web (Rust/WASM): https://github.com/idle-intelligence/t0-web
- Burn (framework de inferencia): https://burn.dev
- Articulo: https://arxiv.org/abs/2609.24559
- The Forecasting Company: https://theforecastingcompany.com/
- Dataset GIFT-Eval: https://huggingface.co/datasets/Salesforce/GiftEval
