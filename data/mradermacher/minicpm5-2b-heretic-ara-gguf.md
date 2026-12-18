# mradermacher/MiniCPM5-2B-heretic-ara-GGUF

## Resumen

MiniCPM5-2B-heretic-ara-GGUF es la version cuantizada en formato GGUF de MiniCPM5-2B-heretic-ara, un modelo de lenguaje de 2.516.756.480 parametros (aproximadamente 2,5 mil millones) derivado de la familia MiniCPM5 de OpenBMB y modificado mediante tecnicas de "abliteration" o "decensoring" (etiquetas heretic, uncensored, abliterated) para eliminar las capas de rechazo del modelo original. La cuantizacion la firma mradermacher, un conocido autor de cuantizaciones GGUF para llama.cpp.

El modelo esta disenado para generacion de texto en ingles y chino, con soporte declarado de contexto largo, tool calling y despliegue en dispositivo (on-device / edge-ai). Su relevancia practica radica en que ofrece un modelo de 2,5B parametros en cuantizaciones que van desde 1,1 GB (Q2_K) hasta 5,1 GB (f16), lo que permite ejecutarlo en hardware muy modesto, incluidas GPU de consumo o incluso CPU.

La ficha se centra en la version GGUF distribuida por mradermacher, que hereda las caracteristicas del modelo base fesfes1/MiniCPM5-2B-heretic-ara y de la familia MiniCPM5. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia MiniCPM5, tag "llama"; detalles no especificados en la informacion) |
| Parametros totales | 2.516.756.480 (~2,5B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (tag "long-context", sin cifra concreta) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (ademas de quants i1/imatrix en repo separado) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de cuantizacion); modelo base en formato transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (transformer, MoE, hybrid, etc.); los tags incluyen "minicpm", "minicpm5" y "llama", y la libreria declarada es transformers. El modelo base es fesfes1/MiniCPM5-2B-heretic-ara, derivado de la familia MiniCPM5 de OpenBMB, y sobre el se han aplicado tecnicas de abliteration/decensoring (tags "heretic", "uncensored", "decensored", "abliterated") que eliminan o reducen las capas de rechazo del modelo original.

Los datasets listados en la model card del modelo base incluyen openbmb/Ultra-FineWeb, openbmb/UltraX-Preview, openbmb/Ultra-FineWeb-L3, openbmb/UltraData-Math, openbmb/UltraData-Code, openbmb/UltraData-SFT-2605, openbmb/UltraData-SFT-Agent-2609 y openbmb/UltraData-RL-2609. Esto sugiere un entrenamiento en fases: preentrenamiento web (Ultra-FineWeb), datos de matematicas y codigo (UltraData-Math, UltraData-Code), y fases de SFT y RL (UltraData-SFT y UltraData-RL), incluyendo un conjunto especifico de agentes (UltraData-SFT-Agent). No se especifican el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se uso RLHF o DPO, aunque la presencia de UltraData-RL-2609 apunta a una fase de aprendizaje por refuerzo.

