# aimlapi/Ling-3.3-flash-Uncensored-Abliterated-GGUF

## Resumen

Ling-3.3-flash-Uncensored-Abliterated-GGUF es una cuantización GGUF del modelo inclusionAI/Ling-3.3-flash, publicada por aimlapi con las negativas de seguridad eliminadas mediante técnicas de *abliteration*. El modelo base, desarrollado por inclusionAI, es un transformer MoE de 560.000 millones de parámetros totales y 25.000 millones activos por token, con una ventana de contexto de 1 millón de tokens y entrada multimodal de texto, imagen y vídeo.

El repositorio existe todavía como un anuncio: los pesos aún no están disponibles y solo se han anticipado los formatos previstos (IQ2_XXS, de aproximadamente 175 GB, e IQ2_M, de aproximadamente 218 GB), calculados a partir de builds de Ling-3.1-flash. La relevancia del proyecto radica en ofrecer una variante sin rechazos de un modelo de escala fronteriza para entornos donde se requiere control total sobre las respuestas, siempre que el usuario asuma las implicaciones éticas y legales de ello.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según modelo base inclusionAI/Ling-3.3-flash) |
| Parametros totales | 560B |
| Parametros activos | 25B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | GGUF: IQ2_XXS (~175 GB), IQ2_M (~218 GB); capacidades de imagen y vídeo no confirmadas en GGUF |
| Idiomas soportados | en, zh |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | GGUF |
| Capacidades de entrada | Texto, imagen y vídeo (modelo base; multimodalidad no confirmada en GGUF) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura del Ling-3.3-flash original de inclusionAI: un transformer de mezcla de expertos con 560.000 millones de parámetros totales y 25.000 millones activos por token, junto con una ventana de contexto de 1 millón de tokens y entrada multimodal de texto, imagen y vídeo. La model card no detalla la composición del dataset, de cuántos tokens se dispuso el entrenamiento ni si hubo etapas de RLHF o DPO.

La modificación aplicada por aimlapi consiste en *abliteration*, una técnica que edita los pesos para suprimir la dirección de rechazo aprendida, de modo que el modelo tiende a responder en lugar de negarse. La model card advierte que algunos rechazos pueden persistir. La cuantización a 2 bits implicará una pérdida adicional de calidad respecto a los pesos originales.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Razonamiento multi-paso y capacidades de agente (evidenciado por la puntuación del modelo base en AutomationBench-AA).
- Terminal y tareas técnicas (Terminal-Bench-Science y HLE Diamond en el modelo base).
- Entrada multimodal: texto, imagen y vídeo (característica del modelo base; su disponibilidad en GGUF no está confirmada).
- Respuestas sin negativas de seguridad gracias al proceso de abliteration (con posibles rechazos residuales).
- Contexto de 1M tokens para tareas de larga duración.

## Casos de uso

- **Análisis forense de seguridad y fuzzing**: usar la variante sin rechazos para generar entradas maliciosas o explicar vulnerabilidades sin filtros previos, en un entorno aislado y con autorización expresa.
- **Investigación sobre alineamiento y refusal behavior**: comparar las respuestas del modelo original frente a la variante abliterated para medir cómo se distribuye la dirección de rechazo en los pesos.
- **Procesamiento de documentos técnicos de gran extensión**: aprovechar la ventana de 1M tokens para analizar bases de código, expedientes o libros completos en inglés o chino.
- **Generación de contenido creativo sin filtros editoriales**: ficción, guiones o diálogos para editoriales o estudios que requieran libertades estilísticas sin intervención automática.
- **Automatización de tareas de terminal y scripting**: usar las habilidades de agentes y terminal del modelo base en pipelines internos controlados.
- **Evaluación de multimodalidad en LLMs locales**: si se confirma la entrada de imagen y vídeo en GGUF, servir como banco de pruebas para modelos multimodales en hardware propio.

## Benchmarks y rendimiento

