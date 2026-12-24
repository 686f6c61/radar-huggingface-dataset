# AmanoShizukikun/NSLM-2-90M-1224-GGUF

## Resumen

NSLM-2-90M-1224-GGUF es la distribucion en formato GGUF del modelo NSLM-2-90M-1224, un modelo de lenguaje conversacional de 89,25 millones de parametros desarrollado por AmanoShizukikun. Su proposito es ofrecer generacion de texto y conversacion multilingue (chino, ingles y japones) en un paquete muy pequeno que puede ejecutarse en CPU, GPU discreta o GPU integrada.

El modelo emplea una arquitectura propia denominada nslm, con mecanismos de atencion local/global, value residual y puertas de salida por cabeza. Al ser una arquitectura personalizada, no es compatible con las compilaciones oficiales de llama.cpp: requiere aplicar el parche `nslm.patch` que el autor publica en su repositorio de GitHub.

La relevancia de esta publicacion es practica: ofrece dos cuantizaciones listas para usar (Q8_0 y F16) con una tasa de coincidencia de token siguiente frente a fp32 del 99,5 % y el 100 % respectivamente, medida sobre 384 posiciones de 12 conversaciones. El repo completo ocupa 0,3 GB y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nslm (transformer personalizado con atencion local/global, value residual y puertas de salida por cabeza) |
| Parametros totales | 89.255.447 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0 (embeddings en F16) |
| Idiomas soportados | Chino (tradicional), ingles, japones |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo base tambien disponible en Hugging Face; formatos adicionales no disponibles) |

## Arquitectura y entrenamiento

El modelo base NSLM-2-90M-1224 emplea la arquitectura `nslm`, definida por el autor como una variante de transformer con atencion local y global combinadas, value residual y puertas de salida por cabeza. No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO.

La model card indica que el modelo dispone de un `chat_template.jinja` con formato `nslm-chat/1.1` y un archivo `capabilities.json` que describe las herramientas que el modelo ha aprendido a manejar, de modo que el entorno de despliegue decide si habilitar el uso de herramientas. Los detalles de entrenamiento, evaluacion y limitaciones se remiten a la pagina del modelo base, que no se incluye en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multilingue en chino tradicional, ingles y japones.
- Razonamiento basico y generacion de codigo: no hay documentacion especifica en la informacion disponible.
- Capacidad de uso de herramientas: el modelo incluye un `capabilities.json` con el catalogo de herramientas aprendidas, lo que sugiere soporte de tool calling condicionado por el entorno.
- Conversacion multi-turno con plantilla de chat propia (`nslm-chat/1.1`).
- Ejecucion en CPU, GPU discreta y GPU integrada via Vulkan a traves de la aplicacion NS-LM para Windows y del NSLM-2 WebUI.
- No se documentan capacidades de vision, audio ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Asistente conversacional local de bajo consumo: el modelo, con 89 M de parametros y cuantizacion Q8_0 de 112 MB, puede ejecutarse en un portatil sin GPU dedicada para asistencia conversacional en chino tradicional, ingles y japones.
- Pruebas y desarrollo de pipelines con herramientas: el archivo `capabilities.json` permite a un entorno de despliegue detectar si el modelo puede invocar herramientas, util para prototipar agentes sencillos en local.
- Evaluacion de cuantizaciones en investigacion: la model card reporta una coincidencia del 99,5 % en Q8_0 y del 100 % en F16 frente a fp32 sobre 384 tokens, lo que lo convierte en un caso util para estudiar el impacto de la cuantizacion en modelos pequenos.
- Traduccion y generacion de texto trilingue en entornos sin conectividad: al ser un modelo de 0,3 GB, puede distribuirse dentro de aplicaciones de escritorio en Windows.
- Integracion en aplicaciones de escritorio con NS-LM App o NSLM-2 WebUI: permite cambiar entre CPU, GPU discreta y GPU integrada (Vulkan) sin recompilar.
- Experimentacion con arquitecturas personalizadas en llama.cpp: sirve como referencia para aplicar el parche `nslm.patch` sobre llama.cpp b12986 y probar atencion local/global y value residual.
- Clasificacion o generacion de respuestas en entornos educativos o de investigacion sobre modelos pequenos en chino tradicional, con licencia Apache-2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica reportada es la coincidencia de siguiente token frente a la version fp32: 99,5 % para Q8_0 y 100 % para F16, medida sobre 384 posiciones correspondientes a 12 conversaciones.

## Requisitos de hardware

- VRAM estimada: F16 requiere unos 180 MB de pesos; Q8_0 unos 112 MB. Con overhead de contexto y ejecucion, el consumo total permanece por debajo de 1 GB en la mayoria de configuraciones.
- GPU recomendadas: no se especifican modelos concretos; la documentacion indica que funciona en CPU, GPU discreta y GPU integrada compatible con Vulkan.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU actual y en muchas GPU integradas; tambien funciona solo en CPU.
- Opciones de despliegue: NS-LM App (Windows), NSLM-2 WebUI y llama.cpp con el parche `nslm.patch` aplicado sobre la base llama.cpp b12986 y compilado con `scripts/build-llama.ps1`. La version estandar de llama.cpp no puede cargarlo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos sobre modelos comparables de tamano y categoria similares, ni resultados de benchmarks que permitan contrastarlos. Cabe senalar que el formato GGUF y la arquitectura nslm personalizada limitan la comparacion directa con modelos estandar de llama.cpp sin aplicar el parche del autor.

## Limitaciones y advertencias

- El modelo esta etiquetado con `not-for-all-audiences`, lo que advierte de que puede generar contenido inapropiado.
- La arquitectura `nslm` es personalizada: las compilaciones oficiales de llama.cpp no pueden cargar el modelo, lo que dificulta el despliegue en infraestructura estandar como vLLM o TGI sin adaptaciones.
- No hay informacion sobre la longitud de contexto, el numero de tokens de entrenamiento ni la composicion del dataset.
- No hay resultados de benchmarks publicados que permitan estimar la calidad frente a otros modelos.
- El tamano de 89 M de parametros limita la capacidad de razonamiento complejo, generacion de codigo extenso y conocimiento factual detallado.
- El modelo esta orientado a chino tradicional, ingles y japones; no se documenta un rendimiento fiable en otros idiomas, incluido el castellano.
- La licencia Apache-2.0 permite uso comercial, pero la etiqueta `not-for-all-audiences` y la falta de documentacion sobre sesgos aconsejan evaluacion propia antes de un uso en produccion.
- Los enlaces de descarga y el repo tienen 0 descargas y 0 likes, lo que indica que el modelo es reciente y ha sido poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmanoShizukikun/NSLM-2-90M-1224-GGUF
- Modelo base: https://huggingface.co/AmanoShizukikun/NSLM-2-90M-1224
- Repositorio GitHub (codigo, parche llama.cpp y scripts de compilacion): https://github.com/AmanoShizukikun/NSLM-2
