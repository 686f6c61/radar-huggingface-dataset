# hdae/karume-gemma4-qat-q4_0

## Resumen

Karume Gemma 4 q4_0 QAT es una conversión no oficial de la familia Gemma 4 de Google al formato de contenedor `.krm` del runtime de inferencia WebGPU Karume. El paquete agrupa los cuatro tamaños de la familia (E2B, E4B, 12B y 26B-A4B) en su variante entrenada con cuantización consciente (QAT, rejilla Q4_0), junto con los respectivos drafters de decodificación especulativa. El objetivo es ejecutar el modelo directamente en el navegador, en Node con una implementación de WebGPU o en Deno, sin depender de PyTorch ni de transformers.

El modelo base es la generación Gemma 4 de Google, publicada bajo licencia Apache 2.0. La conversión la firma el usuario `hdae` y no está afiliada ni respaldada por Google. La innovación principal del paquete es el contenedor: tokenizador y plantilla de chat viajan dentro de los pesos, los pesos lineales conservan los códigos q4_0 originales sin recuantizar, y el grafo de cómputo se incluye en el primer fragmento `.krm`.

El repositorio ocupa 30,1 GB y no registra descargas ni interacciones en el momento de la consulta. La ventana de contexto por defecto es de 4096 tokens por conversación, ampliable hasta el límite posicional declarado de cada variante (131 072 tokens en E2B/E4B y 262 144 en 12B/26B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de Gemma 4; variante 26B-A4B con mezcla de expertos (MoE) |
| Parametros totales | Cuatro variantes: E2B, E4B, 12B y 26B-A4B (cifras exactas no disponibles) |
| Parametros activos | 8 de 128 expertos por capa y token en la variante 26B-A4B (total de parametros activos no disponible) |
| Longitud de contexto | 4096 tokens por defecto; maximo declarado 131 072 (E2B/E4B) y 262 144 (12B/26B) |
| Tipos de cuantizacion | Q4_0 (QAT) en pesos lineales, tabla de embeddings y cabecera de salida; expertos con pasos en f16; vision embedder en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia especifica de Gemma 4) |
| Formato de pesos | Contenedor `.krm` (secuencia de partes; la primera contiene grafo y descriptores); manifiesto `karume.json` (version `karume/6`) |

## Arquitectura y entrenamiento

La familia Gemma 4 emplea una arquitectura transformer decoder-only. La variante 26B-A4B es de tipo mezcla de expertos: cada capa enruta cada token a través de 8 de sus 128 expertos. Las variantes E2B y E4B incorporan embeddings por capa (per-layer embeddings) que, en este contenedor, se tratan como activos del contenedor en lugar de pesos del grafo: se recolectan en el host y se pasan al grafo como entrada, de modo que el cargador solo lee los rangos de vocabulario que toca la conversación.

Los pesos proceden de los checkpoints de Google entrenados con cuantización consciente (QAT, rejilla Q4_0) y publicados como `-qat-q4_0-unquantized`. La conversión no recuantiza: los pesos lineales, la tabla de embeddings y la cabecera de salida conservan los códigos q4_0 originales, empaquetados en int4 con un paso por grupo de 32 valores. En la variante MoE, los pesos de los expertos mantienen los mismos códigos con cada paso almacenado en f16.

El paquete incluye el drafter de predicción multi-token de Google para decodificación especulativa en las cuatro variantes; el drafter toma prestados los estados clave/valor y la tabla de embeddings del modelo principal. La decodificación especulativa no puede combinarse con la caché de expertos (`expertCache`) en la variante 26B. El prefill se ejecuta en fragmentos de 768 filas por defecto, y los cos/sin rotatorios se generan en el host por fragmento a partir de los parámetros `rope` declarados, por lo que no se distribuye tabla de posiciones.

## Capacidades

- Generación de texto conversacional multi-turno con tokenizador y plantilla de chat integrados en los pesos.
- Razonamiento y respuesta a instrucciones heredados del ajuste `-it` de Gemma 4.
- Entrada de imágenes únicamente en la variante 12B, mediante un vision embedder sin encoder que se descarga solo cuando se solicita.
- Decodificación especulativa opcional en E2B, E4B, 12B y 26B mediante el drafter QAT multi-token.
- Gestión de memoria de expertos en 26B mediante `expertCache: { slots: 64 }`, que mantiene 64 expertos por capa en GPU y carga el resto bajo demanda.
- Ejecución en navegador (WebGPU), Node con implementación de WebGPU y Deno.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling, function calling y razonamiento agéntico multi-paso: no disponibles en la información proporcionada.
- Audio: no soportado (el embedder de audio no fue leído en la conversión).

## Casos de uso

