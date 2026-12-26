# L3Digital/Qwen4-35B-A3B-Unbound-v2-Q6_K-Strata

## Resumen

Qwen4-35B-A3B-Unbound-v2-Q6_K-Strata es una cuantización GGUF en formato Q6_K (con algunas capas en Q8_0) del modelo Qwen4-35B-A3B-Unbound v2.0, un modelo de mezcla de expertos (MoE) de 35B parámetros con 3B activos, editado sin censura por nokeep a partir de Qwen4-35B-A3B. La conversión y el empaquetado para el runtime Strata los firma L3Digital, y está optimizada para ejecutarse en tarjetas gráficas NVIDIA de 16 GB de VRAM con 64 GB de RAM del sistema.

El modelo base es un transformer MoE de 40 capas con 256 expertos por capa, capaz de procesar entradas de texto e imagen (pipeline image-text-to-text) y con una ventana de contexto de 262.144 tokens. La variante "Unbound" elimina los mecanismos de rechazo del modelo original y añade soporte de modo de razonamiento (thinking) activable y desactivable, tool calling y capacidades conversacionales multilingües (inglés, chino y otros).

Es relevante para desarrolladores que quieran desplegar localmente un modelo MoE de gran contexto en hardware de consumo (16 GB VRAM), con cuantización de alta fidelidad (predominantemente Q6_K, Q8_0 en capas críticas) y decodificación especulativa incluida mediante DFlash 2, lo que reduce la latencia de generación sin sacrificar calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), 40 capas con 256 expertos por capa; atención, atención lineal, experts compartidos, hyper-connection matrices, sparse-attention indexers |
| Parametros totales | 56.376.690.560 (metadatos del Hub); model card: 35B |
| Parametros activos | 3B |
| Longitud de contexto | 262.144 tokens (prompt más largo probado: 257.858 tokens) |
| Tipos de cuantizacion | Q6_K (experts enrutados, capas 10-38), Q8_0 (experts enrutados capas 0-9 y 39, atención, proyecciones compartidas, output head, embeddings, tabla n-gram, matrices hyper-connection), BF16 (indexers sparse-attention, visión), FP32 (routers, norms, vectores pequeños), Q4_0 (drafter DFlash 2) |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (2 archivos, ~54,1 GB), más `mmproj-BF16.gguf` (encoder de visión, 0,9 GB) y `dflash2/qwen4-35b-a3b-dflash2.q4_0.pack` (drafter, 0,4 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas y 256 expertos por capa, con 3B parámetros activos de los 35B totales. Incorpora rutas de atención estándar y atención lineal, expertos compartidos además de los enrutados, matrices hyper-connection e indexers de sparse-attention, lo que configura una arquitectura híbrida orientada a eficiencia computacional y contexto largo. La versión Unbound v2.0 es una edición sin censura realizada por nokeep sobre el modelo original, con el modo de razonamiento (thinking) activable y desactivable.

La cuantización de L3Digital parte directamente del GGUF `Q6_K-Paired` de nokeep (elaborado con su importance matrix) sin reintroducir redondeos: se reemplazó un único tensor (`blk.9.ffn_down_exps.weight`, 285.212.672 bytes) por su forma Q8_0 derivada de los pesos BF16 originales para homogeneizar los expertos de la capa 9 en Q8_0, y se verificó que los otros 910 tensores y los metadatos coinciden con el archivo de nokeep. El paquete añade un drafter DFlash 2 (decodificación especulativa) construido con la herramienta propia de Strata a partir del drafter de RadixArk. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Modo de razonamiento (thinking) activable y desactivable, con y sin "etiquetas think".
- Tool calling / function calling (verificado, 93,7 sobre 100 en Tool Eval Bench en tres ejecuciones).
- Razonamiento matemático y de conocimiento científico (GSM8K primeras 200 preguntas: 96,0 %; GPQA Diamond: 86,9 %).
- Generación de código (HumanEval: 92,1 % con thinking desactivado).
- Comprensión de imágenes: el modelo recibe texto e imagen (pipeline image-text-to-text) con encoder de visión incluido en `mmproj-BF16.gguf`.
- Capacidades multilingües con foco en inglés y chino.
- Decodificación especulativa integrada mediante DFlash 2 para acelerar la generación.
- Edición sin censura (refusals medidos bajos: 2 y 2 sobre 100 como servido en Strata con dos modelos jueces).
- Vídeo no probado según la model card.

## Casos de uso

- Asistente conversacional de contexto largo en local: con 262.144 tokens de ventana puede mantener conversaciones multi-turno extensas o analizar documentos completos sin truncar, en una tarjeta de 16 GB con 64 GB de RAM.
- Generación de código en flujos de desarrollo: soporta tool calling y HumanEval de 92,1 %, lo que permite integrarlo en pipelines de asistencia a código, revisión de parches o agentes de CI/CD locales.
- Automatización de atención al cliente con entrada de imagen: al procesar texto e imágenes, puede gestionar incidencias con capturas o documentos escaneados además de conversación en inglés, chino y otros idiomas.
- Análisis de documentación técnica y científica: su resultado en GPQA Diamond (86,9 %) y la ventana de 257.858 tokens probados lo hacen apto para responder preguntas sobre corpus extensos de informes o papers.
- Razonamiento matemático asistido: para tutoría o resolución de problemas de tipo GSM8K en entornos con restricciones de privacidad, sin enviar datos a servicios en la nube.
- Agentes autónomos de varios pasos: el modelo combina tool calling verificado con modo de pensamiento configurable, útil en agentes que rozan APIs internas con presupuesto de latencia ajustado gracias al drafter DFlash 2.
- Investigación sobre modelos sin censura: la variante Unbound permite estudiar el comportamiento del modelo tras eliminar las capas de rechazo, con métricas de refusals ya publicadas para comparar configuraciones de thinking.
- Prototipado de asistentes de visión en hardware de consumo: al incluir el encoder de visión BF16 y funcionar en 16 GB, es adecuado para demos locales de pipelines image-text-to-text.

## Benchmarks y rendimiento

Resultados obtenidos en la model card del autor en una tarjeta de 16 GB (comparados con Basalt-Ada ejecutando el mismo modelo en la misma máquina):

| Benchmark | Este modelo (Strata) | Basalt-Ada |
|---|---|---|
| GPQA Diamond | 86,9 % | 84,8 % |
| Tool calling (Tool Eval Bench, media de 3 ejecuciones) | 93,7 / 100 | 93,0 / 100 |
| GSM8K (primeras 200 preguntas, thinking off) | 96,0 % | 96,0 % |
| HumanEval (thinking off) | 92,1 % | 93,3 % |
| Refusals (dos jueces, sobre 100, servido en Strata) | 2 y 2 | 3 y 0 |
| Refusals (thinking off, dos jueces) | 12 y 11 | 13 y 11 |

El autor indica que no hay diferencia medible en precisión entre configuraciones. Una única ejecución por benchmark excepto tool calling.

## Requisitos de hardware

- VRAM: aproximadamente 16 GB; la model card reporta al menos 796 MiB libres en una RTX 4080 SUPER (16 GB) mientras el modelo responde.
- RAM: 64 GB del sistema; en uso ~54 GiB durante la carga y ~39 GiB durante la respuesta.
- Sobre: los pesos ocupan 50,3 GiB (54,1 GB) en dos archivos GGUF, más 0,9 GB de visión y 0,4 GB de drafter; el repo completo son 55,4 GB.
- GPU recomendadas: RTX 4080 SUPER (16 GB) medida por el autor; cualquier NVIDIA de 16 GB compatible con Strata 0.2.38. Para tarjetas Blackwell existe un pack Q8_0 Basalt de L3Digital y packs Basalt de nokeep.
- Cabe en GPU de consumo de 16 GB con 64 GB de RAM del sistema (no en tarjetas de 8 o 12 GB sin offload significativo a RAM).
- Despliegue: runtime Strata 0.2.38 (principal, con drafter DFlash 2 listo); el GGUF `Q6_K-Paired` original se carga también en Strata; en la información disponible no se detallan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se han publicado valores numéricos en la información disponible; la mejora de velocidad se atribuye a la decodificación especulativa de DFlash 2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| L3Digital Qwen4-35B-A3B-Unbound-v2-Q6_K-Strata (este) | 35B totales / 3B activos | 262.144 | GPQA 86,9 %, HumanEval 92,1 %, GSM8K 96,0 %, tool 93,7 | Apache-2.0 | Hugging Face, Strata 0.2.38, 16 GB VRAM |
| nokeepai/Qwen4-35B-A3B-Unbound-GGUF (Q6_K-Paired) | 35B / 3B activos | 262.144 | misma base, sin métricas propias del runtime publicadas | Apache-2.0 | HF; carga en Strata |
| nokeepai/Qwen4-35B-A3B-Unbound-Strata (hasta Ultra, ~6,2 bits/weight) | 35B / 3B activos | 262.144 | mismo modelo base, empaquetado propospio de nokeep | Apache-2.0 | HF |
| L3Digital Qwen4-35B-A3B-Unbound-v2-Q8_0-Basalt | 35B / 3B activos | 262.144 | mismo modelo base, cuantización Q8_0 para tarjetas Blackwell | Apache-2.0 | HF |

## Limitaciones y advertencias

- Edición sin censura: los refusals son muy bajos (2-3 sobre 100), lo que implica mayor riesgo de generar contenido inapropiado o inseguro; requiere filtros externos en producción.
- Riesgo de alucinación estándar en modelos de lenguaje, agravado por la eliminación de mecanismos de rechazo.
- Modelo de contexto muy largo (262.144 tokens): la atención efectiva sobre prompts cercanos al límite puede degradarse; se probó hasta 257.858 tokens pero solo en comprobaciones funcionales.
- Idiomas: capacidades verificadas para inglés y chino; rendimiento en castellano no documentado en la información disponible.
- Vídeo no probado según el autor, pese a ser pipeline image-text-to-text.
- Empaquetado específico de Strata 0.2.38; el drafter DFlash 2 se incluye porque las versiones 0.2.37 y 0.2.38 de Strata no podían descargarlo solas (issue #10718).
- Build independiente: no está hecho ni respaldado por el equipo Qwen, nokeep, RadixArk ni los autores de Strata.
- Licencia Apache-2.0 permite uso comercial, pero el comportamiento sin censura y la posible exención de responsabilidad por contenido generado deben valorarse legalmente.
- Requiere 64 GB de RAM del sistema además de 16 GB de VRAM; no apto para portátiles o equipos con menos memoria.
- No hay medidas publicadas de si el cambio del tensor `blk.9.ffn_down_exps.weight` (65 MB extra) altera velocidad o respuestas en Strata.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/L3Digital/Qwen4-35B-A3B-Unbound-v2-Q6_K-Strata
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- GGUF Q6_K-Paired de nokeep: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Packs Strata de nokeep: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Strata
- Packs Basalt de nokeep: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Pack Q8_0 Basalt de L3Digital: https://huggingface.co/L3Digital/Qwen4-35B-A3B-Unbound-v2-Q8_0-Basalt
- Sitio de nokeep: https://nokeep.ai
- Repositorio de Strata: https://github.com/Niko1221/Strata
- Release de Strata 0.2.38: https://github.com/Niko1221/Strata/releases/tag/v0.2.38
- Issue de Strata #10718: https://github.com/Niko1221/Strata/issues/10718
- Perfil de L3Digital: https://huggingface.co/L3Digital
