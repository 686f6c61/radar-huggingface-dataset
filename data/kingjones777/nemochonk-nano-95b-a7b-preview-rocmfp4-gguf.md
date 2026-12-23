# kingjones777/NemoChonk-Nano-95B-A7B-Preview-ROCmFP4-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-ROCmFP4-GGUF es una cuantización en formato GGUF del modelo Mistral 5 Nano Preview (NemoChonk), un transformer de mezcla de expertos (MoE) desarrollado por Mistral AI con 95,2 mil millones de parámetros totales y 6,7 mil millones activos por token. Esta versión, publicada por el usuario kingjones777, aplica cuantización mixta ROCmFP4 y MXFP4 para reducir el peso a unos 49,70 GiB y hacerlo ejecutable en equipos AMD Ryzen AI Max+ ("Strix Halo") con 128 GiB de memoria unificada.

El modelo está orientado a generación de texto conversacional con razonamiento y decodificación especulativa mediante un bloque interno de predicción multi-token que redacta dos tokens por paso. Su relevancia radica en que permite ejecutar un MoE de casi 100.000 millones de parámetros en hardware de escritorio AMD sin GPU dedicada de gran VRAM, gracias a la memoria unificada de Strix Halo y a un formato de pesos personalizado (tipo GGUF 101) que solo carga el motor Super Roc.

La ficha se centra en la versión cuantizada distribuida en Hugging Face; los datos de arquitectura y entrenamiento del modelo base no están detallados en la información disponible y se indican como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con bloque interno de predicción multi-token |
| Parametros totales | 98.492.739.727 (según metadatos del Hub); 95,2B según la model card |
| Parametros activos | 6,7B (aproximado, según la model card) |
| Longitud de contexto | 65.536 tokens (configurado vía `--recipe auto` en Super Roc) |
| Tipos de cuantizacion | ROCmFP4 (tipo GGUF 101) y MXFP4, cuantización mixta Q4 |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | GGUF en dos partes (44,41 GB + 8,95 GB; total 49,70 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 95,2B parámetros totales y 6,7B activos por token, lo que reduce el coste computacional por paso frente a un modelo denso de tamaño equivalente. Incorpora un bloque interno de predicción multi-token que actúa como draft model para decodificación especulativa, generando dos tokens por paso y acelerando la inferencia sin necesidad de un modelo borrador externo. La cuantización ROCmFP4/MXFP4 reduce los pesos a unos 49,70 GiB, lo que permite cargarlo íntegramente en la memoria unificada de un Ryzen AI Max+ 395 (128 GiB).

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card no detalla innovaciones adicionales más allá del bloque de predicción multi-token y la decodificación especulativa integrada. El formato ROCmFP4 es un tipo GGUF personalizado (tipo 101) que solo es compatible con el motor Super Roc 0.26.6 o superior; otros lectores GGUF no pueden cargar el archivo.

## Capacidades

- Generación de texto conversacional con modo de razonamiento (etiquetas think) y control de esfuerzo de razonamiento mediante el parámetro `reasoning_effort`.
- Razonamiento multi-paso y matemáticas básicas (la model card incluye un ejemplo de cálculo aritmético).
- Decodificación especulativa con bloque interno de predicción multi-token (dos tokens por paso).
- Soporte de API compatible con OpenAI Chat Completions en el servidor Super Roc (`/v1/chat/completions`).
- Capacidad multi-sesión (hasta 8 sesiones concurrentes con `-j 8`).
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- **Asistente conversacional local en estación de trabajo AMD**: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 65.536 tokens en un Ryzen AI Max+ 395, aprovechando la memoria unificada de 128 GiB para evitar GPU dedicada.
- **Razonamiento aritmético y consultas técnicas**: con modo de razonamiento y `reasoning_effort` ajustable, es adecuado para preguntas que requieren pasos intermedios, como cálculos o explicaciones técnicas, manteniendo respuestas concisas cuando se configura esfuerzo bajo.
- **Servidor privado de chat con API OpenAI**: mediante Super Roc se expone un endpoint `/v1/chat/completions` compatible con clientes OpenAI, útil para integrar el modelo en herramientas internas sin depender de la nube.
- **Prototipado de agentes conversacionales multi-sesión**: el servidor admite hasta 8 sesiones concurrentes con `-j 8`, lo que permite probar flujos de atención al cliente o asistentes internos con varios usuarios simultáneos.
- **Evaluación de cuantizaciones FP4 en hardware AMD**: el repositorio sirve como referencia reproducible para medir rendimiento de ROCmFP4/MXFP4 en gfx1151, con cifras de prompt processing (2.639 tok/s) y generación (91,9 tok/s) documentadas.
- **Generación de texto en entornos con restricciones de memoria**: al ocupar 49,70 GiB, es viable en equipos con 64-128 GiB de memoria unificada donde un modelo denso de 95B en FP16 no cabría.
- **Investigación sobre decodificación especulativa integrada**: el bloque de predicción multi-token permite estudiar el impacto de la decodificación especulativa sin modelo borrador externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye métricas de rendimiento de inferencia medidas en un Ryzen AI Max+ 395 (gfx1151, 128 GiB):

| Metrica | Valor | Condiciones |
|---|---|---|
| Prompt processing | 2.639 tok/s | Prompts de 16.384 y 32.768 tokens, Super Roc 0.26.6, ROCm 10.2 |
| Prompt processing (Lemonade) | 2.285 tok/s | Prompts de 14.600 a 17.300 tokens, ROCm 7.13 |
| Generación (Lemonade) | 91,9 tok/s | Mediana de tres primeras peticiones sin caché de prompt |
| Generación greedy | 79,5 tok/s | Directo en el motor, ROCm 10.2 |
| Generación sampled | 79,8 tok/s | Directo en el motor, ROCm 10.2 |

## Requisitos de hardware

- **VRAM/memoria estimada**: 49,70 GiB de pesos en disco; en Strix Halo se carga en memoria unificada de 128 GiB. En GPUs con menos memoria, algunas capas pueden residir en memoria del sistema a menor velocidad.
- **GPU recomendadas**: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) es el objetivo principal y el único con cifras medidas. Build preview para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) sin velocidades publicadas.
- **Compatibilidad con consumer GPU**: no está confirmada en GPUs NVIDIA ni en GPUs AMD de escritorio con menos de 64 GiB de VRAM; el formato ROCmFP4 requiere Super Roc.
- **Opciones de despliegue**: Super Roc 0.26.6 o superior (contenedor `ghcr.io/kingjones30/superroc:0.26.6` o archivo de release), servidor OpenAI-compatible en el puerto 8080. No es compatible con llama.cpp, Ollama, vLLM ni TGI estándar porque el tipo GGUF 101 no lo leen otros motores.
- **Latencia y throughput**: prompt processing 2.639 tok/s y generación 91,9 tok/s en Strix Halo con la receta medida; con `-j 8` (ocho sesiones) la model card indica que las mediciones muestran el impacto, pero no se detallan cifras concretas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-ROCmFP4-GGUF (esta ficha) | 95,2B totales / 6,7B activos | 65.536 | Mistral 5 Ecosystem Open-Weight | GGUF ROCmFP4/MXFP4, solo Super Roc |
| Mistral 5 Nano Preview (modelo base) | 95,2B totales / 6,7B activos | No disponible | Mistral 5 Ecosystem Open-Weight | Pesos originales del Hub |
| Otras cuantizaciones GGUF del mismo base | 95,2B totales / 6,7B activos | Depende de la receta | Mistral 5 Ecosystem Open-Weight | GGUF estándar (Q4, Q5, etc.) |

