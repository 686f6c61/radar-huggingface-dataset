# florianvoss/Qwen3-4B-DFlash-N16-LLiMa-3.0.0

## Resumen

Qwen3-4B-DFlash-N16-LLiMa-3.0.0 es un paquete de artefactos compilados para el acelerador SiMa.ai Modalix, publicado por el usuario florianvoss sobre el modelo base Qwen3-4B-Autoround de SiMa.ai. No se trata de un modelo entrenado desde cero, sino de una distribucion empaquetada que combina un modelo objetivo Qwen3-4B cuantizado (activaciones BF16, pesos INT4) con un modelo borrador DFlash cuantizado a INT8 para decodificacion especulativa. El objetivo es acelerar la generacion en hardware de borde mediante la tecnica de speculative decoding, con una ventana de contexto maxima de 4.096 tokens.

El modelo hereda las capacidades del Qwen3-4B original de Alibaba, un transformer denso de 4.000 millones de parametros con soporte de razonamiento y generacion de texto. La contribucion del paquete es el pipeline de compilacion para el runtime LLiMa de SiMa.ai, que permite ejecutar el modelo en dispositivos Modalix con un incremento de throughput de generacion estimado en 2-4x frente a la decodificacion estandar, segun la model card.

Es relevante para desarrolladores que trabajen con inferencia en el borde sobre hardware SiMa.ai y necesiten reducir la latencia de decodificacion. Su utilidad queda acotada al ecosistema Modalix: los artefactos no son cargables con transformers.AutoModel y requieren el runtime Neat 0.6.0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con decodificacion especulativa DFlash |
| Parametros totales | 4.000 millones (modelo objetivo Qwen3-4B); modelo borrador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (entrada + salida); recompilable a 8.192 |
| Tipos de cuantizacion | Activaciones BF16, pesos objetivo INT4, pesos borrador INT8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Artefactos compilados para Modalix (no safetensors, no GGUF); tamano del repo 8,3 GB |

## Arquitectura y entrenamiento

El modelo objetivo es un transformer denso Qwen3-4B, cuantizado mediante el pipeline Autoround de SiMa.ai con activaciones BF16 y pesos INT4. Sobre el se acopla un modelo borrador DFlash cuantizado a INT8 que implementa decodificacion especulativa: el borrador propone varios tokens candidatos y el modelo objetivo los verifica en paralelo, aceptando los que coinciden con su distribucion. La model card indica que la ganancia de throughput depende de la tasa de aceptacion del borrador y de la aplicacion concreta.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en este paquete. El entrenamiento subyacente corresponde al Qwen3-4B original de Alibaba, del que no se aportan detalles en la informacion disponible. La innovacion tecnica destacable es el pipeline de compilacion (compile.sh) que genera artefactos ejecutables para el runtime LLiMa sobre Modalix, incluyendo la posibilidad de recompilar con contexto de 8.192 tokens mediante la variable MAX_NUM_TOKENS.

## Capacidades

- Generacion de texto autoregresiva sobre el modelo base Qwen3-4B.
- Razonamiento y generacion de codigo heredados del modelo Qwen3 original (no verificados en esta compilacion).
- Decodificacion especulativa con borrador DFlash para acelerar la generacion tras el primer token.
- Despliegue mediante CLI de LLiMa (`llima run`) y APIs compatibles con OpenAI u Ollama segun la documentacion de SiMa.ai.
- Integracion con la aplicacion de demostracion GenAI Multimodal Assistant de SiMa.ai.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia en el borde sobre dispositivos SiMa.ai Modalix: el paquete esta compilado especificamente para este hardware y se ejecuta con el runtime Neat 0.6.0 o superior, lo que permite desplegar generacion de texto local sin depender de la nube.
- Asistentes conversacionales embebidos: con 4.096 tokens de contexto el modelo puede gestionar dialogos multi-turno de longitud moderada en dispositivos con recursos limitados.
- Aceleracion de pipelines de generacion: la decodificacion especulativa DFlash ofrece un throughput 2-4x superior al modelo de decodificacion estandar, adecuado para aplicaciones que priorizan la latencia de generacion.
- Prototipado con la demo GenAI Multimodal Assistant: la guia oficial de SiMa.ai permite instalar y ejecutar la aplicacion de demostracion sobre el modelo compilado para validar el flujo completo.
- Servicio de API compatible con OpenAI u Ollama: siguiendo el tutorial Serve GenAI Models, se puede exponer el modelo como endpoint para integrarlo en aplicaciones existentes.
- Recompilacion para contexto extendido: mediante MAX_NUM_TOKENS=8192 se puede regenerar el paquete con 8.192 tokens de contexto para tareas que requieran entradas mas largas, como resumen de documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta un dato de rendimiento relativo: la decodificacion especulativa DFlash puede proporcionar aproximadamente 2-4x mas throughput de generacion que el modelo de decodificacion estandar, dependiendo de la aplicacion, la entrada y la tasa de aceptacion del borrador. Este rango es indicativo y no se aplica necesariamente al prefill ni a la latencia total de la aplicacion.

