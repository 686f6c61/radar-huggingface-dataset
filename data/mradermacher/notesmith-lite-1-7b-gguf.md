# mradermacher/Notesmith-Lite-1.7B-GGUF

## Resumen

Notesmith-Lite-1.7B-GGUF es la distribucion en formato GGUF, cuantizada por mradermacher, del modelo base JayKayDude/Notesmith-Lite-1.7B. Se trata de un modelo especializado en resumen de notas, actas de reunion y transcripciones, disenado para ejecucion en dispositivo (on-device). El pipeline declarado en el Hub es summarization y los tags del autor lo vinculan a la familia "lfm3", lo que sugiere una base derivada de los modelos LFM (Liquid AI), aunque la model card disponible no detalla la arquitectura interna del modelo original.

El modelo cuenta con 1.728.801.600 parametros (aproximadamente 1,7B) en pesos completos, esta etiquetado para ingles y espanol, y se ofrece en doce variantes de cuantizacion GGUF que van desde 0,9 GB (Q2_K) hasta 3,6 GB (f16). Esto lo hace apto para portatiles, CPUs sin GPU y GPUs de consumo con pocos recursos de VRAM.

Su relevancia actual radica en la combinacion de una tarea acotada (generacion de notas y resumenes de reuniones), un tamano minimo y cuantizaciones ligeras que permiten despliegue local sin infraestructura de servidor. La licencia lfm1.0 (declarada como "other" en el Hub) introduce condiciones de uso que deben revisarse antes de integrarlo en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de la familia LFM ("lfm3" segun los tags del autor); detalles internos no disponibles |
| Parametros totales | 1.728.801.600 (aprox. 1,7B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 y f16 (16 bpw); versiones i-matrix en el repo Notesmith-Lite-1.7B-i1-GGUF |
| Idiomas soportados | Ingles (en) y espanol (es) |
| Licencia | lfm1.0 (en el Hub aparece como "other") |
| Formato de pesos | GGUF (conversion desde safetensors/transformers) |

## Arquitectura y entrenamiento

La informacion disponible no describe en detalle la arquitectura interna del modelo base. El tag "lfm3" y el pipeline de summarization indican que se trata de un modelo de lenguaje autoregresivo orientado a resumen de reuniones y transcripciones, con soporte conversacional. El modelo se distribuye en GGUF, cuantizado por mradermacher a partir de los pesos originales de JayKayDude/Notesmith-Lite-1.7B mediante un flujo de conversion tipo "hf" y cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, segun los metadatos comentados en la model card).

No se encontraron datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, arquitecturas hibridas, etc.). Tampoco se detalla si los pesos originales estan en safetensors; el repo de cuantizacion contiene unicamente el formato GGUF.

## Capacidades

- Generacion de resumenes y notas a partir de transcripciones o texto extenso (pipeline summarization).
- Creacion de notas de reunion estructuradas (tags "meeting-notes" y "transcripts").
- Uso conversacional en tareas de resumen y reformulacion.
- Soporte multilingue limitado a ingles y espanol.
- Ejecucion on-device en entornos con recursos limitados.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- No se indica soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Resumen de reuniones automatico en portatil: el modelo convierte transcripciones de llamadas o reuniones en notas estructuradas, ejecutandose en local con cuantizaciones Q4_K_S (1,2 GB) en CPU o GPU integrada, sin enviar datos confidenciales a terceros.
- Transcripcion y acta de entrevistas: en flujos de investigacion o seleccion de personal, el modelo resume las transcripciones en ingles o espanol, reduciendo el tiempo manual de redaccion de actas.
- Notas de clase o apuntes academicos: a partir de apuntes desordenados o audio transcrito, el modelo produce resumenes organizados para estudiantes que trabajan en equipos modestos.
- Integracion en aplicaciones de captura de notas (apps de escritorio o movil): al ocupar 0,9-1,2 GB segun la cuantizacion, puede empaquetarse en aplicaciones locales que ofrezcan resumen offline de textos y actas.
- Preprocesado de documentacion interna: en un pipeline que recibe correos, chats o transcripciones de soporte, el modelo genera un resumen previo que alimenta una base de conocimiento o un buscador interno.
- Privacidad en sectores regulados: organizaciones que no pueden enviar contenido a APIs externas pueden desplegar el GGUF en local (llama.cpp/Ollama) para resumir las notas de sus reuniones internas con datos sensibles.
- Generacion de resumenes bilingues: al soportar ingles y espanol, permite resumir contenido en cualquiera de los dos idiomas en un mismo flujo de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9-1,1 GB en Q2_K/Q3_K, 1,2-1,4 GB en Q4_K_S/Q4_K_M/Q5, 1,5 GB en Q6_K, 1,9 GB en Q8_0 y 3,6 GB en f16, sin contar la memoria adicional para la ventana de contexto (longitud de contexto no disponible).
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM es suficiente; tambien puede ejecutarse en CPU. GPUs de mayor gama (A100, H100, RTX 4090) no aportan ventajas relevantes dado el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer actual (por ejemplo GTX 1650, RTX 3050, RTX 4060 o integradas con memoria compartida) con cuantizaciones Q4_K_S o Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el tag "endpoints_compatible" sugiere compatibilidad con endpoints de inferencia tipo OpenAI, aunque no se aporta configuracion concreta.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Notesmith-Lite-1.7B-GGUF | 1,7B | No disponible | en, es | lfm1.0 | GGUF | Especializado en notas y resumen; 12 cuantizaciones |
| JayKayDude/Notesmith-Lite-1.7B | 1,7B | No disponible | en, es | lfm1.0 | No disponible | Modelo base sin cuantizar |
| mradermacher/Notesmith-Lite-1.7B-i1-GGUF | 1,7B | No disponible | en, es | lfm1.0 | GGUF (i-matrix) | Variante con cuantizaciones ponderadas/imatrix del mismo modelo |

No se dispone de datos de rendimiento ni de otros modelos de la misma categoria en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos en la informacion disponible; al entrenarse presumiblemente con datos en ingles y espanol, puede presentar sesgos linguisticos y culturales propios de esos corpus.
- Riesgo de alucinacion: como todo modelo generativo de ~1,7B, puede inventar contenido en resumenes y notas, especialmente con transcripciones ruidosas o largas; conviene revisar las salidas en usos criticos.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y solo se declaran ingles y espanol; no hay garantia de buen rendimiento en otros idiomas.
- Restricciones de licencia: la licencia es lfm1.0 (etiquetada como "other" en el Hub), lo que implica condiciones especificas que deben revisarse antes de uso comercial o redistribucion.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; la model card recomienda Q4_K_S o Q4_K_M como equilibrio "fast, recommended". No hay benchmarks publicados que validen la calidad del resumen tras la cuantizacion.
- Al ser una cuantizacion de terceros (mradermacher), la responsabilidad sobre el modelo base recae en JayKayDude/Notesmith-Lite-1.7B.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Notesmith-Lite-1.7B-GGUF
- Modelo base: https://huggingface.co/JayKayDude/Notesmith-Lite-1.7B
- Cuantizaciones i-matrix: https://huggingface.co/mradermacher/Notesmith-Lite-1.7B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Notesmith-Lite-1.7B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
