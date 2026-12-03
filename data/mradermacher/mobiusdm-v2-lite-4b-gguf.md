# mradermacher/MobiusDM-v2-Lite-4B-GGUF

## Resumen

MobiusDM-v2-Lite-4B es un modelo de lenguaje de 4.022 millones de parámetros (4.022.468.096 exactamente) orientado a finanzas cuantitativas, series temporales y datos de mercado OHLCV (open, high, low, close, volume), desarrollado originalmente por MobiusQuant. Esta ficha corresponde a la versión cuantizada en formato GGUF publicada por mradermacher, que la distribuye como "static quants" del modelo base original.

El modelo se construye sobre la arquitectura Qwen3 según las etiquetas de la model card, e incorpora capacidades multimodales y de razonamiento profundo (deep-think) aplicadas al dominio cripto y financiero. Su relevancia radica en que combina un tamaño compacto de 4B con especialización vertical en análisis de series temporales financieras, lo que permite desplegarlo en hardware modesto frente a alternativas de mayor tamaño.

La versión GGUF facilita la inferencia local mediante llama.cpp y herramientas compatibles, con un rango de cuantizaciones que va desde Q2_K (1,8 GB) hasta f16 (8,2 GB). El modelo soporta los idiomas chino (zh) e inglés (en) y se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3 (según etiquetas de la model card) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (versión cuantizada); safetensors en el modelo base |

## Arquitectura y entrenamiento

La model card del repositorio cuantizado no detalla la arquitectura interna ni el proceso de entrenamiento. Las etiquetas indican que el modelo se basa en Qwen3 y que incorpora un modo de razonamiento profundo (deep-think), además de capacidades multimodales y de procesamiento de series temporales OHLCV. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas concretas como decodificación especulativa o atención lineal.

La información disponible no permite confirmar detalles sobre la tokenización, el esquema de atención ni la estrategia de alineación. Cualquier afirmación adicional sobre el entrenamiento sería especulativa y no está respaldada por los datos proporcionados.

## Capacidades

- Generación de texto y razonamiento en los idiomas chino e inglés.
- Procesamiento de datos financieros y series temporales en formato OHLCV.
- Capacidades multimodales (según etiquetas de la model card, sin detalle sobre modalidades concretas).
- Modo de razonamiento profundo (deep-think) para tareas de análisis multi-paso.
- Especialización en finanzas cuantitativas y dominio cripto.
- Soporte de conversación multi-turno (etiqueta conversational).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.

## Casos de uso

- Análisis de series temporales financieras: el modelo puede procesar secuencias OHLCV para identificar patrones de precio y volumen, dado su entrenamiento específico en datos de mercado.
- Investigación cuantitativa en cripto: útil para explorar relaciones entre indicadores técnicos y movimientos de precio en entornos de backtesting y estudio.
- Asistentes de análisis de mercado: generación de resúmenes explicativos sobre el comportamiento de un activo a partir de datos históricos estructurados.
- Extracción de razonamiento multi-paso en finanzas: el modo deep-think permite descomponer problemas de valoración o análisis de riesgo en etapas intermedias verificables.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones GGUF de 2-4 GB, puede ejecutarse en portátiles con GPU de consumo para prototipado rápido.
- Procesamiento bilingüe chino-inglés: adecuado para equipos que operan en mercados asiáticos y necesitan resúmenes o análisis en ambos idiomas.
- Integración en pipelines de datos: la etiqueta endpoints_compatible sugiere su uso detrás de APIs compatibles con OpenAI para servir consultas financieras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K: ~1,8 GB de pesos, ~2,5-3 GB de VRAM efectiva con contexto moderado.
  - Q4_K_M: ~2,6 GB de pesos, ~3,5-4,5 GB de VRAM efectiva.
  - Q8_0: ~4,4 GB de pesos, ~5,5-6,5 GB de VRAM efectiva.
  - f16: ~8,2 GB de pesos, ~9-10 GB de VRAM efectiva.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para las cuantizaciones mayores; A100/H100 solo si se requiere alto throughput en batching.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6 GB o más para cuantizaciones Q4 y Q5; 8 GB o más para Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (llama-server). vLLM y TGI no soportan GGUF de forma nativa, por lo que requerirían el modelo base en safetensors.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada que permitan una comparación rigurosa. Se indica "no disponible" para evitar inferencias sin respaldo.

| Modelo | Parámetros | Contexto | Licencia | Formato | Especialización |
|---|---|---|---|---|---|
| MobiusDM-v2-Lite-4B | 4,02B | no disponible | Apache 2.0 | GGUF / safetensors | Finanzas cuantitativas, OHLCV |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al estar entrenado en dominios financieros y en chino/inglés, puede presentar sesgos hacia esos contextos.
- Riesgo de alucinación: presente como en cualquier LLM; especialmente crítico en un modelo orientado a finanzas, donde datos inventados pueden inducir decisiones erróneas.
- Limitaciones de contexto e idioma: solo se declaran chino e inglés; el castellano no está soportado oficialmente. La longitud de contexto no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original (MobiusQuant/MobiusDM-v2-Lite-4B) por si difiere.
- Caveat para producción: esta es una cuantización estática de terceros (mradermacher); la calidad puede degradarse frente al modelo base en f16, especialmente en Q2_K y Q3. No se ofrecen cuantizaciones ponderadas/imatrix según el autor.
- No debe usarse como asesor financiero automatizado sin supervisión humana: el modelo genera texto, no garantiza exactitud en predicciones de mercado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MobiusDM-v2-Lite-4B-GGUF
- Modelo base: https://huggingface.co/MobiusQuant/MobiusDM-v2-Lite-4B
- Página de descargas del cuantizador: https://hf.tst.eu/model#MobiusDM-v2-Lite-4B-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- README de referencia sobre GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
