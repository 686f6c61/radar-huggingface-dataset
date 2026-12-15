# hdae/karume-gemma4

## Resumen

`hdae/karume-gemma4` es una conversión no oficial de los checkpoints de texto de la familia Gemma 4 de Google (`google/gemma-4-E2B-it` y `google/gemma-4-E4B-it`, junto con sus cabezas drafter de predicción multi-token) al formato de contenedor `.krm` del runtime de inferencia WebGPU **Karume**. No es un modelo nuevo ni un fine-tuning: los pesos bf16 del decodificador de texto se mantienen sin cambios y se reexpresan en una secuencia de partes `.krm` cuya primera parte contiene el grafo y los descriptores del modelo. El objetivo es ejecutar el modelo en el navegador, en Node (con una implementación de WebGPU inyectada) y en Deno, con una interfaz de cadena a cadena.

La distribución es exclusivamente de texto: los checkpoints originales también incluyen torres de visión y audio, pero esta conversión no las contiene y no acepta imágenes ni audio. El tokenizador y el formato de chat viajan con los pesos, de modo que la llamada `chat()` renderiza los turnos, codifica, muestrea y decodifica de forma incremental. La capacidad de contexto por defecto es de 4096 tokens, configurable hasta 131072 (el límite de posición declarado del modelo), con prefill en bloques de 768 filas por defecto.

