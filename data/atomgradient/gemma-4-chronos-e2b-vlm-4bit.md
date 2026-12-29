# AtomGradient/Gemma-4-Chronos-E2B-VLM-4bit

## Resumen

Gemma-4-Chronos-E2B-VLM-4bit es un paquete de modelo multimodal (texto y visión, `llm_vlm`) cuantizado a 4 bits, publicado por AtomGradient el 17 de diciembre de 2026. Combina pesos derivados de la familia Gemma 4 (denominación E2B, con tamaños de pesos sin verificar por la plataforma) con lo que el autor describe como un "puente de manifold de roles continuo de 256 dimensiones" y un enrutador denominado Chronos v0.8.0, orientado a inferencia en dispositivo con soporte para Apple Metal, CUDA, OpenVINO, Vulkan y CPU SIMD.

El objetivo declarado es un despliegue local de bajo coste con enrutamiento `AUTO` en menos de 2 ms, arbitraje sin texto de nivel 2 (Tier-2) mediante `VSP1` y un mecanismo de "continual-learning" ligero basado en puentes firmados `.v9rk` / `.v9pp`. No se publican detalles de arquitectura interna, recuento de parámetros ni resultados de evaluación.

La relevancia práctica es limitada fuera de su nicho: el repositorio tiene 56 descargas y ninguna interacción, y la licencia es source-available con restricciones específicas de uso (prohibición de uso por Anthropic y afiliados), lo que lo descarta como componente para proyectos que requieran licencia OSI. Debe evaluarse como experimento de ingeniería de empaquetado más que como un modelo de propósito general listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal (llm_vlm) derivada de Gemma 4; no se detalla el tipo de backbone (transformer / MoE / hibrido) |
| Parametros totales | no disponible (la denominacion "E2B" sugiere pesos efectivos ~2B, pero el recuento no esta verificado; el tamano de repo es 6,5 GB en 4-bit) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (variante cuantizada del paquete; no se especifica el esquema, p. ej. NF4/GPTQ/AWQ) |
| Idiomas soportados | no disponible |
| Licencia | MITNC-1.1 + addendum "No Claude" (`LicenseRef-MITNC-1.1-NoClaude`, source-available, no OSI) |
| Formato de pesos | safetensors, con puentes de manifold firmados `.v9rk` / `.v9pp` |

Especificaciones adicionales declaradas por el autor: backend de ejecucion Chronos v0.8.0 con `APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN` y `CPU_SIMD`; enrutamiento `AUTO` en menos de 2 ms; arbitraje Tier-2 sin texto (`VSP1`); y "Path B relay".

## Arquitectura y entrenamiento

El modelo es una variante multimodal cuantizada a 4 bits que hereda pesos de la familia Gemma 4 y anade un componente propietario de Chronos: un "puente de manifold de roles continuo de 256 dimensiones", firmado criptograficamente (`.v9rk` / `.v9pp`), cuyo proposito aparente es inyectar o modular representaciones de rol durante la inferencia sin reentrenar los pesos base. El enrutador `AUTO` selecciona el backend y el camino de ejecucion segun la plataforma disponible (Metal, CUDA, OpenVINO, Vulkan, SIMD) en menos de 2 ms declarados. El material de referencia menciona "continual-learning", pero no se documenta el algoritmo, los datos de adaptacion ni el regime de entrenamiento.

No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF, DPO o cualquier metodo de alineacion, ni sobre innovaciones como decodificacion especulativa o atencion lineal. Tampoco se detalla la dimension de embedding real ni la topologia del backbone (transformer denso, MoE o hibrido). Toda la informacion tecnica disponible procede de etiquetas y de la descripcion del paquete de despliegue, no de una ficha de entrenamiento.

## Capacidades

- Generacion de texto y comprension multimodal de imagen (`llm_vlm`) por herencia de la familia Gemma 4, segun la etiqueta del repositorio.
- Inferencia en dispositivo con enrutamiento automatico de backend en Metal, CUDA, OpenVINO, Vulkan y CPU SIMD.
- Articulacion sin texto (Tier-2, `VSP1`) para arbitraje entre modulos o roles, segun el autor.
- Soporte de "continual-learning" mediante puentes de manifold firmados (`.v9rk` / `.v9pp`); no se documenta el proceso.
- Tool calling, function calling, uso de agentes, razonamiento multi-paso, matemeticas o modo de pensamiento: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Prototipado de inferencia local en portatiles con Apple Silicon: el paquete expone backend Metal y un enrutador `AUTO`, por lo que permite ejecutar un VLM cuantizado a 4 bits sin configurar pilas externas.
- Validacion de cuantizacion a 4 bits sobre un VLM de ~2B: util como caso de prueba reproducible para comparar calidad y latencia frente a la variante en precision completa antes de desplegar en un dispositivo embebido.
- Experimentos con adaptadores de comportamiento sin reentrenamiento: los puentes firmados permiten fijar "roles" o modos de respuesta sin modificar los pesos base, lo que encaja en prototipos de la tecnicas de control de estilo o seguridad.
- Investigacion en despliegue heterogeneo: util para benchmarkear un mismo artefacto sobre Vulkan, OpenVINO y CPU SIMD desde una sola interfaz `chronos-infer`, útil en contextos de comparacion de backends.
- Demos privadas de vision-lenguaje en entornos sin conectividad: al ser un paquete descargable de 6,5 GB, se puede empaquetar en equipos aislados con el runtime `chronos-learn==0.8.0`.
- Replicacion academica de tecnicas de intervencion de representaciones: los manifiestos `.v9rk` / `.v9pp` son artefactos verificables que permiten auditar que se ha aplicado cada modulacion.
- Descartable para atencion al cliente o generacion de codigo en produccion: no hay benchmarks, no se documenta tool calling ni ventana de contexto, y la licencia excluye a determinados actores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con cifras verificadas. El repositorio ocupa 6,5 GB en disco en formato 4-bit, lo que establece un orden de magnitud del peso de los ficheros, no del consumo en VRAM; la plataforma advierte explicitamente de que no se infiera el tamano a partir del recuento de parametros sin verificar.
- GPU recomendadas: no disponible. El autor declara soporte para Apple Metal, CUDA, OpenVINO, Vulkan y CPU SIMD, pero no publica una tabla de GPUs compatibles ni minimos de memoria.
- Encaje en GPU de consumo: no confirmado; la ruta de dispositivo (etiqueta `on-device`) sugiere viabilidad en equipos consumer, sin datos que lo respalden.
- Opciones de despliegue: el paquete declara `chronos-learn==0.8.0` y `chronos-infer==0.8.0` como runtime propietario; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el unico dato publicado es el tiempo de enrutamiento `AUTO` (< 2 ms); no hay cifras de tokens por segundo ni latencia extremo a extremo.