## Requisitos de hardware

- Hardware obligatorio: dispositivo SiMa.ai Modalix; el paquete no se ejecuta en GPU convencionales.
- Runtime: SiMa.ai Neat Runtime 0.6.0 o superior, con soporte de LLiMa y DFlash.
- Almacenamiento: repositorio de 8,3 GB; se recomienda descargar en /media/nvme/llima/models/.
- VRAM estimada en GPU: no aplica; no es compatible con CUDA ni con transformers.AutoModel.
- Despliegue: CLI de LLiMa (`llima run`), APIs compatibles con OpenAI u Ollama, y aplicacion GenAI Multimodal Assistant.
- Recompilacion: requiere un entorno SiMa.ai Model Compiler con soporte de compilacion LLiMa DFlash.
- Latencia y throughput absolutos: no disponibles; solo se documenta la mejora relativa de 2-4x en generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen3-4B-DFlash-N16-LLiMa-3.0.0 | 4.000 M | 4.096 (ampliable a 8.192) | BF16 act. / INT4 objetivo / INT8 borrador | apache-2.0 | SiMa.ai Modalix |
| Qwen3-4B-Autoround-a16w4 (SiMa.ai) | 4.000 M | no disponible | BF16 act. / INT4 pesos | apache-2.0 | SiMa.ai Modalix |
| Qwen3-4B (Alibaba, original) | 4.000 M | no disponible en esta ficha | BF16 nativo | apache-2.0 | GPU convencionales |

La diferencia principal frente al modelo estandar de SiMa.ai es la incorporacion del borrador DFlash para decodificacion especulativa, que aporta la mejora de throughput descrita. Frente al Qwen3-4B original, este paquete esta restringido al hardware Modalix y no puede ejecutarse en GPU estandar.

## Limitaciones y advertencias

- Los artefactos estan compilados para Modalix y no pueden cargarse con transformers.AutoModel ni ejecutarse en GPU convencionales.
- El contexto esta limitado a 4.096 tokens en el paquete descargable; ampliarlo requiere recompilar ambos componentes.
- La ganancia de 2-4x en throughput es indicativa y depende de la tasa de aceptacion del borrador y de la carga de trabajo; no se aplica al prefill ni a la latencia total.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad de esta compilacion concreta.
- Idiomas soportados no documentados en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes, por lo que no cuenta con validacion de la comunidad.
- La licencia apache-2.0 permite uso comercial, pero se recomienda revisar los terminos de los repositorios de origen (simaai y Qwen3-4B) por posibles condiciones adicionales.
- Requiere el runtime Neat 0.6.0 o superior y permisos de acceso a /media/nvme en el dispositivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/florianvoss/Qwen3-4B-DFlash-N16-LLiMa-3.0.0
- Modelo de decodificacion estandar: https://huggingface.co/simaai/Qwen3-4B-Autoround-a16w4
- Checkpoint objetivo: https://huggingface.co/simaai/Qwen3-4B-Autoround-Safetensors
- Checkpoint borrador: https://huggingface.co/simaai/Qwen3-4B-DFlash-b16-RTN-INT8-Safetensors
- Guia de inicio de Neat: https://developer.sima.ai/software/getting-started/
- GenAI con LLiMa: https://developer.sima.ai/software/genai-llima/
- Servir modelos GenAI: https://developer.sima.ai/software/tutorials/serve-genai-models
- Demo GenAI Multimodal Assistant: https://developer.sima.ai/examples/app/genai%2Fmultimodal-assistant
