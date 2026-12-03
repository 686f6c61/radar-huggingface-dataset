# logicwahid/Kotha-S2-Instruct

## Resumen

Kotha-S2-Instruct es la variante ajustada por instrucciones del modelo base Kotha-S2, un modelo de lenguaje pequeno (SLM) bilingue bengali-ingles de 201,4 millones de parametros desarrollado por Kotha Lab (usuario `logicwahid`). Emplea la arquitectura `Qwen2ForCausalLM` con un tokenizador ByteLevel BPE propio de 32.768 entradas disenado especificamente para el bengali y el ingles, y fue preentrenado desde cero en lugar de derivarse de un modelo mayor.

El modelo resuelve la escasez de SLM de calidad para bengali, un idioma con recursos limitados en el ecosistema open source. Con 28 capas, tamano oculto de 768 y atencion con GQA (12 cabezas de consulta y 4 de clave/valor), ofrece un contexto de 8.192 tokens y un vocabulario optimizado para reducir la fragmentacion de tokens en bengali.

Es relevante por su tamano reducido, que permite ejecucion en hardware modesto, y por su licencia MIT, que facilita uso comercial y adaptacion. La variante Instruct esta pensada para conversacion y seguimiento de instrucciones, mientras que el modelo base se orienta a completado y fine-tuning posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 201.406.208 (~201,4 M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (RoPE theta = 1.000.000) |
| Tipos de cuantizacion | no disponible en la informacion (existen builds GGUF en repo separado) |
| Idiomas soportados | bengali (bn), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

Datos arquitectonicos adicionales: tamano oculto 768, tamano intermedio FFN 2.048, 28 capas ocultas, 12 cabezas de consulta y 4 de clave/valor (GQA), vocabulario de 32.768 tokens (ByteLevel BPE bilingue personalizado).

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen2 para modelado causal de lenguaje, un transformer decoder-only denso con 28 capas, atencion agrupada por consultas (GQA, 12 cabezas de consulta y 4 de clave/valor) y FFN con tamano intermedio de 2.048. El tokenizador es un ByteLevel BPE propio de 32.768 entradas, entrenado especificamente para bengali e ingles, lo que reduce la fragmentacion de tokens en bengali frente a tokenizadores genericos. El contexto se extiende a 8.192 tokens mediante RoPE con theta de 1.000.000.

Segun la model card, el modelo fue preentrenado desde cero por Kotha Lab; la variante Instruct se obtiene mediante ajuste por instrucciones (SFT) sobre ese modelo base. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. El modelo base se presenta como punto de partida para SFT, DPO y adaptacion de dominio.

## Capacidades

- Generacion de texto bilingue bengali-ingles.
- Seguimiento de instrucciones y conversacion (variante Instruct).
- Completado de texto y punto de partida para fine-tuning (modelo base).
- Capacidad de razonamiento y codigo: no documentada en la informacion disponible.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues limitadas a bengali e ingles.
- Capacidades especiales (modo thinking, vision, audio): no documentadas.

## Casos de uso

- Asistentes conversacionales en bengali: el modelo puede mantener dialogos multi-turno en bengali e ingles con un contexto de 8.192 tokens, adecuado para chatbots de atencion al usuario en ese idioma.
- Generacion y autocompletado de texto en bengali: util para redaccion asistida, resumenes y parafraseo en un idioma con pocos recursos, gracias a su tokenizador especializado.
- Traduccion asistida bengali-ingles: al ser bilingue, sirve como base para tareas de traduccion o como componente en pipelines de traduccion automatica.
- Fine-tuning de dominio: el modelo base permite adaptacion a dominios especificos (legal, medico, educativo) con SFT o DPO sobre hardware modesto.
- Despliegue en edge o entornos con recursos limitados: con 201 M de parametros puede ejecutarse en CPU o GPU de consumo, lo que habilita aplicaciones locales sin conexion.
- Investigacion en SLM y tokenizacion: sirve como referencia para estudiar el impacto de tokenizadores bilingues personalizados en idiomas de bajos recursos.
- Prototipado rapido de aplicaciones NLP en bengali: su tamano y licencia MIT facilitan experimentacion e integracion en productos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 0,4 GB para los pesos (201 M de parametros); en fp32, alrededor de 0,8 GB. El consumo real anade memoria para el contexto y el runtime.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM es suficiente; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo (GTX 1060, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: transformers, text-generation-inference (TGI), endpoints compatibles; existen builds GGUF en el repositorio `logicwahid/Kotha-S2-Instruct-GGUF`, lo que permite usar llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Kotha-S2-Instruct | ~201 M | 8.192 | bn, en | MIT | Tokenizador bilingue propio, preentrenado desde cero |
| Qwen2-0.5B | ~500 M | no disponible en esta ficha | multilingue | Apache 2.0 | Modelo mayor de referencia de la misma familia arquitectonica |
| Modelos SLM bengali alternativos | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas publicadas en la informacion |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, contexto, licencia e idiomas.

## Limitaciones y advertencias

- Al ser un modelo de 201 M de parametros, su capacidad de razonamiento y conocimiento factual es limitada en comparacion con modelos mayores; riesgo elevado de alucinacion.
- Sesgos conocidos: no documentados, pero al entrenarse con datos web puede heredar sesgos presentes en ellos.
- Limitaciones de idioma: solo soporta bengali e ingles; el rendimiento fuera de estos idiomas no esta garantizado.
- Contexto limitado a 8.192 tokens; tareas que requieran ventanas mayores no son viables sin tecnicas adicionales.
- La model card no detalla el dataset de entrenamiento ni si se aplicaron tecnicas de alineacion como RLHF, lo que dificulta evaluar su seguridad.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribucion; conviene revisar los terminos exactos del repositorio.
- Para produccion, es recomendable validar el comportamiento en el dominio concreto y aplicar filtros de salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/logicwahid/Kotha-S2-Instruct
- Modelo base: https://huggingface.co/logicwahid/Kotha-S2
- Builds GGUF: https://huggingface.co/logicwahid/Kotha-S2-Instruct-GGUF
- Kotha Lab: https://kothalab.com
