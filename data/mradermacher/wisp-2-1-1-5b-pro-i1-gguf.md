# mradermacher/Wisp-2.1-1.5B-Pro-i1-GGUF

## Resumen

Wisp-2.1-1.5B-Pro-i1-GGUF es la cuantizacion en formato GGUF, generada por mradermacher, del modelo Wisp-2.1-1.5B-Pro de philipjohnbasile. Se trata de un modelo de lenguaje de 1.543.714.304 parametros (aproximadamente 1,5 mil millones) construido sobre la arquitectura Qwen2 y especializado en completado de codigo y autocompletado mediante relleno en el medio (fill-in-the-middle, FIM). La model card lo etiqueta como un modelo de destilacion con soporte para decodificacion especulativa Eagle3 y orientado a entornos Apple Silicon, ademas de formar parte de la denominada familia Wisp.

El interes practico de esta publicacion reside en que ofrece el modelo original en un espectro amplio de cuantizaciones (desde IQ1_S de 0,5 GB hasta Q6_K de 1,4 GB), lo que permite ejecutarlo en hardware muy modesto, incluidas GPU de consumo y equipos con memoria unificada. Al estar bajo licencia Apache 2.0, es apto para integracion en herramientas de desarrollo y pipelines comerciales sin las restricciones de licencias copyleft.

