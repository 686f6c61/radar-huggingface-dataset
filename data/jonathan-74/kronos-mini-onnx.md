# JONATHAN-74/kronos-mini-onnx

## Resumen

Kronos-mini ONNX es una exportación a formato ONNX del modelo NeoQuasar/Kronos-mini, un modelo de series temporales especializado en datos financieros (velas japonesas o candlestick) que cuenta con tan solo 4,1 millones de parámetros y se distribuye bajo licencia MIT. Lo desarrolla el usuario JONATHAN-74 como artefacto derivado del modelo original de NeoQuasar, con el objetivo explícito de permitir inferencia en el navegador sin servidor mediante `onnxruntime-web` y WebAssembly, dentro de un proyecto llamado `tw-stock-analyzer`.

El modelo resuelve el problema de ejecutar predicción sobre series temporales financieras en el cliente, eliminando la necesidad de infraestructura de servidor. Para ello se han exportado cuatro artefactos ONNX: dos para el tokenizador (codificación y decodificación, en FP32 de unos 8 MB cada uno) y dos para el decodificador del modelo (en cuantización dinámica QUInt8, de 3,8 MB y 0,8 MB respectivamente, presumiblemente correspondientes a dos etapas o cabezas del decodificador).

La relevancia actual radica en su tamaño extremadamente reducido, su licencia permisiva y su empaquetado listo para web, lo que lo hace adecuado para demos interactivas, dashboards financieros y aplicaciones educativas que necesiten estimar la evolución de precios sin depender de APIs externas. No obstante, se trata de un artefacto derivado con cero descargas y sin benchmarks publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Kronos-mini; tokenizador BSQ según la model card) |
| Parametros totales | 4,1 M (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 (tokenizador) y QUInt8 dinámica (decodificador) |
| Idiomas soportados | No disponible (modelo de series temporales, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | ONNX (`tokenizer_encode.onnx`, `tokenizer_decode.onnx`, `kronos_decode_s1.onnx`, `kronos_decode_s2.onnx`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Kronos-mini más allá de que emplea un tokenizador BSQ (probablemente *binary spherical quantization* o similar) y un decodificador dividido en dos etapas (`s1` y `s2`). El modelo original tiene 4,1 millones de parámetros y está orientado a la modelización de series temporales financieras representadas como velas japonesas. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica de esta ficha no reside en el entrenamiento sino en el proceso de exportación: se ha verificado la paridad funcional de cada artefacto ONNX respecto al modelo original. El tokenizador de codificación alcanza un 100,0 % de paridad exacta en la tokenización BSQ; el de decodificación presenta un MAE de reconstrucción de 0,00000; el decodificador `s1` logra una similitud coseno de 0,99989 con paridad Top-1 del 100 %; y el decodificador `s2` alcanza similitud coseno de 1,00000 y paridad Top-1 del 100 %. Estos datos indican que la cuantización dinámica QUInt8 introduce una degradación prácticamente nula en la salida del modelo.

## Capacidades

- Predicción y modelización de series temporales financieras representadas como velas japonesas (OHLC).
- Tokenización y detokenización de secuencias de velas mediante el tokenizador BSQ exportado.
- Inferencia en navegador sin servidor mediante `onnxruntime-web` y WebAssembly.
- Ejecución con huella de memoria muy reducida gracias a los artefactos cuantizados en QUInt8 (3,8 MB y 0,8 MB).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo; se trata de un modelo numérico de series temporales, no de un modelo de lenguaje.
- No se menciona un modo de razonamiento explícito ni etiquetas think en la información disponible.

## Casos de uso

- Análisis técnico en el navegador: integrar los cuatro artefactos ONNX en una aplicación web para calcular proyecciones de velas japonesas directamente en el cliente, sin enviar datos de mercado a un servidor externo.
- Dashboards financieros interactivos: mostrar escenarios simulados de evolución de precios en tiempo real a medida que el usuario cambia de activo o de horizonte temporal, aprovechando la baja latencia de un modelo de 4,1 M de parámetros.
- Herramientas educativas de trading: permitir a estudiantes experimentar con modelización de series temporales y entender el funcionamiento de un tokenizador BSQ y un decodificador en dos etapas sin necesidad de infraestructura.
- Prototipado rápido de estrategias: validar ideas de indicadores o señales sobre velas sintéticas generadas por el modelo antes de invertir en modelos mayores o en datos reales.
- Aplicaciones offline o con privacidad estricta: desplegar el modelo en entornos sin conectividad o con requisitos de residencia de datos, ya que toda la inferencia ocurre en el dispositivo del usuario.
- Integración en extensiones de navegador o PWA: incorporar el modelo como componente de una extensión que analice gráficos de bolsa directamente en la página, sin backend.
- Benchmarking de pipelines ONNX: usar los artefactos como referencia para medir el rendimiento de `onnxruntime-web` en distintos navegadores y dispositivos, dado que se documentan métricas de paridad reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de predicción (tipo MMLU, HumanEval o GSM8K, no aplicables) en la información disponible. Los únicos datos numéricos son las métricas de paridad de la exportación ONNX respecto al modelo original:

| Artefacto | Cuantizacion | Tamano | Metrica de paridad |
|---|---|---|---|
| `tokenizer_encode.onnx` | FP32 | ~8,0 MB | 100,0 % paridad exacta en tokenización BSQ |
| `tokenizer_decode.onnx` | FP32 | ~8,0 MB | MAE de reconstrucción 0,00000 |
| `kronos_decode_s1.onnx` | QUInt8 dinámica | ~3,8 MB | Similitud coseno 0,99989; Top-1 100 % |
| `kronos_decode_s2.onnx` | QUInt8 dinámica | ~0,8 MB | Similitud coseno 1,00000; Top-1 100 % |

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el conjunto completo de artefactos ONNX ocupa aproximadamente 20,6 MB en disco y una fracción de eso en memoria durante la inferencia.
- GPU recomendadas: no se requieren; el modelo está diseñado para ejecutarse en CPU mediante WebAssembly en el navegador.
- Cabe en cualquier GPU consumer e incluso en dispositivos móviles y navegadores de gama baja, dado el tamaño de 4,1 M de parámetros.
- Opciones de despliegue: `onnxruntime-web` (objetivo principal), `onnxruntime` en Python/C++ para servidor, y potencialmente otros runtimes compatibles con ONNX.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del navegador, del dispositivo y de la implementación WASM.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (series temporales financieras de tamaño reducido exportados a ONNX para navegador). El propio modelo base NeoQuasar/Kronos-mini podría considerarse la alternativa directa, pero no se dispone de sus especificaciones completas ni de benchmarks para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Artefacto derivado con cero descargas y cero likes en el momento de la consulta; no ha sido validado por la comunidad.
- No se documentan sesgos, pero al tratarse de un modelo financiero entrenado sobre datos históricos de mercado, puede reproducir patrones y sesgos presentes en esos datos.
- Riesgo de alucinación en el sentido de generar proyecciones de precios plausibles pero sin valor predictivo real; no debe usarse para decisiones de inversión.
- No se especifican limitaciones de contexto ni de idioma porque el modelo no es lingüístico; su ámbito es exclusivamente numérico y de series temporales.
- Licencia MIT permisiva, que permite uso comercial y modificación, pero se recomienda verificar la licencia del modelo base NeoQuasar/Kronos-mini y del tokenizador original.
- La model card no documenta el proceso de entrenamiento, la composición del dataset ni las métricas de rendimiento predictivo, lo que limita la evaluación de su calidad.
- El repositorio indica un tamaño de 0,0 GB, lo que sugiere que los artefactos podrían no estar efectivamente alojados o que la métrica no se ha actualizado; conviene verificar la disponibilidad de los archivos antes de integrarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JONATHAN-74/kronos-mini-onnx
- Modelo base Kronos-mini: https://huggingface.co/NeoQuasar/Kronos-mini
- Tokenizador base Kronos-Tokenizer-2k: https://huggingface.co/NeoQuasar/Kronos-Tokenizer-2k
- Documentación de onnxruntime-web: https://onnxruntime.ai/docs/tutorials/web/
- Proyecto tw-stock-analyzer: no disponible (mencionado en la model card sin enlace)
