# mradermacher/Scrivener-Base-V3-LLaMA-70B-GGUF

## Resumen

Scrivener-Base-V3-LLaMA-70B-GGUF es la version cuantizada en formato GGUF del modelo Scrivener-Base-V3-LLaMA-70B, publicado por el usuario TareksGraveyard y convertido a GGUF por mradermacher, un conocido creador de cuantizaciones para la comunidad de inferencia local. Se trata de un modelo de lenguaje de gran tamano con 70.554 millones de parametros, derivado de la arquitectura LLaMA y construido mediante tecnicas de fusion de modelos (mergekit), lo que sugiere que combina pesos de varios modelos base para obtener capacidades agregadas.

El modelo esta disenado para generacion de texto conversacional en ingles y se distribuye exclusivamente en formato GGUF, lo que lo hace directamente utilizable con llama.cpp, Ollama y otros motores de inferencia local compatibles con este formato. La cuantizacion abarca desde Q2_K (26,5 GB) hasta Q8_0 (75,1 GB), ofreciendo un rango amplio de opciones segun el hardware disponible.

Su relevancia radica en que permite ejecutar un modelo de 70B parametros en hardware de consumo mediante cuantizaciones agresivas, aunque su naturaleza de modelo fusionado sin model card detallada implica un riesgo significativo para uso en produccion. No se dispone de informacion sobre licencia, datos de entrenamiento ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo LLaMA (derivada de mergekit) |
| Parametros totales | 70.554.280.000 (70,55B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (tambien disponible el modelo base en safetensors) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de tipo LLaMA con 70.554 millones de parametros. El modelo ha sido construido mediante mergekit, una herramienta de fusion de modelos que combina los pesos de dos o mas modelos base para producir un modelo derivado. No se dispone de informacion sobre la receta de fusion concreta (metodo de merge, pesos, capas afectadas), los datos de entrenamiento originales, el numero de tokens utilizados ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Al tratarse de un modelo etiquetado como "Base", es probable que no haya recibido un ajuste fino instruccional extenso, aunque la etiqueta "conversational" en los tags de Hugging Face sugiere cierta capacidad de dialogo. La cuantizacion GGUF ha sido realizada por mradermacher con la version 2 del proceso de cuantizacion y cuantizacion de tensores de salida activada. Existe una version alternativa con cuantizaciones ponderadas/imatrix en el repositorio mradermacher/Scrivener-Base-V3-LLaMA-70B-i1-GGUF, que suele ofrecer mejor calidad por tamano que las cuantizaciones estaticas.

## Capacidades

- Generacion de texto en ingles con capacidad conversacional multi-turno.
- Razonamiento general y respuesta a instrucciones, aunque al ser un modelo "Base" el grado de alineacion instruccional no esta documentado.
- Generacion de codigo y matematicas: capacidad esperable por el tamano del modelo, pero no verificada con benchmarks.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de gran VRAM: la cuantizacion Q4_K_M (42,6 GB) permite ejecutar el modelo en una unica GPU de 48 GB o en configuraciones multi-GPU consumer, adecuado para experimentacion sin dependencia de la nube.
- Prototipado de aplicaciones conversacionales en ingles: el modelo puede gestionar dialogos multi-turno, aunque la falta de documentacion sobre contexto maximo limita la planificacion de conversaciones largas.
- Generacion de texto creativo y redaccion asistida: un modelo de 70B ofrece coherencia y riqueza lexica superiores a modelos mas pequenos, util para borradores y lluvia de ideas en ingles.
- Investigacion sobre fusion de modelos: util para estudiar el comportamiento de modelos derivados de mergekit y comparar su calidad frente a los modelos originales.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 variantes de cuantizacion, lo que permite medir el impacto de la cuantizacion en la perplejidad y calidad de salida para un mismo modelo base.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente con llama.cpp u Ollama, los datos no salen del hardware del usuario, adecuado para prototipos con datos sensibles.
- Fine-tuning posterior sobre el modelo base en safetensors: el modelo original (no GGUF) puede servir como punto de partida para ajuste fino con LoRA/QLoRA, aunque la licencia no documentada es un riesgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (incluyendo overhead de contexto):
  - Q2_K (26,5 GB): ~28-30 GB de VRAM.
  - Q4_K_M (42,6 GB): ~44-46 GB de VRAM.
  - Q5_K_M (50,1 GB): ~52-54 GB de VRAM.
  - Q6_K (58,0 GB): ~60-62 GB de VRAM.
  - Q8_0 (75,1 GB): ~77-80 GB de VRAM.
- GPU recomendadas: A100 80 GB para Q8_0 o Q6_K en una sola tarjeta; H100 80 GB para mayor throughput; 2x RTX 4090 (24 GB cada una) para Q4_K_M o Q5_K_M; 4x RTX 3090/4090 para cuantizaciones altas.
- Cabe en GPU consumer: Q2_K y Q3_K_S pueden caber en una RTX 4090 (24 GB) solo parcialmente con offloading a RAM; en la practica se requiere offloading parcial o cuantizaciones muy agresivas con CPU. Para ejecucion completamente en GPU consumer se necesitan al menos 2 tarjetas de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui (oobabooga), koboldcpp. No es compatible directamente con vLLM ni TGI en formato GGUF sin conversion.
- Latencia y throughput estimados: no disponibles. Dependen fuertemente del hardware y de la cuantizacion; en configuraciones multi-GPU consumer con Q4_K_M se puede esperar un throughput moderado, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Scrivener-Base-V3-LLaMA-70B-GGUF | 70,55B | no disponible | no disponible | GGUF | Modelo fusionado via mergekit, solo ingles |
| Llama 3.1 70B Instruct | 70,6B | 128K | Llama 3.1 Community License | safetensors, GGUF | Modelo oficial de Meta, ampliamente benchmarkeado |
| Qwen 2.5 72B | 72,7B | 128K | Apache 2.0 (segun variante) | safetensors, GGUF | Multilingue, buenos resultados en codigo y matematicas |
| Mistral Large 2 | 123B | 128K | Mistral Research License | safetensors | Mayor tamano, requiere mas hardware |

La comparativa se basa en caracteristicas generales; no hay datos de rendimiento del modelo Scrivener que permitan una comparacion cuantitativa. La principal desventaja frente a alternativas es la ausencia de licencia documentada, benchmarks y model card detallada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede determinar si el uso comercial esta permitido; esto supone un riesgo legal para produccion.
- Modelo "Base" fusionado: no hay garantia de alineacion instruccional ni de calidad conversacional consistente.
- Solo ingles: no soporta otros idiomas de forma fiable.
- Sin benchmarks publicados: imposible evaluar su calidad frente a alternativas sin pruebas propias.
- Riesgo de alucinacion: inherente a los modelos de lenguaje, agravado por la falta de documentacion sobre alineacion.
- Longitud de contexto desconocida: no se puede planificar el uso con documentos largos o conversaciones extensas.
- Sesgos: no documentados; al derivar de modelos base desconocidos, puede heredar sesgos de sus componentes.
- Repositorio con muy pocas descargas (108) y cero likes: baja validacion por parte de la comunidad.
- Modelo fusionado sin receta publica: dificil de auditar y reproducir.
- Las cuantizaciones Q2_K y Q3_K_S degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso practico.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Scrivener-Base-V3-LLaMA-70B-GGUF
- Modelo base: https://huggingface.co/TareksGraveyard/Scrivener-Base-V3-LLaMA-70B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Scrivener-Base-V3-LLaMA-70B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Scrivener-Base-V3-LLaMA-70B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
