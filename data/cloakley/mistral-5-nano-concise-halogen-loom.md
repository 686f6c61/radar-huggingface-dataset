# Cloakley/Mistral-5-Nano-Concise-Halogen-Loom

## Resumen

Mistral-5-Nano-Concise-Halogen-Loom es un paquete de conversion (no un fine-tune adicional) del modelo `detectivevoke/Mistral-5-Nano-Concise` (v2), un ajuste fino del base `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral AI, orientado a reducir la longitud de la cadena de razonamiento sin perder precision en tareas de codigo, matematicas y uso de herramientas. El modelo soluciona el problema del "sobre-razonamiento" caracteristico del base: mantiene las respuestas finales practicamente intactas pero reduce el consumo de tokens de forma sustancial (segun la model card, un 69% menos en HumanEval, 44% menos en GSM8K y 58% menos en llamadas a herramientas frente al original).

Arquitectura MoE (Mixture of Experts) de tipo transformer con parametros activos en el orden de miles de millones, contexto extendido hasta 1.048.576 tokens segun la model card, y capacidades de vision habilitadas. El paquete Halogen Loom redistribuye los pesos en formato MXFP4 (116 tensores MoE) para ejecucion optimizada sobre hardware AMD (ROCm), verificado en un Ryzen AI Max+ 395 / Radeon 8060S con 128 GB de memoria.

Es relevante ahora porque demuestra una via practica para desplegar modelos de razonamiento grandes en hardware de consumo con aceleracion AMD, manteniendo un rendimiento cercano al modelo original (156/164 en HumanEval, 242/250 en GSM8K, 166.5/200 en llamadas exactas a herramientas) mientras reduce el coste por consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), base NemoChonk-Nano-95B-A7B-Preview |
| Parametros totales | 95B (segun denominacion del modelo base) |
| Parametros activos | 7B (segun denominacion del modelo base) |
| Longitud de contexto | 1.048.576 tokens (vision habilitada) |
| Tipos de cuantizacion | MXFP4 (116 tensores MoE en el paquete Loom); GGUF de Q1 a BF16 disponibles en el repo hermano |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" con enlace propio) |
| Formato de pesos | Empaquetado Halogen Loom (MXFP4); tambien disponible en GGUF a traves de Mistral-5-Nano-Concise-GGUF |

## Arquitectura y entrenamiento

El modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` es un transformer MoE con 95B de parametros totales y aproximadamente 7B activos por token, disenado para razonamiento y uso de herramientas. El fine-tune `Mistral-5-Nano-Concise` (v1 y v2) se entreno mediante DPO y LoRA segun las etiquetas del repo, con el objetivo de acortar las cadenas de razonamiento sin degradar la precision: la model card indica que solo se acorta el razonamiento, manteniendose las respuestas finales con la misma longitud, y que el estilo de pensamiento (notas recortadas) se conserva eliminando desvios y re-verificaciones repetidas. No se ha publicado el volumen de datos de entrenamiento en la informacion disponible.

El paquete Halogen Loom que ocupa esta ficha no implica entrenamiento adicional: es una conversion y empaquetado de pesos MXFP4 realizada con `pack_wmma.py`, verificada con 116 tensores MXFP4 MoE. El modelo soporta codificacion especulativa y decodificacion de alto throughput gracias al runtime `halogen-flash-server` (Loom), que reporta ~110-129 tok/s de decode con `reasoning_effort: low` y ~3.325-3.500 tok/s de prefill en caliente a 32k, y ~3.408 tok/s a 64k sobre AMD Ryzen AI Max+ 395.

## Capacidades

- Generacion de texto y razonamiento, con cadenas de pensamiento acortadas respecto al modelo original.
- Programacion: generacion y resolucion de codigo (evaluado en HumanEval con 156/164 en la version v2).
- Matematicas: resolucion de problemas aritmeticos y de varios pasos (GSM8K con 242/250 en v2).
- Tool calling / function calling: soporte de llamadas a herramientas con seleccion correcta de herramienta (187.5/200) y coincidencia exacta de argumentos (166.5/200); cero llamadas JSON invalidas en las pruebas reportadas.
- Razonamiento multi-paso y flujo de agentes: apto para cadenas de herramientas y agentes.
- Capacidades de vision segun la model card (vision habilitada junto al contexto de 1.048.576 tokens).
- Modo de racionamiento configurable mediante `reasoning_effort` (valores como `low` o `high`) y presets de chat de Loom.
- Capacidades multilingues: no disponible (los idiomas no se documentan en la model card).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno de larga duracion impulsadas por sus 1.048.576 tokens de contexto y una cadena de pensamiento acortada, lo que reduce el coste por turno en produccion.
- Agentes con llamadas a herramientas: la alta precision en tool calling (187.5/200 de herramienta correcta y 166.5/200 de coincidencia exacta) y la ausencia de JSON invalido lo hacen adecuado para orquestadores que ejecutan acciones externas.
- Asistencia a la programacion: con 156/164 en HumanEval, puede integrarse en pipelines de generacion y revision de codigo, y en flujos de CI/CD donde se necesite analisis rapido sin sobre-razonamiento.
- Analisis de documentos extensos: su ventana de ~1M de tokens permite procesar contratos, informes o expedientes completos sin troceado agresivo.
- Razonamiento matematico de negocio: con 242/250 en GSM8K, sirve para calculos financieros, estimaciones y problemas de varios pasos en cuadros de mando internos.
- Despliegue local sobre hardware AMD: la conversion MXFP4 y el runtime `halogen-flash-server` permiten servir el modelo en un equipo con Ryzen AI Max+ 395 y 128 GB para prototipos, investigacion y puestos de desarrollo.
- Procesamiento de imagen junto a texto: con vision habilitada y contexto largo, puede emplearse en revision de capturas, documentos escaneados y preguntas sobre imagenes.

