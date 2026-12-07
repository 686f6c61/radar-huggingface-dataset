# idle-intelligence/t0-alpha-q4_0-webgpu

## Resumen

t0-alpha-q4_0-webgpu es una versión cuantizada en Q4_0 del modelo de series temporales t0-alpha, desarrollado originalmente por The Forecasting Company y portado de forma independiente por idle-intelligence. El modelo resuelve el problema de la previsión probabilística multi-horizonte de series temporales, es decir, generar distribuciones de predicción (no solo valores puntuales) para horizontes futuros. Su relevancia radica en que está empaquetado para ejecutarse íntegramente en el navegador mediante WASM y WebGPU, sin necesidad de servidor.

Arquitectura patch transformer con atención temporal y de grupo, aproximadamente 102 millones de parámetros (101.641.541 según safetensors), contexto de 512 pasos y decodificador de cuantiles de 32 pasos con 5 niveles (0.1, 0.25, 0.5, 0.75, 0.9). El archivo GGUF pesa 58,6 MB, lo que supone 0,14 veces los pesos F32 y aproximadamente la mitad de un Q8_0.

Este port es relevante ahora porque demuestra que un modelo fundacional de forecasting puede desplegarse en el cliente con latencias de decenas de milisegundos (29,8 ms en un Apple M2), abriendo la puerta a previsiones en aplicaciones web sin infraestructura de inferencia dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Patch transformer con atención temporal y de grupo |
| Parametros totales | 101.641.541 (~102M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 pasos de serie temporal |
| Tipos de cuantizacion | Q4_0 (bloques de 32 valores, escala fp16); normas, embeddings, sesgos y cabeza de cuantiles en f16 |
| Idiomas soportados | No disponible (modelo de series temporales, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`t0-alpha-q4_0.gguf`, 58,6 MB) y `config.json` |

## Arquitectura y entrenamiento

El modelo es un patch transformer que divide la serie de entrada en parches de 32 pasos (vectores de 96 dimensiones cada uno) y los procesa con 24 bloques transformer con atención temporal y de grupo, con dimensión de embedding 512. La salida pasa por un decodificador de cuantiles de 32 pasos que produce 5 niveles de cuantil (0.1, 0.25, 0.5, 0.75, 0.9), y se emplea rollout autorregresivo para horizontes más largos. La cuantización es solo de pesos, usando bloques GGUF Q4_0 estándar en disposición compatible con ggml, desquantizados en GPU dentro de la matmul WGSL con cómputo en F32.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. El modelo base está documentado en el paper arXiv:2609.24559 (Meyer et al., 2026), titulado "t0: A Time-Series Foundation Model for Forecasting with Context". La ruta F32 del port coincide con la referencia de PyTorch con un error máximo absoluto de 1,2e-6.

## Capacidades

- Previsión probabilística multi-horizonte de series temporales con 5 niveles de cuantil.
- Previsión autorregresiva para horizontes superiores a los 32 pasos del decodificador.
- Ejecución en navegador mediante WASM y WebGPU (kernels WGSL propios) o CPU (backend ndarray de Burn).
- Procesamiento de contexto de hasta 512 pasos de serie.
- Inferencia por lotes (batch de 24 señales) con throughput medido.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües de texto: es un modelo especializado en series temporales.

## Casos de uso

- Previsión de demanda en aplicaciones web: el modelo puede ejecutarse en el navegador del usuario para generar previsiones probabilísticas de ventas o tráfico sin enviar datos sensibles a un servidor, gracias a sus 58,6 MB de descarga y caché posterior.
- Paneles de analítica en tiempo real: con 29,8 ms por previsión en un Apple M2, se pueden actualizar gráficos de pronóstico interactivos a medida que el usuario modifica parámetros o filtra series.
- Planificación de capacidad en herramientas internas: el rollout autorregresivo permite proyectar horizontes largos a partir de 512 pasos de histórico, útil para planificación de recursos.
- Previsión de métricas de infraestructura (latencia, CPU, tráfico) en dashboards de observabilidad desplegados como aplicaciones web.
- Aplicaciones offline o de borde: al ejecutarse en WASM, funciona en entornos sin conectividad una vez cacheado el modelo.
- Prototipado rápido de modelos de forecasting: investigadores pueden integrar el modelo en demos web sin montar infraestructura de inferencia, usando el motor t0-web.
- Previsión financiera o de series sintéticas en entornos educativos: la licencia Apache-2.0 permite uso y modificación sin restricciones comerciales.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados) sobre GIFT-Eval, 97 configuraciones, normalizado a Seasonal Naive:

