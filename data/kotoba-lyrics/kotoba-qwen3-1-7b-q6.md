# kotoba-lyrics/kotoba-qwen3-1.7b-q6

## Resumen

Kotoba Qwen3-1.7B Q6 es un ajuste fino experimental del modelo Qwen3-1.7B de Alibaba, publicado por el proyecto kotoba-lyrics. No se trata de un modelo generalista, sino de un especialista orientado a tareas concretas de una aplicación de letras de canciones: clasificación local de vídeo, generación de pistas de búsqueda de canciones y verificación de pares de letras en japonés y chino tradicional. El autor lo describe explícitamente como un piloto experimental (v48 step59) y no como una versión aceptada para producción.

El modelo se distribuye únicamente en formato GGUF con cuantización Q6_K, lo que reduce el peso del repositorio a 4,3 GB frente a los aproximadamente 3,4 GB que ocuparían los pesos en bf16. Mantiene la arquitectura transformer densa del Qwen3-1.7B original, con 1.720.574.976 parámetros totales, y conserva la licencia Apache 2.0 del modelo base.

Su relevancia es acotada: sirve como ejemplo de integración de un ajuste fino pequeño en un pipeline de aplicación real (con backend compacto, verificación de identidades y lectura estructural de metadatos), más que como alternativa a modelos generales. La model card documenta resultados de un piloto de diez casos de metadatos, no de precisión real sobre canciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (GGUF); no se documentan otras variantes |
| Idiomas soportados | no disponible (la model card menciona japones y chino tradicional en las tareas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer denso de 1,7 mil millones de parámetros, y se ha ajustado mediante fine-tuning para el dominio de letras de canciones y metadatos asociados. La model card identifica la rama de integración `codex/specialist-v48-integration` en el commit `a736398` y el checkpoint retenido como "v48 step59". El repositorio incluye únicamente el GGUF necesario para inferencia; el adaptador y los pesos fusionados de entrenamiento no se distribuyen.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se describe ninguna innovación arquitectónica propia: el valor diferencial está en el ajuste de comportamiento para tareas de clasificación y emparejamiento de letras, junto con un "lector estructural" en la rama de integración que recupera pares confirmados por revisores sin llamadas al modelo. El autor advierte que el fallback de emparejamiento v31 sigue siendo un helper heredado distinto, pendiente de una evaluación equiparable con v48.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3-1.7B.
- Clasificación local de vídeo (categorización de contenido audiovisual).
- Generación de pistas de búsqueda de canciones (search hints).
- Verificación de pares de letras japonés/chino tradicional en el orden de origen.
- Procesamiento de decisiones sobre metadatos: en el piloto de diez casos repetido tres veces, 30/30 decisiones de procesamiento correctas y 12/12 identidades elegibles.
- Integración con un backend compacto dentro de una aplicación que también ofrece Apple Foundation Models, Codex Auth y API personalizada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Clasificación de vídeo en local: el modelo etiqueta contenido audiovisual sin enviar datos a la nube, lo que encaja en aplicaciones de escritorio con requisitos de privacidad; una llamada de humo local devolvió una clasificación de vocal japonés.
- Generación de pistas de búsqueda de letras: a partir de metadatos de una canción, el modelo produce consultas de búsqueda que la aplicación usa para recuperar letras atribuidas por separado.
- Verificación de pares bilingües: comprueba correspondencias japonés/chino tradicional respetando el orden de origen, útil en catálogos de canciones con traducciones.
- Enrutado de decisiones de metadatos: en pipelines de ingesta musical, decide si un registro es procesable, con resultados de 30/30 en el piloto de diez casos.
- Prototipado de especialistas pequeños: sirve como referencia para equipos que quieran ajustar un modelo de 1,7B a una tarea acotada y desplegarlo en formato GGUF.
- Integración en aplicaciones de escritorio con múltiples backends: el modelo convive con Apple Foundation Models y APIs personalizadas, de modo que la app puede elegir el backend sin migrar perfiles de usuario de forma silenciosa.
- Evaluación de pipelines de emparejamiento: el lector estructural de la rama de integración recuperó los 16 pares confirmados por revisores en extractos guardados, sin llamadas al modelo, lo que permite comparar enfoques con y sin inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de evaluación son los del piloto interno del autor:

| Prueba | Resultado |
|---|---|
| Piloto de metadatos, 10 casos x 3 repeticiones | 30/30 decisiones de procesamiento correctas |
| Identidades elegibles en el mismo piloto | 12/12 correctas |
| Llamada de humo local | Clasificación de vocal japonés devuelta correctamente |
| RSS máximo del worker | 2.116.829.184 bytes (aprox. 2,12 GB) |
| Prueba de estrés de agrupación directa | 0/16 pares revisados en propuestas en bruto |
| Lector estructural (sin llamadas al modelo) | 16/16 pares confirmados recuperados |

El autor advierte que estos resultados no establecen precisión sobre canciones reales, cobertura completa de letras ni idoneidad para máquinas de 8 GB.

## Requisitos de hardware

- VRAM estimada para inferencia en Q6_K: en torno a 2 GB para los pesos, más overhead de contexto y runtime; el RSS máximo observado del worker fue de aproximadamente 2,12 GB.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cualquier GPU consumer con 4 GB o más de VRAM debería ser suficiente.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3050/4060 y superiores, aunque el autor no confirma aptitud para máquinas de 8 GB completas.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo TGI, aunque no se detalla.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| kotoba-qwen3-1.7b-q6 | 1,72 B | no disponible | GGUF Q6_K | Apache 2.0 | Especialista experimental en letras y metadatos |
| Qwen/Qwen3-1.7B | 1,72 B | no disponible | safetensors y otros | Apache 2.0 | Modelo base generalista, sin ajuste de dominio |
| Alternativas de 1-2B generalistas | no disponible | no disponible | varios | varias | No se dispone de datos comparativos en la información proporcionada |

La comparación directa con otros especialistas de letras no está disponible.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo califica de piloto y no de aceptación de release; no debe tratarse como listo para producción.
- Los resultados del piloto (30/30, 12/12) se refieren a metadatos y no demuestran precisión sobre canciones reales ni cobertura completa de letras.
- La prueba de agrupación directa obtuvo 0/16 pares correctos en propuestas en bruto; solo el lector estructural externo recuperó los pares, lo que indica una capacidad débil del modelo para esa tarea.
- El fallback de emparejamiento v31 es un helper heredado distinto, pendiente de evaluación equiparable con v48.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un ajuste de dominio estrecho, es esperable un rendimiento pobre fuera de sus tareas.
- Idiomas soportados no declarados formalmente; las tareas cubren japonés y chino tradicional, pero no hay garantía de calidad en otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero deben conservarse los avisos de copyright originales de Qwen y del proyecto Kotoba.
- El repositorio no incluye claves de API, perfiles de navegador, biblioteca de subtítulos ni audio capturado; conviene verificar `SHA256SUMS` tras la transferencia.
- El autor no confirma idoneidad para máquinas de 8 GB completas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kotoba-lyrics/kotoba-qwen3-1.7b-q6
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Documentación del proyecto Kotoba (referencia de la app): https://site.kotoba.tech/
- Referencias de documentación citadas en la model card: `PROTOCOL.md` y `TESTING.md` (incluidos en el repositorio del modelo)
- No se han encontrado papers, blogs ni demos adicionales específicos de este modelo en la búsqueda web.
