# kingjones777/Muse-Glimmer-30B-ROCmFP4-Strix-Halo-DFlash-GGUF

## Resumen
Muse-Glimmer-30B-ROCmFP4-Strix-Halo-DFlash-GGUF es una cuantización en formato GGUF del modelo multimodal Muse-Glimmer-30B, desarrollado originalmente por meta-models y distribuida por el usuario kingjones777. El modelo base está orientado a tareas de agente autónomo en equipos domésticos sin dependencia de la nube, con capacidad de razonamiento, llamada a herramientas y visión.

La versión publicada emplea tipos de tensor ROCmFP4 y ROCmFP5 específicos para la arquitectura AMD gfx1151 (Strix Halo, Ryzen AI Max+ 395 y Radeon 8060S), junto con un decodificador especulativo DFlash2 en Q4_K para acelerar la generación. Requiere una bifurcación concreta de llama.cpp (ROCmFPX con soporte de la arquitectura muse-glimmer) o el runtime Super Roc, por lo que no es cargable en llama.cpp estándar.

Su relevancia actual radica en que permite ejecutar un modelo de 30B con contexto de 131.072 tokens y capacidades multimodales en hardware de consumo AMD con memoria unificada de 128 GB, alcanzando hasta 670 tok/s en procesamiento de prompt y 121 tok/s en generación en la variante FAST.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), arquitectura muse-glimmer; decodificación especulativa DFlash2 |
| Parámetros totales | Modelo base de 30B (recuento de parámetros del repo sin verificar) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (valor de ejemplo en la receta de lanzamiento) |
| Tipos de cuantización | ROCmFP4 (FAST, w3) y ROCmFP5 (COHERENT, w3); decodificador DFlash2 en Q4_K; proyector multimodal mmproj-kquant |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | GGUF (con ficheros .recipe.json asociados) |

## Arquitectura y entrenamiento
El modelo base Muse-Glimmer-30B procede de meta-models y, según la model card, fue destilado a partir de Muse Spark para agentes autónomos que operan en un ordenador doméstico sin nube. Incluye un decodificador (drafter) publicado por el autor original para acelerar la escritura, que aquí se materializa en el fichero Muse-Glimmer-30B-DFlash2-Q4_K.gguf para decodificación especulativa.

La cuantización redistribuye los pesos en tipos ROCmFP4/ROCmFP5 optimizados para gfx1151 y añade un proyector multimodal (mmproj-kquant.gguf) para la entrada de imágenes. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card indica que el modelo siempre razona (thinking mode activado) y que la versión Glimmer 1.0 realiza una llamada a herramienta cada vez.

## Capacidades
- Generación de texto y razonamiento con modo de pensamiento siempre activo (etiquetas think).
- Llamada a herramientas (tool calling) y function calling, con soporte para agentes de un solo paso por turno.
- Razonamiento multi-paso orientado a agentes autónomos en entorno local.
- Capacidades multimodales de imagen a texto mediante el proyector mmproj.
- Generación de código, con rendimiento superior en prompts de código que en prosa (hasta 121 tok/s en código a 4K frente a 58,7 tok/s en prosa).
- Decodificación especulativa con DFlash2 para reducir latencia de generación.
- Compatibilidad de endpoints (tag endpoints_compatible) y extracción de características (feature-extraction).
- Soporte de contexto largo de hasta 131.072 tokens.

## Casos de uso
- Agente de código local en IDE: integrado en herramientas como OpenCode o GitHub Copilot CLI mediante el runtime Super Roc 0.28.4 o superior; en las pruebas del autor con 160 peticiones, la variante FAST resolvió correctamente o inspeccionó los ficheros en el 98 % de los casos y acertó 96 de 96 llamadas en la prueba estricta de herramientas.
- Asistente personal sin nube: despliegue en un Ryzen AI Max+ 395 con 128 GB de memoria unificada, aprovechando el contexto de 131.072 tokens para mantener conversaciones largas sin enviar datos a servicios externos.
- Análisis de documentos e imágenes: el proyector mmproj-kquant permite procesar entradas de imagen y texto combinadas, útil para extracción de información de capturas, diagramas o documentos escaneados.
- Automatización de tareas de sistema: con tool calling y razonamiento multi-paso, el modelo puede encadenar llamadas a herramientas locales (ficheros, shell, APIs) en un equipo doméstico.
- Generación de código en pipelines locales: la velocidad de generación en código (hasta 121 tok/s a 4K y 96,1 tok/s a 32K con FAST) lo hace viable para completar fragmentos y refactorizaciones en entornos de desarrollo sin GPU de datacenter.
- Evaluación e investigación de cuantizaciones de baja precisión: la publicación incluye métricas de fidelidad (94,3 % en FAST y 96,3 % en COHERENT de coincidencia en la siguiente palabra respecto al modelo de precisión completa), útil para estudiar el impacto de ROCmFP4/FP5 en calidad.
- Servidor de inferencia local con API compatible: `superroc serve` expone un endpoint HTTP en 127.0.0.1:8080 con contexto configurable, apto para integrarse en aplicaciones locales.

## Benchmarks y rendimiento
Datos de rendimiento medidos por el autor en Ryzen AI Max+ 395 (gfx1151), 128 GB, perfil de potencia "performance", temperatura 0, una petición simultánea, caché de prompt vacía y 128 tokens generados:

