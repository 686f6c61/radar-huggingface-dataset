# FactorialGenrativeModals/delta-12b

## Resumen

Delta 12B es una redistribucion renombrada de los pesos de `mistralai/Mistral-Nemo-Instruct-2407`, publicada por el usuario FactorialGenrativeModals bajo licencia Apache 2.0. No se trata de un modelo original ni de un fine-tune: los pesos son los del modelo upstream de Mistral AI, convertidos a formato GGUF con cuantizacion Q4_K_M y acompanados de un system prompt propio que instruye al modelo a identificarse como "Delta 12B". El repositorio incluye tambien un `Modelfile` para Ollama con los valores de muestreo por defecto.

El modelo hereda la arquitectura y capacidades de Mistral Nemo Instruct 2407: un transformer denso de 12.247.782.400 parametros (aproximadamente 12,2B), con una ventana de contexto upstream de hasta 128K tokens, aunque los ajustes por defecto de esta distribucion limitan el contexto a 8.192 tokens por motivos de velocidad. Esta pensado como asistente general para razonamiento equilibrado, redaccion y ayuda con codigo.

Su relevancia es limitada desde el punto de vista tecnico, ya que no aporta mejoras de capacidad respecto al modelo base. Resulta util unicamente como empaquetado listo para usar en Ollama o llama.cpp con una identidad y unos defaults de inferencia predefinidos. La model card advierte explicitamente de que el renombrado y el cambio de system prompt alteran la identidad y el estilo, no la capacidad del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Mistral Nemo Instruct 2407; detalles finos no disponibles en la informacion proporcionada) |
| Parametros totales | 12.247.782.400 (unos 12,2B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128K tokens upstream; 8.192 tokens en los defaults de esta distribucion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible (la model card no detalla cobertura linguistica; el tag "greek" hace referencia a la familia de nombres, no al idioma griego) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`delta-12b-Q4_K_M.gguf`) y `Modelfile` para Ollama |

## Arquitectura y entrenamiento

La arquitectura corresponde integramente a Mistral Nemo Instruct 2407, un transformer denso de aproximadamente 12,2B parametros desarrollado por Mistral AI. Esta distribucion no incluye informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de alineacion (RLHF/DPO) del modelo original; la model card se limita a indicar que los pesos son los upstream convertidos a GGUF.

El unico cambio respecto al original, ademas del renombrado, es la sustitucion del system prompt y de los parametros de muestreo por defecto (temperatura 0.3, top-p 0.9 en el ejemplo de llama.cpp). La conversion a GGUF Q4_K_M fue realizada por `bartowski/Mistral-Nemo-Instruct-2407-GGUF`, no por el autor de esta redistribucion. No se documenta ninguna innovacion tecnica adicional ni modo de razonamiento extendido: la model card indica explicitamente que las respuestas se generan de forma directa.

## Capacidades

- Generacion de texto conversacional en modo instruct, heredada de Mistral Nemo Instruct 2407.
- Razonamiento general y redaccion, segun la descripcion del autor ("balanced reasoning, writing, and coding help").
- Ayuda con codigo a nivel de asistente general (sin garantias especificas de rendimiento documentadas en esta distribucion).
- Respuestas directas sin modo de pensamiento extendido ni etiquetas think.
- Identidad configurada como "Delta 12B" mediante system prompt.
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada (el modelo base lo soporta, pero esta distribucion no lo declara).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no soportados.

## Casos de uso

