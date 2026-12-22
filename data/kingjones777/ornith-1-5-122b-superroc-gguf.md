# kingjones777/Ornith-1.5-122B-SuperRoc-GGUF

## Resumen

Ornith-1.5-122B-SuperRoc-GGUF es una cuantizacion GGUF en formato ROCm-FP4 del modelo base ornith-ai/Ornith-1.5-122B, publicada por el usuario kingjones777 y optimizada para el motor de inferencia local Super Roc sobre la plataforma Strix Halo de AMD (Ryzen AI Max+ 395, gfx1151). El modelo base es un modelo de 122.000 millones de parametros con capacidad multimodal (incluye un proyector mmproj en BF16), ventana de contexto de 131.072 tokens y modo de razonamiento opcional ("thinking") activable por peticion.

La relevancia de esta ficha radica en que demuestra que un modelo de 122B puede ejecutarse de forma local en hardware consumer de AMD con memoria unificada de 128 GB, alcanzando 38,41 tok/s de generacion y 633,9 tok/s de procesamiento de prompt en una sola peticion. El repo ocupa 69,1 GB repartidos en dos shards GGUF (39,64 GB y 28,56 GB) mas el proyector multimodal (0,91 GB), con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer multimodal; detalles no publicados en la informacion disponible) |
| Parametros totales | 122B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (cargados y verificados en la medicion) |
| Tipos de cuantizacion | Q4_0 con ROCm-FP4, imatrix, head Q6K; proyector mmproj en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (2 shards + mmproj GGUF) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base ornith-ai/Ornith-1.5-122B en la documentacion proporcionada: no se especifica si es un transformer denso o MoE, ni el numero de tokens de entrenamiento, composicion del dataset o metodos de alineacion (RLHF, DPO). Lo que si se documenta es que el modelo es multimodal (requiere el archivo mmproj-Ornith-1.5-122B-BF16.gguf para vision) y que soporta un modo de razonamiento opcional controlado mediante chat_template_kwargs.enable_thinking, con etiquetas think.

La cuantizacion Super Roc aplica Q4_0 con formato ROCm-FP4, calibracion imatrix y cabezas en Q6K, disenada especificamente para las unidades matriciales FP4 de las GPU RDNA 3.5 (gfx1151). El motor Super Roc 0.20.0 emplea decodificacion especulativa con drafter MTP (multi-token prediction) y prompt lookup, lo que explica las velocidades reportadas. Existe una compilacion preview para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas para esas chips.

## Capacidades

- Generacion de texto y razonamiento, con modo "thinking" activable por peticion (etiquetas think).
- Capacidades multimodales de vision: el proyector mmproj BF16 supera la prueba de vision segun la model card.
- Soporte de tool calling / function calling: 7/8 en modo requerido y 7/8 en modo automatico en las pruebas del autor.
- Generacion de codigo: 47,3 tok/s de media en dos prompts de codigo.
- Contexto largo de 131.072 tokens con cache de prompt (6.961 de 6.986 tokens cacheados en el segundo turno).
- Decodificacion especulativa con drafter MTP y prompt lookup integrados en el motor Super Roc.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente de codigo local en estacion de trabajo: con 47,3 tok/s en generacion de codigo y 131.072 tokens de contexto, el modelo puede mantener conversaciones largas sobre repositorios completos sin salir del equipo, usando el modo thinking para tareas de depuracion compleja.
- Agentes con tool calling en local: la tasa de 7/8 en llamadas a herramientas permite integrar el modelo en flujos de automatizacion (consulta de APIs, ejecucion de comandos) en entornos donde no se puede enviar codigo a la nube.
- Analisis de documentos e imagenes: el proyector mmproj BF16 habilita tareas de vision como extraccion de informacion de capturas, diagramas o PDF escaneados, combinado con el contexto de 131k para documentos extensos.
- Procesamiento por lotes de prompts largos: los 633,9 tok/s de prompt processing a 1k y 593,5 tok/s a 8k lo hacen adecuado para resumir o clasificar documentos largos en pipelines offline.
- Prototipado de investigacion en IA: al ser un GGUF MIT sobre un modelo de 122B ejecutable en 128 GB de memoria unificada, sirve para experimentar con tecnicas de razonamiento, decodificacion especulativa y cuantizacion FP4 sin infraestructura de datacenter.
- Chat multiusuario con cache de prompt: la cache de prompt verificada (6.961/6.986 tokens en el turno 2) reduce la latencia en conversaciones multi-turno con contexto compartido, util en asistentes internos de equipo.
- Evaluacion de cuantizaciones ROCm-FP4: el repo sirve como referencia para comparar calidad y velocidad de Q4_0 ROCm-FP4 frente a otras cuantizaciones del mismo modelo base en hardware AMD.