## Benchmarks y rendimiento

Resultados de la model card del fine-tune (respuestas correctas, media de dos semillas):

| Benchmark | Original | v1 | **v2 (modelo de esta ficha)** |
|---|---|---|---|
| HumanEval (164) | 159.5 | 158.0 | **156.0** |
| GSM8K (250) | 244.5 | 243.0 | **242.0** |
| Tool calls, coincidencia exacta (200) | 165.0 | 166.0 | **166.5** |
| Tool calls, herramienta correcta (200) | 186.0 | 189.0 | **187.5** |
| Preguntas sin herramienta (50) | 37.5 | 39.0 | **37.0** |
| Llamadas JSON invalidas | 0 | 0 | **0** |

Tokens consumidos (media de dos semillas):

| Benchmark | Original | v1 | **v2** | Reduccion v2 vs original |
|---|---|---|---|---|
| HumanEval | 182.944 | 68.641 | **56.667** | **−69%** |
| GSM8K | 92.459 | 56.190 | **51.421** | **−44%** |
| Llamadas a herramienta (250) | 84.406 | 40.579 | **35.472** | **−58%** |

Rendimiento del runtime sobre AMD Ryzen AI Max+ 395 (Radeon 8060S, 128 GB), con `reasoning_effort: low`: ~110-129 tok/s de decode; prefill en caliente de ~3.325-3.500 tok/s a 32k y ~3.408 tok/s a 64k.

## Requisitos de hardware

- VRAM / memoria: el paquete ocupa 65,6 GB en disco en formato MXFP4; en ejecucion necesita al menos el tamano de los pesos mas KV cache, por lo que 128 GB de memoria unificada (o son equivalente) es el escenario verificado.
- GPU recomendadas: Radeon 8060S integrada en Ryzen AI Max+ 395 (Strix Halo, ROCm, verificado); para GPU discretas AMD con ROCm se espera compatibilidad, pero no hay datos publicados en la informacion disponible; en NVIDIA no hay reportes publicados para este paquete concreto.
- GPU de consumo: no cabe en GPU de consumo de 16-24 GB en MXFP4 completo (pesos ~65,6 GB); para RTX 4090/5090 se requeriria usar los GGUF de baja cuantizacion (Q1 a BF16) del repo hermano.
- Opciones de despliegue: `halogen-flash-server:0.27.1` (Loom, via Docker con ROCm y montaje del paquete en `/models/package`); `llama.cpp` usando los GGUF de `detectivevoke/Mistral-5-Nano-Concise-GGUF`; no hay informacion de soporte en vLLM, TGI u Ollama.
- Latencia y throughput: ~110-129 tok/s decode y ~3.325-3.500 tok/s warm prefill 32k con presets de Loom; no disponible para configuraciones distintas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (HumanEval / GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Nano-Concise-Halogen-Loom (esta ficha) | 95B totales / 7B activos | 1.048.576 | 156.0 / 242.0 | mistral-5-ecosystem-open-weight-license | Hugging Face, paquete MXFP4 |
| detectivevoke/Mistral-5-Nano-Concise v2 | 95B / 7B | 1.048.576 | 156.0 / 242.0 | mistral-5-ecosystem-open-weight-license | Hugging Face, pesos base |
| detectivevoke/Mistral-5-Nano-Concise v1 | 95B / 7B | 1.048.576 | 158.0 / 243.0 | mistral-5-ecosystem-open-weight-license | Hugging Face, rama v1 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original) | 95B / 7B | 1.048.576 | 159.5 / 244.5 | no disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- Riesgo de alucinacion: como en cualquier modelo de lenguaje, puede generar contenido incorrecto; el acortamiento de la cadena de pensamiento puede reducir la auto-verificacion en casos limite.
- Perdida de precision en codigo dificil: la model card advierte de una posible perdida de 1-2 puntos en HumanEval frente a v1 o al original (156 frente a 157-159), aunque dentro del ruido de una prueba de 164 preguntas.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Idiomas: los idiomas soportados no estan documentados; no hay garantias de rendimiento fuera del ingles o del conjunto de entrenamiento original.
- Licencia: la licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other" y con restricciones propias; debe revisarse el archivo MISTRAL-LICENSE.md antes de uso comercial.
- Dependencia de runtime: el paquete Loom esta verificado para `halogen-flash-server:0.27.1` sobre ROCm; fuera de ese stack necesita conversion a GGUF o a un formato soportado por otros runtimes.
- Hardware: el paquete completo requiere del orden de 65,6 GB de pesos, por lo que no es viable en GPU de consumo sin cuantizacion adicional.
- Fecha del repositorio: creado el 1 de enero de 2027 con 0 descargas y 0 likes en la informacion disponible; no hay comunidades de validacion externas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Cloakley/Mistral-5-Nano-Concise-Halogen-Loom
- Modelo base del fine-tune: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise
- Modelo base original de Mistral AI: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Paquete Loom y tooling de referencia: https://huggingface.co/Quat3rnion/NemoChonk-Nano-95B-A7B-Preview-Halogen-Loom
- Cuantizaciones GGUF: https://huggingface.co/detectivevoke/Mistral-5-Nano-Concise-GGUF
- Licencia: https://huggingface.co/Cloakley/Mistral-5-Nano-Concise-Halogen-Loom/blob/main/MISTRAL-LICENSE.md