| Fichero | Tamaño | Procesamiento de prompt (hasta) | Generación (hasta) | Coincidencia siguiente palabra |
|---|---:|---:|---:|---:|
| FAST (ROCmFP4, w3) | 16,2 GB | 670 tok/s | 121,2 tok/s | 94,3 % |
| COHERENT (ROCmFP5, w3) | 19,0 GB | 565 tok/s | 66,9 tok/s | 96,3 % |

Desglose por tipo de texto y longitud (prompt / generación, tok/s):

| Variante | prosa 4K | código 4K | prosa 32K | código 32K |
|---|---:|---:|---:|---:|
| FAST | 670 / 58,7 | 669 / 121,2 | 653 / 57,5 | 639 / 96,1 |
| COHERENT | 562 / 66,9 | 565 / 61,4 | 563 / 52,9 | 556 / 59,0 |

Comparativa de runtimes en las mismas condiciones (media de 16 respuestas): HRX 51,3 tok/s de generación y 664 tok/s de prompt, frente a HIP con 49,4 tok/s y 656 tok/s.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- Memoria: los ficheros pesan 16,2 GB (FAST) y 19,0 GB (COHERENT); a esto se suman el decodificador DFlash2 en Q4_K y el proyector mmproj-kquant. En el caso de la receta de ejemplo con contexto de 131.072 tokens, el requisito real de memoria es notablemente mayor que el tamaño de los pesos; no se especifica la cifra exacta.
- GPU objetivo: AMD gfx1151 (Strix Halo), es decir, Ryzen AI Max+ 395 con Radeon 8060S y memoria unificada. La máquina de referencia tiene 128 GB y consume unos 140 W bajo carga con perfil "performance".
- No está pensado para GPU de consumo tipo RTX 4090 ni para A100/H100: los tipos ROCmFP4/ROCmFP5 son específicos de ROCm y gfx1151.
- Runtimes de despliegue: Super Roc 0.27.3 o superior (recomendado 0.28.4 en herramientas de código y 0.28.2 para el runtime HRX), o la bifurcación kingjones30/ROCmFPX de llama.cpp compilada con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`.
- llama.cpp estándar no puede cargar estos ficheros: la bifurcación debe incluir tanto la arquitectura muse-glimmer como los tipos ROCmFP4.
- Latencia y throughput: hasta 670 tok/s de prompt y 121 tok/s de generación con FAST; 565/66,9 con COHERENT (ver sección de benchmarks).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento local | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-ROCmFP4-FAST (este repo) | 30B | 131.072 tokens | 670 tok/s prompt / 121 tok/s gen en Strix Halo | other | HF, runtime Super Roc / ROCmFPX |
| Muse-Glimmer-30B-ROCmFP5-COHERENT (este repo) | 30B | 131.072 tokens | 565 tok/s prompt / 66,9 tok/s gen; 96,3 % fidelidad | other | HF, runtime Super Roc / ROCmFPX |
| Muse-Glimmer-30B original (meta-models) | 30B | No disponible en la información | Precisión completa; referencia de fidelidad | No disponible en la información | HF (meta-models/Muse-Glimmer-30B) |
| charlie12345/ROCmFPX (runtime, no modelo) | — | — | Soporta ROCmFP4 pero no muse-glimmer | No disponible | GitHub |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Requiere software no estándar: llama.cpp de serie no carga los ficheros; sin la bifurcación kingjones30/ROCmFPX o Super Roc 0.27.3+, el modelo no funciona. La compilación debe fijarse a gfx1151.
- Licencia "other": no se detallan los términos concretos de uso comercial en la información disponible; hay que revisar la licencia del modelo base en meta-models/Muse-Glimmer-30B antes de desplegarlo en producción.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe.
- Pérdida de fidelidad por cuantización: FAST coincide con el modelo original en el 94,3 % de las siguientes palabras y COHERENT en el 96,3 %; en tareas sensibles a precisión esto puede traducirse en errores acumulados.
- Llamadas a herramientas de un solo paso: Glimmer 1.0 realiza una llamada a herramienta por turno, lo que limita el paralelismo de llamadas.
- Modo de razonamiento siempre activo: implica coste adicional de tokens en cada respuesta.
- Riesgo de alucinación: inherente a modelos generativos; no se han publicado benchmarks que cuantifiquen la tasa en esta versión cuantizada.
- Rendimiento dependiente del texto: la velocidad de generación varía de 121 tok/s en código a 58,7 tok/s en prosa con FAST; las cifras "hasta" corresponden a las mejores mediciones, no a la media.
- El runtime HRX de AMD está etiquetado como experimental.
- No se dispone de datos de sesgos conocidos ni de evaluación de seguridad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kingjones777/Muse-Glimmer-30B-ROCmFP4-Strix-Halo-DFlash-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Autor original del modelo base: https://huggingface.co/meta-models
- Bifurcación de llama.cpp: https://github.com/kingjones30/ROCmFPX
- ROCmFPX upstream: https://github.com/charlie12345/ROCmFPX
- Super Roc 0.27.3: https://github.com/kingjones30/superroc/releases/tag/v0.27.3
- Super Roc 0.28.2: https://github.com/kingjones30/superroc/releases/tag/v0.28.2
- Super Roc 0.28.4: https://github.com/kingjones30/superroc/releases/tag/v0.28.4
- Prompts de referencia: https://github.com/JohannesBertens/strix-benchmarks