No se dispone de datos de benchmarks comparativos ni de otros modelos de la misma categoría en la información proporcionada. La comparativa se limita a variantes del mismo modelo base y a la versión sin cuantizar.

## Limitaciones y advertencias

- **Compatibilidad restringida**: el tipo GGUF 101 (ROCmFP4) solo lo carga Super Roc 0.26.6 o superior; llama.cpp, Ollama, vLLM, TGI y otros lectores GGUF estándar no pueden abrir el archivo.
- **Hardware objetivo muy específico**: las cifras de rendimiento solo están medidas en Ryzen AI Max+ 395 (gfx1151); en otras GPUs AMD el soporte es preview y no hay velocidades publicadas.
- **Riesgo de alucinación**: no se documentan evaluaciones de fidelidad factual ni de tasas de alucinación; como todo modelo generativo, puede producir contenido incorrecto.
- **Idiomas no especificados**: la model card no detalla la cobertura lingüística; no se puede asumir buen rendimiento en castellano sin evaluación previa.
- **Licencia**: Mistral 5 Ecosystem Open-Weight License (`license: other`); es necesario revisar `LICENSE.md` antes de uso comercial, ya que puede imponer restricciones adicionales.
- **Contexto efectivo**: el contexto configurado es de 65.536 tokens, pero no se documenta la degradación de calidad en ventanas largas.
- **Dependencia de la receta**: el rendimiento anunciado depende de `superroc-recipe.json` y de `--recipe auto`; sin esa configuración los resultados pueden diferir.
- **Formato en dos partes**: el modelo se distribuye en dos archivos GGUF que deben mantenerse en la misma carpeta; cargar solo la primera parte sin la segunda provoca error.
- **Madurez del ecosistema**: Super Roc es un motor joven con build preview para GPUs distintas de Strix Halo; no se garantiza estabilidad en producción fuera del hardware objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/NemoChonk-Nano-95B-A7B-Preview-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Release Super Roc 0.26.6: https://github.com/kingjones30/superroc/releases/tag/v0.26.6
- Build preview AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Guía de instalación: https://github.com/kingjones30/superroc/blob/main/docs/INSTALL.md
- Issue de reportes de compatibilidad: https://github.com/kingjones30/superroc/issues/4
- Contenedor: ghcr.io/kingjones30/superroc:0.26.6
- Vídeo de demostración: https://huggingface.co/kingjones777/NemoChonk-Nano-95B-A7B-Preview-ROCmFP4-GGUF/resolve/main/media/nemochonk-nano-95b-a7b.mp4
