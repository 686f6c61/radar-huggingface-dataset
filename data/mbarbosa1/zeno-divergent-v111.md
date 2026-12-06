# mbarbosa1/zeno-divergent-v111

## Resumen

Zeno v1.11 es una red neuronal de 15,9 millones de parámetros desarrollada por el autor independiente mbarbosa1 (bajo la marca Zeno Divergent) que no genera pronósticos, sino que evalúa y corrige los pronósticos de terceros. Dado un panel de hasta 11 predictores (modelos, multitudes, expertos o agentes de IA) junto con sus rangos declarados, señales de contexto y el texto de la pregunta, el modelo devuelve un pronóstico corregido, una advertencia de fallo confiado y una puntuación de sorpresa respecto a una referencia nombrada. Se trata, por tanto, de un "modelo de modelos" orientado a la calibración y la detección de sobreconfianza.

La relevancia del modelo reside en su enfoque agnóstico al dominio: una única red entrenada sobre 19 campos distintos (desde meteorología hasta criptomonedas, energía o salud) que normaliza cada caso sobre el propio panel, de modo que la misma red procesa grados, megavatios y probabilidades sin necesidad de pesos específicos por campo. En la evaluación sobre datos retenidos, mejora la referencia entre un +9% y un +25% según el campo, y transfiere a un dominio nunca visto en entrenamiento (hospitalizaciones por COVID) con una mejora del +17%.

La arquitectura es propietaria en su implementación, aunque el autor la describe como un núcleo compartido de 15,9M de parámetros que consume hasta 128 tokens de texto de pregunta y 7 señales de contexto. Se distribuye con pesos en PyTorch, safetensors y ONNX (con una diferencia máxima de 6,0e-08 frente a PyTorch), bajo licencia Apache 2.0, e incluye un servidor MCP público para auditar pronósticos de forma remota.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal propietaria de núcleo compartido (no se especifica si es transformer); entrada de panel de pronosticadores + texto + señales de contexto |
| Parametros totales | 15.928.714 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 128 tokens de texto de pregunta; hasta 11 pronosticadores por caso y 7 señales de contexto |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (procesa texto de pregunta, presumiblemente en inglés; no se declara) |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (`weights.pt`), safetensors (`model.safetensors`), ONNX (`model.onnx`) |

## Arquitectura y entrenamiento

El modelo se describe como un "modelo de modelos": una única red de 15,9M de parámetros que no necesita la física subyacente ni los datos de mercado, sino que aprende de los propios pronósticos: su acuerdo, dispersión, historial y formulación textual. Cada caso se centra y escala sobre el propio panel de pronosticadores, lo que permite que la misma red procese magnitudes heterogéneas (grados, megavatios, probabilidades). La entrada incluye hasta 11 pronosticadores, sus rangos declarados, 7 señales de contexto (campo, horizonte, momento temporal) y 128 tokens de texto de la pregunta. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, aunque se mencionan 19 campos y 185.168 resultados de entrenamiento.

El autor documenta varias lecciones del entrenamiento: el límite superior de escala de resultados afecta a menos del 1% de los casos (1.653 de 185.168); los casos con un solo pronosticador eran el punto débil, y añadirlos elevó los resultados truncados de 1.653 a 22.287 porque la escala colapsa sin panel; y el entrenamiento es exactamente reproducible (un control reentrenado coincidió bit a bit con los pesos publicados). No se especifica si hubo RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Corrección de pronósticos: recibe un panel de pronosticadores y devuelve un pronóstico corregido con mejora medida sobre la referencia.
- Detección de fallo confiado: emite una advertencia cuando el panel probablemente está equivocado con exceso de confianza.
- Puntuación de sorpresa: calcula una sorpresa relativa a una referencia nombrada.
- Procesamiento de texto de la pregunta: incorpora 128 tokens de formulación; en 1.623 preguntas no vistas, ocultar el texto empeoró el error 1,31 veces.
- Generalización entre dominios: una sola red para 19 campos, sin copias por campo.
- Transferencia a dominios no vistos: evaluado en hospitalizaciones por COVID con +17% de mejora sin entrenamiento previo en ese campo.
- Integración como agente: servidor MCP público en `https://zenodivergent.dev/mcp` para auditar cualquier pronóstico.
- Exportación a ONNX: inferencia portable con diferencia máxima de 6,0e-08 frente a PyTorch.
- No soporta campos fuera de alcance: el MCP marca como no soportados los campos problemáticos (estado del mar, meteorología de una sola pasada, viento en aire y miembros individuales de ensemble) en lugar de adivinar.

## Casos de uso

