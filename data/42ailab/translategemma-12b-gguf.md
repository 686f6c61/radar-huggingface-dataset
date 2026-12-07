# 42ailab/TranslateGemma-12B-GGUF

## Resumen

TranslateGemma-12B-GGUF es una cuantización en formato GGUF del modelo de traducción TranslateGemma-12B-IT desarrollado por el equipo de Google Translate. El modelo base parte de Gemma 3 y ha sido ajustado específicamente para tareas de traducción automática sobre 55 idiomas, con un total de 11.766.034.176 parámetros. Esta versión concreta, publicada por 42ailab, no introduce ningún cambio en los pesos: replica byte a byte la cuantización comunitaria de bullerwins y la empaqueta para el motor de inferencia 42model.

El problema que aborda es la traducción automática con privacidad: en lugar de enviar texto a un servicio en la nube, el modelo se ejecuta íntegramente en local sobre macOS, Windows o Linux. La versión de 12B se presenta como el nivel "equilibrado" de la familia, apta para máquinas con 16 GB de memoria. El repositorio ocupa 7,3 GB y acumula 2.049 descargas desde su creación en julio de 2026.

La relevancia actual reside en la combinación de un modelo de traducción de calidad (respaldado por el informe técnico de Google en arXiv:2601.09012) con un formato GGUF listo para llama.cpp y una interfaz conversacional que evita tener que construir la plantilla estructurada original de código de idioma origen/destino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3), ajustado para traducción |
| Parametros totales | 11.766.034.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | aproximadamente 2K tokens por llamada (según la model card) |
| Tipos de cuantizacion | GGUF (cuantización comunitaria de bullerwins, replicada byte a byte); niveles concretos no disponibles |
| Idiomas soportados | 55 idiomas en el modelo base; el repo declara zh, en, ja, ko, fr, de, es, ru y expone 34 direcciones de traducción en la app |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (librería llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es TranslateGemma-12B-IT, construido por el equipo de Google Translate a partir de Gemma 3 y ajustado específicamente para traducción. Según la model card oficial citada, se entrenó sobre grandes volúmenes de datos paralelos, incluyendo traducciones de alta calidad generadas por Gemini y documentos paralelos públicos. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La contribución de 42ailab se limita al empaquetado: espeja la cuantización GGUF de la comunidad con sha256 idéntico, sin reentrenar ni recuantizar, y adapta la interfaz de uso. El formato estructurado original (que exige pasar códigos de idioma origen y destino) se sustituye por una forma conversacional estándar de Gemma 3 con una instrucción en lenguaje natural (por ejemplo, "Translate the following text into English"). Los pesos no se modifican; solo cambian el prompt y los valores por defecto de muestreo (temperatura 0,3, top-p 0,95, top-k 64) para favorecer la reproducibilidad.

## Capacidades

- Traducción de texto entre 55 idiomas en el modelo base, con 34 direcciones expuestas directamente en la aplicación de escritorio de 42model.
- Traducción a nivel de frase y párrafo, adecuada para documentos cortos y medios.
- Interfaz conversacional: acepta instrucciones en lenguaje natural para indicar el idioma destino.
- Ejecución 100 % local y offline, sin dependencia de servicios en la nube.
- Compatible con llama.cpp y con el motor de inferencia 42model.
- Reproducibilidad mejorada mediante parámetros de muestreo bajos por defecto.
- No incluye componente de visión: esta cuantización es solo texto, aunque el modelo original soporta traducción de texto en imágenes.

## Casos de uso

- Traducción de documentos confidenciales: contratos, informes médicos o comunicaciones internas que no deben salir de la red corporativa se traducen en local, sin subir el texto a ningún servidor.
- Atención al cliente multilingüe: el modelo puede traducir mensajes entrantes en ocho idiomas declarados (chino, inglés, japonés, coreano, francés, alemán, español y ruso) antes de pasarlos a un agente humano o a un sistema de tickets.
- Redacción de correo en otro idioma: un profesional escribe en su lengua materna y obtiene el borrador traducido al idioma del destinatario mediante una instrucción conversacional simple.
- Navegación y lectura de contenido extranjero: traducción de párrafos de webs, artículos o documentación técnica directamente en el escritorio, manteniendo la privacidad del historial de lectura.
- Entornos aislados o con conectividad limitada: despliegues en redes air-gapped, vuelos o ubicaciones remotas donde no hay acceso a APIs de traducción en la nube.
- Preprocesado en pipelines de datos: traducción por lotes de corpus multilingües antes de tareas de análisis, indexación o búsqueda, dividiendo los documentos en fragmentos de hasta 2K tokens.
- Traducción de correspondencia personal: cartas y mensajes privados que el usuario prefiere no enviar a servicios externos.

## Benchmarks y rendimiento

Resultados del informe técnico oficial de Google (arXiv:2601.09012), citados en la model card y no medidos por el publicador de esta cuantización:

| Benchmark | Métrica | Resultado 12B |
|---|---|---|
| WMT24++ (55 idiomas) | MetricX (menor es mejor) | 3,60 |
| WMT24++ (55 idiomas) | Comet (mayor es mejor) | 83,5 |
| WMT25 (10 idiomas) | MQM (menor es mejor) | 7,94 |

No se han publicado resultados de benchmarks propios de esta cuantización GGUF en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 7,3 GB, por lo que la inferencia requiere aproximadamente 8 GB de memoria (VRAM o memoria unificada) para el archivo cuantizado, más overhead del runtime.
- La model card indica que una máquina con 16 GB puede ejecutar el modelo; es el nivel "equilibrado" de la familia.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, cabe en GPUs de consumo con 12-16 GB o más (por ejemplo, RTX 4070 Ti, RTX 4080, RTX 4090) y en Apple Silicon con memoria unificada de 16 GB o superior.
- Opciones de despliegue: llama.cpp, el motor 42model (aplicación de escritorio para macOS, Windows y Linux) y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TranslateGemma-12B-GGUF (este) | 11,77B | ~2K tokens | Traducción, 55 idiomas | Gemma Terms of Use | GGUF local |
| TranslateGemma-12B-IT (original) | 11,77B | ~2K tokens | Traducción, 55 idiomas, con visión | Gemma Terms of Use | Pesos originales en HF |
| Cuantización de bullerwins | 11,77B | ~2K tokens | Traducción, 55 idiomas | Gemma Terms of Use | GGUF en HF |

No se dispone en la información proporcionada de datos comparativos con otros modelos de traducción de tamaño similar (por ejemplo, NLLB o M2M-100) en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Esta compilación es solo texto: no incluye el componente de visión del modelo original, por lo que no puede traducir texto dentro de imágenes.
- Contexto de aproximadamente 2K tokens por llamada: los documentos largos deben dividirse en fragmentos, con el riesgo de perder coherencia entre fragmentos.
- El prompt utilizado no es la plantilla estructurada oficial: Google solo soporta oficialmente su formato con códigos de idioma, por lo que los resultados con el prompt conversacional quedan a evaluar por el usuario.
- Riesgo de imprecisión en jerga, juegos de palabras e ironía; se recomienda revisión humana en contenido crítico.
- Posibles sesgos heredados de los datos de entrenamiento del modelo base Gemma 3; no se detallan en la información disponible.
- Riesgo de alucinación y de traducciones inexactas, especialmente fuera de los pares de idiomas mejor representados.
- La licencia Gemma Terms of Use impone restricciones de uso comercial; es necesario revisar sus términos antes de un despliegue en producción.
- El publicador no ha reejecutado los benchmarks sobre la cuantización, por lo que no hay garantía medida sobre la pérdida de calidad respecto al modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/42ailab/TranslateGemma-12B-GGUF
- Modelo base: https://huggingface.co/google/translategemma-12b-it
- Cuantización comunitaria original: https://huggingface.co/bullerwins/translategemma-12b-it-GGUF
- Informe técnico (arXiv): https://arxiv.org/pdf/2601.09012
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
- ModelScope: https://modelscope.cn/models/42ailab/TranslateGemma-12B-GGUF
- Plataforma 42model: https://42model.com
- Sitio del autor: https://42ailab.com
