# Maksupl/glyph-3

## Resumen

Glyph 3 es un modelo de lenguaje de 98 millones de parámetros entrenado desde cero para generar texto en polaco. Lo desarrolla Maksupl, un autor individual, y destaca por un detalle poco habitual: todo el entrenamiento se realizó en una única GPU de consumo, una Radeon RX 5500 XT. El checkpoint publicado es la versión ajustada (SFT) para preguntas cortas de un solo turno en polaco, con una ventana de contexto de solo 512 tokens que incluye tanto la pregunta como la respuesta.

Arquitectónicamente es un transformer decoder-only convencional de 12 capas, 12 cabezas de atención y dimensión oculta 768, con un tokenizador SentencePiece BPE de 16.000 tokens. Procesó 1.760 millones de tokens durante el preentrenamiento, con una mezcla centrada en polaco que incluye FinetextPL-Edu, Wikipedia, literatura y actas parlamentarias, y se ajustó con 5.000 pares pregunta-respuesta.

Su relevancia es principalmente didáctica y de investigación: demuestra que es posible entrenar un modelo de lenguaje funcional desde cero con hardware muy limitado y publicarlo en formatos prácticos (GGUF para llama.cpp, SafeTensors FP32 con implementación PyTorch propia). No es un modelo de propósito general ni compite con modelos multilingües grandes; es una pieza pequeña, especializada y con limitaciones explícitas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 12 capas, 12 cabezas de atención, hidden size 768 |
| Parámetros totales | 97.654.272 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (incluye pregunta y respuesta) |
| Tipos de cuantización | F16, Q8_0, Q4_K_M (GGUF); FP32 en SafeTensors |
| Idiomas soportados | Polaco (pl) |
| Licencia | other (la model card indica que no se especifica licencia pública para los pesos; el código de referencia es MIT) |
| Formato de pesos | safetensors (FP32), GGUF (F16, Q8_0, Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estándar con 12 capas, 12 cabezas de atención y dimensión oculta 768, sin innovaciones arquitectónicas destacables (no hay MoE, atención lineal ni decodificación especulativa). El tokenizador es SentencePiece BPE con vocabulario de 16.000 tokens. La exportación a llama.cpp mapea los pesos al layout de GPT-2 y rellena con ceros las proyecciones sin sesgo, según el script de conversión incluido.

El preentrenamiento procesó 1.760 millones de tokens, principalmente en polaco, a partir de FinetextPL-Edu y datos polacos previos de Wikipedia, literatura y actas parlamentarias. Después se aplicó un ajuste supervisado (SFT) con 5.000 pares pregunta-respuesta que cubren preguntas técnicas y generales, además de ejemplos de expresión de incertidumbre; el checkpoint publicado se seleccionó en el paso 2.500. No se menciona RLHF ni DPO. La model card incluye verificaciones de exportación: para 12 preguntas en polaco, F16 coincide con FP32 en el primer token greedy en 13 de 13 casos (incluida una prompt Unicode adicional), Q8_0 en 12 de 13 y Q4_K_M en 12 de 13, con diferencias máximas de log-probabilidad entre los cinco tokens más probables de 0,005, 0,111 y 0,380 respectivamente.

## Capacidades

- Generación de texto conversacional en polaco para preguntas cortas de un solo turno.
- Respuesta a preguntas técnicas y generales (el ajuste cubrió ambas categorías).
- Expresión de incertidumbre en algunos casos, gracias a los ejemplos incluidos en el SFT.
- Plantilla de chat embebida en los GGUF, con marcadores de chat propios de Glyph.
- Compatibilidad con llama.cpp (`llama-cli` y `llama-server`) y con endpoints compatibles.
- Cliente Python incluido (`ask.py`) que envía IDs de token del tokenizador SentencePiece original a un `llama-server` local, útil cuando el tokenizador GGUF rechaza ciertos caracteres (emoji, acentos descompuestos).
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Demostración educativa de entrenamiento desde cero: sirve para ilustrar el pipeline completo (tokenizador, preentrenamiento, SFT, exportación a GGUF) en un curso o taller, ya que todo el proceso cupo en una GPU de consumo.
- Asistente de preguntas frecuentes en polaco: con su ventana de 512 tokens y su ajuste a preguntas cortas, puede responder consultas puntuales en una aplicación web ligera (la demo de navegador del proyecto es un ejemplo directo).
- Pruebas de integración con llama.cpp: al publicar GGUF verificados con una versión concreta de llama.cpp (b13146), es útil como banco de pruebas para validar pipelines de despliegue en CPU.
- Investigación sobre cuantización: los tres GGUF con métricas de fidelidad publicadas permiten estudiar el efecto de Q8_0 y Q4_K_M frente a FP32 en un modelo pequeño y controlado.
- Prototipado de chat local en hardware modesto: 63-100 MiB de descarga y ejecución en CPU lo hacen adecuado para entornos sin GPU o con recursos muy limitados.
- Referencia para modelos de baja resource: investigadores que trabajan en lenguas con pocos recursos pueden usar su mezcla de datos (FinetextPL-Edu, Wikipedia, literatura, actas parlamentarias) como punto de partida metodológico.
- Evaluación de tokenizadores: el cliente con SentencePiece original permite comparar el comportamiento del tokenizador GGUF frente al original en caracteres problemáticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye verificaciones de fidelidad de exportación (coincidencia del primer token greedy y diferencias de log-probabilidad frente a FP32), no resultados en MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones; FP32 ocupa unos 373 MiB de pesos, F16 unos 187 MiB, Q8_0 unos 100 MiB y Q4_K_M unos 63 MiB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre; el propio autor entrenó el modelo en una Radeon RX 5500 XT (4 GB). Funciona igualmente en CPU.
- Cabe en cualquier GPU de consumo, incluida la gama de entrada, y en placas integradas.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), con GGUF; PyTorch con la implementación incluida (`glyph_gpt.py`) y los pesos FP32 en SafeTensors. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. El contexto máximo es de 512 tokens y la generación de referencia usa `-n 64`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Glyph 3 | 97,6 M | 512 | pl | other (sin licencia pública de pesos) | safetensors, GGUF |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada; no se han incluido alternativas para no inventar datos.