La cuantizacion GGUF la realiza mradermacher, y se ofrece tambien un repositorio de cuantizaciones ponderadas/imatrix (i1-GGUF) para mayor calidad en cuantizaciones bajas.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag "conversational").
- Soporte declarado de tool calling / function calling (tag "tool-calling").
- Soporte declarado de contexto largo (tag "long-context"), aunque sin cifra concreta.
- Orientado a despliegue on-device y edge-ai (tags "on-device", "edge-ai").
- Capacidades multilingues limitadas a ingles y chino (en, zh).
- Modelo "decensored"/"abliterated": sin las capas de rechazo del modelo original, lo que permite generar contenido que el modelo base rechazaria.
- No se declara soporte de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistente conversacional local en dispositivo: con cuantizaciones Q4_K_M (1,7 GB) o Q5_K_M (1,9 GB) el modelo cabe en portatiles modestos, moviles de gama alta o mini-PC, permitiendo un chatbot privado sin conexion a la nube.
- Generacion de codigo asistida en IDE local: el soporte de tool calling y el entrenamiento con UltraData-Code lo hacen adecuado para autocompletado y generacion de funciones en entornos de desarrollo con recursos limitados.
- Automatizacion de agentes ligeros: el tag "tool-calling" y el entrenamiento con UltraData-SFT-Agent permiten construir agentes que invocan funciones o APIs en flujos multi-paso, siempre que el contexto lo permita.
- Procesamiento de documentos largos en ingles o chino: el tag "long-context" sugiere uso en resumen y extraccion de informacion sobre textos extensos, aunque la ventana concreta no esta documentada.
- Experimentacion en investigacion sobre seguridad y alineacion: al ser un modelo abliterated, es util para estudiar el efecto de eliminar capas de rechazo y comparar comportamiento frente al modelo original.
- Prototipado rapido con llama.cpp/Ollama: el formato GGUF y el amplio rango de cuantizaciones permiten integrar el modelo en pipelines existentes de inferencia local sin infraestructura GPU dedicada.
- Aplicaciones de generacion creativa sin filtros: el caracter decensored lo hace adecuado para escritura creativa o generacion de contenido que modelos alineados rechazan, con las advertencias legales y eticas correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (solo pesos, sin contar overhead de contexto): Q2_K ~1,1 GB; Q3_K_S ~1,3 GB; Q4_K_M ~1,7 GB; Q5_K_M ~1,9 GB; Q6_K ~2,2 GB; Q8_0 ~2,8 GB; f16 ~5,1 GB.
- Cabe en GPU de consumo: cualquier GPU con 4 GB o mas de VRAM puede ejecutar cuantizaciones Q4/Q5; una RTX 3060 (12 GB), RTX 4060 (8 GB) o RTX 4090 (24 GB) lo ejecutan con holgura incluso en f16.
- Tambien es viable en CPU (con llama.cpp) y en dispositivos edge, dado el tamano reducido de las cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base (no GGUF) usa transformers. No se menciona vLLM ni TGI en la informacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-2B-heretic-ara-GGUF (este) | ~2,5B | no disponible (tag long-context) | Apache 2.0 | GGUF | Version abliterated/decensored, cuantizada por mradermacher |
| MiniCPM5-2B-heretic-ara (base) | ~2,5B | no disponible | Apache 2.0 | transformers | Modelo base sin cuantizar del que deriva este repo |
| Modelos MiniCPM5 originales de OpenBMB | no disponible | no disponible | no disponible | no disponible | Familia original alineada; no se dispone de datos concretos en la informacion |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa numerica con alternativas concretas (rendimiento, contexto exacto, etc.).

## Limitaciones y advertencias

- Modelo abliterated/decensored: al eliminar las capas de rechazo, puede generar contenido danino, ofensivo o ilegal; requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion propio de un modelo de 2,5B parametros; no es adecuado para tareas que exijan alta fiabilidad factual sin verificacion.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- La longitud de contexto concreta no esta disponible, por lo que no se debe asumir una ventana larga sin probarla.
- La modificacion heretic puede degradar capacidades del modelo original (razonamiento, instruction following); no hay benchmarks que lo cuantifiquen.
- Aunque la licencia declarada es Apache 2.0, el uso comercial del modelo abliterated conlleva responsabilidad sobre el contenido generado; conviene revisar las condiciones del modelo base y de la familia MiniCPM5.
- El repo GGUF ocupa 22,8 GB en total por incluir todas las cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MiniCPM5-2B-heretic-ara-GGUF
- Modelo base: https://huggingface.co/fesfes1/MiniCPM5-2B-heretic-ara
- Cuantizaciones i1/imatrix: https://huggingface.co/mradermacher/MiniCPM5-2B-heretic-ara-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#MiniCPM5-2B-heretic-ara-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
