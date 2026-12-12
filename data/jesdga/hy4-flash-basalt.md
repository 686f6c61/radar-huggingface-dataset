# jesdga/Hy4-flash-Basalt

## Resumen

Hy4-flash-Basalt es un empaquetado cuantizado y autocontenido del modelo Tencent Hy4-flash, un transformer de mezcla de expertos (MoE) desarrollado por Tencent. Lo publica el usuario jesdga como fichero único para Basalt, un motor de inferencia local orientado a GPUs NVIDIA Blackwell (sm_120) que expone una API compatible con OpenAI y Anthropic. El objetivo no es reentrenar el modelo, sino ofrecer una distribución lista para ejecutar en hardware de consumo profesional: pesos, tabla Engram, codificador de visión, tokenizador y drafter DFly2 en un solo archivo de 159 GB.

El modelo base es un MoE con 41 capas enrutadas y 512 expertos por capa, atención MLA y una tabla Engram de 4 capas con 660 millones de filas de 96 dimensiones. La ventana de contexto alcanza 1.048.576 tokens, lo que lo sitúa en la categoría de modelos de contexto largo. El pack está cuantizado en NVFP4 para los expertos enrutados (redondeado una sola vez desde BF16, sin calibración sobre datos) y Q8_0 para atención y proyecciones auxiliares, con el objetivo de caber en una sola tarjeta Blackwell más RAM del sistema.

La relevancia actual es doble: por un lado, permite ejecutar un modelo de escala grande con contexto de un millón de tokens en una RTX 5090 con una segunda GPU como peer; por otro, demuestra una ruta de cuantización NVFP4 sin calibración que mantiene una perplejidad cercana a la referencia BF16. La licencia es la Tencent Hy License 1.0, no una licencia open source estándar, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MLA, 41 capas enrutadas, 512 expertos por capa, tabla Engram de 4 capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens (configurable con `--max-context`) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q8_0 (atención, proyecciones latentes, shared expert, embeddings), E4M3 (tabla Engram), BF16 (cabeza de salida, visión, drafter), F32 (router, norms, biases) |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License 1.0 (licencia `other`, no open source estándar) |
| Formato de pesos | `.basalt` (fichero único propietario del motor Basalt) |
| Tamano del repo | 158,7 GB |
| Modelo base | tencent/Hy4-flash |
| Libreria | basalt |
| Vision | SigLIP2 incluido en el fichero |
| Drafter | DFly2 incluido (decodificación especulativa) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con atención de latentes (MLA) en las proyecciones q/kv, 41 capas MoE con 512 expertos enrutados cada una y un experto compartido. Incorpora además una tabla Engram de 4 capas con 660 millones de filas de 96 dimensiones, un mecanismo de memoria asociativa que se consulta junto con las proyecciones del modelo. La capa 0 usa un MLP denso en lugar de MoE. El pack incluye un codificador de visión SigLIP2 con su proyector, lo que habilita entrada multimodal de imágenes.

El entrenamiento original corresponde a Tencent y no se detalla en la información disponible: no se especifican el número de tokens, la composición del dataset ni si hubo RLHF o DPO. Lo que sí documenta el autor del pack es el proceso de cuantización: cada parte se redondea una sola vez desde los pesos BF16 de Tencent, sin calibración sobre datos. Los expertos enrutados usan NVFP4 con códigos E2M1, una escala UE4M3 por cada 16 valores elegida por mínimo error cuadrático y una escala FP32 por proyección. La tabla Engram se guarda en E4M3, la atención y proyecciones auxiliares en Q8_0 y la cabeza de salida en BF16.

La innovación práctica del empaquetado es la integración del drafter DFly2 para decodificación especulativa: los tokens redactados se verifican, de modo que la salida final es la del propio modelo y no la del drafter. El motor permite desactivarlo con `--spec 0`. El caché KV puede guardarse en FP16 (por defecto) o en FP8 con `--kv fp8`, lo que reduce el consumo de 14,3 GiB a 8,4 GiB a un millón de tokens.

## Capacidades

- Generación de texto y razonamiento de propósito general sobre el checkpoint Hy4-flash.
- Procesamiento de imágenes mediante el codificador SigLIP2 integrado, activable con `--vision dynamic`.
- Contexto largo de hasta 1.048.576 tokens, con recuperación verificada en pruebas needle-in-a-haystack.
- Soporte de tool calling y function calling: el motor lee la sintaxis de llamadas a herramientas del propio fichero del modelo.
- Modo de razonamiento con etiquetas think, conmutables desde el propio fichero según el formato de chat del modelo.
- Decodificación especulativa con DFly2 activada por defecto, con verificación de tokens.
- API compatible con OpenAI y Anthropic a través del servidor Basalt.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Procesamiento de documentos extensos: con una ventana de hasta 1M tokens, el modelo puede ingerir contratos, expedientes o libros completos en una sola pasada y responder preguntas sobre ellos sin fragmentación, apoyándose en la recuperación verificada a 256K y 1M.
- Análisis de imágenes en flujos documentales: la torre SigLIP2 permite extraer información de capturas, diagramas o páginas escaneadas y combinarla con el contexto textual largo en la misma conversación.
- Asistentes de código con tool calling: el soporte de function calling y la API compatible con OpenAI permiten integrarlo en entornos de desarrollo que ya consumen ese protocolo, con el modelo invocando herramientas de compilación, test o búsqueda.
- Despliegue local con privacidad de datos: al ejecutarse en una o dos GPUs Blackwell con RAM del sistema, permite mantener el corpus y las consultas dentro de la infraestructura propia, sin depender de APIs externas.
- Agentes multi-paso: el modo de razonamiento con etiquetas think y la ventana de contexto larga facilitan cadenas de razonamiento con historial extenso, útil en automatización de tareas que requieren varios pasos y consultas a herramientas.
- Evaluación de cuantizaciones en investigación: el pack incluye métricas reproducibles de perplejidad y divergencia KL frente a una referencia BF16, lo que lo convierte en una base para estudiar el impacto de NVFP4 sin calibración en modelos MoE grandes.
- Servicio de chat de baja latencia en local: con 84 tok/s en prosa y 92 tok/s en chat sobre una RTX 5090 más una RTX 5060 Ti, es viable para prototipos y equipos pequeños que necesitan respuestas interactivas sin infraestructura de centro de datos.

