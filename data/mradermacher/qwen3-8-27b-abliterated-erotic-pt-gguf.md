# mradermacher/Qwen3.8-27B-abliterated-erotic-pt-GGUF

## Resumen

`Qwen3.8-27B-abliterated-erotic-pt-GGUF` es un repositorio de cuantizaciones GGUF generado por mradermacher a partir del modelo `feng-ai-1022/Qwen3.8-27B-abliterated-erotic-pt`. No se trata de un modelo entrenado desde cero, sino de una distribucion de pesos cuantizados destinada a facilitar la inferencia en hardware de consumo mediante llama.cpp y runtimes compatibles. El autor del modelo base no publica information detallada sobre el proceso de entrenamiento original en la informacion disponible.

El modelo base fue derivado de un modelo de la familia Qwen de aproximadamente 26,9 mil millones de parametros, sometido a tecnicas de abliteration (eliminacion de direcciones de rechazo en pesos) y posteriormente ajustado en el dominio erotico/NSFW. El repositorio incluye cuantizaciones desde Q2_K hasta Q8_0, ademas de archivos mmproj para modalidad multimodal, lo que sugiere que el modelo original acepta entradas de imagen.

Su relevancia es limitada y de nicho: la licencia es `other`, no hay resultados de benchmarks publicados, el repositorio no tiene descargas ni likes registrados en la fecha de consulta, y su uso esta restringido a fines no productivos y audiencias adultas (`not-for-all-audiences`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen); detalles de configuracion no disponibles |
| Parametros totales | 26.895.998.464 (aprox. 26,9B) |
| Parametros activos | no disponible (no se indica arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mas mmproj Q8_0 y f16 (existen versiones imatrix en el repo i1-GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | other |
| Formato de pesos | GGUF (repo cuantizado); safetensors en el modelo base, formato exacto no verificado |

## Arquitectura y entrenamiento

Los metadatos indican que el modelo base proviene de un entrenamiento full-parameter gestionado mediante llava-factory/LLaMA-Factory (`library_name: transformers`, tags `llama-factory`, `full`, `generated_from_trainer`), con un modelo preentrenado de la familia Qwen como punto de partida. Los tags del autor sugieren abliteration sobre un modelo Qwen preexistente y un ajuste adicional orientado a contenido erotico, aunque no se especifican datos, numero de tokens, composicion del dataset ni si hubo RLHF/DPO.

No se dispone de informacion sobre innovaciones tecnicas del modelo base (por ejemplo, tipos de atencion, decodificacion especulativa o modo de razonamiento). La existencia de archivos `mmproj` sugiere soporte de entrada visual en el modelo base, pero no se documenta capacidad de audio ni de otro tipo.

## Capacidades

- Generacion de texto conversacional en ingles orientada a tematica adulta/erotica.
- Ajuste para reducir rechazos tipicos mediante abliteration, lo que permite respuestas en dominios habitualmente bloqueados.
- Presunta capacidad multimodal (imagen) por la presencia de archivos `mmproj`, no documentada explicitamente en la model card.
- No consta soporte verificado de tool calling, uso de agentes, razonamiento multi-paso ni modo de pensamiento.
- No pretendido como modelo multilingue: el campo `language` solo declara `en`.
- Capacidades de codigo, matematicas y conocimientos generales heredadas del modelo Qwen base no documentadas.

## Casos de uso

- Generacion de contenido narrativo erotico de ficcion: el ajuste especifico del modelo permite redactar texto de caracter adulto sin rechazos de seguridad, util para proyectos creativos privados.
- Investigacion de red-teaming y evaluacion de safety filters: sirve como caso de estudio de como la abliteration altera el comportamiento de seguridad de un modelo Qwen.
- Clientes de chat locales NSFW: con cuantizaciones Q4_K_M (16,9 GB) se puede ejecutar en una RTX 3090/4090 y ofrecer respuestas coherentes en ingles para conversaciones multipartida.
- Experimentos de cuantizacion: el repositorio ofrece un abanico Q2_K a Q8_0 que permite al investigador comparar degradacion de calidad frente a tamano de archivo.
- Ejecucion con Ollama/llama.cpp: la disponibilidad de GGUF permite integrar el modelo en interfaces de escritorio como LM Studio o Jan sin requerir infraestructura en la nube.
- Evaluacion de licencias y cumplimiento legal: util como ejercicio de auditoria sobre cuando un modelo `other` derivado de Qwen resulta adecuado o no para entornos regulados.

No se recomienda para aplicaciones de produccion con usuarios generales, atencion al cliente o tareas profesionales por la ausencia de evaluaciones y su orientacion NSFW.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K ~11,2 GB, Q3_K_S ~12,2 GB, Q3_K_M ~13,6 GB, Q3_K_L ~14,9 GB, Q4_K_S ~15,7 GB, Q4_K_M ~16,9 GB, Q5_K_S ~18,8 GB, Q5_K_M ~19,5 GB, Q6_K ~22,2 GB, Q8_0 ~28,7 GB (el tamano del archivo se aproxima a la VRAM necesaria a la que hay que sumar la cache KV y overhead).
- El repositorio completo ocupa 189,8 GB, lo que impide almacenarlo comodamente en discos de consumo pequenos.
- GPU recomendadas: A100 40/80 GB o H100 para Q8_0 y cargas multiusuario; RTX 3090/4090 (24 GB) para Q4_K_M, Q5 y superiores; GPUs de 16 GB pueden ejecutar Q3_K_L con offloading parcial.
- Cabe en GPUs de consumo: si, en RTX 3090, RTX 4090, RTX 4080 (16 GB con Q3_K_S/M) y graficas Apple Silicon con memoria unificada equivalente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y en la nube cualquier runtime compatible con GGUF via los endpoints de la propia HF; el modelo base tambien puede cargarse con transformers.
- Latencia y throughput: no se han publicado mediciones; dependera de la cuantizacion y de la GPU utilizada.

## Comparativa con modelos similares

No disponible. No se ha identificado informacion de comparativas oficiales ni de variantes hermanas (por ejemplo, cuantizaciones del mismo modelo base en otros repositorios) en los datos proporcionados.

## Limitaciones y advertencias

- Tono y contenido sexual explicito: el modelo esta etiquetado como `not-for-all-audiences`; no debe desplegarse en plataformas con menores ni en productos publicos sin controles.
- Abliteration implica posible degradacion de coherencia y seguridad general, no solo del filtro de contenido.
- Riesgo de alucinacion: no hay benchmarks publicados ni informe de evaluacion independiente.
- Limitacion idiomatica: la model card solo declara ingles; el castellano no esta soportado oficialmente.
- Licencia `other`: no se especifican terminos; antes de cualquier uso comercial es obligatorio revisar la licencia del modelo base `feng-ai-1022/Qwen3.8-27B-abliterated-erotic-pt` y, en ultima instancia, la de Qwen.
- Contexto y capacidades multimodales no documentados: no se puede asumir una ventana de contexto ni fiabilidad en vision sin pruebas.
- Repositorio sin traccion (0 descargas, 0 likes) y fecha de creacion muy reciente: no hay evidencia de comunidad, mantenimiento ni soporte.
- Las cuantizaciones IQ se distribuyen en un repo separado (`i1-GGUF`); el repo principal solo incluye cuantizaciones K y Q8_0.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.8-27B-abliterated-erotic-pt-GGUF
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen3.8-27B-abliterated-erotic-pt-i1-GGUF
- Modelo base: https://huggingface.co/feng-ai-1022/Qwen3.8-27B-abliterated-erotic-pt
- Listado de ficheros y resumen: https://hf.tst.eu/model#Qwen3.8-27B-abliterated-erotic-pt-GGUF
- Guia de uso de GGUF de TheBloke (referenciada por el autor): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones del cuantizador: https://huggingface.co/mradermacher/model_requests
- Cuantizador: https://www.nethype.de/