Su relevancia es de nicho pero concreta: permite desplegar Gemma 4 (tamaños E2B y E4B) en entornos sin Python ni `transformers`, con decodificación especulativa mediante los drafter incluidos, y con gestión explícita de memoria al mantener los embeddings por capa fuera del conjunto residente en GPU. El repositorio ocupa 38,3 GB y no tiene descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (decodificador de texto de Gemma 4) con drafter de predicción multi-token; grafo trazado en formato Karume `gemma4/1` |
| Parametros totales | no disponible (variantes E2B y E4B; cifras exactas no publicadas en la información disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens por defecto; configurable entre la longitud de bloque en uso y 131072 (límite de posición declarado) |
| Tipos de cuantizacion | `bf16` y `bf16-fast` para los modelos principales; drafter cuantizados a int8 en todas sus capas, incluidas las lineales |
| Idiomas soportados | no disponible (la model card remite a las tarjetas upstream) |
| Licencia | Apache 2.0 (con enlace adicional a la licencia de Gemma 4 de Google) |
| Formato de pesos | Contenedor Karume `.krm` (secuencia de partes; manifiesto `karume.json` versión `karume/6`); no legible por `transformers` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 4 en su variante de decodificador de texto, con embeddings por capa (per-layer embeddings) que en esta conversión se han sacado del grafo y se tratan como activos del contenedor: el host los recolecta y los entrega al grafo como entrada, de modo que quedan fuera del conjunto residente en GPU y el cargador solo lee los rangos de vocabulario que una conversación toca realmente. Las tablas cos/sin de rotación (RoPE) no se distribuyen: se generan en el host por bloque a partir de los parámetros `rope` declarados. El prefill se ejecuta en bloques de 768 filas por defecto, y la longitud de bloque puede subirse hasta 768, que es el límite superior trazado del símbolo de bloque.

No hubo reentrenamiento ni fine-tuning. Los pesos del decodificador principal se conservan en bf16 sin cambios respecto al checkpoint original; los drafter (cabezas de predicción multi-token de `gemma-4-E2B-it-assistant` y `gemma-4-E4B-it-assistant`) se redistribuyen con su cabeza de salida dispersa por clústeres sustituida por una proyección densa sobre el vocabulario completo, y con sus propios pesos cuantizados a int8 en todas las capas. Los drafter leen los estados clave/valor y la tabla de embeddings de su modelo principal en lugar de portar los suyos. El exportador utilizado fue `karume/0.25.0`. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional con formato de chat incluido en los pesos: `chat()` renderiza turnos, codifica, muestrea y decodifica incrementalmente.
- Decodificación especulativa mediante los drafter de predicción multi-token incluidos (variantes E2B y E4B).
- Ejecución en navegador (WebGPU), Node (con implementación de WebGPU proporcionada) y Deno.
- Contexto largo configurable hasta 131072 tokens, con gestión de memoria por rangos de vocabulario.
- Interfaz de cadena a cadena: el llamante entrega mensajes y recibe fragmentos de texto a medida que se deciden.
- Capacidades de razonamiento, código, matemáticas y multilingüismo: no detalladas en esta distribución; la model card remite explícitamente a las tarjetas upstream de Gemma 4.
- Sin capacidades multimodales: no incluye torres de visión ni audio y no acepta imágenes ni audio.

## Casos de uso

- **Asistentes conversacionales en el navegador**: el modelo se ejecuta íntegramente en WebGPU sin backend Python, con tokenizador y formato de chat embebidos, lo que permite ofrecer un chat local en una aplicación web sin enviar datos a un servidor.
- **Aplicaciones de escritorio o CLI en Node/Deno**: la interfaz de cadena a cadena y la carga selectiva de rangos de vocabulario encajan en herramientas de línea de comandos o plugins de editor que necesitan un modelo de texto ligero sin dependencias de `transformers`.
- **Generación incremental con baja latencia percibida**: los drafter de predicción multi-token permiten decodificación especulativa, adecuada para interfaces donde importa el tiempo hasta el primer token y la fluidez del streaming.
- **Procesamiento de documentos largos en local**: con contexto configurable hasta 131072 tokens, el modelo puede resumir o extraer información de documentos extensos sin salir del dispositivo, siempre que la memoria del host y la GPU lo permitan.
- **Prototipado de pipelines de inferencia WebGPU**: el formato `.krm` con grafo trazado y manifiesto `karume.json` sirve para experimentar con despliegues de LLM en el navegador y comparar cuantizaciones `bf16` frente a `bf16-fast`.
- **Evaluación de Gemma 4 sin stack de Python**: investigadores que quieran probar E2B o E4B en entornos restringidos (sandbox de navegador, contenedores mínimos) pueden usar esta conversión como alternativa al checkpoint original.
- **Integración en flujos de CI/CD para pruebas de regresión de prompts**: al fijar un commit del repositorio, se obtiene un entorno reproducible para ejecutar conjuntos de prompts y comparar salidas entre versiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 38,3 GB e incluye las variantes `e2b` y `e4b` en `bf16` y `bf16-fast`, además de los drafter en int8. La carga selectiva de rangos de vocabulario y la exclusión de los embeddings por capa del conjunto residente reducen el uso de memoria respecto a una carga completa.
- GPU recomendadas: no disponible. El runtime es WebGPU, por lo que requiere una implementación de WebGPU funcional (navegador compatible, Node con implementación inyectada o Deno).
- Cabe en GPU de consumo: no disponible; depende de la variante (`e2b` o `e4b`) y de la cuantización elegida, datos no publicados en la información disponible.
- Opciones de despliegue: runtime Karume (navegador, Node, Deno) mediante `Pipeline.fromPretrained` del paquete `jsr:@karume/models/gemma`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el contenedor `.krm` no es legible por `transformers`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hdae/karume-gemma4` | E2B y E4B (cifras exactas no disponibles) | 4096 por defecto, hasta 131072 | Contenedor Karume `.krm` | Apache 2.0 | Hugging Face, runtime Karume |
| `google/gemma-4-E2B-it` | E2B (cifras exactas no disponibles) | no disponible | Checkpoint original (legible por `transformers`) | Apache 2.0 | Hugging Face |
| `google/gemma-4-E4B-it` | E4B (cifras exactas no disponibles) | no disponible | Checkpoint original (legible por `transformers`) | Apache 2.0 | Hugging Face |

La diferencia principal frente a los checkpoints originales no es de capacidad sino de formato y runtime: esta conversión elimina las torres de visión y audio, cambia el contenedor y añade drafter cuantizados a int8 para decodificación especulativa. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- **Conversión no oficial**: no está afiliada ni respaldada por Google; los cambios respecto al checkpoint original se documentan en `NOTICE.md` según la sección 4(b) de Apache 2.0.
- **Sin multimodalidad**: no incluye torres de visión ni audio; no acepta imágenes ni audio aunque el checkpoint original sí las contenga.
- **Incompatibilidad con el ecosistema `transformers`**: el contenedor `.krm` con grafo embebido solo lo lee el pipeline Karume que implementa `gemma4/1`; no se puede cargar con `AutoModelForCausalLM` ni con servidores de inferencia estándar.
- **Capacidades y seguridad no reexpresadas**: la model card no restata capacidades, limitaciones, uso previsto, evaluaciones ni guía de seguridad; remite a las tarjetas upstream, que deben consultarse antes de usar el modelo.
- **Idiomas no especificados**: la información disponible no detalla los idiomas soportados.
- **Riesgo de alucinación y sesgos**: no documentados en esta distribución; aplican los del modelo base.
- **Licencia**: Apache 2.0 en el repositorio, con enlace adicional a la licencia de Gemma 4 de Google; conviene revisar ambas antes de un uso comercial.
- **Madurez del repositorio**: 0 descargas y 0 likes en el momento de la consulta; el autor recomienda fijar un commit para builds reproducibles en lugar de seguir `main`.
- **Dependencia de WebGPU**: el despliegue requiere una implementación de WebGPU operativa en el entorno de destino.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hdae/karume-gemma4
- Modelo base E2B: https://huggingface.co/google/gemma-4-E2B-it
- Modelo base E4B: https://huggingface.co/google/gemma-4-E4B-it
- Drafter E2B: https://huggingface.co/google/gemma-4-E2B-it-assistant
- Drafter E4B: https://huggingface.co/google/gemma-4-E4B-it-assistant
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Paquete Karume para Gemma: `jsr:@karume/models/gemma`