| Variante | MASE | CRPS |
|---|---|---|
| Model card publicada de t0-alpha (F32) | 0.7240 | 0.4941 |
| Control F32 del port | 0.7255 | 0.4942 |
| Esta Q4_0 | 0.7334 | 0.4973 |

Deriva frente a la referencia F32 propia (54 casos sintéticos):

| Cuantización | Deriva media peor % | Deriva puntual peor % |
|---|---|---|
| Esta Q4_0 | 3.11 | 8.42 |
| Q8_0 propia | 0.53 | 1.78 |
| Reconstrucción de la receta INT8 de t0-beta (no export oficial) | 0.85 | 2.04 |

Latencia en navegador (Chromium headless, Apple M2, señal única, contexto 512):

| Implementación | Caliente (ms) | Lote-24 (ms/señal) |
|---|---|---|
| Export ONNX WebGPU oficial | 64.0 | 8.87 |
| Este archivo (Q4_0 en WebGPU) | 29.8 | 11.2 |

La comparación con el export ONNX se midió contra la revisión 1c18a3e2 de t0-alpha-onnx-int8, antes de su reexportación del 2026-10-18.

## Requisitos de hardware

- Descarga de ~59 MB en la primera carga; posteriormente cacheado por el navegador.
- VRAM: no disponible de forma explícita; el modelo completo en Q4_0 ocupa 58,6 MB, por lo que cabe holgadamente en cualquier GPU integrada o dedicada con soporte WebGPU.
- GPU recomendadas: cualquier GPU con WebGPU (Chrome o Edge 113+ sobre HTTPS); medido en Apple M2. En ausencia de WebGPU, funciona en CPU vía WebAssembly.
- Cabe en cualquier GPU de consumo y en GPUs integradas, dado el reducido tamaño.
- Opciones de despliegue: motor t0-web (Rust/WASM con kernels WGSL y backend ndarray de Burn); no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia: 29,8 ms por previsión individual en caliente y 11,2 ms/señal en lote de 24 (Apple M2); el round trip completo de la demo es de ~40 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MASE (GIFT-Eval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| t0-alpha-q4_0-webgpu (este) | ~102M | 512 | 0.7334 | Apache-2.0 | GGUF para navegador |
| t0-alpha (F32, original) | ~102M | 512 | 0.7240 | Apache-2.0 | Pesos F32 en HF |
| t0-alpha-onnx-int8 | No disponible | 512 | No disponible | Apache-2.0 | ONNX WebGPU |
| t0-beta INT8 | No disponible | No disponible | No disponible | No disponible | Pesos INT8 |

La comparativa se limita a variantes del mismo modelo base, ya que la información proporcionada no incluye datos de modelos de forecasting alternativos de otros desarrolladores.

## Limitaciones y advertencias

- La cuantización Q4_0 introduce una deriva mayor que Q8_0: hasta 3,11 % en media y 8,42 % en predicción puntual sobre 54 casos sintéticos; para aplicaciones donde la precisión sea crítica se recomienda Q8_0.
- Coste de +1,1 % en MASE y +0,6 % en CRPS frente al control F32 propio.
- Modelo especializado exclusivamente en series temporales; no procesa texto, imágenes ni audio.
- Contexto limitado a 512 pasos; horizontes largos dependen de rollout autorregresivo, con posible acumulación de error.
- Es un port independiente de idle-intelligence, no afiliado ni respaldado por The Forecasting Company; los valores pueden diferir de la implementación original en PyTorch.
- Los benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- Licencia Apache-2.0 permite uso comercial, pero debe conservarse el aviso de licencia y el NOTICE.
- No se dispone de información sobre sesgos del modelo base ni sobre su comportamiento en dominios fuera de los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/idle-intelligence/t0-alpha-q4_0-webgpu
- Modelo base: https://huggingface.co/theforecastingcompany/t0-alpha
- Demo: https://idle-intelligence.github.io/t0-web/web/
- Motor t0-web: https://github.com/idle-intelligence/t0-web
- Burn: https://burn.dev
- Paper: https://arxiv.org/abs/2609.24559
- The Forecasting Company: https://theforecastingcompany.com/
