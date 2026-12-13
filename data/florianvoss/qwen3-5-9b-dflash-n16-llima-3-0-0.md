# florianvoss/Qwen3.5-9B-DFlash-N16-LLiMa-3.0.0

## Resumen

Qwen3.5-9B-DFlash-N16-LLiMa-3.0.0 (publicado por el autor florianvoss bajo el identificador interno Qwen3.5-9B-Autoround-DFlash-a16w4) es un paquete compilado del modelo multimodal Qwen3.5-9B, optimizado y empaquetado para ejecutarse en el hardware de borde SiMa.ai Modalix mediante el runtime LLiMa. No es un modelo entrenado desde cero, sino un artefacto de despliegue que combina el modelo objetivo (target) cuantizado a INT4 con un modelo borrador (draft) cuantizado a INT8 para decodificacion especulativa DFlash.

El paquete resuelve un problema muy concreto: llevar un modelo de lenguaje y vision de 9.000 millones de parametros a un acelerador de inferencia de bajo consumo, con un contexto utilizable de 4.096 tokens y una resolucion de imagen fija de 448 x 448. La decodificacion especulativa DFlash permite, segun el autor, multiplicar por 2 a 4 el throughput de generacion respecto al modelo de decodificacion estandar, a costa de depender de la aceptacion del borrador.

