# kingjones777/MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-GGUF

## Resumen

MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-GGUF es una cuantización en formato ROCmFP4 de 4 bits del modelo multimodal XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, publicada por el usuario kingjones777. Se trata de un modelo denso de aproximadamente 8.950 millones de parámetros (8,95 B) orientado a tareas de visión-lenguaje (pipeline image-text-to-text), razonamiento agéntico y uso de herramientas, derivado de la familia Qwen y destilado por Xiaomi.

El interés de esta publicación no reside en un modelo nuevo, sino en el formato de cuantización: ROCmFP4 es un esquema de 4 bits diseñado específicamente para GPUs AMD, con 4,25 o 4,5 bits por peso según la variante. El repositorio ofrece dos niveles de compresión (FAST y STRIX_LEAN) junto con la torre de visión exportada como fichero `mmproj` en FP16, todo pensado para ejecutarse en placas AMD Strix Halo (Ryzen AI Max+ 395, Radeon 8060S, gfx1151) mediante el motor de inferencia Super Roc, construido sobre llama.cpp/ggml.

La relevancia actual es práctica: permite ejecutar un modelo de 9 B con contexto de hasta 131.072 tokens en hardware AMD de memoria unificada, con velocidades medidas de aproximadamente 40-43 tokens/s en generación y cerca de 2.000 tokens/s en preprocesado de prompt. La licencia MIT y los 1.515 descargas registradas reflejan un uso activo dentro de la comunidad de inferencia local en AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no MoE), multimodal con torre de visión; modelo base derivado de Qwen |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (configurado en el ejemplo de ejecución de Super Roc) |
| Tipos de cuantizacion | ROCmFP4 (4,25 bits/peso), Q6_K (6,56 bits), Q5_K (5,5 bits), FP16 (mmproj); escalas y normas en FP32 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp / Super Roc) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 9 B de la familia Qwen, destilado por Xiaomi y adaptado para tareas multimodales y agénticas (etiquetas `vision`, `multimodal`, `agentic`, `tool-use`). Incluye una torre de visión separada que el autor del repositorio exporta como `mmproj-MiMo-V2.6-Distill-Qwen-9B-F16.gguf` (918 MB, FP16), aunque la propia model card advierte de que la build de Super Roc 0.20.0 no soporta todavía visión.

Esta publicación no entrena un modelo nuevo: toma los pesos de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B y los convierte a ROCmFP4, un formato de 4 bits desarrollado por la comunidad ROCmFPX para GPUs AMD. ROCmFP4 almacena 4,25 bits por peso con una escala cada 32 pesos, o 4,5 bits por peso con dos escalas cada 32 pesos. En los ficheros de este repositorio se aplica a capas feed-forward, atención, cabeza de salida, embedding de entrada y capas recurrentes; las normas y escalas permanecen en FP32. La variante STRIX_LEAN protege además la cabeza de salida en Q6_K y el embedding de entrada en Q5_K.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor del repositorio también publica una build con matriz de importancia en un repositorio separado (`MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-imatrix-GGUF`).

## Capacidades

- Generación de texto y razonamiento de forma conversacional (pipeline `image-text-to-text`, etiqueta `conversational`).
- Capacidad multimodal: el repositorio incluye el `mmproj` FP16 de la torre de visión, aunque la build de Super Roc 0.20.0 no la soporta todavía y la model card la marca como "unsupported by this build".
- Uso de herramientas (tool calling / function calling), con métricas medidas de 6/8 llamadas correctas en modo required y 5/8 en modo auto.
- Flujos agénticos y razonamiento multi-paso (etiqueta `agentic`).
- Modo de razonamiento explícito (thinking) activable por petición mediante `chat_template_kwargs.enable_thinking`; el autor recomienda desactivarlo en la invocación por defecto (`--think off`).
- Soporte de contexto largo: 131.072 tokens cargados, con caché de prompt que conserva 6.962 de 6.986 tokens del prompt en el segundo turno.
- Compatibilidad con endpoints (`endpoints_compatible`) para servidores de inferencia estilo OpenAI.