- Auditoría de pronósticos de agentes de IA: un agente que responde "¿ocurrirá X antes de Y?" con una probabilidad puede enviar su respuesta al MCP de Zeno para obtener una corrección y una advertencia de sobreconfianza antes de mostrarla al usuario.
- Predicción meteorológica por ensembles: con 6.542 casos evaluados y +15% de mejora, se usa para corregir la salida agregada de ensembles meteorológicos y detectar cuándo el ensemble es confiadamente erróneo.
- Previsión de demanda energética: con 1.271 casos y +16% de mejora, corrige paneles de pronosticadores de demanda y señala casos de alta incertidumbre no declarada.
- Pronóstico de precios de criptomonedas: con 428 casos y +25% de mejora, ajusta predicciones de paneles de modelos o expertos en mercados volátiles.
- Salud pública y epidemiología: transferencia demostrada a hospitalizaciones por COVID (+17% en 5.726 casos) sin entrenamiento previo, útil para corregir paneles de expertos en nuevas crisis sanitarias.
- Mercados de predicción y crowdsourcing: agregación calibrada de probabilidades de multitudes, corrigiendo la sobreconfianza típica de los paneles y emitiendo puntuaciones de sorpresa.
- Evaluación de modelos de forecasting en producción: capa de control de calidad que audita las salidas de otros modelos antes de que se consuman en decisiones, con salida en Markdown vía MCP.

## Benchmarks y rendimiento

Resultados sobre datos retenidos (skill = mejora sobre el pronóstico de referencia; rangos al 99,17% con corrección de Bonferroni sobre 6 campos):

| Campo | Skill | Rango | Casos |
|---|---|---|---|
| Precios de criptomonedas | +25% | +8% a +34% | 428 |
| Demanda energética | +16% | +13% a +18% | 1.271 |
| Meteorología (ensembles) | +15% | +12% a +17% | 6.542 |
| Meteorología (historial) | +9% | +6% a +15% | 286 |
| Hospitalizaciones por COVID (nunca entrenado) | +17% | +9% a +23% | 5.726 |

Prueba de ablación sobre el texto de la pregunta: en 1.623 preguntas no vistas, ocultar la formulación empeoró el error 1,31 veces. Campos con pérdidas medidas (fuera de alcance): estado del mar, meteorología de una sola pasada; viento en aire y miembros individuales de ensemble fueron peores en una muestra de 40 días. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, dado que el modelo no es de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 15,9M de parámetros en fp32 ocupa aproximadamente 64 MB de pesos, más el overhead de runtime. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; no requiere A100 ni H100. Funciona en CPU sin problema.
- Cabe en GPU consumer: sí, en cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.), e incluso en CPU y dispositivos embebidos.
- Opciones de despliegue: PyTorch nativo, safetensors, ONNX Runtime, y el servidor MCP público en `https://zenodivergent.dev/mcp`. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, la inferencia es de milisegundos en GPU y de decenas de milisegundos en CPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Zeno v1.11 ocupa una categoría poco poblada (meta-forecasting o calibración de pronósticos) y no se han identificado alternativas directas con parámetros, contexto y licencia comparables en la información disponible.

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zeno v1.11 | 15,9M | 128 tokens de texto + panel de 11 pronosticadores | Corrección y auditoría de pronósticos | Apache 2.0 | Hugging Face, ONNX, MCP |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Alcance limitado: el propio autor declara que el modelo rinde peor en estado del mar, meteorología de una sola pasada, viento en aire y miembros individuales de ensemble; el MCP los marca como no soportados.
- Dependencia de rangos declarados: los paneles que no declaran incertidumbre (mar, energía, historial) degradan el rendimiento, según el autor.
- Casos con un solo pronosticador: punto débil reconocido; la escala colapsa sin panel y el sucesor planea corregirlo con un suelo basado en la dispersión típica del campo.
- Texto de la pregunta necesario: ocultar la formulación empeora el error 1,31 veces, por lo que el modelo no es puramente numérico.
- Idiomas: no se declara soporte multilingüe; el procesamiento de texto parece orientado al inglés.
- Riesgo de alucinación: no evaluado en la información disponible; el modelo emite advertencias de fallo confiado, pero no se documenta su tasa de falsos positivos o negativos.
- Sesgos: no documentados en la información disponible; al aprender de paneles de pronosticadores, puede heredar sesgos de esos paneles.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios fuera de los 19 campos entrenados.
- Reproducibilidad: el autor afirma que el entrenamiento es exactamente reproducible, pero no se publican los datos de entrenamiento, lo que limita la verificación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/mbarbosa1/zeno-divergent-v111
- Demo en Spaces: https://huggingface.co/spaces/mbarbosa1/zeno-v111
- Servidor MCP: https://zenodivergent.dev/mcp
- Endpoint de auditoría: https://zenodivergent.dev/mcp/audit
- Sitio del proyecto: https://zenodivergent.dev
- Repositorio alternativo citado en el código: ZenoDivergent/zeno-divergent-v111