La relevancia actual del modelo radica en su enfoque especifico: no compite como asistente conversacional generalista, sino como motor de autocompletado de codigo de baja latencia y bajo coste computacional, un nicho donde el tamano reducido y las cuantizaciones agresivas son una ventaja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (segun etiquetas de la model card) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-Q2_K, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (cuantizaciones ponderadas con imatrix) |
| Idiomas soportados | codigo (segun campo language de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (el modelo base original esta en safetensors/transformers) |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como basado en Qwen2, lo que implica una arquitectura transformer decoder-only con atencion por grupos (GQA) y normalizacion RMSNorm, si bien la ficha del cuantizador no detalla la configuracion exacta de capas, cabezas de atencion ni dimension oculta. El modelo base philipjohnbasile/Wisp-2.1-1.5B-Pro incorpora, segun las etiquetas, un proceso de destilacion y soporte para Eagle3, un esquema de decodificacion especulativa que acelera la generacion mediante un modelo borrador ligero.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. Las etiquetas indican especializacion en FIM (fill-in-the-middle) y autocompletado, lo que sugiere un entrenamiento orientado a tareas de completado de codigo mas que a conversacion general. La cuantizacion i1 emplea un fichero imatrix (incluido en el repositorio) para ponderar la importancia de los tensores durante la cuantizacion, lo que mejora la calidad respecto a cuantizaciones estaticas del mismo tamano.

## Capacidades

- Completado de codigo y autocompletado en linea, con soporte explicito de relleno en el medio (FIM).
- Generacion de codigo a partir de contexto parcial, adecuada para integracion en editores e IDE.
- Capacidad conversacional basica, segun la etiqueta "conversational" del repositorio.
- Compatibilidad con endpoints (etiqueta endpoints_compatible), lo que facilita su despliegue en infraestructuras de inferencia estandar.
- Ejecucion optimizada en Apple Silicon, segun etiquetas del modelo.
- Soporte de decodificacion especulativa Eagle3 en el modelo base (no confirmado en el formato GGUF).
- Capacidades multilingues: no disponibles; el campo de idioma declara unicamente "code".
- Tool calling, function calling, agentes y multi-step reasoning: no disponible en la informacion proporcionada.

## Casos de uso

- Autocompletado en editores de codigo: el modelo esta entrenado para FIM, por lo que puede insertarse en extensiones de VS Code, Neovim o JetBrains para sugerir lineas y bloques mientras el desarrollador escribe, con latencia baja gracias a su tamano reducido.
- Asistente de completado en terminales y shells: integrado mediante llama.cpp u Ollama, puede sugerir comandos y fragmentos de script en entornos de linea de comandos, donde el coste de ejecucion local es minimo.
- Generacion de tests unitarios a partir de firmas de funciones: dado un contexto de codigo, el modelo puede completar el cuerpo de pruebas en pipelines de CI, reduciendo trabajo repetitivo.
- Relleno de plantillas y snippets en herramientas internas: en generadores de codigo corporativos, el modelo puede completar fragmentos parametrizados dentro de plantillas, aprovechando su entrenamiento en FIM.
- Prototipado rapido en equipos con hardware limitado: al caber en cuantizaciones de 0,5 a 1,4 GB, permite desplegar un asistente de codigo en portatiles sin GPU dedicada o en mini-PC con memoria unificada.
- Educacion y formacion en programacion: puede emplearse en plataformas de aprendizaje para ofrecer sugerencias de completado en ejercicios, con la ventaja de que su licencia Apache 2.0 permite uso comercial y modificacion.
- Inferencia en el borde (edge) y entornos Apple Silicon: las etiquetas del modelo indican optimizacion para Apple Silicon, lo que lo hace adecuado para aplicaciones de escritorio en macOS con Metal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB (IQ1_S) hasta 1,4 GB (Q6_K) para los pesos; anadir overhead de contexto y cache KV (tipicamente 0,5-1 GB adicionales segun longitud de contexto).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre para cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4090 y superiores ejecutan sin problema las cuantizaciones Q4-Q6.
- Cabe en GPU de consumo: si, practicamente en todas las GPU modernas, incluidas integradas con memoria compartida y en Apple Silicon con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; para el modelo base en safetensors, vLLM o TGI si se dispone del formato original.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, se espera throughput alto en GPU de consumo, pero no se aportan cifras verificables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Wisp-2.1-1.5B-Pro-i1-GGUF | 1,54 B | no disponible | Apache 2.0 | GGUF | Especializado en FIM y autocompletado de codigo |
| Qwen2.5-Coder-1.5B | 1,5 B | 32 K (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Modelo generalista de codigo de referencia de la familia Qwen2 |
| StarCoder2-3B | 3 B | 16 K (segun documentacion publica) | BigCode OpenRAIL-M | safetensors, GGUF | Mayor tamano, requiere mas VRAM |
| CodeGemma-2B | 2 B | 8 K (segun documentacion publica) | Gemma Terms | safetensors, GGUF | Restricciones de licencia mas estrictas |

Nota: los datos de contexto y licencia de los modelos comparativos provienen de sus fichas publicas; no se dispone de comparaciones de rendimiento verificadas entre ellos y Wisp en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en codigo; su rendimiento en lenguaje natural general o en tareas conversacionales complejas probablemente sea limitado.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad; se recomienda auditar antes de uso en produccion.
- Riesgo de alucinacion y de generar codigo sintacticamente valido pero incorrecto; es imprescindible validar las sugerencias con tests automatizados.
- La longitud de contexto no esta documentada, lo que impide planificar el uso en tareas que requieran ventanas largas.
- Las cuantizaciones IQ1 e IQ2 (0,5-0,7 GB) degradan notablemente la calidad; la propia model card las describe como "for the desperate" o "mostly desperate". Para uso real se recomienda Q4_K_M o superior.
- El repositorio ocupa 19,1 GB porque incluye todas las cuantizaciones; conviene descargar unicamente el fichero necesario.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento no estan documentados en esta ficha, por lo que conviene revisar la model card del modelo original.
- El soporte de Eagle3 y de decodificacion especulativa corresponde al modelo base; no esta confirmado que funcione con los ficheros GGUF.

## Enlaces

- Repositorio Hugging Face (cuantizaciones i1): https://huggingface.co/mradermacher/Wisp-2.1-1.5B-Pro-i1-GGUF
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Wisp-2.1-1.5B-Pro-GGUF
- Modelo base: https://huggingface.co/philipjohnbasile/Wisp-2.1-1.5B-Pro
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Wisp-2.1-1.5B-Pro-i1-GGUF
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- nethype GmbH: https://www.nethype.de/