## Limitaciones y advertencias

- Modelo de investigación pequeño: puede inventar hechos con confianza, rechazar preguntas ordinarias y repetirse, según reconoce el propio autor.
- La cuantización puede alterar la redacción y la calidad de las respuestas; las verificaciones publicadas miden compatibilidad y acuerdo numérico, no calidad.
- Contexto muy limitado (512 tokens incluyendo la respuesta), lo que restringe conversaciones multi-turno y documentos largos.
- Solo soporta polaco; no hay capacidades multilingües.
- El tokenizador GGUF puede fallar con algunos emoji y caracteres acentuados descompuestos; se recomienda la ruta con SentencePiece original en esos casos.
- Licencia de pesos no especificada: la model card indica que esta release no declara una licencia pública para los pesos, lo que impide asumir uso comercial libre; el código de referencia es MIT.
- No dispone de tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado para pipelines de producción que requieran esas funciones.
- Descargas y likes nulos en el momento de la consulta, lo que indica una adopción muy limitada y ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maksupl/glyph-3
- Archivos y versiones: https://huggingface.co/Maksupl/glyph-3/tree/main
- Sitio del proyecto: https://glyph.maksu.online/
- Demo en navegador: https://glyph.maksu.online/chat
- Implementación PyTorch de referencia: https://huggingface.co/Maksupl/glyph-3/blob/main/glyph_gpt.py
- Script de conversión a GGUF: https://huggingface.co/Maksupl/glyph-3/blob/main/convert_glyph3.py
- Cliente Python con tokenizador original: https://huggingface.co/Maksupl/glyph-3/blob/main/ask.py
- Licencia del código (MIT): https://huggingface.co/Maksupl/glyph-3/blob/main/LICENSE-code
- Descarga Q8_0 GGUF: https://huggingface.co/Maksupl/glyph-3/resolve/main/glyph-3-q8_0.gguf
- Descarga Q4_K_M GGUF: https://huggingface.co/Maksupl/glyph-3/resolve/main/glyph-3-q4_k_m.gguf
- Descarga F16 GGUF: https://huggingface.co/Maksupl/glyph-3/resolve/main/glyph-3-f16.gguf
- Descarga FP32 SafeTensors: https://huggingface.co/Maksupl/glyph-3/resolve/main/model.safetensors
- llama.cpp (release b13146): https://github.com/ggml-org/llama.cpp/releases/tag/b13146
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
