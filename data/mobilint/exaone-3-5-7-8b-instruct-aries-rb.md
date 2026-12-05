# mobilint/EXAONE-3.5-7.8B-Instruct-aries-rb

## Resumen

EXAONE-3.5-7.8B-Instruct-aries-rb es una versión del modelo EXAONE-3.5-7.8B-Instruct de LG AI Research, compilada y optimizada por Mobilint para su propio hardware NPU (unidad de procesamiento neuronal). No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue: el modelo base se ha convertido al stack de aceleración de Mobilint bajo la etiqueta "aries-rb" y está pensado para ejecutarse exclusivamente dentro de ese entorno.

El modelo base EXAONE-3.5-7.8B-Instruct es un transformer decoder-only de aproximadamente 7.800 millones de parámetros, entrenado por LG AI Research con soporte para inglés y coreano, y ajustado para instrucciones y conversación. La versión de Mobilint hereda esas capacidades lingüísticas y de razonamiento, pero las empaqueta en un formato propietario que depende del runtime de Mobilint.

La relevancia de este repositorio es acotada: resulta útil para equipos que ya operan infraestructura NPU de Mobilint y quieren desplegar un modelo instructivo bilingüe inglés-coreano sin pasar por el proceso de compilación. Para el resto de la comunidad, el modelo de referencia directo es el EXAONE-3.5-7.8B-Instruct original de LGAI-EXAONE. El repositorio acumula 983 descargas y no tiene likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base EXAONE-3.5-7.8B-Instruct), compilado para NPU de Mobilint |
| Parametros totales | 7.800 millones (modelo base); el checkpoint safetensors del repo declara 419.430.400 parametros en el artefacto empaquetado |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; el artefacto es un binario compilado para NPU, no un checkpoint estándar cuantizable por el usuario |
| Idiomas soportados | inglés (en) y coreano (ko) |
| Licencia | EXAONE license (other, license_name: exaone), con enlace a la licencia del modelo base |
| Formato de pesos | safetensors (repo de 49,0 GB) con código personalizado (custom_code) para el runtime de Mobilint |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo EXAONE-3.5-7.8B-Instruct de LG AI Research: un transformer decoder-only denso de unos 7.800 millones de parámetros, entrenado con datos multilingües (inglés y coreano) y sometido a ajuste por instrucciones y preferencias. La model card de este repositorio no aporta detalles adicionales sobre el número de tokens de entrenamiento, la composición del dataset ni las técnicas de alineación empleadas.

La contribución de Mobilint no es de entrenamiento, sino de compilación: el modelo se convierte al stack de aceleración "aries-rb" para ejecutarse sobre NPUs de Mobilint. Esto implica que el grafo computacional se optimiza para ese hardware concreto y que el artefacto resultante no es portable a GPUs convencionales sin volver al modelo base. El repositorio incluye código personalizado (custom_code) necesario para cargar el modelo con la librería transformers dentro del entorno de Mobilint.

## Capacidades

- Generación de texto conversacional e instrucciones en inglés y coreano, heredadas del modelo base EXAONE-3.5-7.8B-Instruct.
- Razonamiento de propósito general y respuesta a preguntas.
- Generación de código y resolución de problemas matemáticos, según las capacidades del modelo base.
- Soporte de conversaciones multi-turno con formato de chat instructivo.
- Capacidades de tool calling y agentes: no confirmadas en la información proporcionada para este artefacto.
- Capacidades multimodales (visión, audio): no disponibles en este modelo.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.

## Casos de uso

