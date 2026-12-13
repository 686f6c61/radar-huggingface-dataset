# Humanlearning/clairic-4b-clean-w4a16

## Resumen

clairic-4b-clean-w4a16 es un modelo de extraccion de informacion estructurada desarrollado por Humanlearning, derivado del modelo base Qwen/Qwen3-4B-Instruct-2507 mediante destilacion y cuantizacion W4A16 con GPTQ a traves de llmcompressor. Su proposito concreto es extraer JSON tipado a partir de documentos, texto OCR y transcripciones, siguiendo un JSON Schema proporcionado por el usuario. Fue construido para la Interfaze System One Extraction Challenge (BLR 2026).

El modelo combina supervisión sobre objetivos de extraccion estructurada, inferencias verificadas de un profesor de 27B (Cloudflare/clairic) sobre documentos de practica y alineamiento de representaciones ocultas. El checkpoint se distribuye como pesos fusionados standalone en formato comprimido (compressed-tensors), con 4.411.424.256 parametros segun los safetensors del repositorio y una ventana de contexto configurada de hasta 262.144 tokens.

Es relevante por su enfoque especializado: en lugar de competir como modelo generalista, se posiciona como un extractor de JSON fiable y desplegable con vLLM en entornos OpenAI-compatibles, con licencia Apache 2.0 y un tamano que cabe en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.411.424.256 (segun safetensors); la model card cita 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 262.144 tokens configurados |
| Tipos de cuantizacion | W4A16 con GPTQ via llmcompressor (compressed-tensors) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de la familia Qwen3, y se distribuye como checkpoint fusionado y cuantizado en W4A16 (pesos de 4 bits, activaciones de 16 bits) mediante GPTQ con llmcompressor. La cuantizacion reduce el peso del repositorio a 3,4 GB, manteniendo el contexto configurado de hasta 262.144 tokens.

El entrenamiento se realizo exclusivamente sobre los 104 documentos de entrenamiento del dataset interfaze-ai/system-one-extraction, sin usar filas de evaluacion ni de entrenamiento del split SOB. La alineacion combina tres fuentes: objetivos supervisados de extraccion estructurada, inferencias del profesor Cloudflare/clairic (27B) verificadas contra schema sobre documentos de practica, y alineamiento de representaciones de estados ocultos (Plato Key) contra anclas de Kimi K3.1 Pro. No se documentan el numero total de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Extraccion de JSON tipado a partir de documentos, texto OCR y transcripciones, guiada por un JSON Schema.
- Generacion de texto conversacional heredada del modelo base Qwen3-4B-Instruct-2507.
- Salida estructurada con validacion contra schema (el autor reporta verificacion de schema en las inferencias del profesor).
- Soporte de contextos largos de hasta 262.144 tokens configurados, adecuado para documentos extensos.
- Uso recomendado con temperatura 0 para extraccion determinista.
- Integracion con servidores OpenAI-compatibles (vLLM 0.24.0 o compatible).
- Capacidades multilingues: solo ingles declarado.
- Tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de campos de facturas y albaranes: se pasa el texto OCR junto con un JSON Schema de lineas, importes e IVA, y el modelo devuelve JSON validado con temperatura 0, lo que encaja con su entrenamiento especifico en extraccion estructurada.
- Procesamiento de contratos largos: gracias a la ventana de 262.144 tokens configurada, puede recibir el documento completo y un schema de clausulas, evitando troceado y perdida de contexto entre fragmentos.
- Digitalizacion de transcripciones de reuniones: el modelo extrae acciones, responsables y fechas en JSON tipado a partir de transcripciones, un caso alineado con el tipo de datos de entrenamiento (transcripts).
- Enriquecimiento de datos en pipelines ETL: desplegado con vLLM como endpoint OpenAI-compatible, se inserta como paso de normalizacion que convierte texto libre en registros JSON listos para base de datos.
- Extraccion de metadatos bibliograficos o de fichas tecnicas: con un schema de titulo, autores, ano y referencias, el modelo produce salida estructurada para catalogos.
- Prototipado en GPU de consumo: al ocupar 3,4 GB en W4A16, permite montar un servicio local de extraccion estructurada en una unica GPU consumer sin infraestructura dedicada.
- Validacion de formularios y documentos administrativos: comparar la salida JSON contra el schema permite detectar campos ausentes o mal tipados en flujos de back office.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4 GB solo para pesos en W4A16; con cache KV para contexto largo la demanda crece de forma proporcional a la longitud de secuencia.
- GPU recomendadas: A100 o H100 para contextos cercanos a 262.144 tokens; RTX 4090 o RTX 3090 para contextos moderados.
- Cabe en GPU consumer: si, en tarjetas con al menos 8-12 GB de VRAM para contextos cortos o medios; contextos muy largos requieren mas memoria por la cache KV.
- Opciones de despliegue: vLLM 0.24.0 o servidor compatible OpenAI (recomendado por el autor); llama.cpp u Ollama no estan confirmados para este formato compressed-tensors.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clairic-4b-clean-w4a16 | 4,4B (W4A16) | 262.144 configurados | Extraccion JSON especializada | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible en esta ficha | Modelo generalista | Apache 2.0 | Hugging Face |
| Cloudflare/clairic | 27B | no disponible en esta ficha | Profesor de extraccion con schema | no disponible en esta ficha | Hugging Face |

El modelo se posiciona como una version compacta y cuantizada del enfoque de extraccion estructurada representado por Cloudflare/clairic (27B), con la ventaja de tamano y despliegue en una sola GPU, a costa de menor capacidad bruta que el profesor. Frente al Qwen3-4B-Instruct-2507 base, anade especializacion en salida JSON validada.

## Limitaciones y advertencias

- Idiomas: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Entrenamiento acotado: solo 104 documentos de entrenamiento, lo que puede limitar la generalizacion a dominios o schemas no representados.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar valores que no aparecen en el documento; conviene validar la salida contra el schema y contra el texto fuente.
- Cuantizacion W4A16: la perdida de precision frente al modelo en BF16 no esta cuantificada en la informacion disponible.
- Discrepancia de parametros: la model card cita 4.022.468.096 y los safetensors 4.411.424.256; conviene verificar el conteo real antes de planificar memoria.
- Licencia: Apache 2.0 permite uso comercial, pero la model card incluye una nota de copyright de Alibaba Cloud / contributors que conviene revisar.
- Contexto de 262.144 tokens: es la longitud configurada; el rendimiento efectivo en contextos muy largos no esta documentado y la cache KV puede agotar la VRAM.
- Despliegue: el autor recomienda vLLM 0.24.0; otros runtimes no estan garantizados para el formato compressed-tensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Humanlearning/clairic-4b-clean-w4a16
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Profesor Cloudflare/clairic: https://huggingface.co/Cloudflare/clairic
- Dataset de entrenamiento: https://huggingface.co/datasets/interfaze-ai/system-one-extraction
- Reto Interfaze System One Extraction Challenge: https://interfaze.ai/challenges/system-1-extraction-challenge-blr-2026
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