## Benchmarks y rendimiento

Calidad medida con `basalt-bench --quality` sobre 100 fragmentos de wikitext-2 de 512 tokens, comparada con una referencia BF16 en llama.cpp (perplejidad de referencia 18,572 en las filas evaluadas):

| Pack | PPL | KLD media | mismo top-1 |
|---|---:|---:|---:|
| NVFP4 | 17,55 | 0,201 | 86,09% |
| Q4_K_M (GGUF de AngelSlim, no incluido) | 19,82 | 0,176 | 86,96% |

Rendimiento de inferencia en un solo flujo, RTX 5090 a 400 W más RTX 5060 Ti a 180 W como peer, 121 GiB de RAM:

| Prosa | Estructurado | Chat | Prefill, prompt de 14K |
|---:|---:|---:|---:|
| 84 tok/s | 172 tok/s | 92 tok/s | 3.454 tok/s |

Con prompts largos, la lectura alcanza unos 3.500 tok/s a 128K y 2.090 tok/s a 1M; la decodificación tras un prompt de 116K ronda los 70 tok/s. La recuperación needle-in-a-haystack pasa a 256K (profundidades del 10%, 50% y 90%, con caché FP16 y FP8) y a 1M (50% de profundidad, caché FP8). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU objetivo: NVIDIA Blackwell (sm_120). El motor está diseñado específicamente para esta arquitectura.
- Configuración de referencia: una RTX 5090 a 400 W más una RTX 5060 Ti a 180 W como peer, con 121 GiB de RAM del sistema.
- VRAM: el fichero pesa 159 GB; los expertos que no caben en VRAM se descargan a RAM del sistema, por lo que la VRAM necesaria depende de cuántos expertos se mantengan residentes. No se especifica un mínimo exacto en la información disponible.
- Caché KV: 14,3 GiB a 1M tokens en FP16; 8,4 GiB con `--kv fp8`.
- Cabe en GPU de consumo: sí, en RTX 5090 (y presumiblemente otras Blackwell), apoyándose en RAM del sistema para los expertos no residentes.
- Despliegue: exclusivamente mediante el motor Basalt 0.5.0 o superior, con servidor `bin/basalt serve` y API compatible con OpenAI y Anthropic. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI con este fichero.
- Latencia y throughput: ver tabla de rendimiento; 84 tok/s en prosa y 3.454 tok/s de prefill con prompt de 14K en la configuración de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash-Basalt (este) | no disponible (MoE 41 capas × 512 expertos) | 1.048.576 | `.basalt`, motor Basalt | Tencent Hy License 1.0 | Hugging Face, 367.707 descargas |
| tencent/Hy4-flash (original) | no disponible | no disponible | BF16, ecosistema estándar | Tencent Hy License 1.0 | Hugging Face, oficial |
| AngelSlim/Hy4-flash-GGUF | no disponible | no disponible | GGUF, llama.cpp | Tencent Hy License 1.0 | Hugging Face, comunidad |

El original en BF16 y el GGUF de AngelSlim comparten el mismo modelo base y licencia; la diferencia está en el formato, el motor de inferencia y la cuantización. El pack Basalt es el único que integra visión, drafter y tabla Engram en un fichero único para Blackwell. No se dispone de datos de benchmarks comparativos entre los tres en la información proporcionada.

## Limitaciones y advertencias

- Licencia Tencent Hy License 1.0: no es una licencia open source estándar; conviene revisar sus términos antes de cualquier uso comercial.
- Es un pack no oficial: se trata de una forma modificada (cuantizada y reempaquetada) de los pesos originales, no de una release de Tencent.
- Dependencia total del motor Basalt 0.5.0 o superior: no es utilizable con vLLM, llama.cpp, Ollama ni TGI.
- Requiere GPU NVIDIA Blackwell (sm_120); no funciona en arquitecturas anteriores.
- La cuantización NVFP4 sin calibración introduce divergencia respecto a BF16: KLD media de 0,201 y coincidencia top-1 del 86,09%, con una perplejidad de 17,55 frente a 18,572 de referencia.
- Riesgo de alucinación: no se documentan evaluaciones de veracidad ni de sesgos en la información disponible.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe.
- El rendimiento depende fuertemente de la configuración de hardware y de cuántos expertos residan en VRAM frente a RAM del sistema; las cifras publicadas corresponden a una configuración concreta.
- El proyecto advierte que las cifras de velocidad cambian con cada release del motor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jesdga/Hy4-flash-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Documentación de Hy4-flash en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/hy4-flash.md
- Documentación de modelos y router: https://github.com/jesdga95/basalt/blob/main/docs/configuration/models.md
- Web del proyecto: https://basaltllm.com
- GGUF de comparación (AngelSlim): https://huggingface.co/AngelSlim/Hy4-flash-GGUF
- Dataset de referencias KL: https://huggingface.co/datasets/jesdga/basalt-kld-bases
- Motor Strata (base de Basalt): https://github.com/Niko1221/Strata
