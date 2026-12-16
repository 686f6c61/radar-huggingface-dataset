# nazotelif/turkllm

## Resumen

TürkLLM 1.0 es un modelo de lenguaje de tipo GPT para turco, desarrollado por el usuario nazotelif, con 17,3 millones de parámetros. Su rasgo principal es que está disenado para ejecutarse en el propio dispositivo y en el navegador: los pesos se distribuyen como `model.bin` exportado en int8 para un runtime de navegador, y el repositorio incluye el manifiesto `model.json` y el tokenizer, aunque no el código de entrenamiento ni la aplicación web. La librería declarada en Hugging Face es `mlx`, orientada a Apple Silicon, lo que encaja con el enfoque de inferencia local.

El modelo se entrenó con texto de la Wikipedia en turco y está etiquetado únicamente para el idioma turco, con licencia MIT. Su relevancia es acotada pero clara: ocupa el nicho de los modelos de lenguaje muy pequenos y ejecutables sin GPU dedicada, útiles como base para prototipos, demos en navegador o experimentos de entrenamiento de bajo coste en una lengua con menos recursos que el inglés. No es un modelo de propósito general de alto rendimiento, sino una pieza de infraestructura mínima y abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT (transformer decoder-only; detalles internos no disponibles) |
| Parametros totales | 17,3 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (pesos exportados en `model.bin`); otras cuantizaciones no disponibles |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | `model.bin` (int8) con manifiesto `model.json`; repositorio en librería MLX |

## Arquitectura y entrenamiento

La model card describe el modelo como un GPT pequeno de 17,3 millones de parámetros, con arquitectura de transformer decoder-only. No se publican detalles sobre número de capas, dimensión del modelo, número de cabezas de atención, tipo de tokenizer ni función de activación. Tampoco se indica la longitud de contexto máxima.

El entrenamiento se realizó con datos preparados a partir del texto de la Wikipedia en turco. No se especifica el número de tokens procesados, la composición exacta del conjunto de datos, ni si hubo fases de ajuste fino supervisado, RLHF o DPO. Tampoco se documentan innovaciones técnicas como atención lineal o decodificación especulativa. La exportación de pesos en int8 para runtime de navegador es el único detalle de despliegue destacado.

## Capacidades

- Generación de texto en turco, orientada a completar y continuar texto.
- Modelo de lenguaje base: no se documentan capacidades específicas de razonamiento, matemáticas o código.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al turco según la metadata del modelo.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Ejecución local en dispositivo y en navegador mediante pesos int8 y manifiesto `model.json`.

## Casos de uso

- Autocompletado y continuación de texto en turco en aplicaciones web ligeras: el modelo puede cargarse en el navegador con los pesos int8 y ofrecer sugerencias de texto sin enviar datos a un servidor.
- Demo educativa de entrenamiento e inferencia de modelos de lenguaje: al ser un modelo de 17,3 M de parámetros con código y tokenizer accesibles, sirve para ilustrar el ciclo completo de un LLM pequeno sobre Wikipedia en turco.
- Prototipado de asistentes de texto en turco para entornos con recursos muy limitados: cabe en cualquier portátil o incluso en el navegador, sin GPU dedicada.
- Generación de texto en aplicaciones offline o de privacidad estricta: al ejecutarse localmente, el texto del usuario no sale del dispositivo.
- Filtrado o generación de borradores en herramientas de escritura en turco: útil para completar frases o generar variantes de texto breve.
- Base para experimentos de ajuste fino o destilación en turco: el tamano reducido permite reentrenar o adaptar el modelo con presupuestos de cómputo mínimos.
- Investigación sobre modelos de lenguaje de bajo recurso: referencia abierta para comparar el comportamiento de modelos diminutos en turco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB con pesos int8 (17,3 M de parámetros); no se publica una cifra oficial.
- GPU recomendadas: no disponible; el modelo está pensado para CPU y para runtime de navegador, no requiere GPU.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y en CPU convencional; también en Apple Silicon mediante la librería MLX.
- Opciones de despliegue: runtime de navegador con `model.bin` y `model.json`; MLX en Apple Silicon; otras opciones (llama.cpp, Ollama, vLLM, TGI) no están documentadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia cualitativa, el propio autor publica una variante denominada TürkLLM 1.0 Lite, cuyas especificaciones no se detallan en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TürkLLM 1.0 | 17,3 M | no disponible | MIT | Hugging Face (nazotelif/turkllm) |
| TürkLLM 1.0 Lite | no disponible | no disponible | no disponible | Hugging Face (nazotelif/turkllm-1.0-lite) |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo muy pequeno (17,3 M de parámetros): la calidad y la coherencia del texto generado serán limitadas en comparación con modelos de miles de millones de parámetros.
- Riesgo alto de alucinación y de generar texto gramaticalmente plausible pero factualmente incorrecto.
- Entrenado únicamente con texto de Wikipedia en turco: el dominio cubierto es enciclopédico y el registro, formal; puede fallar en conversación, código, matemáticas o jerga.
- Solo soporta turco según la metadata; no hay evidencia de capacidades multilingües.
- No se documenta la longitud de contexto, por lo que no se puede garantizar el manejo de entradas largas.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y sin garantía; conviene revisar los términos completos antes de integrarlo en producción.
- El repositorio no incluye el código de entrenamiento ni la aplicación web, lo que dificulta reproducir el entrenamiento.
- El repositorio figura con 0,0 GB de tamano y 0 descargas en el momento de la consulta; la disponibilidad y el mantenimiento no están garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/nazotelif/turkllm
- TürkLLM 1.0 Lite: https://huggingface.co/nazotelif/turkllm-1.0-lite
- Sitio en vivo: https://turkllm.vercel.app
