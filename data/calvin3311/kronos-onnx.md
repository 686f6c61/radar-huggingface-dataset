# Calvin3311/kronos-onnx

## Resumen

Kronos en ONNX es una conversión al formato ONNX de los modelos Kronos-small y Kronos-mini, junto con sus tokenizadores, desarrollada por el usuario Calvin3311. Kronos es un modelo de series temporales orientado a datos financieros (predicción de precios y comportamiento de mercado) publicado originalmente en el repositorio shiyu-coder/Kronos bajo licencia MIT. Esta conversión no entrena un modelo nuevo: empaqueta los pesos originales de NeoQuasar para que puedan ejecutarse en el navegador y en dispositivos móviles mediante onnxruntime-web.

El objetivo es habilitar la inferencia local en Kronos Studio, una demo alojada en Hugging Face Spaces que ejecuta el modelo en el propio dispositivo del usuario sin depender de servidores. Cada modelo se descompone en cuatro grafos ONNX: el codificador del tokenizador, el decodificador del tokenizador, el transformer principal con caché de clave/valor y la cabeza del segundo token. Según el autor, la conversión reproduce la inferencia en PyTorch token a token con las mismas semillas aleatorias.

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue derivado, con cero descargas y sin métricas publicadas, útil para quienes quieran integrar Kronos en aplicaciones web o móviles sin infraestructura de servidor. No es un modelo de lenguaje ni un modelo multimodal, sino un modelo de series temporales financieras.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer para series temporales con tokenizador discreto (codificador/decodificador) y cabeza de segundo token; exportado a ONNX en cuatro grafos (enc, dec, step, s2) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el grafo step usa caché de clave/valor, una posición por nueva barra) |
| Tipos de cuantización | no disponible (el autor no documenta cuantizaciones; el repo pesa 0,2 GB) |
| Idiomas soportados | no disponible (modelo de series temporales, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | ONNX (cuatro grafos por modelo: enc, dec, step, s2) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Kronos, un modelo de series temporales que discretiza las velas de mercado (barras OHLC u similares) mediante un tokenizador con codificador y decodificador, y modela la secuencia de tokens con un transformer autorregresivo. En esta conversión, el transformer se exporta con caché de clave/valor, de modo que cada nueva barra procesada cuesta una sola posición de cómputo en lugar de reprocesar toda la secuencia. La cabeza adicional `s2` genera el segundo token, lo que sugiere una decodificación en dos pasos por barra.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos pertenecen a los modelos originales de NeoQuasar y no se detallan en la model card de esta conversión. La innovación técnica destacable aquí es puramente de despliegue: la exportación a ONNX con caché de clave/valor y la verificación de equivalencia token a token frente a la inferencia en PyTorch.

## Capacidades

- Predicción de series temporales financieras: genera barras futuras a partir de un histórico de velas de mercado.
- Tokenización discreta de series temporales mediante codificador y decodificador propios.
- Inferencia autorregresiva con caché de clave/valor, una posición por barra nueva.
- Ejecución en navegador y dispositivos móviles mediante onnxruntime-web.
- Equivalencia con la inferencia en PyTorch del modelo original, según el autor.
- No dispone de tool calling, function calling, capacidades de agente ni razonamiento multi-paso.
- No dispone de capacidades multilingües, visión ni audio: no es un modelo de lenguaje.

## Casos de uso

- Demo interactiva en navegador: Kronos Studio ejecuta el modelo en el dispositivo del usuario con onnxruntime-web, de modo que las predicciones se calculan localmente sin enviar datos de mercado a un servidor.
- Aplicaciones móviles de análisis financiero: al ser ONNX, los grafos pueden integrarse en apps iOS o Android con runtimes nativos, manteniendo la inferencia offline.
- Prototipado rápido de estrategias: un desarrollador puede cargar el modelo en una página web y visualizar proyecciones de precios sobre datos históricos sin montar backend.
- Educación y divulgación: permite mostrar cómo funciona un modelo de series temporales financieras de forma reproducible en un cuaderno o demo web.
- Investigación sobre despliegue en el borde: sirve como caso de estudio de exportación de un transformer con caché de clave/valor a ONNX y su validación frente a PyTorch.
- Integración en paneles de visualización: el grafo `step` con caché permite actualizar la predicción barra a barra con coste constante, adecuado para gráficos en tiempo real en cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo completo pesa 0,2 GB, por lo que la huella en memoria es reducida y compatible con dispositivos de gama baja.
- GPU recomendadas: no disponible; el diseño apunta a CPU y ejecución en navegador mediante onnxruntime-web, sin requisitos de GPU dedicada documentados.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del artefacto, aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: onnxruntime-web (navegador), ONNX Runtime nativo (móvil y escritorio); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Kronos ONNX (esta ficha) | Series temporales financieras, exportación ONNX | no disponible | no disponible | MIT | ONNX | Hugging Face, 0 descargas |
| Kronos-small / Kronos-mini (NeoQuasar) | Series temporales financieras, PyTorch original | no disponible | no disponible | MIT | PyTorch | Hugging Face |
| Otros modelos de series temporales (p. ej. Chronos, TimesFM) | Series temporales generales | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni respuestas conversacionales.
- Riesgo de alucinación en el sentido de proyecciones financieras plausibles pero incorrectas; el propio autor advierte que no es asesoramiento de inversión.
- Sesgos potenciales derivados de los datos de mercado usados en el entrenamiento original, no documentados en esta conversión.
- Sin métricas publicadas de error (MAE, RMSE u otras) que permitan evaluar la calidad de las predicciones.
- Repositorio sin descargas ni validación comunitaria; la equivalencia con PyTorch la afirma el autor, no un tercero.
- Licencia MIT permisiva, incluido uso comercial, pero sin garantías; conviene revisar también la licencia de los pesos originales de NeoQuasar.
- No apto para producción financiera sin validación independiente y sin gestión de riesgo adecuada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Calvin3311/kronos-onnx
- Demo Kronos Studio: https://huggingface.co/spaces/Calvin3311/kronos-studio
- Repositorio original de Kronos: https://github.com/shiyu-coder/Kronos
- Pesos originales: https://huggingface.co/NeoQuasar/Kronos-small
- Pesos originales: https://huggingface.co/NeoQuasar/Kronos-mini
- Tokenizador original: https://huggingface.co/NeoQuasar/Kronos-Tokenizer-base
- Tokenizador original: https://huggingface.co/NeoQuasar/Kronos-Tokenizer-2k