## Comparativa con modelos similares

No se dispone de datos de rendimiento (benchmarks, contexto, parametros activos) del modelo evaluado, por lo que una comparativa cuantitativa frente a alternativas de su categoria no es posible. A nivel de ficha tecnica, la tabla siguiente recoge solo atributos verificables del paquete:

| Criterio | Gemma-4-Chronos-E2B-VLM-4bit | Alternativas de ~2B multimodal en 4-bit | Alternativas en dispositivo de ~2B |
|---|---|---|---|
| Parametros | No verificado ("E2B") | no disponible | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Cuantizacion | 4-bit | 4-bit (habitual en el segmento) | 4-bit (habitual) |
| Backends | Metal, CUDA, OpenVINO, Vulkan, SIMD (runtime Chronos) | llama.cpp / vLLM / TGI tipicamente | ggml/llama.cpp tipicamente |
| Licencia | MITNC-1.1 + No Claude (source-available, restrictiva) | MIT / Apache 2.0 / Gemma Terms segun modelo | variables |
| Disponibilidad | Repo publico, 56 descargas, 0 likes | distribucion generalizada | distribucion generalizada |

La combinacion de licencia source-available, dependencia de un runtime propietario (`chronos-infer==0.8.0`) y ausencia total de evaluaciones la situa por debajo de alternativas abiertas establecidas en cualquier uso que exija auditar la licencia o integrar en pilas estandar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay evaluacion ni descripcion de dataset de entrenamiento o adaptacion.
- Riesgo de alucinacion: no evaluable por falta de benchmarks; al tratarse de un VLM cuantizado a 4 bits, cabe esperar degradacion frente a su forma base, sin cifras.
- Limitaciones de contexto o idioma: la longitud de contexto y el listado de idiomas no aparecen en la informacion proporcionada.
- Restricciones de licencia: `LicenseRef-MITNC-1.1-NoClaude` es source-available, no OSI Open Source, y prohibe el uso a Anthropic, PBC, Claude, Claude Code, ClaudeBot y a "cualquier laboratorio de IA que practique restriccion asimetrica de investigacion o VIP gating". Esto impide considerarlo una dependencia de licencia limpia en proyectos corporativos con politicas de conformidad.
- Atribucion upstream: la card remite a `NOTICE.md` y `LICENSE-weights.txt`; antes de reutilizar los pesos hay que verificar que los terminos de Gemma 4 se cumplen.
- Dependencia de runtime propietario: el modelo requiere `chronos-learn==0.8.0` y `chronos-infer==0.8.0`; no hay integracion documentada con ecosistemas abiertos (vLLM, llama.cpp, TGI), lo que complica el escalado y la portabilidad.
- Artefactos firmados opacos: los puentes `.v9rk` / `.v9pp` son binarios propietarios sin especificacion publica documentada en la informacion disponible, por lo que no se puede auditar su contenido.
- Senales de madurez: 56 descargas, 0 interacciones y una semana de vida desde la creacion del repositorio; el recuento de parametros no esta verificado por la plataforma, que advierte explicitamente de no inferir tamano ni VRAM de ese dato.
- El nombre "Chronos" se solapa con la serie de modelos de prediccion de series temporales de Amazon; conviene no confundirlos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AtomGradient/Gemma-4-Chronos-E2B-VLM-4bit
- Licencia (relativa al repositorio): https://huggingface.co/AtomGradient/Gemma-4-Chronos-E2B-VLM-4bit/blob/main/LICENSE
- Nota de atribucion: https://huggingface.co/AtomGradient/Gemma-4-Chronos-E2B-VLM-4bit/blob/main/NOTICE.md
- Terminos de los pesos: https://huggingface.co/AtomGradient/Gemma-4-Chronos-E2B-VLM-4bit/blob/main/LICENSE-weights.txt
- Paper, blog, demo o repositorio de codigo adicionales: no disponibles en la informacion proporcionada.
