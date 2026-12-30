# 21313iaksda/Huihui-MiniCPM5-2B-abliterated

## Resumen

Huihui-MiniCPM5-2B-abliterated es una version "abliterada" (sin mecanismos de rechazo) del modelo openbmb/MiniCPM5-2B, un modelo de lenguaje de 2.000 millones de parametros desarrollado por OpenBMB para despliegue en dispositivo y edge. La modificacion la firma el usuario 21313iaksda, que aplica una tecnica de abliteracion para eliminar las respuestas de rechazo del modelo base sin recurrir a TransformerLens.

El modelo hereda las etiquetas del base: soporte de contexto largo, tool calling, generacion conversacional y orientacion a edge-ai, con idiomas ingles y chino. La arquitectura es de tipo transformer con identificador de modelo tipo llama, y se distribuye en formato safetensors con licencia Apache 2.0.

Es relevante ahora como muestra de una tendencia creciente: variantes abliteradas de modelos pequenos publicadas de forma comunitaria. El propio autor advierte de que el resultado es una implementacion "cruda, prueba de concepto" y que, por el tamano reducido del modelo, el rendimiento tras la ablacion "sigue siendo insuficiente".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tipo llama, segun tags del repo) |
| Parametros totales | 2B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en detalle (etiqueta "long-context" en el repo) |
| Tipos de cuantizacion | No disponible (el repo no publica variantes cuantizadas; la model card usa bfloat16/float16/float32) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo deriva de openbmb/MiniCPM5-2B, un transformer de 2B parametros orientado a inferencia en dispositivo. Sobre el modelo base se ha aplicado una ablacion de capas: segun la model card se abliteran las capas 6 a 37 y la 40 (indexacion 0-based), lo que modifica los pesos de las proyecciones residuales/atencion para suprimir la direccion de rechazo. El autor indica que este es un metodo de ablacion propio, pensado para explorar que capas tienen mayor impacto en el proceso.

No se proporcionan datos del entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni hiperparametros de la ablacion mas alla del listado de capas afectadas. La model card incluye un script de ejemplo que emplea `trust_remote_code=True` y `AutoModelForCausalLM`/`AutoTokenizer` de `transformers`, con un streamer personalizado que mide latencia al primer token y tokens por segundo; el script hace referencia a etiquetas think en la salida, lo que sugiere que el modelo base puede tener modo de razonamiento.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Tool calling / function calling (etiqueta "tool-calling" del repo).
- Contexto largo (etiqueta "long-context"), aunque sin longitud exacta publicada.
- Orientacion a despliegue en dispositivo y edge ("on-device", "edge-ai").
- Capacidad de razonamiento en contexto extendido inferida de las etiquetas del base, pero no documentada en detalle.
- Sin mecanismos de rechazo por seguridad tras la abliteracion ("uncensored"), con el objetivo de responder a peticiones que el modelo base rechazaria.
- No se documentan capacidades de vision, audio ni generacion de codigo especializada.

## Casos de uso

- **Generacion conversacional sin filtros en investigacion**: el modelo responde a peticiones que el base rechazaria, lo que es util para estudiar el efecto de la abliteracion sobre el comportamiento y la seguridad del modelo.
- **Despliegue en edge con 2B parametros**: al ser un modelo de 2B y con soporte de transformers, se puede ejecutar en portatiles, mini-PC o telefonos con cuantizacion, para chatbots locales de bajo coste.
- **Tool calling en pipelines internos**: el repo declara soporte de function calling; se puede emplear en agentes locales que llaman a APIs internas, donde la cuantizacion reduce el consumo de memoria.
- **Asistentes bilingues en/zh para mercados internacionales**: los dos idiomas declarados permiten atender usuarios angloparlantes y sinoparlantes con el mismo checkpoint.
- **Prototipado rapido de aplicaciones de contexto largo**: la etiqueta long-context permite documentar resumenes o Q&A sobre textos moderadamente extensos sin desplegar modelos grandes.
- **Base para fine-tuning comunitario**: el checkpoint se ofrece como version modificada de un modelo abierto, y puede servir de punto de partida para ajustes especificos con LoRA sobre los pesos safetensors.
- **Evaluacion de metodos de abliteracion**: el autor explicita que busca probar su metodo en capas concretas; este checkpoint funciona como objeto de estudio para comparar el rendimiento del base frente al abliterado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: en bfloat16/float16, un modelo de 2B parametros ocupa aproximadamente 4 a 5 GB de memoria (el repo pesa 5,0 GB en safetensors). Con cuantizacion de 8 bits puede bajar a unos 2,5 GB y con 4 bits a unos 1,5 GB; no se publican checkpoints cuantizados.
- **GPU recomendadas**: cualquier GPU con 6-8 GB de VRAM, como RTX 3060/4060 o T4, permite inferencia en precision completa; GPU de mayor capacidad (A100, H100) son innecesarias para un 2B.
- **GPU de consumo**: cabe en consumer GPU de gama media y en GPUs integradas con memoria compartida si se cuantiza.
- **Opciones de despliegue**: transformers (ejemplo incluido en la model card), text-generation-inference (etiqueta en el repo), endpoints compatibles. No se menciona soporte de llama.cpp, Ollama ni GGUF.
- **Latencia y throughput**: no se publican cifras; el script de ejemplo mide tokens por segundo y latencia al primer token, pero no hay valores de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| 21313iaksda/Huihui-MiniCPM5-2B-abliterated | 2B (sin verificar) | No disponible | Apache 2.0 | Hugging Face, safetensors |
| openbmb/MiniCPM5-2B (base) | 2B | No disponible (etiqueta long-context) | Apache 2.0 | Hugging Face, safetensors |
| Huihui-AI MiniCPM 2B abliterated (referencia mencionada en la card) | 2B | No disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a los datos publicados en la informacion disponible; no se han encontrado benchmarks ni otros modelos comparables con datos verificables.

## Limitaciones y advertencias

- **Rendimiento degradado por la ablacion**: el autor afirma que, por el tamano reducido del modelo, "el rendimiento sigue siendo insuficiente" tras la ablacion; es un resultado de prueba de concepto, no un modelo listo para produccion.
- **Riesgo de alucinacion**: al ser un modelo de 2B y estar abliterado, la probabilidad de alucinaciones aumenta; el autor no documenta evaluaciones de fidelidad.
- **Sesgos**: no se han publicado estudios de sesgo; al eliminar rechazos, el modelo puede generar contenido sesgado o inapropiado.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el checkpoint se distribuye como modificacion de un modelo base; conviene revisar los terminos aplicables a la distribucion de variantes modificadas.
- **Idiomas**: solo en y zh; no hay evaluacion de calidad en otros idiomas, incluido el castellano.
- **Contexto**: la longitud exacta no esta documentada, por lo que no se puede garantizar el comportamiento en ventanas muy largas.
- **Repositorio sin validacion**: 0 descargas y 0 likes en el momento de la consulta, creado el 2026-12-30; no hay evidencia publica de uso ni de calidad.
- **Confiar en `trust_remote_code`**: el script de ejemplo lo exige, lo que implica ejecutar codigo remoto del autor del repo.
- **Etiquetas think**: la model card menciona etiquetas think en el codigo del streamer; el contenido generado puede incluir razonamiento interno que conviene filtrar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/21313iaksda/Huihui-MiniCPM5-2B-abliterated
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Repositorio de la tecnica de abliteracion: https://github.com/Sumandora/remove-refusals-with-transformers
- Repositorio del autor referenciado en la card: https://huggingface.co/huihui-ai/Huihui-MiniCPM5-2B-abliterated
