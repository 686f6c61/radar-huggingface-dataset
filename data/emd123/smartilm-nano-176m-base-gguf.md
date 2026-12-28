# EMD123/SmartiLM-Nano-176M-Base-GGUF

## Resumen

SmartiLM-Nano-176M-Base-GGUF es una version cuantizada en formato GGUF de SmartiLM-Nano, un modelo de lenguaje de tipo base (no instruido) especializado en hebreo e ingles. Lo desarrolla el usuario EMD123 y se distribuye a traves de Hugging Face con acceso restringido (requiere aceptar las condiciones de la licencia). El modelo deriva de un fine-tuning de google/gemma-3-270m y cuenta con 176.372.352 parametros, una reduccion respecto al modelo original que sugiere un proceso de poda o destilacion durante el ajuste.

Su relevancia radica en tres factores: es un modelo ultraligero (176M) disenado explicitamente para ejecucion on-device, incorpora hebreo como idioma principal (una lengua historicamente poco cubierta en modelos abiertos), y se publica en formato GGUF compatible con llama.cpp, lo que facilita su despliegue en CPU, moviles y dispositivos de borde mediante inferencia cuantizada. Al ser un modelo base, no dispone de plantilla de chat ni de alineamiento conversacional, y esta orientado a tareas de completado de texto y fine-tuning posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-3-270m); detalles concretos no disponibles |
| Parametros totales | 176.372.352 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones especificas no disponibles; repo de 1,1 GB) |
| Idiomas soportados | he (hebreo), en (ingles) |
| Licencia | Gemma (terminos de uso de Google) |
| Formato de pesos | GGUF (pensado para llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del checkpoint google/gemma-3-270m, que pertenece a la familia Gemma 3 de Google. La arquitectura subyacente es de tipo transformer, aunque la informacion disponible no detalla configuracion de capas, dimensiones de atencion ni mecanismos especificos. La reduccion de parametros desde el modelo original (270M) hasta 176.372.352 indica que el ajuste incluyo un proceso de poda estructurada o destilacion, aunque no se documenta el metodo exacto.

No se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens utilizados, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo se etiqueta como base-model, lo que implica ausencia de alineamiento instruccional: genera continuaciones de texto y requiere fine-tuning o prompting especifico para tareas concretas.

## Capacidades

- Generacion de texto y completado de secuencias (text-completion) en hebreo e ingles.
- Base para fine-tuning en tareas especificas del dominio hebreo.
- Inferencia on-device mediante llama.cpp (CPU, GPU de gama baja y dispositivos de borde).
- Soporte multilingue limitado a he y en.
- No dispone de modo conversacional ni plantilla de chat por su naturaleza de modelo base.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de vision, audio ni modo thinking.

## Casos de uso

- Completado de texto en hebreo en aplicaciones de escritorio o moviles: al ejecutarse via llama.cpp y ocupar menos de 1,1 GB en disco, puede integrarse en editores o teclados predictivos sin conexion.
- Fine-tuning ligero para dominios especificos en hebreo: su tamano reducido permite reentrenar con un unico GPU consumer para tareas como clasificacion o resumen en hebreo.
- Generacion de texto en dispositivos con recursos limitados: Raspberry Pi, telefonos o portatiles sin GPU dedicada pueden ejecutar la version cuantizada con llama.cpp.
- Prototipado rapido de pipelines de NLP en hebreo: sirve como baseline economico antes de escalar a modelos mayores como Gemma 3 de mayor tamano.
- Sistemas embebidos con requisitos de privacidad: la inferencia local evita enviar datos a la nube, adecuado para aplicaciones de salud o legal en hebreo.
- Educacion e investigacion sobre modelos pequenos: sirve para estudiar tecnicas de poda y destilacion aplicadas sobre la familia Gemma 3.
- Rellenado de plantillas y generacion de texto corto en ingles/hebreo en aplicaciones de bajo consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con cuantizacion Q4 (modelo de 176M parametros); la RAM necesaria depende de la cuantizacion concreta, no disponible en la informacion.
- GPU recomendadas: innecesarias; el modelo cabe en cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) y funciona razonablemente en CPU.
- Cabe en consumer GPU y tambien en dispositivos sin GPU: telefonos, Raspberry Pi, portatiles de gama baja.
- Opciones de despliegue: llama.cpp (formato nativo del repositorio), Ollama (a partir del GGUF), y otros runners compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput estimados: no disponibles. Para modelos de este tamano en llama.cpp sobre CPU moderna se esperan decenas de tokens por segundo, pero no hay mediciones publicadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| SmartiLM-Nano-176M-Base-GGUF | 176M | no disponible | he, en | Gemma | GGUF | Acceso restringido (gated) |
| google/gemma-3-270m | 270M | no disponible | multilingue (Google) | Gemma | safetensors | Abierto con aceptacion de licencia |
| Qwen2.5-0.5B | ~494M | 32K | multilingue (mas de 29) | Apache 2.0 | safetensors, GGUF | Abierto |
| SmolLM2-135M | ~135M | 8K | ingles | Apache 2.0 | safetensors, GGUF | Abierto |

Nota: los datos de contexto y parametros de modelos comparables se basan en informacion publica general; para este modelo concreto no se dispone de contexto documentado. SmartiLM-Nano destaca por su cobertura de hebreo, mientras que SmolLM2 y Qwen2.5 se orientan a ingles y multilingue general sin foco en hebreo.

## Limitaciones y advertencias

- Modelo base sin alineamiento: no sigue instrucciones ni mantiene conversaciones; requiere fine-tuning o formatos de completado especificos.
- Riesgo elevado de alucinacion y texto incoherente por el tamano reducido (176M) y la falta de datos de evaluacion.
- Cobertura idiomatica limitada a hebreo e ingles; otros idiomas no estan soportados.
- Longitud de contexto no documentada, lo que dificulta el diseno de aplicaciones con ventanas largas.
- Licencia Gemma con terminos de uso de Google: existen restricciones para ciertos usos (por ejemplo, no se permite el uso en ciertos contextos prohibidos por la licencia Gemma); revisar terminos antes de uso comercial.
- Acceso restringido en Hugging Face (gated): requiere aceptar condiciones y puede no estar disponible para descarga automatica en pipelines.
- Sin benchmarks publicados: no hay evidencia empirica de calidad frente a alternativas.
- Sin documentacion de composicion del dataset: no se puede evaluar sesgo de entrenamiento ni contaminacion de datos.

## Enlaces

- Hugging Face: https://huggingface.co/EMD123/SmartiLM-Nano-176M-Base-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-270m
- llama.cpp (runner compatible con GGUF): https://github.com/ggml-org/llama.cpp
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