## Benchmarks y rendimiento

Datos medidos por el autor en Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.0, una peticion a la vez, 2026-11-23:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 74 s |
| Prompt tok/s (p1k) | 633,9 |
| Prompt tok/s (p8k) | 593,5 |
| Generacion tok/s (p1k) | 38,41 |
| Generacion tok/s (p8k) | 29,94 |
| Generacion de codigo tok/s | 47,3 (media de 2 prompts) |
| Tool calls (requerido / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheado / total) | 6.961 / 6.986 tokens |
| Contexto cargado | 131.072 tokens |
| Vision | pass |
| Drafter | mtp |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos suman 68,20 GB (39,64 GB + 28,56 GB) mas 0,91 GB del proyector mmproj; se recomienda un minimo de 80 GB de memoria accesible para el modelo y margen para KV cache de 131k tokens. El autor lo prueba en 128 GB de memoria unificada.
- GPU recomendadas: Ryzen AI Max+ 395 (Strix Halo, gfx1151) es la plataforma objetivo y la unica con velocidades publicadas. Preview para RDNA 3 (gfx1100-1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- GPU consumer: no cabe en GPUs consumer con memoria dedicada convencional (24 GB o menos); si puede ejecutarse parcialmente con offload de capas a memoria de sistema, a menor velocidad.
- Despliegue: motor Super Roc (superroc serve), con integracion documentada en Lemonade (lemonade pull Ornith-1.5-122B). No se documenta compatibilidad con vLLM, llama.cpp estandar, Ollama o TGI en la informacion disponible.
- Latencia y throughput: 38,41 tok/s de generacion a p1k y 29,94 tok/s a p8k; 633,9 tok/s de prompt processing a p1k; carga en 74 s.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria (122B multimodal con cuantizacion ROCm-FP4 para Strix Halo).

## Limitaciones y advertencias

- El recuento de parametros (122B) procede del nombre del modelo y esta sin verificar; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Las velocidades publicadas corresponden exclusivamente a Strix Halo (Ryzen AI Max+ 395) con Super Roc 0.20.0 y una sola peticion concurrente; no hay datos de rendimiento con concurrencia ni en otras GPU AMD.
- La compilacion para RDNA 3, RDNA 3.5 y RDNA 4 es preview y el propio autor solicita reportes de que funciona y que falla.
- El modo thinking viene desactivado por defecto en el comando de ejemplo; debe activarse por peticion con chat_template_kwargs.enable_thinking.
- No se documentan sesgos conocidos, riesgo de alucinacion ni idiomas soportados del modelo base.
- La licencia MIT del repo de cuantizacion no necesariamente cubre las condiciones del modelo base ornith-ai/Ornith-1.5-122B; conviene verificar la licencia del modelo original antes de uso comercial.
- Dependencia de un motor de inferencia especifico (Super Roc) y de una plataforma de hardware concreta; la portabilidad a otros stacks no esta documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Ornith-1.5-122B-SuperRoc-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Motor Super Roc: https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad AMD: https://github.com/kingjones30/superroc/issues/4
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
