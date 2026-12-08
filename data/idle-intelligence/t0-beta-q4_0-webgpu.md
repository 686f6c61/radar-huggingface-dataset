# idle-intelligence/t0-beta-q4_0-webgpu

## Resumen

t0-beta-q4_0-webgpu es una versión cuantizada en Q4_0 del modelo fundacional de series temporales t0-beta, desarrollado originalmente por The Forecasting Company y portado de forma independiente por idle-intelligence. El modelo resuelve el problema de la previsión probabilística multi-horizonte de series temporales directamente en el navegador, sin necesidad de servidor, mediante un motor Rust/WASM con kernels WGSL sobre WebGPU y el backend ndarray de Burn en CPU. Con 255.614.293 parámetros (~256M), es la variante más pequeña y rápida de t0-beta en esta release.

La relevancia de esta ficha radica en su enfoque de despliegue: un transformer de parches de 24 bloques con atención temporal y de grupo, embed de 1024 y un decodificador de cuantiles de 32 pasos que emite 21 niveles de cuantil, todo empaquetado en un GGUF de 149,5 MB (0,14x los pesos F32). El contexto de entrada es de 512 puntos de serie y el horizonte nativo de 32 pasos, con rollout autorregresivo para horizontes mayores.

El autor advierte explícitamente de que esta cuantización pierde más precisión que la Q4_0 de t0-alpha: la deriva de punto en el peor caso es del 14,6% frente a la referencia F32, por encima del umbral del 10% de la model card INT8 oficial de t0-beta. La recomendación del propio autor es usar Q8_0 salvo que el tamaño de fichero sea la restricción vinculante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de parches con atención temporal y de grupo (24 bloques, embed 1024) |
| Parametros totales | 255.614.293 (~256M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 puntos de serie (ventana de entrada); horizonte nativo de 32 pasos |
| Tipos de cuantizacion | Q4_0 (bloques GGUF de 32 valores, escala fp16); normas, embeddings, sesgos y cabeza de cuantiles en f16 |
| Idiomas soportados | No disponible (modelo de series temporales, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`t0-beta-q4_0.gguf`, 149,5 MB) + `config.json` |

## Arquitectura y entrenamiento

El modelo base es un transformer de parches para series temporales: la serie de entrada se divide en parches de 32 puntos (vectores de 96 dimensiones cada uno), que pasan por 24 bloques transformer con atención temporal y de grupo y un embedding de 1024 dimensiones. La salida la produce un decodificador de cuantiles de 32 pasos que emite 21 niveles de cuantil, lo que permite previsión probabilística; para horizontes superiores a 32 pasos se emplea rollout autorregresivo. La cuantización Q4_0 afecta únicamente a `attention.wQKV.weight`, `attention.wO.weight`, `mlp.0.weight` y `mlp.2.weight` de cada capa; el resto de tensores se mantiene en f16. Los pesos se exportaron desde los safetensors F32 con el empaquetador propio de t0-web, en disposición compatible con ggml, y se desquantizan en la GPU dentro del matmul WGSL con cómputo en F32.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. El modelo se cita en el artículo arXiv:2609.24559, "$t_0$: A Time-Series Foundation Model for Forecasting with Context", de Meyer et al. (2026). La ruta F32 del port coincide con la referencia de PyTorch con un error máximo absoluto de 3,2e-6.

## Capacidades

- Previsión probabilística multi-horizonte de series temporales con 21 niveles de cuantil por paso.
- Previsión con contexto: acepta una ventana de 512 puntos de historia para condicionar la predicción.
- Rollout autorregresivo para horizontes superiores a los 32 pasos nativos.
- Inferencia íntegra en el navegador mediante WASM + WebGPU, sin servidor.
- Ejecución en CPU vía WebAssembly cuando WebGPU no está disponible.
- API JavaScript sencilla (`t0wasm.initBackend()`, `T0Wasm.load()`, `model.forecast(context, 32)`).
- Caché de pesos en el navegador tras la primera descarga de 149,5 MB.
- No dispone de tool calling, capacidades de agente, visión, audio ni multilingüismo: es un modelo especializado en series temporales.

## Casos de uso

- Paneles de previsión en el navegador: una aplicación web puede cargar el GGUF y generar previsiones probabilísticas de demanda o tráfico directamente en el cliente, sin backend de inferencia ni coste de servidor.
- Herramientas de análisis para analistas no técnicos: integrado en una web interna, permite subir una serie histórica y obtener bandas de cuantiles al instante, con la privacidad de que los datos no salen del navegador.
- Previsión de métricas operativas en tiempo real: con 512 puntos de contexto y horizontes de 32 pasos, encaja en la monitorización de latencia, errores o carga de sistemas, donde el rollout autorregresivo cubre ventanas más largas.
- Prototipado rápido de productos de forecasting: el formato GGUF y la API WASM permiten validar una idea de producto en horas, sin montar infraestructura de GPU.
- Educación y demos interactivas: el demo público permite experimentar con previsión probabilística sin instalación, útil para formación y divulgación.
- Aplicaciones offline o de borde: al ejecutarse en el navegador con pesos cacheados, funciona en escenarios con conectividad intermitente una vez descargado el modelo.
- Previsión de series financieras o de sensores en entornos con restricciones de privacidad, donde enviar los datos a un servidor no es aceptable.

## Benchmarks y rendimiento

Deriva frente a la referencia F32 propia y frente a la model card INT8 oficial de t0-beta:

| Cuantización | Deriva media peor % | Deriva de punto peor % |
|---|---|---|
| Esta Q4_0 | 2,55 | 14,58 |
| INT8 oficial (publicada antes del 2026-10-18, generador de casos distinto) | 0,23 | 9,39 |

GIFT-Eval, subconjunto de 8 configuraciones con protocolo oficial (desquantizado a f32 en la arquitectura de referencia):

| Métrica | f32 (pesos originales) | Esta Q4_0 |
|---|---|---|
| CRPS agregado (8 configuraciones) | 0,0749 | 0,0752 |
| MASE agregado (8 configuraciones) | 1,0522 | 1,0552 |

El subconjunto de 8 configuraciones no es comparable con las cifras publicadas de 97 configuraciones (CRPS 0,4738 / MASE 0,6865); no existe una ejecución completa de 97 configuraciones para este checkpoint.

Latencia (solo Metal nativo, sin medición en navegador):

| Cuantización | Individual (ms/señal) | Lote de 24 (ms/señal) |
|---|---|---|
| Esta Q4_0 | 145,3 | 54,5 |

Medido con `t0-fast` sobre `wgpu`/Apple Metal, contexto 512 y horizonte 32. No existe ejecución en Chromium headless para t0-beta.

## Requisitos de hardware

- Descarga inicial de 149,5 MB; posteriormente los pesos quedan cacheados por el navegador.
- WebGPU disponible en Chrome o Edge 113 o superior, sobre HTTPS; en su defecto, ejecución en CPU vía WebAssembly.
- Al ser una inferencia en navegador, no requiere VRAM dedicada en el sentido tradicional: consume memoria del proceso del navegador, con la GPU del sistema cuando WebGPU está activo.
- GPU de escritorio o portátil con soporte WebGPU para el mejor rendimiento; el autor solo ha medido latencia en Apple Metal nativo (145,3 ms/señal individual, 54,5 ms/señal en lote de 24).
- No se dispone de mediciones de latencia en navegador ni de requisitos de VRAM específicos en la información proporcionada.
- Despliegue mediante el motor t0-web (Rust/WASM) y su API JavaScript; no se documentan opciones con vLLM, llama.cpp, Ollama ni TGI, dado que el modelo no es de lenguaje.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| t0-beta-q4_0-webgpu (esta ficha) | ~256M | 512 puntos, horizonte 32 | GGUF Q4_0, WASM + WebGPU | Apache-2.0 | Deriva de punto peor 14,58% frente a F32 |
| t0-beta F32 (original) | ~256M | 512 puntos, horizonte 32 | Safetensors, PyTorch | Apache-2.0 | Referencia de precisión; CRPS 0,0749 en el subconjunto de 8 configuraciones |
| t0-beta Q8_0 | ~256M | 512 puntos, horizonte 32 | GGUF Q8_0 | Apache-2.0 | Recomendada por el autor de esta ficha frente a Q4_0 salvo restricción de tamaño |
| t0-alpha Q4_0 | No disponible | No disponible | GGUF Q4_0 | No disponible | Deriva de punto peor 8,4%, mejor que esta Q4_0 |

No se dispone de datos de otros modelos fundacionales de series temporales en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de precisión superior a la de t0-alpha Q4_0: deriva de punto peor del 14,58% frente al 8,4% de aquella, y por encima del umbral del 10% de la model card INT8 oficial de t0-beta.
- El propio autor recomienda Q8_0 para este checkpoint salvo que el tamaño de fichero sea la restricción vinculante.
- Solo existe evaluación en el subconjunto de 8 configuraciones de GIFT-Eval; no hay ejecución completa de 97 configuraciones, por lo que las cifras no son comparables con los números publicados del modelo base.
- Las latencias publicadas se midieron únicamente en Metal nativo; no hay mediciones en navegador, que es el entorno de despliegue previsto.
- Los valores de previsión pueden diferir ligeramente de la implementación original en PyTorch debido a la cuantización.
- Es un port independiente de idle-intelligence, no afiliado ni respaldado por The Forecasting Company.
- Modelo especializado en series temporales: no soporta lenguaje natural, tool calling, agentes, visión ni audio.
- No se dispone de información sobre sesgos del modelo base en la documentación proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar los ficheros LICENSE y NOTICE del repositorio por las obligaciones de atribución del trabajo derivado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/idle-intelligence/t0-beta-q4_0-webgpu
- Modelo base: https://huggingface.co/theforecastingcompany/t0-beta
- Demo en navegador: https://idle-intelligence.github.io/t0-web/web/
- Motor t0-web (GitHub): https://github.com/idle-intelligence/t0-web
- Burn (framework Rust): https://burn.dev
- Artículo arXiv: https://arxiv.org/abs/2609.24559
- The Forecasting Company: https://theforecastingcompany.com/
