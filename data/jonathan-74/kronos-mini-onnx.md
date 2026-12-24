# JONATHAN-74/kronos-mini-onnx

## Resumen

Kronos-mini ONNX es una exportación a formato ONNX del modelo Kronos-mini de NeoQuasar, junto con su tokenizador Kronos-Tokenizer-2k, preparada por el usuario JONATHAN-74 para ejecución de inferencia en el navegador mediante `onnxruntime-web` (WebAssembly). El modelo pertenece a la familia Kronos, orientada al análisis de series temporales financieras y, más concretamente, a la modelización de velas japonesas (candlestick) para mercados como el de acciones. No es un modelo de lenguaje generalista: su dominio es la predicción y el análisis de series temporales financieras tokenizadas.

La relevancia de esta exportación radica en que permite inferencia sin servidor (zero-server) directamente en el cliente, lo que facilita integrar capacidades de análisis financiero en aplicaciones web sin depender de infraestructura backend. El paquete completo ocupa 19,65 MB, un tamaño reducido que encaja con el despliegue en navegador. Incluye además una corrección upstream (issue #423) que afecta al cálculo de posiciones RoPE en la atención cruzada del decodificador `decode_s2`.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado datos sobre arquitectura interna, número de parámetros, contexto o idiomas en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Kronos; el paquete incluye un decodificador con atención cruzada y RoPE, segun la correccion #423) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportacion ONNX; el tamano total del paquete es 19,65 MB) |
| Idiomas soportados | no disponible (modelo de series temporales, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnxruntime-web`, WebAssembly) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Kronos-mini. La model card de esta exportación menciona que el modelo emplea atención cruzada en el decodificador `decode_s2` y posiciones RoPE (Rotary Position Embeddings), y que la exportación incorpora la corrección upstream #423: en lugar de colapsar todas las posiciones a 0, se aplican posiciones RoPE reales `0..L-1` a las claves de contexto y la posición `L-1` a la consulta de un solo paso `s1_sample`. Este detalle indica un diseño autorregresivo con decodificación paso a paso sobre contexto tokenizado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO. El modelo base es NeoQuasar/Kronos-mini y el tokenizador asociado es NeoQuasar/Kronos-Tokenizer-2k, que sugiere un vocabulario de 2.000 tokens orientado a la representación de velas y eventos de mercado.

## Capacidades

- Análisis y modelización de series temporales financieras en formato de velas japonesas (candlestick).
- Tokenización específica de eventos de mercado mediante Kronos-Tokenizer-2k.
- Inferencia en navegador mediante `onnxruntime-web` y WebAssembly, sin servidor.
- Decodificación autorregresiva con atención cruzada y RoPE corregido (issue #423).
- Integración pensada para la aplicación `tw-stock-analyzer`.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos especiales como visión o audio.

## Casos de uso

- Análisis de velas en aplicaciones web cliente: el modelo puede ejecutarse íntegramente en el navegador vía `onnxruntime-web`, permitiendo mostrar predicciones o análisis de candlestick sin enviar datos del usuario a un servidor, lo que resulta adecuado por privacidad y por eliminar costes de backend.
- Integración en `tw-stock-analyzer`: es el caso de uso declarado por el autor; el paquete ONNX se carga directamente en la aplicación para analizar series de acciones taiwanesas o de otros mercados.
- Prototipado y demos sin infraestructura: al ocupar 19,65 MB y ejecutarse en WASM, permite publicar demos estáticas (por ejemplo en GitHub Pages) que analicen series financieras sin aprovisionar GPU ni servidor.
- Educación y experimentación: investigadores pueden inspeccionar el comportamiento del modelo Kronos-mini en el navegador con herramientas de desarrollo, sin montar un entorno Python.
- Análisis exploratorio de series históricas: el modelo puede procesar secuencias de velas tokenizadas para generar representaciones o predicciones sobre la evolución del precio.
- Evaluación de paridad numérica: el `manifest.json` incluye métricas de paridad multi-longitud, útil para validar que la exportación ONNX reproduce fielmente el modelo original antes de integrarla en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que el `manifest.json` incluye métricas de paridad multi-longitud, pero no se proporcionan valores concretos.

## Requisitos de hardware

- VRAM estimada: no disponible; el paquete ONNX ocupa 19,65 MB, por lo que la huella en memoria es reducida y compatible con ejecución en CPU/WASM.
- GPU recomendadas: no aplica para el modo principal (navegador con `onnxruntime-web` sobre WebAssembly); no se especifican requisitos de GPU.
- Compatibilidad con GPU de consumo: no disponible; el diseño está orientado a ejecución en cliente sin GPU dedicada.
- Opciones de despliegue: `onnxruntime-web` (WebAssembly) en navegador; también podría ejecutarse con ONNX Runtime en otros entornos, aunque no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa con alternativas de la misma categoría (modelos de series temporales financieras exportados a ONNX para navegador). Los modelos base citados (NeoQuasar/Kronos-mini y NeoQuasar/Kronos-Tokenizer-2k) son los predecesores directos de esta exportación, no alternativas comparables.

## Limitaciones y advertencias

- Modelo de dominio específico (series temporales financieras); no es un modelo de lenguaje general y no debe usarse para tareas de texto, código o conversación.
- No se dispone de información sobre sesgos, tasas de alucinación ni fiabilidad de las predicciones financieras; cualquier uso en decisiones de inversión debe tratarse con cautela.
- La licencia MIT permite uso comercial, pero se recomienda verificar las condiciones de los modelos base (NeoQuasar/Kronos-mini y NeoQuasar/Kronos-Tokenizer-2k) antes de desplegar en producción.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validación por parte de la comunidad.
- La corrección #423 afecta a la paridad numérica con el modelo original; es necesario revisar el `manifest.json` para confirmar que las métricas de paridad son aceptables en el caso de uso previsto.
- No se documentan limitaciones de contexto ni de idioma porque el modelo no opera sobre lenguaje natural.

## Enlaces

- Hugging Face: https://huggingface.co/JONATHAN-74/kronos-mini-onnx
- Modelo base: https://huggingface.co/NeoQuasar/Kronos-mini
- Tokenizador base: https://huggingface.co/NeoQuasar/Kronos-Tokenizer-2k
