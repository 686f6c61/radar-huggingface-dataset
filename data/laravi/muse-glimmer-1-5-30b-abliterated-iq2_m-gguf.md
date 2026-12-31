# laravi/Muse-Glimmer-1.5-30B-Abliterated-IQ2_M-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Abliterated-IQ2_M-GGUF es una cuantizacion GGUF en formato IQ2_M del modelo multimodal meta-models/Muse-Glimmer-1.5-30B (Apache 2.0), publicada por el usuario laravi. El autor aplica una ablacion de rechazos ("abliterated") mediante proyeccion triplicada post-norm, cuantiza a IQ2_M con asignacion de precision guiada por sondas de divergencia KL y anade una variante de decodificacion especulativa DFlash-2. El objetivo declarado es ejecutar un modelo denso de aproximadamente 27.850 millones de parametros, con vision integrada, en Macs Apple Silicon de 16 GB sin swap.

La relevancia practica esta en la combinacion de tamano y requisitos: el fichero principal ocupa 9,17 GiB (IQ2_M), frente a los 23,9 GB del repositorio completo, e incluye un proyector de vision (`mmproj`) sin alterar, un borrador especulativo `Squeeze-Q2_K` de 1,21 GiB y un LoRA opcional de rango 32. El autor reporta contexto verificado de hasta 128k y un rendimiento de 18,7 tok/s en generacion de codigo (pico de 24,9) y 25,6-28,8 tok/s en JSON estructurado y llamadas a herramientas sobre un Apple M4 de 16 GB.

La ficha se basa en la model card y en los metadatos del Hub; no hay informacion publicada sobre el entrenamiento del modelo base, su arquitectura interna detallada ni su longitud de contexto nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base de tipo multimodal texto-imagen (pipeline image-text-to-text); detalles internos de arquitectura no disponibles. El autor menciona 52 capas con cache atencion `attn_k/v` |
| Parametros totales | 27.854.794.240 (27,85 B, drones del Hub para los pesos del modelo base) |
| Parametros activos | No aplica; modelo denso segun la model card |
| Longitud de contexto | Hasta 128k verificado en vivo por el autor; 64k configurados con cache KV f16 en las recetas de inicio rapido; contexto nativo de la arquitectura no disponible |
| Tipos de cuantizacion | IQ2_M (fichero principal, 9,17 GiB); borrador DFlash-2 Squeeze-Q2_K con Q8_0 en fc.weight/selectores/KV y Q2_K en FFN; borrador Q4_0; proyector de vision Q4_K_M; LoRA opcional de rango 32 |
| Idiomas soportados | Ingles (`en`) segun los metadatos del Hub |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); compatible con Ollama >= 0.40.25 y LM Studio |

## Arquitectura y entrenamiento

El modelo es una cuantizacion, no un entrenamiento: parte de meta-models/Muse-Glimmer-1.5-30B (27,85 B parametros, Apache 2.0) y aplica ablacion de rechazos con proyeccion triplicada post-norm, con una divergencia KL por token de 0,0090 frente al base en BF16 (medicion declarada por el autor, no verificada). Segun la model card, la torre de vision no se modifica (conservacion byte a byte) y el ajuste de alineamiento se recupera con ORPO.

La innovacion tecnica es la asignacion de precision "IsoPhysics": una sonda de divergencia KL en BF16 sobre las 52 capas (418/418 tensores) que decide que bloques reciben Q8_0 (todas las matrices `attn_k/v`, segun el autor) y cuales quedan en precision inferior, manteniendo el tamano de fichero en 9,17 GiB. El autor reporta que esta asignacion reduce la perplejidad de WikiText-2 de 7,6250 (cuantizacion IQ2_M de la comunidad) a 7,4684 en la v1 y 7,1032 en la v2.0. La decodificacion especulativa usa un borrador DFlash-2 ("block-diffusion") propio, `Squeeze-Q2_K`, que segun el autor pesa 258 MiB menos, acepta un 9,6 puntos porcentuales mas que el Q4_0 y no introduce perdida de calidad en el modelo objetivo.

No hay datos publicados sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni proceso de alineamiento del modelo base. Tampoco se documenta la arquitectura exacta (transformer denso, attention linear, etc.).