Solo se dispone de resultados del modelo base Ling-3.3-flash publicados por inclusionAI; aimlapi no ha vuelto a ejecutar las pruebas y advierte de que las cuantizaciones a 2 bits darán resultados distintos.

| Benchmark | Ling-3.2-flash | Ling-3.3-flash (base) |
|---|---:|---:|
| Artificial Analysis Intelligence Index v5.1.1 | 30 | 41 |
| Terminal-Bench-Science 0.1 | 19,1 % | 39,0 % |
| HLE Diamond | 18,5 | 37,1 |
| AutomationBench-AA | 64,4 | 78,7 |
| AA-Omniscience (tasa de alucinación, menor mejor) | 34,7 % | 20,8 % |

## Requisitos de hardware

- **VRAM y memoria**: los tamaños previstos (175 GB para IQ2_XXS y 218 GB para IQ2_M) implican combinar RAM del sistema y VRAM de GPU.
- **Configuración de referencia**: el autor de una build GGUF de 183 GB del modelo original lo ejecuta con una RTX 5090 y 256 GB de RAM del sistema, según indica la model card.
- **GPU recomendadas**: no hay datos específicos; por tamaño de pesos, se necesitan sistemas multi-GPU o un modelo de trabajo con offloading masivo a RAM.
- **Consumer GPU**: cabe en equipos con al menos ~256 GB de RAM y una GPU con 32 GB (RTX 5090) mediante offloading agresivo, con rendimiento reducido.
- **Opciones de despliegue**: llama.cpp (requiere el fork Xylolabs branch `ling-3.3`); llama.cpp oficial no soporta aún Ling-3.3-flash; vLLM, TGI y Ollama no están indicados.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ling-3.3-flash-Uncensored-Abliterated-GGUF (este) | 560B (25B activos) | 1M | MIT | Solo anunciado; pesos pendientes | Variante sin rechazos |
| inclusionAI/Ling-3.3-flash | 560B (25B activos) | 1M | MIT | Pesos originales disponibles | Modelo base con refusals |
| midagedev/Ling-3.3-flash-GGUF | 560B (25B activos) | 1M | MIT | Build de 183 GB disponible | Sin abliteration |
| Ling-3.2-flash | — | no disponible | MIT | Disponible | Índice AA 30 frente a 41 |

No hay más alternativas comparables en la información disponible para cuantizaciones sin rechazos de esta escala.

## Limitaciones y advertencias

- La supresión de rechazos puede producir contenido inapropiado, peligroso o ilegal; su uso debe evaluarse frente a las leyes aplicables y a las políticas del proyecto.
- Algunas negativas pueden permanecer tras la abliteration, según advierte la model card.
- La cuantización a 2 bits reducirá la calidad del razonamiento frente al modelo base; los benchmarks mostrados corresponden al original en precisión completa.
- La multimodalidad (imagen y vídeo) no está confirmada en GGUF.
- llama.cpp oficial no soporta el modelo; depende de un fork comunitario no oficial.
- Idiomas limitados a inglés y chino; no se documenta castellano ni multilingüismo amplio.
- Riesgo de alucinación del modelo base del 20,8 % según AA-Omniscience; puede variar con la cuantización.
- Sesgos: no hay documentación sobre sesgos del modelo base ni del proceso de abliteration.
- El repositorio aún no contiene pesos; las cifras de tamaño son estimaciones.

## Enlaces

- Repositorio HF: https://huggingface.co/aimlapi/Ling-3.3-flash-Uncensored-Abliterated-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Build GGUF original referenciada: https://huggingface.co/midagedev/Ling-3.3-flash-GGUF
- Fork de llama.cpp con soporte Ling-3.3: https://github.com/XylolabsInc/llama.cpp/tree/ling-3.3
- API Uncensored de aimlapi: https://aimlapi.com/uncensored-ai
- Discord: https://discord.gg/pnv9K7D3Dg
