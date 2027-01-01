# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX

## Resumen

Qwen3.8-27B-Abliterated-MTP-MLX es un derivado comunitario no oficial de Qwen/Qwen3.8-27B publicado por GCSA-AiLab. Se trata de un modelo multimodal denso de 27.000 millones de parametros orientado a tareas de image-text-to-text, es decir, entrada de texto, imagen y video con salida de texto, codigo o peticiones de llamada a herramientas. La variante "Abliterated" aplica una modificacion experimental del comportamiento de rechazo (abliteration), lo que reduce los filtros de seguridad del modelo original.

El repositorio actua como archivo publico de la coleccion y distribuye tres cuantizaciones MLX (4 bits, 6 bits y 8 bits), cada una con los pesos MTP (multi-token prediction) incluidos para decodificacion especulativa. El modelo hereda la arquitectura hibrida del upstream: 64 capas con grupos de tres capas Gated DeltaNet y una capa de atencion con compuerta, con una ventana de contexto nativa de 262.144 tokens ampliable hasta 1.000.000 mediante YaRN.

Su relevancia es acotada pero concreta: permite ejecutar en hardware Apple (MLX) un modelo multimodal de 27B con contexto muy largo y decodificacion especulativa, algo poco habitual en el ecosistema open source. El precio es la ausencia de garantias de seguridad y la condicion de derivado experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido: 64 capas, grupos de 3 Gated DeltaNet + 1 capa de atencion con compuerta; multimodal (vision-lenguaje) |
| Parametros totales | 27.000 millones (27B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | MLX en 4 bits, 6 bits y 8 bits |
| Idiomas soportados | Multilingue (conjunto exacto de idiomas no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX, runtime mlx-vlm) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3.8-27B, un modelo denso de 27B con 64 capas que combina mecanismos de atencion lineal (Gated DeltaNet) y atencion clasica con compuerta en una proporcion de 3 a 1. Esta mezcla reduce el coste de atencion en contextos largos respecto a un transformer convencional. Incluye soporte nativo de imagen y video, ademas de multi-token prediction (MTP), utilizado para decodificacion especulativa y acelerar la generacion.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO en el modelo upstream. Sobre el derivado si se indica una intervencion experimental de abliteration que altera el comportamiento de rechazo. El upstream menciona que el esfuerzo de razonamiento es ajustable por peticion, y que el modelo puede planificar tareas multi-paso y revisar sus siguientes pasos en funcion de los resultados de herramientas. No consta informacion sobre el proceso de cuantizacion MLX ni sobre la conversion de pesos.

## Capacidades

- Generacion de texto y razonamiento con profundidad de razonamiento configurable por peticion.
- Comprension nativa de imagenes y video (pipeline image-text-to-text): lectura de diagramas tecnicos y documentos.
- Generacion de codigo a partir de texto, imagenes o video.
- Soporte de tool calling y function calling, con peticiones de llamada a herramientas como salida.
- Planificacion multi-paso y ajuste de pasos intermedios segun los resultados de las herramientas.
- Multi-token prediction (MTP) integrado para decodificacion especulativa.
- Capacidad multilingue (idiomas concretos no detallados).
- Cuantizaciones MLX de 4, 6 y 8 bits para ejecucion en hardware Apple.

## Casos de uso

- Extraccion de informacion de documentos tecnicos: el modelo procesa diagramas y documentos como entrada de imagen junto a consultas de texto, util en pipelines de digitalizacion y analisis documental donde se necesita contexto largo para adjuntar multiples paginas.
- Analisis de video para resumenes y preguntas: permite responder preguntas sobre contenido de video combinando entrada visual y texto, adecuado para revision de material grabado en entornos controlados.
- Asistentes de programacion con vision: generacion de codigo a partir de capturas de interfaces, diagramas de arquitectura o fragmentos de video de una aplicacion, integrable en herramientas de desarrollo locales en macOS.
- Agentes con herramientas en contexto largo: con 262.144 tokens nativos y planificacion multi-paso, puede mantener el estado de una tarea larga y llamar a funciones externas, apropiado para prototipos de agentes en investigacion.
- Experimentacion en investigacion sobre abliteration y seguridad: el derivado permite estudiar como la modificacion del comportamiento de rechazo afecta a utilidad, tasas de rechazo y calidad de salida frente al upstream.
- Inferencia local en Apple Silicon con contexto extenso: las cuantizaciones MLX de 4 a 8 bits y la decodificacion especulativa MTP permiten ejecutar un modelo de 27B en equipos con memoria unificada, para pruebas y desarrollos sin GPU dedicada.
- Evaluacion comparativa de cuantizaciones: los tres niveles (4/6/8 bits) permiten medir el compromiso entre calidad, memoria y velocidad en un mismo modelo antes de fijar una configuracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: no disponible de forma oficial; el repositorio completo ocupa 69,4 GB e incluye las tres cuantizaciones, por lo que debe descargarse solo la carpeta de la version deseada.
- Orientado a Apple Silicon con runtime MLX (mlx-vlm); no es un formato GGUF ni safetensors estandar para vLLM o TGI.
- Cabe en equipos Apple con memoria unificada suficiente para la cuantizacion elegida; el detalle por version remite a las guias del repositorio, no incluido en la informacion disponible.
- GPU NVIDIA no aplicables directamente al formato MLX; requeririan conversion previa a otro runtime.
- Opciones de despliegue: MLX / mlx-vlm; vLLM, llama.cpp, Ollama y TGI no estan indicados en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Se menciona el uso de MTP y decodificacion especulativa como mecanismo de aceleracion, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-MTP-MLX (este) | 27B denso | 262.144 nativos / 1M con YaRN | Si (texto, imagen, video) | Apache-2.0 | safetensors MLX (4/6/8 bits) | Derivado no oficial con abliteration y MTP; sin benchmarks publicados |
| Qwen/Qwen3.8-27B (upstream) | 27B denso | 262.144 nativos / 1M con YaRN | Si (texto, imagen, video) | Apache-2.0 | safetensors (upstream) | Modelo oficial con salvaguardas; sin datos de benchmarks en la informacion disponible |
| Otros derivados de 27B open source | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de informacion de modelos comparables en la fuente |

## Limitaciones y advertencias

- La abliteration reduce significativamente el filtrado de seguridad: el propio autor advierte de que puede generar contenido sensible, controvertido o inapropiado.
- No es adecuado para audiencias generales, menores ni aplicaciones con requisitos altos de seguridad.
- Sin garantias de seguridad por defecto; el autor declina responsabilidad sobre las consecuencias de su uso.
- Recomendado por el autor para investigacion, pruebas y entornos controlados, evitando produccion o aplicaciones comerciales de cara al publico.
- Se recomienda monitorizacion en tiempo real y revision manual de las salidas.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas que cuantifiquen estos riesgos.
- Las especificaciones de contexto y entradas son las del modelo upstream; el contexto util depende de los archivos elegidos, el runtime y la memoria disponible.
- Los pesos estan en formato MLX, lo que limita el despliegue a entornos Apple salvo conversion adicional.
- Licencia Apache-2.0 con obligaciones de atribucion y cumplimiento de los terminos del upstream; la modificacion de comportamiento no exime de responsabilidad legal.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario no acreditados.

## Enlaces

- Repositorio principal (archivo de la coleccion): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX
- Version 4 bits: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-4bit
- Version 6 bits: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-6bit
- Version 8 bits: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuracion oficial del base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Licencia upstream: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Documentacion tecnica (ingles): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive/blob/main/docs/technical-en.md
- Documentacion tecnica (chino simplificado): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive/blob/main/docs/technical-zh-CN.md
- Guia de uso (ingles): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive/blob/main/docs/en.md