## Capacidades

- Generacion de texto conversacional en ingles, con modo de razonamiento controlable (`--reasoning-effort low`) y etiquetas think gestionables en llama.cpp.
- Vision multimodal: lectura de imagenes mediante el proyector `mmproj` Q4_K_M; el autor cita OCR y calculo de facturas verificados en la v2.0.
- Generacion de codigo y "agentic coding": soporte de tool calling y function calling.
- Salidas estructuradas: JSON y llamadas a herramientas con el mayor rendimiento reportado (25,6-28,8 tok/s).
- Decodificacion especulativa con los borradores DFlash-2 (`--spec-type draft-dflash2`) para acelerar la generacion.
- Razonamiento de varios pasos y uso como agente con configuracion de 128k para OpenCode.
- Capacidades multilingues: solo ingles declarado.
- Modelo "abliterated": no aplica filtros de rechazo, lo que permite a contenido que otros modelos evitan (con implicaciones legales y de seguridad).
- Compatible con endpoints del Hub y con llamadas de tipo conversacional.

## Casos de uso

- Asistencia de programacion agente en Mac de 16 GB: el modelo cabe en 9,17 GiB mas borrador y cache, y su soporte de tool calling y contexto de hasta 128k permite integrarlo en flujos tipo OpenCode o pipelines de edicion de codigo en local sin conexion a la nube.
- Procesamiento de documentos con OCR y calculo sobre imagenes: facturas, recibos y formularios, usando el proyector de vision y el modelo de texto en una sola sesion para extraer campos y hacer aritmetica.
- Generacion de JSON estructurado para integracion de sistemas: es el caso de mayor rendimiento declarado (25,6-28,8 tok/s), adecuado para rellenar esquemas o extraer entidades en backends locales.
- Atencion al cliente automatizada en ingles: conversaciones multi-turno con contexto largo (hasta 128k verificado) y sin coste de API, siempre que se acepte el riesgo de respuesta sin filtros.
- Analisis de imagenes en entornos sin conexion o con requisitos de privacidad: al ejecutarse en un portatil Apple Silicon con 16 GB, los datos no salen del equipo, algo relevante para empresas que no pueden usar servicios en la nube.
- Investigacion sobre ablacion de rechazos: el modelo publica una metrica de fidelidad (KLD 0,0090) y permite reproducir experimentos sobre cuantizacion agresiva y perdida de capacidades, util para quien estudia tecnicas de compresion.
- Prototipado de asistentes de voz/chat con coste cero en hardware de consumo: la receta de llama-server con `--jinja` y cuantizacion IQ2_M permite levantar un servidor OpenAI-compatible en un M4 de 16 GB.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Metrica | Dataset / tarea | Valor | Nota |
|---|---|---|---|
| Perplejidad WikiText-2 (v2.0 IsoPhysics) | WikiText-2, test, 40x512 chunks | 7,1032 | Fichero de 9,17 GiB |
| Perplejidad WikiText-2 (v1 baseline) | WikiText-2, test, 40x512 chunks | 7,4684 | Fichero de 9,17 GiB |
| Divergencia KL vs base BF16 (ablacion) | Tri-Projected Abliteration | 0,0090 | Por token |

El autor anade resultados no estructurados: 18,7 tok/s en codigo (pico 24,9), 25,6-28,8 tok/s en JSON y llamadas a herramientas, 0,0 MB de swap, carga en 2,55 s y 0,661 J/tok en un Apple M4 de 16 GB. Tambien cita una perplejidad de referencia de 7,6250 para la cuantizacion IQ2_M de la comunidad y 7,0981 con el LoRA opcional. No hay resultados de MMLU, HumanEval, GSM8K ni de benchmarks multimodales.

## Requisitos de hardware