- Asistentes conversacionales en el navegador: el contenedor `.krm` permite cargar el modelo en una pestaña mediante WebGPU y mantener conversaciones multi-turno con 4096 tokens de contexto por defecto, sin backend ni API externa.
- Procesamiento de documentos con imágenes en local: la variante 12B acepta imágenes a través de su vision embedder y puede describir o extraer información de capturas y documentos escaneados sin enviar datos a un servidor.
- Herramientas de línea de comandos en Node y Deno: el runtime acepta una implementación de WebGPU inyectada, lo que permite integrar el modelo en scripts de escritorio para resumen, clasificación o generación de texto.
- Prototipado de aplicaciones de IA sin infraestructura de GPU dedicada: al ejecutarse sobre WebGPU, el modelo aprovecha la GPU del equipo del usuario y elimina el coste de servidores de inferencia.
- Despliegue de la variante MoE 26B con presupuesto de VRAM ajustado: `expertCache` con 64 slots por capa reduce la memoria residente a cambio de velocidad de decodificación, útil en equipos con GPU de gama alta pero no profesional.
- Evaluación comparativa de Gemma 4 en entornos de investigación: el paquete reúne los cuatro tamaños en un mismo formato y permite medir latencia y calidad con la misma tubería de inferencia.
- Generación de texto de baja latencia en local: la decodificación especulativa del drafter QAT acelera la salida en E2B, E4B, 12B y 26B cuando todos los expertos están residentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio completo ocupa 30,1 GB; la variante 26B-A4B en Q4_0 requiere mantener los expertos en GPU salvo que se use `expertCache`, y el vision embedder de 12B se carga en bf16 solo bajo demanda.
- GPU recomendadas: no disponibles en la información proporcionada. El runtime exige una implementación de WebGPU, por lo que se necesita una GPU con soporte WebGPU (navegadores Chromium recientes, Node con implementación compatible o Deno).
- GPU de consumo: no se especifica compatibilidad con modelos concretos. La variante E2B, con embeddings por capa fuera del conjunto residente en GPU, es la opción más ligera de la familia.
- Opciones de despliegue: exclusivamente el runtime Karume (versión del exportador `karume/0.24.0`); no es legible por transformers ni por llama.cpp, vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles. La decodificación especulativa y el tamaño de fragmento de prefill (768 filas, ampliable) son los parámetros que el autor expone para ajustar rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Karume Gemma 4 q4_0 QAT (este) | E2B, E4B, 12B, 26B-A4B | 4096 por defecto; hasta 131 072 / 262 144 | `.krm` (WebGPU) | Apache 2.0 | Conversión no oficial; runtime Karume; visión solo en 12B |
| google/gemma-4-*-it (original) | E2B, E4B, 12B, 26B-A4B | No disponible | Safetensors / transformers | Apache 2.0 | Checkpoints oficiales de Google; requieren PyTorch o un runtime compatible |
| google/gemma-4-*-it-qat-q4_0-unquantized | E2B, E4B, 12B, 26B-A4B | No disponible | Safetensors | Apache 2.0 | Pesos QAT originales sin contenedor; base directa de esta conversión |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por Google; la validez de los pesos depende del proceso de exportación de `karume/0.24.0`.
- Solo es legible por el runtime Karume; no funciona con transformers, llama.cpp, vLLM, Ollama ni TGI.
- El contexto por defecto es de 4096 tokens; ampliarlo hasta 131 072 o 262 144 requiere configuración explícita del cargador y consume más memoria.
- Solo la variante 12B acepta imágenes; E2B, E4B y 26B no son multimodales en esta distribución y no admiten audio en ningún caso.
- En 26B, `expertCache` y decodificación especulativa son mutuamente excluyentes: el drafter solo funciona con todos los expertos residentes.
- Los idiomas soportados no están documentados en la información disponible; no se puede garantizar calidad en castellano.
- No se han publicado benchmarks ni evaluaciones de sesgo o alucinación para esta conversión.
- La licencia Apache 2.0 se acompaña de un enlace a la licencia específica de Gemma 4; conviene revisar sus términos adicionales antes de un uso comercial.
- El repositorio no registra descargas ni validación por parte de la comunidad en el momento de la consulta.

## Enlaces

- [Hugging Face: hdae/karume-gemma4-qat-q4_0](https://huggingface.co/hdae/karume-gemma4-qat-q4_0)
- [Licencia Gemma 4](https://ai.google.dev/gemma/docs/gemma_4_license)
- [google/gemma-4-E2B-it](https://huggingface.co/google/gemma-4-E2B-it)
- [google/gemma-4-E2B-it-qat-q4_0-unquantized](https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized)
- [google/gemma-4-E4B-it-qat-q4_0-unquantized](https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized)
- [google/gemma-4-12B-it-qat-q4_0-unquantized](https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized)
- [google/gemma-4-26B-A4B-it-qat-q4_0-unquantized](https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized)
- [Pull request #51 de google/gemma-4-E2B-it (remediación de tokens defectuosos)](https://huggingface.co/google/gemma-4-E2B-it/discussions/51)