Es relevante para desarrolladores que trabajen con el stack de SiMa.ai y necesiten desplegar un asistente multimodal en el dispositivo, no en la nube. La licencia Apache 2.0 facilita el uso comercial, pero el artefacto solo es utilizable con el runtime propietario Neat 0.6.0 o superior y no puede cargarse con transformers.AutoModel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con decodificacion especulativa DFlash; pesos compilados para SiMa.ai Modalix |
| Parametros totales | 9.000 millones (aproximado, segun el nombre del modelo base Qwen3.5-9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens (entrada y salida combinadas); recompilable a 8.192 |
| Tipos de cuantizacion | Activaciones BF16, pesos del target INT4, pesos del draft/assistant INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefactos compilados para LLiMa/Modalix (no safetensors, no GGUF); tamano del repo 17,0 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-9B en su variante Autoround, un transformer multimodal que procesa imagenes y texto. Sobre el se aplica DFlash, una tecnica de decodificacion especulativa en la que un modelo borrador ligero propone varios tokens que el modelo objetivo verifica en paralelo; el paquete incluye tanto el target como su draft correspondiente, y ambos deben mantenerse juntos en el mismo directorio padre para que llima los localice.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, ya que la model card solo describe el proceso de compilacion y despliegue, no el entrenamiento del modelo base. La innovacion tecnica destacable es la propia cadena de compilacion (compile.sh y recompile.json), que permite regenerar los artefactos con soporte de DFlash y ajustar la ventana de contexto mediante la variable MAX_NUM_TOKENS.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno dentro de la ventana de 4.096 tokens.
- Comprension de imagenes (image-text-to-text) con resolucion fija de 448 x 448.
- Decodificacion especulativa DFlash para acelerar la generacion tras el primer token.
- Ejecucion local en dispositivo SiMa.ai Modalix mediante el runtime LLiMa.
- APIs compatibles con OpenAI y Ollama a traves de la guia "Serve GenAI Models".
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal en el borde: describir imagenes capturadas por una camara conectada al dispositivo Modalix, usando la entrada fija de 448 x 448 y la ventana de 4.096 tokens para dialogos cortos.
- Clasificacion y etiquetado visual en planta: procesar imagenes de inspeccion y generar descripciones o etiquetas textuales sin enviar datos a la nube, lo que reduce latencia y cumple requisitos de privacidad.
- Chat de atencion al cliente embebido: desplegar un endpoint compatible con OpenAI en el propio dispositivo para conversaciones multi-turno de longitud moderada.
- Prototipado de aplicaciones GenAI: usar la demo GenAI Multimodal Assistant para validar flujos de vision-lenguaje antes de invertir en infraestructura mayor.
- Inferencia de bajo consumo en entornos sin conectividad: el paquete compilado permite ejecutar un modelo de 9B en hardware de borde con cuantizacion INT4/INT8.
- Evaluacion de decodificacion especulativa: comparar el throughput del paquete DFlash frente al modelo de decodificacion estandar del mismo autor para medir la tasa de aceptacion del borrador en cargas reales.
- Recompilacion a contexto extendido: generar una variante de 8.192 tokens con MAX_NUM_TOKENS=8192 para tareas que requieran documentos o dialogos mas largos.

## Benchmarks y rendimiento

La model card indica una mejora de throughput de generacion de aproximadamente 2 a 4 veces frente al modelo de decodificacion estandar, dependiendo de la aplicacion, la entrada y la aceptacion del borrador. No se publican cifras absolutas de MMLU, HumanEval, GSM8K ni latencias concretas en la informacion disponible; el autor remite a benchmarks.md para mediciones detalladas, que no se incluyen en el material proporcionado.

| Metrica | Resultado |
|---|---|
| Aceleracion de generacion (DFlash vs. estandar) | 2-4x indicativo |
| MMLU / HumanEval / GSM8K | no disponible |
| Latencia y throughput absolutos | no disponible |

## Requisitos de hardware

- Hardware obligatorio: dispositivo SiMa.ai Modalix; el paquete no esta pensado para GPU convencional.
- Runtime: SiMa.ai Neat Runtime 0.6.0 o superior, con soporte de LLiMa y DFlash.
- Almacenamiento: aproximadamente 17,0 GB para el repositorio completo (target y draft).
- VRAM en GPU: no aplica; no es cargable con transformers.AutoModel ni con llama.cpp, vLLM u Ollama estandar.
- Despliegue: CLI llima run, API compatible con OpenAI/Ollama segun la guia de SiMa.ai, y demo GenAI Multimodal Assistant.
- Latencia y throughput estimados: solo se conoce el rango relativo de 2-4x; no hay cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-DFlash-N16-LLiMa-3.0.0 | 9B | 4.096 (8.192 recompilando) | BF16 activaciones, INT4 target, INT8 draft | Apache 2.0 | Solo SiMa.ai Modalix |
| Qwen3.5-9B-Autoround-a16w4 | 9B | no disponible | a16w4 | Apache 2.0 | SiMa.ai Modalix, decodificacion estandar |
| Qwen3.5-9B-Autoround-Safetensors | 9B | no disponible | checkpoint original | Apache 2.0 | Pesos safetensors, cargables con transformers |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de rendimiento de alternativas de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio contiene artefactos compilados para Modalix y no puede cargarse con transformers.AutoModel.
- La ventana de contexto del paquete descargable es de 4.096 tokens; ampliarla exige recompilar ambos componentes.
- La entrada de imagen esta fija a 448 x 448 en esta compilacion.
- Dependencia total del runtime propietario Neat 0.6.0 o superior; no hay soporte para vLLM, llama.cpp, Ollama estandar ni TGI.
- La aceleracion de 2-4x es indicativa y puede ser menor si el borrador tiene baja aceptacion; no se aplica necesariamente al prefill ni a la latencia total.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; conviene verificar el comportamiento multilingue del modelo base antes de usarlo en produccion.
- La licencia Apache 2.0 del paquete no exime de revisar los terminos de los checkpoints de origen y del runtime de SiMa.ai.

## Enlaces

- Hugging Face: https://huggingface.co/florianvoss/Qwen3.5-9B-DFlash-N16-LLiMa-3.0.0
- Modelo de decodificacion estandar: https://huggingface.co/simaai/Qwen3.5-9B-Autoround-a16w4
- Checkpoint target: https://huggingface.co/simaai/Qwen3.5-9B-Autoround-Safetensors
- Checkpoint draft: https://huggingface.co/simaai/Qwen3.5-9B-DFlash-RTN-INT8-Safetensors
- Guia de inicio de Neat: https://developer.sima.ai/software/getting-started/
- GenAI con LLiMa: https://developer.sima.ai/software/genai-llima/
- Servir modelos GenAI: https://developer.sima.ai/software/tutorials/serve-genai-models
- Demo GenAI Multimodal Assistant: https://developer.sima.ai/examples/app/genai%2Fmultimodal-assistant
- Mediciones detalladas: benchmarks.md (referenciado en la model card, no incluido en la informacion proporcionada)
