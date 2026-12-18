# lynxpurr/ZhenLM-140M-SFT-v2e-30b-GGUF

## Resumen

ZhenLM-140M-SFT-v2e-30b-GGUF es la conversion a formato GGUF del modelo ZhenLM-140M-SFT-v2e-30b, un modelo decoder-only bilingue chino-ingles entrenado desde cero por el autor lynxpurr. Se trata de un modelo de 137.847.552 parametros (162.423.552 segun los metadatos del Hub) con tokenizador BPE de 32k y una ventana de contexto de 1024 tokens, disenado como artefacto de aprendizaje e investigacion, no como modelo de produccion.

El modelo fue entrenado integramente en una unica GPU de 16 GB: 30.000 millones de tokens de preentrenamiento (6,8 dias) sobre un corpus compuesto por FineWeb-Edu, Cosmopedia v2 y SkyPile-150B con una proporcion aproximada en:zh de 60:40, seguido de 250 millones de tokens de SFT. La relevancia de esta publicacion radica en que demuestra que es posible entrenar desde cero un modelo bilingue funcional con recursos muy limitados, y en que documenta de forma transparente sus limitaciones, incluida una regresion de calibracion respecto a su predecesor.

Esta variante GGUF incluye cuantizaciones Q8_0 (166 MiB, opcion por defecto de despliegue) y F16 (311 MiB), junto con Modelfiles para Ollama. El autor advierte explicitamente que Q4_K_M no es fiel para esta familia de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (entrenado desde cero) |
| Parametros totales | 137.847.552 (model card); 162.423.552 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | Q8_0, F16 (Q4_K_M no soportada de forma fiel) |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Tokenizador | BPE de 32k |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

ZhenLM-140M es un transformer decoder-only entrenado desde cero, sin partir de un modelo preentrenado existente. El preentrenamiento consumio 30.000 millones de tokens durante 6,8 dias en una sola GPU de 16 GB, sobre un corpus formado por FineWeb-Edu, Cosmopedia v2 y SkyPile-150B, con proporcion aproximada de ingles a chino de 60:40. Posteriormente se aplico una fase de SFT con 250 millones de tokens (receta v2e).

El autor reporta que la receta SFT v2e mejora la perdida de validacion (1,4848 frente a 1,6065 en el modelo v2e de 3B-base), reduce la repeticion en holdout (rep-4 de 0,106 frente a 0,138) y mejora la traduccion en→zh (7/14 frente a 4/14). Sin embargo, la calibracion empeoro (4/6 frente a 6/6), con tendencia a fabricar detalles de eventos futuros como ciudades anfitrionas de los Juegos Olimpicos. Dos intentos de corregir la calibracion fracasaron, atribuidos a un problema de suma cero a 140M de parametros. No se mencionan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Traduccion en→zh (7/14 aciertos en la evaluacion del autor).
- Razonamiento matematico muy limitado (1/14 en la evaluacion del autor).
- Soporte de conversaciones multi-turno mediante plantilla de chat (tag conversational, Modelfiles para Ollama).
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Investigacion y docencia sobre entrenamiento desde cero: el modelo sirve como caso de estudio reproducible de un pipeline completo de preentrenamiento y SFT en una sola GPU de 16 GB, con evaluaciones y limitaciones documentadas publicamente.
- Experimentos de tokenizacion y arquitectura a escala reducida: con 137M de parametros y tokenizador BPE de 32k, es adecuado para probar modificaciones de arquitectura o recetas de datos antes de escalar.
- Pruebas de despliegue local con Ollama y llama.cpp: los Modelfiles incluidos permiten validar flujos de cuantizacion GGUF y comparar fidelidad Q8_0 frente a F16 respecto a PyTorch greedy (5/6 y 6/6 coincidencias verbatim, respectivamente).
- Generacion de texto bilingue zh/en de baja latencia en hardware modesto: al ocupar 166 MiB en Q8_0, cabe en CPU o en cualquier GPU consumer y permite experimentar con inferencia local sin requisitos de VRAM.
- Evaluacion de calibracion y alucinacion en modelos pequenos: el comportamiento documentado (fabricacion de detalles de eventos futuros) lo convierte en un banco de pruebas para tecnicas de mitigacion de alucinacion a escala 140M.
- Prototipado de interfaces conversacionales: su formato de chat y compatibilidad con endpoints permiten montar demos de chatbot bilingue para validar integraciones antes de sustituir el modelo por uno de mayor escala.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluacion interna del autor en la model card del modelo base. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K).