- VRAM/unified memory: el fichero principal IQ2_M ocupa 9,17 GiB; el borrador Squeeze-Q2_K 1,21 GiB; el proyector de vision 1,20 GiB; el LoRA 42,3 MiB. La receta del autor esta pensada para 16 GB de memoria unificada en Apple Silicon (M4) con cache KV f16 y contexto de 64k, sin swap.
- GPU recomendadas: Apple M4 con 16 GB o superior es el objetivo principal; cualquier GPU con 12-16 GB de VRAM puede ejecutar el GGUF IQ2_M con llama.cpp, aunque el autor no publica pruebas fuera de Apple Silicon.
- Consumer GPU: cabe en GPUs de 12 GB o mas con el fichero principal, y en 16 GB con borrador y proyector; con menos de 12 GB habria que reducir contexto o usar cuantizaciones aun mas agresivas (no publicadas).
- Opciones de despliegue: llama.cpp (b13806+ verificado, Metal arm64), Ollama >= 0.40.25, LM Studio; el Hub indica compatibilidad con endpoints.
- Latencia y rendimiento: 2,55 s de carga, 18,7 tok/s en codigo (pico 24,9), 25,6-28,8 tok/s en JSON y tool calls, 0,661 J/tok, segun el autor en Apple M4 de 16 GB. No hay datos de throughput en GPU NVIDIA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Abliterated-IQ2_M-GGUF | 27,85 B | Hasta 128k verificado por el autor | Apache-2.0 | Vision intacta, borrador DFlash-2, pensado para 16 GB Mac |
| meta-models/Muse-Glimmer-1.5-30B | 27,85 B | No disponible | Apache-2.0 | Modelo base sin ablacion ni cuantizar; mayor calidad de referencia |
| Cuantizacion IQ2_M de la comunidad del mismo base | 27,85 B | No disponible | Apache-2.0 | Perplejidad WikiText-2 de 7,6250 segun el autor |
| Mistral Small 3.1 24B | 24 B | 128k | Apache-2.0 | Alternativa multimodal de tamano cercano; no evaluada en esta ficha |

La comparativa con otros modelos de la misma categoria (modelos multimodales abiertos de 20-35 B) no esta documentada en la informacion disponible, por lo que no se puede establecer una comparacion rigurosa de rendimiento.

## Limitaciones y advertencias

- Solo ingles declarado: no hay garantia de calidad multilingue, incluido el castellano.
- Modelo abliterated: no aplica rechazos, por lo que puede generar contenido no seguro, sesgado o danino. Su uso en produccion exige filtros externos y evaluacion de riesgos.
- Cuantizacion IQ2_M: perdida de precision notable frente al BF16; el propio autor documenta una brecha de perplejidad (7,1032 frente a 7,6250 en la variante de la comunidad) y la mejora con LoRA sugiere que el margen de error sigue presente.
- Riesgo de alucinacion: sin datos de benchmarks de razonamiento ni de evaluaciones de fidelidad factua; los resultados publicados (perplejidad y KLD) no miden alucinacion.
- La etiqueta de vision existe y el autor afirma OCR y calculo de facturas, pero no hay benchmarks multimodales publicados; el soporte visual podría degradarse en escenarios no probados.
- Los datos de rendimiento y perplejidad son mediciones del autor no verificadas por terceros y obtenidas en un Apple M4 de 16 GB; no se garantiza su transferencia a otras GPUs.
- Contexto: 128k verificado en vivo, pero las recetas de inicio rapido usan 64k con cache KV f16; a mayor contexto el consumo de memoria crece y la calidad puede caer.
- Requisito de version: Ollama >= 0.40.25 y llama.cpp b13806+ para soportar el borrador DFlash-2 y las banderas usadas; versiones anteriores perderan la aceleracion especulativa.
- Licencia Apache-2.0: permite uso comercial, pero el usuario asume la responsabilidad legal sobre la salida generada por un modelo sin filtros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/laravi/Muse-Glimmer-1.5-30B-Abliterated-IQ2_M-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio de lanzadores, configuracion de OpenCode y benchmarks: https://github.com/lucky0612/muse-glimmer-1.5-16gb-mac
- Especificaciones para agentes (llms.txt): https://raw.githubusercontent.com/lucky0612/muse-glimmer-1.5-16gb-mac/main/llms.txt
- Especificaciones completas (llms-full.txt): https://raw.githubusercontent.com/lucky0612/muse-glimmer-1.5-16gb-mac/main/llms-full.txt
- Instrucciones de agente (AGENTS.md): https://raw.githubusercontent.com/lucky0612/muse-glimmer-1.5-16gb-mac/main/AGENTS.md
