# mradermacher/Shakk-Dawn-9B-i1-GGUF

## Resumen

Shakk-Dawn-9B-i1-GGUF es la colección de cuantizaciones GGUF en formato imatrix del modelo base Fluqxo/Shakk-Dawn-9B, un modelo multimodal de 9.197.093.888 parámetros (aproximadamente 9,2 B) publicado por el usuario mradermacher. El modelo base está orientado a conversación, visión y tool calling, y según sus etiquetas declara soporte para seis idiomas (portugués, inglés, español, alemán, francés y chino) y haber pasado por una fase de DPO (Direct Preference Optimization).

La relevancia de este repositorio es práctica: ofrece el modelo en decenas de niveles de cuantización GGUF (desde IQ1_S de 3,1 GB hasta Q6_K de 7,7 GB) generados con imatrix, lo que permite ejecutar un modelo multimodal de casi 10 B en GPUs de consumo y en CPU mediante llama.cpp u Ollama. La licencia es Apache 2.0, lo que facilita el uso comercial sin restricciones adicionales.

El repositorio ocupa 114,7 GB en total porque incluye todas las variantes de cuantización, no porque el modelo requiera ese espacio: la variante recomendada para uso general (i1-Q4_K_M) pesa 5,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje); detalles internos no disponibles |
| Parametros totales | 9.197.093.888 (~9,2 B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF imatrix (i1): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; también existe repositorio estático con cuantizaciones estáticas y mmproj |
| Idiomas soportados | pt, en, es, de, fr, zh (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base original en formato transformers/safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su naturaleza multimodal con soporte de visión y tool calling. Los metadatos indican que se trata de un transformer de aproximadamente 9,2 B de parámetros, con etiquetas que confirman capacidades de visión y function calling. La presencia de la etiqueta "dpo" en la model card sugiere que el modelo base fue ajustado mediante Direct Preference Optimization tras el entrenamiento supervisado, aunque no se especifican los detalles del dataset, el número de tokens de entrenamiento ni la composición de los datos.

El valor técnico añadido de este repositorio concreto es la cuantización con imatrix (importance matrix): mradermacher genera una matriz de importancia a partir de datos de calibración y la aplica al proceso de cuantización, lo que mejora la calidad de los cuantizados de baja precisión (especialmente los de la familia IQ) frente a la cuantización estática tradicional. El repositorio incluye el propio fichero imatrix (0,1 GB) para que los usuarios puedan generar sus propias cuantizaciones. Al ser un modelo de visión, los ficheros mmproj necesarios para el procesamiento de imágenes se encuentran en el repositorio estático hermano (mradermacher/Shakk-Dawn-9B-GGUF).

## Capacidades

- Generación de texto conversacional multi-turno, según la etiqueta "conversational".
- Procesamiento de imágenes y visión: el modelo está etiquetado como "multimodal" y "vision"; requiere los ficheros mmproj del repositorio estático para funcionar con llama.cpp.
- Tool calling / function calling: etiqueta "tool-calling" explícita en la model card.
- Razonamiento y matemáticas: no se documentan capacidades específicas ni benchmarks.
- Multilingüismo: declarado soporte para portugués, inglés, español, alemán, francés y chino.
- Ajuste por preferencias (DPO): etiqueta "dpo" en los metadatos del modelo base.
- Compatibilidad con endpoints: etiqueta "endpoints_compatible" en el Hub.
- Capacidades de agente multi-paso: no documentadas de forma explícita, aunque el soporte de tool calling es un requisito habitual para ello.

## Casos de uso

- Atención al cliente con entrada de imágenes: un asistente que recibe capturas de pantalla o fotos de productos y responde en español, inglés o portugués. La cuantización Q4_K_M (5,9 GB) permite desplegarlo en una RTX 4090 o incluso en una RTX 3090 con margen para el contexto.
- Extracción de información de documentos escaneados: el modelo puede procesar imágenes de facturas, formularios o recibos y devolver campos estructurados mediante tool calling, integrándose en un pipeline de automatización documental.
- Automatización de agentes con herramientas: gracias al soporte de function calling, puede conectarse a APIs externas (calendario, bases de datos, búsqueda) en flujos de agentes con múltiples pasos, ejecutándose en local para evitar enviar datos sensibles a la nube.
- Asistente de accesibilidad en local: descripción de imágenes y respuesta a preguntas sobre contenido visual en dispositivos con GPU de consumo, útil para usuarios que necesitan privacidad y no quieren depender de servicios en la nube.
- Chat multilingüe para soporte técnico en Europa: el soporte declarado de español, alemán, francés, inglés y portugués lo hace adecuado para equipos de soporte con clientes en varios países, con una única instancia cuantizada en Q5_K_M (6,8 GB).
- Prototipado e investigación de modelos multimodales: la disponibilidad de cuantizaciones desde 3,1 GB (IQ1_S) hasta 7,7 GB (Q6_K) permite experimentar con distintos compromisos calidad/tamaño en hardware modesto, y el fichero imatrix incluido facilita generar cuantizaciones propias adaptadas a un dominio concreto.
- Despliegue en CPU o equipos sin GPU dedicada: las variantes Q3_K_M (4,9 GB) o Q4_K_S (5,6 GB) son ejecutables con llama.cpp en CPU con 16-32 GB de RAM, cubriendo escenarios de edge computing o servidores sin acelerador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin KV cache): IQ1_S ~3,1 GB; IQ2_M ~3,9 GB; IQ3_M ~4,7 GB; Q4_K_M ~5,9 GB; Q5_K_M ~6,8 GB; Q6_K ~7,7 GB. Hay que añadir entre 1 y 3 GB adicionales para el contexto, el KV cache y, en el caso de visión, los ficheros mmproj.
- GPU recomendadas: RTX 4090 (24 GB) ejecuta cómodamente Q6_K con contexto amplio; RTX 3090 (24 GB) y RTX 4080 (16 GB) ejecutan Q4_K_M y Q5_K_M sin problemas; RTX 4060 Ti (16 GB) o RTX 3060 (12 GB) son suficientes para Q4_K_S o IQ4_XS.
- Cabe en GPU de consumo: sí, desde tarjetas de 8 GB con cuantizaciones IQ2/IQ3 hasta 24 GB con Q6_K. En 8 GB, Q3_K_M (4,9 GB) o IQ3_M (4,7 GB) dejan margen para contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y cualquier runtime compatible con GGUF. Para visión es necesario cargar el mmproj del repositorio estático. vLLM y TGI no consumen GGUF directamente; para esos motores habría que usar el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Como referencia cualitativa, la model card marca Q4_K_M como "fast, recommended" y Q4_0 como "fast, low quality", sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shakk-Dawn-9B (este, GGUF i1) | ~9,2 B | No disponible | Sí | Apache 2.0 | GGUF imatrix y estático en HF |
| Qwen2.5-VL-7B | ~7 B | No disponible en esta ficha | Sí | Apache 2.0 (según versión) | HF, GGUF de terceros |
| Llama 3.2 11B Vision | ~11 B | No disponible en esta ficha | Sí | Llama 3.2 Community License | HF, GGUF de terceros |
| Gemma 3 12B | ~12 B | No disponible en esta ficha | Sí | Gemma Terms of Use | HF, GGUF de terceros |

La comparación cuantitativa de rendimiento no es posible porque no se han publicado benchmarks para Shakk-Dawn-9B en la información disponible. Frente a las alternativas, su ventaja diferencial es la licencia Apache 2.0 pura (sin cláusulas de uso aceptable adicionales como las de Llama o Gemma) y la disponibilidad inmediata de cuantizaciones imatrix de alta calidad en un rango muy amplio de tamaños.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo entrenado con datos web es esperable un sesgo similar al de otros modelos de su clase, pero no hay evaluación publicada.
- Riesgo de alucinación: no cuantificado; no hay benchmarks ni evaluaciones de fidelidad. En tareas de visión y tool calling conviene validar las salidas en producción.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada, lo que impide planificar despliegues con requisitos de ventana larga. El soporte multilingüe es declarado por el autor pero no hay evaluación por idioma; el español figura entre los seis idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y sin garantías; no impone restricciones de uso aceptable adicionales.
- Caveats para producción: las cuantizaciones por debajo de Q4 (especialmente IQ1, IQ2 y Q2_K) degradan notablemente la calidad; la propia model card desaconseja Q2_K_S ("very low quality") y marca IQ1_S como "for the desperate". Para visión es imprescindible descargar los ficheros mmproj del repositorio estático, no incluidos en este repositorio. El modelo base tiene muy pocas descargas y ningún like en el Hub, por lo que carece de validación comunitaria amplia. Los ficheros GGUF son de un tercero (mradermacher) y no del autor original del modelo.

## Enlaces

- Repositorio GGUF imatrix: https://huggingface.co/mradermacher/Shakk-Dawn-9B-i1-GGUF
- Repositorio GGUF estático (incluye mmproj): https://huggingface.co/mradermacher/Shakk-Dawn-9B-GGUF
- Modelo base: https://huggingface.co/Fluqxo/Shakk-Dawn-9B
- Página de descarga del cuantizador: https://hf.tst.eu/model#Shakk-Dawn-9B-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Comparativa de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