## Casos de uso

- Asistente local con contexto muy largo: con 131.072 tokens de ventana y una caché de prompt que retiene casi el 99,7 % del contexto entre turnos, resulta adecuado para asistentes que mantienen conversaciones extensas o analizan documentos largos sin reiniciar el contexto.
- Programación asistida en local: la build STRIX_LEAN genera 42,9 tokens/s en prompts de código (media de dos), lo que permite completar y refactorizar funciones en un entorno de desarrollo sin conexión.
- Agentes con uso de herramientas sobre hardware AMD: la tasa de tool calling de 6/8 en modo obligatorio permite construir agentes de varios pasos (búsqueda, consulta de APIs, ejecución de acciones) en un Ryzen AI Max+ 395 sin depender de la nube.
- Servidor de inferencia autoalojado: el comando `superroc serve` expone un servicio HTTP compatible con endpoints, útil para despliegues internos de un único nodo en ámbitos donde los datos no deben salir de la máquina.
- Integración con Lemonade: la model card documenta la carga directa del modelo en Lemonade (`lemonade pull` y `lemonade chat`), una vía sencilla para añadir el modelo a un entorno de IA local ya configurado.
- Evaluación y comparación de formatos de cuantización: al publicar dos niveles (FAST y STRIX_LEAN) con perplejidad medida sobre wikitext-2, el repositorio sirve de banco de pruebas para medir la pérdida de calidad de ROCmFP4 frente al BF16 fuente.
- Base para flujos de visión en cuanto la build lo soporte: la inclusión del `mmproj` FP16 permite prever un pipeline de imagen-texto en entornos Strix Halo cuando Super Roc añada el soporte, pero conviene señalar que hoy no hay capacidad de visión operativa en esta build.

## Benchmarks y rendimiento

Las cifras disponibles son mediciones de inferencia y de perplejidad proporcionadas por el autor, no benchmarks estandarizados como MMLU, HumanEval o GSM8K.

| Metrica | Valor |
|---|---|
| Prompt processing (p1k) | 1937,6 tok/s |
| Prompt processing (p8k) | 2014,9 tok/s |
| Generacion (p1k) | 42,64 tok/s |
| Generacion (p8k) | 39,4 tok/s |
| Generacion de codigo | 42,9 tok/s (media de 2 prompts) |
| Tool calling (required / auto) | 6/8 / 5/8 |
| Cache de prompt, turno 2 | 6962 / 6986 tokens |
| Tiempo de carga | 7 s |
| Vision | No soportada en esta build |

| Fichero | Tamano (bytes) | ftype | Decode tok/s | Prefill tok/s | PPL (wikitext-2) |
|---|---:|---:|---:|---:|---:|
| STRIX_LEAN.gguf | 5.251.552.384 | 106 | 40,97 | 650,6 | 8,2378 ±0,079 |
| FAST.gguf | 4.771.353.728 | 103 | 43,46 | 681,4 | 8,6603 ±0,084 |
| BF16 fuente (referencia) | 17.920.693.376 | — | — | — | 8,4921 ±0,084 |

Estas cifras se midieron en un Ryzen AI Max+ 395 con 128 GB de memoria unificada, Super Roc 0.20.0, una sola petición a la vez y el equipo dedicado en reposo, el 23 de noviembre de 2026. El propio autor advierte de que la perplejidad de STRIX_LEAN (8,2378) por debajo del BF16 fuente (8,4921) procede de una muestra de 40 fragmentos de wikitext-2 y no debe interpretarse como una victoria del 4 bits sobre el 16 bits.

## Requisitos de hardware