| Metrica | ZhenLM-140M-SFT-v2e-30b | v2e 3B-base (referencia del autor) |
|---|---|---|
| Perdida de validacion SFT | 1,4848 | 1,6065 |
| Repeticion holdout (rep-4) | 0,106 | 0,138 |
| Traduccion en→zh | 7/14 | 4/14 |
| Calibracion | 4/6 | 6/6 |
| Matematicas | 1/14 | no disponible |
| Fidelidad GGUF vs PyTorch greedy | Q8_0: 5/6 verbatim + 1 variante de cola; F16: 6/6 verbatim | no aplica |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 166 MiB en Q8_0 y 311 MiB en F16, mas el overhead del runtime (llama.cpp u Ollama).
- GPU recomendadas: cualquier GPU consumer, incluida una RTX 4090, o incluso CPU, dado el tamano reducido del modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna y en CPU.
- Opciones de despliegue: llama.cpp, Ollama (Modelfiles incluidos para Q8_0 y F16) y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible.
- Nota: el autor desaconseja Q4_K_M por perdida de fidelidad; usar Q8_0 o F16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| ZhenLM-140M-SFT-v2e-30b-GGUF | 137,8M | 1024 | zh, en | Apache-2.0 | Entrenado desde cero en 1 GPU de 16 GB; artefacto de investigacion |
| ZhenLM-140M-SFT-v2e-30b (base) | 137,8M | 1024 | zh, en | Apache-2.0 | Pesos originales en PyTorch; referencia de evaluacion |
| v2e 3B-base (familia del autor) | 3B | no disponible | zh, en | no disponible | Predecesor de mayor escala; mejor calibracion (6/6) pero peor traduccion y repeticion |

No se dispone de comparativas con modelos externos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de aprendizaje e investigacion, no un modelo de produccion, segun el propio autor.
- Alucinacion y calibracion deficiente: fabrica detalles especificos de eventos futuros (por ejemplo, ciudades anfitrionas de los Juegos Olimpicos); la calibracion empeoro respecto al predecesor (4/6 frente a 6/6).
- Razonamiento matematico practicamente inexistente (1/14).
- Ventana de contexto muy limitada (1024 tokens), insuficiente para documentos largos o conversaciones extensas.
- Solo soporta chino e ingles; sin capacidades multilingues adicionales documentadas.
- Q4_K_M no es fiel para esta familia: pierde comportamiento aprendido en el predecesor (matematicas y traduccion degradadas) y no se construyo para este modelo.
- Las salidas son mas verbosas que en el predecesor.
- Dos intentos de corregir la calibracion fallaron por un problema de suma cero a 140M de parametros.
- Restricciones de datos upstream: SkyPile-150B bajo Skywork Community License y FineWeb-Edu / Cosmopedia v2 bajo ODC-BY, detalladas en el archivo NOTICE; revisar antes de uso comercial aunque los pesos sean Apache-2.0.
- Sin soporte documentado de tool calling, agentes, vision ni modo de razonamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/lynxpurr/ZhenLM-140M-SFT-v2e-30b-GGUF
- Modelo base: https://huggingface.co/lynxpurr/ZhenLM-140M-SFT-v2e-30b
- Paper, blog, repositorio de codigo o demos: no disponible en la informacion proporcionada.