- Prototipado rapido en local con Ollama: el repositorio incluye un `Modelfile` listo para `ollama create`, lo que permite tener un asistente conversacional funcionando en pocos minutos sin configuracion adicional.
- Asistente de redaccion y correccion de textos: el modelo puede generar y reescribir parrafos en conversaciones multi-turno dentro de la ventana de 8.192 tokens configurada por defecto.
- Ayuda basica con codigo en entornos de desarrollo sin GPU dedicada: la cuantizacion Q4_K_M reduce el peso a unos 7,5 GB, lo que facilita su ejecucion en equipos modestos mediante llama.cpp.
- Chatbot interno de proposito general: adecuado para equipos que necesitan un asistente desplegado en infraestructura propia con licencia Apache 2.0 y sin dependencias de API externas.
- Evaluacion y comparacion de cuantizaciones: sirve como referencia practica para medir el impacto de Q4_K_M frente a los pesos originales en tareas de generacion de texto.
- Pruebas de integracion con llama.cpp: util para validar pipelines de inferencia local (CLI, servidores compatibles con endpoints) antes de adoptar el modelo base sin cuantizar.
- Base para experimentos de personalizacion de identidad: permite estudiar como un system prompt altera el estilo y las respuestas sin modificar los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica "Benchmark pending" y advierte de que, cuando existan cifras, provenDran de una unica maquina CPU-only y variaran segun el hardware.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,5 GB para los pesos Q4_K_M, mas overhead de contexto KV (variable segun la longitud de contexto; con 8.192 tokens el consumo adicional es moderado pero no cuantificado en la informacion disponible).
- GPU recomendadas: no especificadas por el autor. Por tamano, el modelo cabe en GPUs consumer con 8-12 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4080) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: si, en modelos con al menos 8-12 GB de VRAM para la cuantizacion Q4_K_M; tambien puede ejecutarse en CPU.
- Opciones de despliegue: Ollama (via `Modelfile` incluido), llama.cpp (`llama-cli`), y cualquier runtime compatible con GGUF. vLLM y TGI no se mencionan en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles. La model card solo indica que los benchmarks, cuando existan, se obtuvieron en una maquina CPU-only.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Delta 12B | 12,2B | 128K upstream / 8.192 por defecto | GGUF Q4_K_M | Apache 2.0 | Redistribucion renombrada con system prompt propio |
| Mistral Nemo Instruct 2407 | 12,2B | 128K | safetensors, GGUF (via terceros) | Apache 2.0 | Modelo base original de Mistral AI; identico en pesos |
| Mistral Nemo Instruct 2407 GGUF (bartowski) | 12,2B | 128K | GGUF (multiples cuantizaciones) | Apache 2.0 | Conversion de referencia; misma cuantizacion Q4_K_M disponible |

La comparativa relevante es directa: Delta 12B no se diferencia tecnicamente de su modelo base ni de las conversiones GGUF de terceros. La unica diferencia es el renombrado, el system prompt y los defaults de muestreo.

## Limitaciones y advertencias

- No es un modelo original ni un fine-tune: el renombrado y el system prompt cambian identidad y estilo, no la capacidad. Cualquier evaluacion debe hacerse contra el modelo base.
- La identidad "Delta 12B" es artificial y el modelo esta instruido a no discutir sus instrucciones, lo que puede dificultar la trazabilidad en auditorias.
- Riesgo de alucinacion inherente al modelo base, no mitigado por esta distribucion.
- La cuantizacion Q4_K_M introduce una perdida de calidad respecto a los pesos originales en precision completa.
- El contexto por defecto se reduce a 8.192 tokens, muy por debajo de los 128K del modelo base; usos con documentos largos requeriran reconfigurar el runtime.
- Cobertura de idiomas no documentada; no se garantiza un rendimiento optimo en castellano.
- El tag "greek" se refiere a la familia de nombres (letras griegas), no al idioma griego; no debe interpretarse como soporte linguistico.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar la atribucion a Mistral AI y el aviso de cambios (LICENSE y NOTICE).
- Repositorio sin descargas ni likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.
- No hay benchmarks publicados, por lo que no existen garantias de rendimiento medido en esta distribucion.
- El autor del repositorio no esta afiliado ni respaldado por los autores upstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FactorialGenrativeModals/delta-12b
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- Conversion GGUF de referencia: https://huggingface.co/bartowski/Mistral-Nemo-Instruct-2407-GGUF
