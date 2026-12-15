# alphaedge-ai/gemma-3-270m-it-cos-32768

## Resumen

`alphaedge-ai/gemma-3-270m-it-cos-32768` es una version podada (trimmed) del modelo instructivo `google/gemma-3-270m-it`, adaptada especificamente al idioma corso mediante la reduccion del vocabulario del tokenizador de 262.144 a 32.768 tokens. El autor, alphaedge-ai, aplica la tecnica de trimming documentada por Loick Bourdois en el blog de Hugging Face, que consiste en identificar los tokens realmente utiles para un idioma o dominio concreto y eliminar el resto del vocabulario junto con las filas y columnas correspondientes de la matriz de embeddings.

El resultado es un modelo de 121.297.536 parametros (un 54,76% menos que los 268.098.176 del original) con un repo de aproximadamente 0,2 GB, lo que reduce drasticamente la huella de memoria y facilita el despliegue en entornos con recursos muy limitados. La contrapartida es que el modelo pierde cobertura para otros idiomas, ya que los tokens eliminados no pueden recuperarse. Es relevante para desarrolladores que necesiten un modelo conversacional ultraligero para corso o para estudiar tecnicas de compresion de vocabulario aplicadas a modelos Gemma 3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 3 text, `gemma3_text`) |
| Parametros totales | 121.297.536 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; admite cuantizacion posterior con herramientas estandar) |
| Idiomas soportados | Corso (`co`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` de la familia Gemma 3 de Google, un transformer denso de 270 millones de parametros en su version original. La modificacion aplicada por alphaedge-ai es exclusivamente de vocabulario: se reduce el tamizador de 262.144 a 32.768 tokens (una reduccion del 87,50%), lo que implica recortar las matrices de embeddings de entrada y de salida y, con ello, el numero total de parametros. El proceso de seleccion de tokens se realizo mediante mineria sobre 108.548 textos del dataset `lbourdois/fineweb-2-trimming`, orientado al idioma corso.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento original, ni si hubo fases de RLHF o DPO en el modelo base. Tampoco se documenta si se realizo un reentrenamiento o fine-tuning posterior al trimming para recuperar rendimiento tras el recorte. La model card indica que el modelo podado deberia comportarse de forma similar al original dentro del idioma objetivo, pero advierte que el rendimiento en otros idiomas puede degradarse significativamente.

## Capacidades

- Generacion de texto conversacional en corso, con plantilla de chat (`apply_chat_template`) heredada de la version instructiva.
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano de 121 millones de parametros.
- Generacion de codigo y matematicas: capacidades residuales heredadas del modelo base, no garantizadas tras el recorte de vocabulario.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: restringidas al corso; el vocabulario recortado elimina tokens de otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Generacion de texto en corso para aplicaciones locales: el modelo puede producir respuestas conversacionales en corso con una huella de memoria muy reducida, adecuado para prototipos de asistentes en lengua corsa.
- Despliegue en dispositivos con recursos limitados: con 121 millones de parametros y un repo de 0,2 GB, cabe en CPU, moviles o Raspberry Pi para tareas de generacion de texto sin GPU dedicada.
- Educacion e investigacion sobre compresion de vocabulario: sirve como caso de estudio reproducible de la tecnica de trimming aplicada a un modelo Gemma 3, comparando el original con la version podada.
- Filtrado y clasificacion de texto en corso: puede usarse para tareas ligeras de etiquetado o generacion de resumenes en corpus corsos, siempre que no se requiera alta precision.
- Chatbots de bajo coste en entornos embebidos: integrable en aplicaciones de mensajeria o interfaces de voz locales donde el coste por inferencia debe ser minimo.
- Evaluacion de la degradacion por recorte de vocabulario: util para medir empiricamente cuanto rendimiento se pierde al pasar de 262.144 a 32.768 tokens en un modelo de 270 millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en FP16 (121 millones de parametros), y menos de 0,3 GB en cuantizacion de 8 bits o 4 bits.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; tambien funciona en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (libreria indicada en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp u Ollama requeririan conversion previa a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-270m-it-cos-32768 | 121.297.536 | 32.768 | No disponible | Gemma Terms of Use | Hugging Face |
| google/gemma-3-270m-it | 268.098.176 | 262.144 | No disponible | Gemma Terms of Use | Hugging Face |
| Otros modelos trimmed de la familia Gemma 3 | No disponible | No disponible | No disponible | Gemma Terms of Use | No disponible |

La comparativa principal es frente al modelo base original: el podado reduce parametros un 54,76% y vocabulario un 87,50%, a cambio de perder cobertura multilingue. No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del modelo base `google/gemma-3-270m-it`; no se documentan analisis especificos tras el trimming.
- Riesgo de alucinacion: elevado por el tamano reducido (121 millones de parametros) y por la perdida de vocabulario, que puede afectar a la coherencia en dominios fuera del corpus de mineria.
- Limitaciones de contexto o idioma: el modelo esta optimizado exclusivamente para corso; el rendimiento en otros idiomas puede degradarse gravemente porque los tokens eliminados no existen en el vocabulario.
- Restricciones de licencia: uso gobernado por los Gemma Terms of Use; el modelo no esta afiliado ni respaldado por Google.
- Caveats para produccion: no se han publicado benchmarks ni evaluaciones de calidad tras el recorte; se recomienda validar empiricamente antes de usar en produccion. El modelo tiene 43 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion comunitaria.
- La longitud de contexto no esta documentada en la informacion disponible, por lo que no debe asumirse la del modelo base sin verificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-cos-32768
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Gemma 3: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
