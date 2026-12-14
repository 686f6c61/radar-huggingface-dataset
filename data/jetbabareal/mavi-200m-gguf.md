# jetbabareal/mavi-200m-gguf

## Resumen

Mavi-200M-SFT GGUF es la version cuantizada en formato GGUF del modelo jetbabareal/mavi-200m-sft, un modelo de lenguaje conversacional en turco de aproximadamente 197,4 millones de parametros, disenado por el autor jetbabareal para despliegue ligero y a escala movil. El modelo resuelve el problema de disponer de un asistente conversacional en turco que pueda ejecutarse en dispositivos con recursos muy limitados, como telefonos iPhone o equipos de escritorio sin GPU dedicada.

La relevancia de esta publicacion radica en que ofrece cuatro niveles de cuantizacion (Q4_K_M, Q6_K, Q8_0 y F16) empaquetados con el layout de metadatos de Qwen3 para garantizar compatibilidad directa con llama.cpp, LM Studio, Ollama y aplicaciones moviles como PocketPal AI o Private LLM, evitando errores de arquitectura desconocida. El modelo base emplea una arquitectura tipo transformer con Pre-Norm RMSNorm, GQA 12/4, QK-Norm, SwiGLU, embeddings atados y BPE a nivel de byte con separacion de digitos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (Pre-Norm RMSNorm, GQA 12/4, QK-Norm, SwiGLU, embeddings atados) |
| Parametros totales | 197.435.136 (~197,4 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (recomendada en la model card) |
| Tipos de cuantizacion | Q4_K_M (4-bit), Q6_K (6-bit), Q8_0 (8-bit), F16 (16-bit) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer densa con componentes propios de la familia Qwen3: normalizacion RMSNorm previa a la atencion, atencion con query-key normalization (QK-Norm), atencion de queries agrupadas con 12 cabezas de query y 4 de key/value (GQA 12/4), activacion SwiGLU y embeddings atados entre entrada y salida. El tokenizador es BPE a nivel de byte con separacion de digitos.

Un detalle tecnico destacable es que el modelo original utiliza un esquema hibrido de RoPE con `rope_theta=10000` en la mayoria de capas y `rope_theta=1000000` en cada cuarta capa y en la capa final, ademas de un soft-capping de logits con valor 30.0. Los GGUF publicados convierten los pesos RoPE intercalados al layout NeoX/Qwen3, pero la implementacion estandar de Qwen3 en llama.cpp usa un `rope_theta` uniforme de 10000 y omite el soft-capping final, por lo que el comportamiento exacto de referencia solo se obtiene con la implementacion PyTorch original. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en turco con plantilla de chat especifica (`Kullanici:` / `Model:`).
- Razonamiento basico y respuesta a preguntas de conocimiento general dentro de los limites de un modelo de 197 M de parametros.
- Conversacion multi-turno limitada por la ventana de contexto de 1024 tokens.
- Ejecucion local en dispositivos moviles y equipos sin GPU dedicada gracias a las cuantizaciones de 4 a 8 bits.
- Compatibilidad con llama.cpp, LM Studio, Ollama y aplicaciones iOS que consumen GGUF.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Asistente conversacional en turco en aplicaciones moviles: con la cuantizacion Q4_K_M (127,4 MB) el modelo cabe en iPhone y telefonos Android, permitiendo un chatbot offline sin conexion a servidores externos.
- Prototipado rapido de interfaces conversacionales: al cargarse en llama.cpp o Ollama en cuestion de segundos, sirve para validar flujos de chat y plantillas de prompt antes de invertir en modelos mayores.
- Educacion y demos de IA local: su tamano reducido permite ejecutar el modelo en aulas o talleres con portatiles sin GPU, mostrando el ciclo completo de inferencia local.
- Generacion de texto auxiliar en turco: completado de frases cortas, reformulacion o respuestas plantilla en herramientas de productividad ligeras.
- Filtrado o clasificacion conversacional de bajo coste: al ser un modelo pequeno, puede usarse como primera capa para detectar intenciones o generar respuestas rapidas antes de derivar a un modelo mayor.
- Integracion en aplicaciones de escritorio tipo LM Studio: usuarios que necesitan un asistente en turco sin depender de la nube pueden desplegarlo con Q8_0 (201,4 MB) para una calidad casi sin perdida.
- Investigacion sobre cuantizacion y despliegue movil: comparar el impacto de Q4_K_M, Q6_K, Q8_0 y F16 en un modelo de ~200 M permite estudiar degradaciones de calidad en entornos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~130 MB (Q4_K_M) y ~380 MB (F16), incluyendo overhead de contexto de 1024 tokens.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) puede ejecutarlo con holgura.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y en telefonos moviles modernos (iPhone y Android de gama media-alta).
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), LM Studio, Ollama, aplicaciones iOS como PocketPal AI o Private LLM, y cualquier runtime compatible con GGUF y arquitectura Qwen3.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; por el tamano del modelo se espera inferencia en tiempo real en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Mavi-200M-SFT GGUF | ~197,4 M | 1024 | Turco | Apache 2.0 | GGUF |
| Qwen3-0.6B | ~600 M | no disponible en esta ficha | Multilingue | Apache 2.0 | safetensors / GGUF |
| SmolLM2-135M | ~135 M | no disponible en esta ficha | Ingles principalmente | Apache 2.0 | safetensors / GGUF |

No se dispone de datos de rendimiento comparativo publicados para Mavi-200M-SFT; la comparativa se limita a parametros, contexto, idiomas, licencia y formato. La principal diferencia de Mavi-200M-SFT es su especializacion en turco y su empaquetado GGUF listo para movil.

## Limitaciones y advertencias

- Modelo de ~197 M de parametros: capacidad de razonamiento y conocimiento factual muy limitada; riesgo alto de alucinacion en preguntas complejas.
- Contexto de solo 1024 tokens: no apto para documentos largos ni conversaciones extensas sin truncado.
- Entrenado exclusivamente en turco: el rendimiento en castellano, ingles u otros idiomas sera deficiente.
- La cuantizacion a Qwen3 en llama.cpp no reproduce exactamente el `rope_theta` hibrido ni el soft-capping de logits del modelo original; para maxima fidelidad debe usarse la implementacion PyTorch de jetbabareal/mavi-200m-sft.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el comportamiento en produccion.
- Sin datos de sesgos, composicion del dataset ni evaluaciones de seguridad publicadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: modelo muy reciente y sin validacion comunitaria.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/jetbabareal/mavi-200m-gguf
- Modelo base (SFT): https://huggingface.co/jetbabareal/mavi-200m-sft