- Despliegue en infraestructura NPU de Mobilint: el caso principal y prácticamente exclusivo. Equipos que ya operan aceleradores de Mobilint pueden cargar este artefacto directamente y servirlo como modelo de chat sin recompilar.
- Asistencia conversacional en inglés y coreano: atención a usuarios en entornos empresariales donde se requiere un modelo instructivo bilingüe y el hardware disponible es NPU de Mobilint.
- Procesamiento de documentos y resumen en coreano: el modelo base maneja coreano con soltura, lo que permite resumir informes o extraer información de textos en ese idioma dentro de un pipeline on-premise.
- Generación de código en entornos con restricciones de hardware: para equipos que desarrollan sobre NPU y necesitan autocompletado o explicación de código sin depender de GPUs.
- Chatbot interno de soporte técnico: con la ventana de contexto del modelo base (no confirmada aquí), puede gestionar conversaciones multi-turno en un despliegue cerrado.
- Evaluación comparativa de rendimiento NPU frente a GPU: útil para medir latencia y throughput del stack de Mobilint con un modelo instructivo conocido.
- Prototipado de asistentes bilingües en mercados coreano-angloparlantes: el modelo cubre ambos idiomas sin necesidad de modelos separados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU de Mobilint con el stack de aceleración "aries-rb". El artefacto no está pensado para GPUs convencionales.
- VRAM estimada para inferencia en GPU: no aplicable directamente; el modelo compilado no se ejecuta en GPU. Para el modelo base de 7.800 millones de parámetros en GPU, se requerirían aproximadamente 16 GB en FP16 o 6-8 GB en cuantización de 4 bits, pero eso corresponde al EXAONE-3.5-7.8B-Instruct original.
- GPU recomendadas: no aplicable para este artefacto. Para el modelo base: A100, H100, L40S o RTX 4090 (esta última en cuantización).
- ¿Cabe en GPU de consumo? El modelo base sí, en cuantización de 4 bits (RTX 3090/4090). El artefacto de Mobilint, no.
- Opciones de despliegue: runtime de Mobilint con transformers y custom_code. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| mobilint/EXAONE-3.5-7.8B-Instruct-aries-rb | 7.800 M (base) | no disponible | en, ko | EXAONE (other) | NPU Mobilint |
| LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct | 7.800 M | no disponible | en, ko | EXAONE (other) | GPU, transformers, vLLM |
| Qwen2.5-7B-Instruct | 7.600 M | 128 K | multilingüe | Apache 2.0 | GPU, vLLM, llama.cpp, Ollama |
| Llama-3.1-8B-Instruct | 8.000 M | 128 K | multilingüe | Llama 3.1 Community | GPU, vLLM, llama.cpp, Ollama |

La diferencia clave frente a las alternativas es la portabilidad: este artefacto solo funciona en NPU de Mobilint, mientras que el modelo base y los competidores se despliegan en GPU con runtimes estándar. La licencia EXAONE, además, es más restrictiva que Apache 2.0.

## Limitaciones y advertencias

- Portabilidad nula: el artefacto está compilado para NPU de Mobilint y no se ejecuta en GPU ni en runtimes estándar como vLLM o llama.cpp.
- Licencia EXAONE: no es una licencia de código abierto permisiva; conviene revisar las condiciones de uso comercial antes de desplegar en producción.
- Idiomas limitados a inglés y coreano; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación inherente a los modelos instructivos de 7-8 mil millones de parámetros; requiere verificación en dominios factuales.
- Sesgos: no documentados en la información proporcionada, pero el modelo base puede reflejar sesgos de sus datos de entrenamiento.
- Longitud de contexto no confirmada en este repositorio; no asumir la del modelo base sin verificarla.
- El checkpoint safetensors declara 419.430.400 parámetros, muy por debajo de los 7.800 millones del modelo base; esto sugiere un empaquetado parcial o un artefacto de compilación, no un checkpoint completo. Verificar antes de usarlo.
- Sin likes y con 983 descargas: comunidad pequeña, soporte limitado y poca validación externa.
- No hay benchmarks publicados para este artefacto; el rendimiento real en NPU de Mobilint no está cuantificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/EXAONE-3.5-7.8B-Instruct-aries-rb
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct
- Licencia EXAONE: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct/blob/main/LICENSE
- Web de Mobilint: https://mobilint.com
