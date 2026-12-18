# JONATHAN-74/kronos-small-onnx

## Resumen

Kronos-small ONNX es una exportación a formato ONNX de los modelos NeoQuasar/Kronos-small y NeoQuasar/Kronos-Tokenizer-base, orientada a la inferencia de series temporales financieras (velas japonesas o candlestick) directamente en el navegador mediante `onnxruntime-web` y WebAssembly, sin necesidad de servidor. El autor de la exportación es JONATHAN-74 y el modelo base pertenece al proyecto Kronos de NeoQuasar.

La relevancia de esta ficha radica en que permite ejecutar un modelo especializado en predicción de series temporales de mercado en el cliente, con un tamaño total de 39,81 MB, lo que facilita su integración en aplicaciones web como `tw-stock-analyzer`. La exportación incorpora además la corrección upstream #423, que afecta a la aplicación de posiciones RoPE en la atención cruzada del decodificador `decode_s2`.

La información pública disponible sobre esta ficha es muy limitada: el repositorio figura con 0 GB de tamaño declarado, 0 descargas y 0 likes, y no se detallan parámetros, contexto ni idiomas en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Kronos-small; el autor menciona atención cruzada con RoPE en `decode_s2`) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato ONNX; el tamaño total del export es 39,81 MB) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | ONNX (con `manifest.json` asociado) |

## Arquitectura y entrenamiento

La información proporcionada no describe la arquitectura interna del modelo base más allá de la referencia a un decodificador `decode_s2` con atención cruzada y a la aplicación de posiciones RoPE (Rotary Position Embeddings) sobre las claves de contexto (`0..L-1`) y sobre la consulta de un solo paso `s1_sample` (`L-1`). La exportación corrige el comportamiento previo, en el que todas las posiciones se colapsaban a 0 (issue upstream #423).

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO. El modelo base combina dos componentes: `NeoQuasar/Kronos-small` y `NeoQuasar/Kronos-Tokenizer-base`, este último presumiblemente un tokenizador específico para representar velas japonesas o series financieras.

## Capacidades

- Predicción y modelado de series temporales financieras en formato candlestick (velas japonesas).
- Inferencia en el navegador mediante `onnxruntime-web` y WebAssembly, sin servidor.
- Ejecución en cliente con un tamaño de export de 39,81 MB.
- Integración prevista en la aplicación `tw-stock-analyzer`.
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, visión, tool calling ni agentes.
- No se documenta soporte multilingüe ni modo de razonamiento extendido.

## Casos de uso

- Análisis técnico en el navegador: la aplicación puede cargar el modelo ONNX y generar predicciones sobre velas japonesas directamente en el cliente, evitando enviar datos de mercado a un servidor y reduciendo la latencia de red.
- Herramientas de visualización financiera offline: al ejecutarse con `onnxruntime-web`, el modelo puede integrarse en paneles web que funcionan sin backend, útil para demos, prototipos o aplicaciones de escritorio empaquetadas.
- Procesamiento de datos sensibles de mercado: al no requerir servidor, permite analizar series de precios localmente, lo que resulta adecuado cuando los datos no deben salir del dispositivo del usuario.
- Prototipado rápido de estrategias: un desarrollador puede validar hipótesis de predicción de series temporales en un cuaderno o página web sin aprovisionar infraestructura GPU.
- Integración en extensiones o widgets web: el tamaño de 39,81 MB permite incluirlo como recurso descargable en una aplicación web de análisis bursátil.
- Evaluación de la corrección RoPE #423: el export sirve como referencia para comparar el comportamiento del decodificador `decode_s2` antes y después del arreglo en tareas de predicción de un solo paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona que `manifest.json` incluye métricas de paridad multi-longitud, pero no se proporcionan valores numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el export ONNX ocupa 39,81 MB, por lo que la huella de memoria será reducida, pero no se especifica.
- GPU recomendadas: no disponible; el caso de uso principal es CPU mediante WebAssembly en el navegador.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `onnxruntime-web` (WebAssembly) en navegador; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JONATHAN-74/kronos-small-onnx | No disponible | No disponible | Series temporales financieras (candlestick) | MIT | Hugging Face (0 descargas) |
| NeoQuasar/Kronos-small | No disponible | No disponible | Series temporales financieras | No disponible en la información | Hugging Face |
| NeoQuasar/Kronos-Tokenizer-base | No disponible | No disponible | Tokenización de series financieras | No disponible en la información | Hugging Face |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Información pública muy escasa: 0 descargas, 0 likes y tamaño de repo declarado de 0,0 GB, lo que sugiere un repositorio recién creado o incompleto.
- No se documentan parámetros, contexto, idiomas ni datos de entrenamiento, lo que dificulta evaluar su idoneidad en producción.
- Riesgo de alucinación y de predicciones financieras erróneas: se trata de un modelo de series temporales aplicado a mercados, con la incertidumbre inherente a ese dominio; no debe usarse como asesoramiento financiero.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base y el tokenizador pueden tener condiciones propias no reflejadas en la información disponible.
- Dependencia de la corrección upstream #423: si se reexporta o se modifica el modelo, debe verificarse que la corrección RoPE se mantiene.
- No se documenta soporte multilingüe ni de texto general; su uso está restringido a series temporales.

## Enlaces

- Hugging Face: https://huggingface.co/JONATHAN-74/kronos-small-onnx
- Modelo base: https://huggingface.co/NeoQuasar/Kronos-small
- Tokenizador base: https://huggingface.co/NeoQuasar/Kronos-Tokenizer-base