- Hardware objetivo: AMD Ryzen AI Max+ 395 con Radeon 8060S y memoria unificada (gfx1151, Strix Halo). Las 128 GB unificadas del equipo de pruebas alojan cómodamente el modelo.
- VRAM/espacio necesario: 4,76 GB para FAST, 5,24 GB para STRIX_LEAN y 0,92 GB adicionales para el `mmproj` FP16. El repositorio completo ocupa 10,9 GB.
- Compatibilidad con otras GPU AMD: build preliminary para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante "AMD Preview 1", sin velocidades publicadas. Si la GPU tiene menos memoria que el modelo, algunas capas se desplazan a memoria del sistema con menor velocidad.
- GPU consumer: el modelo cabe en cualquier GPU con 6-8 GB de VRAM si se usa FAST o STRIX_LEAN, pero las velocidades medidas pertenecen exclusivamente a Strix Halo; no hay datos para RTX 4090, A100 ni H100.
- Motor de despliegue: Super Roc (sobre llama.cpp/ggml) y Lemonade mediante configuración de binarios llama.cpp de ROCm. La model card no menciona soporte específico de vLLM, Ollama o TGI.
- Latencia y throughput: carga en 7 s, prefill de 1.937-2.015 tok/s, generación de 39-43 tok/s. STRIX_LEAN cuesta un 6,1 % de velocidad de decodificación a cambio de 0,45 GB más y mejor perplejidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-GGUF | 8,95 B | 131.072 tokens | GGUF, ROCmFP4 4 bits (FAST/STRIX_LEAN) | MIT | AMD Strix Halo (gfx1151) |
| MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-imatrix-GGUF | 8,95 B (base) | No disponible | GGUF, ROCmFP4 con matriz de importancia | MIT (segun base) | AMD Strix Halo |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (base) | 8,95 B | No disponible | Safetensors/BF16 (17,92 GB en referencia) | MIT | GPUs generales |
| Otras cuantizaciones del mismo base (Q4_0, Q5_K, etc.) | 8,95 B | Segun build | GGUF estandar llama.cpp | MIT | GPUs generales |

La comparativa con modelos de distinta familia del mismo tamanio no esta disponible en la informacion proporcionada. Dentro de la propia familia, la diferencia clave entre este repositorio y el base es el formato ROCmFP4 optimizado para AMD, con una perdida de perplejidad medible (8,24 frente a 8,49 en BF16) y una reduccion del tamanio de aproximadamente un 70 % respecto al BF16.

## Limitaciones y advertencias

- La vision no funciona en la build de Super Roc 0.20.0, pese a que el repositorio incluye el `mmproj` FP16 y el pipeline figure como image-text-to-text.
- Las velocidades publicadas corresponden exclusivamente a Ryzen AI Max+ 395 (gfx1151); para otras GPU AMD no hay mediciones y el soporte es de vista previa.
- La cuantizacion a 4 bits introduce ruido medible: la perplejidad de FAST (8,6603) empeora respecto al BF16 fuente (8,4921) y solo STRIX_LEAN queda por debajo, con un margen estrecho y en una evaluacion de 40 fragmentos.
- La etiqueta de cuantizacion que muestra Hugging Face puede no corresponder al formato real, porque la plataforma no reconoce los tipos de tensor ROCmFP4; el autor indica que las cifras validas son las leidas de las cabeceras del fichero.
- El modo de razonamiento thinking esta desactivado por defecto en el comando de ejemplo y debe habilitarse explicitamente por peticion, lo que conviene tener en cuenta en despliegues automaticos.
- No se dispone de datos sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo base en la informacion proporcionada; al ser un modelo destilado de 9 B, la exposicion a alucinacion es plausible y requiere validacion en tareas criticas.
- La licencia MIT permite uso comercial sin restricciones conocidas, pero conviene verificar la licencia y los terminos del modelo base XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B.
- La build depende de Super Roc, un motor de inferencia local con compatibilidad limitada a una gama concreta de chips AMD; no hay confirmacion de funcionamiento en vLLM, Ollama o TGI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Repositorio imatrix: https://huggingface.co/kingjones777/MiMo-V2.6-Distill-Qwen-9B-ROCmFP4-imatrix-GGUF
- Motor Super Roc: https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad: https://github.com/kingjones30/superroc/issues/4
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Proyecto ROCmFPX: https://github.com/charlie12345/ROCmFPX
