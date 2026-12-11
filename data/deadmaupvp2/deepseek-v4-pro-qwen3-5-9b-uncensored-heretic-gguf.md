# Deadmaupvp2/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF es una cuantizacion estatica en formato GGUF del modelo xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic, publicada por el usuario Deadmaupvp2. Se trata de un modelo de lenguaje de aproximadamente 9.197 millones de parametros (9,2 B) construido sobre la arquitectura Qwen 3.5, segun las etiquetas del repositorio, y sometido a un proceso de destilacion desde DeepSeek junto con tecnicas de ajuste supervisado (SFT) y aprendizaje por refuerzo (RL, con mencion a GSPO). El sufijo "heretic" y "abliterated" indica que se ha aplicado una tecnica de ablacion de direcciones de rechazo para eliminar el alineamiento de seguridad, dando lugar a una variante "uncensored".

La relevancia de esta ficha radica en que combina tres tendencias actuales: modelos compactos de razonamiento (9 B) con soporte de tool calling y function calling, destilacion de modelos mayores para transferir capacidades de matematicas y STEM, y la publicacion de cuantizaciones GGUF listas para ejecucion local. El repositorio incluye pesos en precision f16, ademas de cuantizaciones de 2 a 8 bits, lo que permite desplegar el modelo en hardware de consumo.

El modelo base declara licencia Apache 2.0 y soporte para seis idiomas (ingles, chino, coreano, japones, espanol y ruso). La model card disponible es la generada automaticamente por la herramienta de cuantizacion de mradermacher y no incluye detalles sobre datos de entrenamiento, contexto maximo ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen 3.5 (segun etiqueta `qwen3_5`); detalles no disponibles |
| Parametros totales | 9.197.093.888 (9,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj Q8_0 y f16 |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio de cuantizacion); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta `qwen3_5`, que apunta a la familia Qwen 3.5 de Alibaba. El tamano de 9,2 B de parametros y la presencia de un fichero `mmproj` (proyector multimodal) en la lista de cuantizaciones sugieren que el modelo base incorpora capacidades multimodales, aunque la model card no lo confirma explicitamente. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni configuracion de atencion.

Las etiquetas del repositorio indican un pipeline de entrenamiento que combina destilacion desde DeepSeek, SFT, RL con GSPO (Group Sequence Policy Optimization) y MTP (multi-token prediction). El proceso "heretic"/"abliterated" implica la identificacion y ablacion de direcciones en el espacio de activaciones asociadas al rechazo de peticiones, una tecnica de desalineamiento que modifica los pesos para eliminar comportamientos de negativa. No hay informacion sobre la magnitud de la intervencion ni sobre el impacto en capacidades.

## Capacidades

- Generacion de texto conversacional en seis idiomas (ingles, chino, coreano, japones, espanol y ruso).
- Razonamiento y modo de pensamiento (etiquetas think), segun las etiquetas `reasoning` del repositorio.
- Matematicas y STEM, derivadas de la destilacion desde DeepSeek y las etiquetas `math` y `stem`.
- Tool calling y function calling, segun las etiquetas `tool-use` y `function-calling`.
- Capacidades multimodales potenciales (presencia de ficheros `mmproj`), no confirmadas en la model card.
- Comportamiento desalineado intencionadamente: el modelo no aplica filtros de rechazo por defecto.
- Compatibilidad con endpoints y TGI (etiqueta `endpoints_compatible` y `text-generation-inference`).

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar el efecto de la ablacion de direcciones de rechazo comparando su comportamiento con el modelo base alineado, en entornos controlados y con supervision.
- Generacion de codigo en pipelines internos: el soporte de tool calling y function calling permite integrarlo en flujos de CI/CD para autocompletar funciones, generar tests o resumir diffs, siempre que se revise la salida.
- Razonamiento matematico asistido: util para prototipar tutores o asistentes de resolucion de problemas STEM en local, gracias a la destilacion desde DeepSeek y al tamano contenido.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M (5,9 GB) y Q5_K_M (6,7 GB) caben en GPUs de 8-12 GB de VRAM, lo que facilita prototipos offline sin dependencia de API.
- Procesamiento multilingue en seis idiomas: traduccion, resumen o clasificacion de documentos en ingles, chino, coreano, japones, espanol y ruso en entornos donde no se requiere alineamiento estricto.
- Experimentacion con decodificacion y cuantizacion: el repositorio ofrece un abanico amplio de cuantizaciones (de Q2_K a f16) que permite medir el impacto de la precision en calidad y latencia sobre una misma base.
- Generacion creativa sin restricciones editoriales: escritura de ficcion, guiones o contenido que otros modelos rechazan, con la advertencia de que la ausencia de filtros traslada toda la responsabilidad al operador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con Q4_K_S/Q4_K_M, 6,5-7 GB con Q5_K_M, 8-10 GB con Q8_0 y 18-19 GB con f16 (mas overhead de contexto).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090 para cuantizaciones altas; A100 o H100 para f16 con contexto largo.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas usando cuantizaciones de 4-5 bits; las de 6 GB solo con Q3 o Q2.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF; TGI si se convierte a un formato compatible.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic (GGUF) | 9,2 B | no disponible | Apache 2.0 | GGUF | Variante desalineada, destilada de DeepSeek |
| Qwen3.5-9B base (familia Qwen) | ~9 B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo original alineado; referencia para comparar el efecto de la ablacion |
| Gemma 3 9B / Llama 3.1 8B | 8-9 B | 128 K (Gemma 3), 128 K (Llama 3.1) | Gemma / Llama | safetensors, GGUF | Alternativas alineadas de tamano similar para despliegue local |

No se dispone de datos de rendimiento comparativo para esta variante concreta.

## Limitaciones y advertencias

- Modelo desalineado por diseno ("uncensored", "abliterated"): no aplica filtros de rechazo, lo que lo hace inadecuado para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo elevado de generar contenido danino, ilegal o sesgado; la responsabilidad recae integramente en el operador.
- La ablacion puede degradar capacidades generales (razonamiento, instrucciones) respecto al modelo base; no hay evaluaciones publicadas que lo cuantifiquen.
- Riesgo de alucinacion propio de modelos de 9 B, especialmente en tareas de conocimiento factual.
- No se documentan la longitud de contexto ni los datos de entrenamiento, lo que dificulta evaluar su idoneidad para tareas de contexto largo.
- La licencia Apache 2.0 se hereda del modelo base, pero el uso comercial de una variante desalineada puede incumplir politicas de plataformas y normativa local.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria de la calidad de las cuantizaciones.
- El autor del repositorio (Deadmaupvp2) no es el autor original del modelo; conviene verificar la integridad de los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Deadmaupvp2/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-i1-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
