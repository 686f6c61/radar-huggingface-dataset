# idle-intelligence/t0-beta-q8_0-webgpu

## Resumen

t0-beta Q8_0 WebGPU es una versión cuantizada en Q8_0 del modelo fundacional de series temporales t0-beta, desarrollado originalmente por The Forecasting Company y portado de forma independiente por idle-intelligence. El modelo resuelve el problema de la previsión probabilística multivariante y multihorizonte de series temporales, y su particularidad es que ha sido empaquetado para ejecutarse íntegramente en el navegador mediante WASM y WebGPU, sin necesidad de servidor.

La arquitectura es un transformer de parches con atención temporal y de grupo, de aproximadamente 256 millones de parámetros (255.614.293 exactos según safetensors) y 24 bloques transformer con dimensión de embedding 1024. El modelo base se describe en el artículo arXiv:2609.24559 de Meyer et al. (2026), y esta versión mantiene la licencia Apache-2.0 del original.

Su relevancia actual radica en que demuestra que un modelo fundacional de forecasting de tamaño medio puede desplegarse en el cliente, con una deriva (drift) respecto a la referencia F32 de solo el 0,20 % en la media y el 1,06 % en el punto peor caso, y un rendimiento en GIFT-Eval prácticamente idéntico al de los pesos originales en el subconjunto de 8 configuraciones evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de parches (patch transformer) con atención temporal y de grupo |
| Parametros totales | 255.614.293 (~256M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 pasos de serie temporal en la demo; parches de 32 pasos con vectores de 96 dimensiones |
| Tipos de cuantizacion | Q8_0 (bloques de 32 valores con escala fp16); normas, embeddings, sesgos y cabeza de cuantiles en f16 |
| Idiomas soportados | no disponible (modelo de series temporales, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`t0-beta-q8_0.gguf`, 275,3 MB) + `config.json` |

## Arquitectura y entrenamiento

El modelo es un transformer de parches: la serie de entrada se divide en parches de 32 pasos, cada uno representado por un vector de 96 dimensiones, que se procesan a través de 24 bloques transformer con atención temporal y de grupo y un embedding de dimensión 1024. La salida pasa por un decodificador de cuantiles de 32 pasos que produce 21 niveles de cuantil, lo que permite generar previsiones probabilísticas; para horizontes más largos se emplea un despliegue autorregresivo (autoregressive rollout).

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que se trata de un modelo de series temporales y no de lenguaje. La innovación destacable de esta versión es el proceso de cuantización: se aplica cuantización solo de pesos con bloques GGUF Q8_0 estándar en disposición compatible con ggml, que se descomprimen en la GPU dentro del kernel WGSL de multiplicación de matrices con cómputo en F32. El exportador propio de t0-web genera los pesos desde los safetensors F32, y la ruta F32 coincide con la referencia de PyTorch con un error máximo absoluto de 3,2e-6.

## Capacidades

- Previsión probabilística de series temporales multihorizonte, con 21 niveles de cuantil por paso.
- Previsión multivariante con atención de grupo entre series relacionadas.
- Contexto de hasta 512 pasos de serie temporal.
- Horizontes largos mediante despliegue autorregresivo.
- Ejecución íntegra en el navegador: WebGPU (Chrome o Edge 113+ sobre HTTPS) con respaldo en CPU vía WebAssembly.
- Inferencia por lotes (batch) para múltiples señales simultáneas.
- No soporta tool calling, function calling, agentes ni capacidades multilingües de texto: es un modelo especializado en series temporales.

## Casos de uso

- Previsión de demanda en el navegador: un panel web puede cargar el modelo (275 MB, cacheado tras la primera carga) y generar previsiones probabilísticas de ventas por producto directamente en el cliente, sin enviar datos históricos a un servidor.
- Análisis financiero interactivo: un dashboard puede calcular intervalos de confianza a 21 niveles de cuantil sobre series de precios o indicadores, aprovechando el contexto de 512 pasos para capturar estacionalidad.
- Monitorización de métricas de infraestructura: integrado en una consola de observabilidad, el modelo puede predecir latencia o uso de CPU por servicio y señalar desviaciones con bandas cuantílicas, ejecutándose en WebGPU del propio operador.
- Previsión energética en aplicaciones de domótica: dispositivos o aplicaciones web pueden estimar consumo futuro a partir de lecturas históricas, con la ventaja de que el procesamiento local evita dependencias de red.
- Herramientas educativas y de demostración: al ejecutarse en el navegador y ser de código abierto, sirve para enseñar forecasting probabilístico sin infraestructura de servidor.
- Previsiones por lotes en pipelines de datos: con latencia de 54,6 ms por señal en lotes de 24 (medido en Metal nativo), es adecuado para procesar conjuntos de series en trabajos programados.

## Benchmarks y rendimiento

| Metrica | f32 (pesos originales) | Este Q8_0 |
|---|---|---|
| CRPS agregado (GIFT-Eval, 8 configuraciones) | 0,0749 | 0,0749 |
| MASE agregado (GIFT-Eval, 8 configuraciones) | 1,0522 | 1,0519 |
| Deriva media peor caso vs F32 | referencia | 0,20 % |
| Deriva de punto peor caso vs F32 | referencia | 1,06 % |

| Latencia (Metal nativo, contexto 512, horizonte 32) | ms/señal |
|---|---|
| Inferencia individual | 219,3 |
| Lote de 24 | 54,6 |

El subconjunto de 8 configuraciones de GIFT-Eval no es comparable con las cifras publicadas de 97 configuraciones (CRPS 0,4738 / MASE 0,6865); no existe una ejecución completa de 97 configuraciones para este checkpoint. Las cifras de latencia son solo en Metal nativo; no hay medición en navegador para t0-beta.

## Requisitos de hardware

- Descarga inicial de ~275 MB; el navegador la cachea después.
- WebGPU requiere Chrome o Edge 113+ sobre HTTPS; en su defecto, funciona en CPU vía WebAssembly.
- VRAM estimada: no disponible de forma explícita; el archivo de pesos ocupa 275,3 MB, por lo que la huella de memoria es modesta y cabe en cualquier GPU de consumo con soporte WebGPU.
- GPU recomendadas: cualquier GPU integrada o dedicada con WebGPU; las mediciones de latencia se hicieron en Apple Metal (GPU de Apple).
- Cabe en GPU de consumo: sí, dado el tamaño del modelo.
- Opciones de despliegue: motor t0-web (Rust/WASM con kernels WGSL sobre WebGPU y backend ndarray de Burn en CPU); no se documentan opciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia: 219,3 ms/señal en inferencia individual y 54,6 ms/señal en lotes de 24 (Metal nativo); throughput en navegador no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| t0-beta Q8_0 WebGPU (este) | ~256M | 512 pasos | GGUF Q8_0 | Apache-2.0 | Port para navegador con WebGPU/WASM |
| theforecastingcompany/t0-beta (F32) | ~256M | 512 pasos | safetensors F32 | Apache-2.0 | Modelo base original en PyTorch |
| t0-beta ONNX INT8 (oficial) | ~256M | 512 pasos | ONNX INT8 | Apache-2.0 | Deriva peor caso publicada: 0,23 % media y 9,39 % punto |

No se dispone de información en la documentación proporcionada sobre otros modelos fundacionales de series temporales comparables (por ejemplo, de otros autores) con sus especificaciones, por lo que la comparativa se limita a las variantes del propio t0-beta.

## Limitaciones y advertencias

- Es un modelo especializado en series temporales; no genera texto ni soporta tool calling, agentes o capacidades multilingües.
- Los valores de previsión pueden diferir ligeramente de la implementación original en PyTorch debido a la cuantización.
- La evaluación GIFT-Eval solo cubre 8 configuraciones; no hay ejecución completa de 97 configuraciones para este checkpoint, por lo que el rendimiento agregado a gran escala no está verificado.
- No existe medición de latencia en navegador para t0-beta; las cifras de latencia son solo en Metal nativo y pueden no trasladarse a WebGPU en otros sistemas.
- Las cifras de deriva se comparan con la tarjeta INT8 oficial publicada antes del 2026-10-18, generada con un generador de casos distinto, por lo que la comparación no es estrictamente homogénea.
- Es un port independiente de idle-intelligence, no afiliado ni respaldado por The Forecasting Company.
- Riesgo de sesgo y alucinación en el sentido habitual de modelos de lenguaje no aplica; el riesgo propio es la extrapolación incorrecta ante regímenes de serie no vistos en entrenamiento, sobre lo que la información disponible no aporta detalles.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar los archivos LICENSE y NOTICE del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/idle-intelligence/t0-beta-q8_0-webgpu
- Modelo base: https://huggingface.co/theforecastingcompany/t0-beta
- Demo: https://idle-intelligence.github.io/t0-web/web/
- Motor t0-web: https://github.com/idle-intelligence/t0-web
- Burn: https://burn.dev
- Artículo: https://arxiv.org/abs/2609.24559
- The Forecasting Company: https://theforecastingcompany.com/
