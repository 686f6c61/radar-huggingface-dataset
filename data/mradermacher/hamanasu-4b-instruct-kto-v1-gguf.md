# mradermacher/Hamanasu-4B-Instruct-KTO-V1-GGUF

## Resumen

Hamanasu-4B-Instruct-KTO-V1-GGUF es la version cuantizada en formato GGUF del modelo Hamanasu-4B-Instruct-KTO-V1, desarrollado por Delta-Vector y cuantizado por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 4.500 millones de parametros, ajustado mediante KTO (Kahneman-Tversky Optimization) sobre el dataset NewEden/KTO-IF-Dans, y orientado a tareas de roleplay, escritura creativa y generacion de historias en ingles.

El modelo esta disenado para su uso en conversaciones y generacion de texto narrativo, con enfasis en el seguimiento de instrucciones y la coherencia en dialogos de rol. Su relevancia practica radica en que, al estar disponible en multiples cuantizaciones GGUF (desde Q2_K de 1,9 GB hasta f16 de 9,1 GB), puede ejecutarse en hardware de consumo mediante llama.cpp, Ollama o herramientas compatibles, lo que facilita el despliegue local de un modelo afinado para escritura y roleplay sin necesidad de GPU de gama alta.

La informacion disponible sobre la arquitectura interna, la longitud de contexto y los datos de entrenamiento detallados es limitada: la model card del cuantizador no incluye esos datos y solo remite al modelo base. Esta ficha documenta lo que se puede verificar a partir de los metadatos y la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta llama; probablemente transformer decoder-only, sin confirmar) |
| Parametros totales | 4.512.746.560 (~4,5 B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); el modelo base esta en formato Hugging Face/transformers |
| Tamano del repo | 40,6 GB |
| Modelo base | Delta-Vector/Hamanasu-4B-Instruct-KTO-V1 |
| Dataset de ajuste | NewEden/KTO-IF-Dans |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. La etiqueta "llama" sugiere que se basa en la familia Llama, y el numero de parametros (4,5 B) es coherente con un transformer decoder-only de tamano medio, pero no se confirma el numero de capas, dimensiones de atencion ni mecanismos de atencion empleados.

El ajuste se realizo mediante KTO (Kahneman-Tversky Optimization), una tecnica de alineacion alternativa a DPO que optimiza directamente una funcion de utilidad basada en la teoria prospectiva, utilizando el dataset NewEden/KTO-IF-Dans. Las etiquetas indican que el modelo esta orientado a roleplay, storywriting y finetune, lo que sugiere un entrenamiento centrado en seguimiento de instrucciones conversacionales y generacion narrativa. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF o SFT. El cuantizador indica que las cuantizaciones son estaticas (quantize_version 2, output_tensor_quantised 1) y que existen versiones con imatrix en el repositorio i1-GGUF.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en dialogos multi-turno.
- Roleplay: interpretacion de personajes y mantenimiento de la coherencia en conversaciones de rol.
- Escritura creativa y generacion de historias (storywriting), segun las etiquetas del modelo.
- Seguimiento de instrucciones (instruct), derivado del ajuste con KTO sobre un dataset de instrucciones.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta soporte de vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles segun el campo language.

## Casos de uso

- Roleplay conversacional local: el modelo puede mantener personajes y dialogos multi-turno en ingles, ejecutandose en local con llama.cpp u Ollama gracias a las cuantizaciones GGUF de 2-4 GB, lo que permite privacidad y ausencia de coste por token.
- Escritura asistida de ficcion: generacion de escenas, dialogos y continuaciones narrativas en ingles, aprovechando el ajuste especifico en storywriting.
- Prototipado de chatbots de personaje: integracion en aplicaciones de chat con personalidad definida mediante prompts de sistema, usando la cuantizacion Q4_K_M (2,9 GB) como equilibrio entre calidad y velocidad.
- Experimentacion academica con tecnicas KTO: el modelo sirve como caso de estudio de ajuste KTO sobre un modelo de 4,5 B, comparable con variantes DPO o RLHF.
- Generacion de contenido para juegos de rol de mesa: creacion de respuestas de PNJ y tramas en ingles, ejecutable en portatiles con GPU de 6-8 GB.
- Evaluacion de cuantizaciones: el repositorio ofrece 12 variantes GGUF, lo que permite comparar calidad y velocidad entre Q2_K y Q8_0 en tareas de generacion narrativa.
- Despliegue en entornos sin GPU: las cuantizaciones Q2_K (1,9 GB) y Q3_K_S (2,2 GB) permiten inferencia en CPU con llama.cpp para pruebas y demos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB para Q2_K, 2,8-2,9 GB para Q4_K_S/Q4_K_M, 3,8 GB para Q6_K y 4,9 GB para Q8_0, mas overhead de contexto y KV cache (no cuantificado en los datos disponibles).
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2070) puede ejecutar Q4_K_M o Q5_K_M con contexto moderado; GPUs de 16 GB o mas (RTX 4080, RTX 4090, A100, H100) permiten Q8_0 o f16 con contextos largos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas usando cuantizaciones Q4 o inferiores; tambien en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base puede servirse con transformers, vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hamanasu-4B-Instruct-KTO-V1-GGUF | ~4,5 B | no disponible | no disponible | GGUF | Ajuste KTO, orientado a roleplay y storywriting, solo ingles |
| Modelo base (Delta-Vector/Hamanasu-4B-Instruct-KTO-V1) | ~4,5 B | no disponible | no disponible | HF/transformers | Version sin cuantizar del mismo modelo |
| Alternativas de ~4 B para roleplay | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un modelo ajustado para roleplay y ficcion, puede reproducir estereotipos presentes en los datos de entrenamiento.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como todo modelo de 4,5 B, es propenso a inventar hechos, especialmente fuera de tareas narrativas.
- Limitaciones de contexto e idioma: solo se declara soporte de ingles; la longitud de contexto no esta documentada, lo que impide planificar conversaciones largas con garantias.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial; es imprescindible consultar el repositorio del modelo base antes de desplegarlo en produccion.
- Caveats para produccion: el modelo esta orientado a roleplay y escritura creativa, no a tareas de codigo, matematicas o agentes; no se documenta tool calling ni modo de razonamiento. Las cuantizaciones Q2_K y Q3_K_M tienen calidad reducida segun el propio cuantizador (Q3_K_M marcada como "lower quality").
- El repositorio tiene un tamano de 40,6 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario.
- El modelo es un cuantizado de terceros (mradermacher); la responsabilidad sobre el ajuste y los datos recae en Delta-Vector.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Hamanasu-4B-Instruct-KTO-V1-GGUF
- Modelo base: https://huggingface.co/Delta-Vector/Hamanasu-4B-Instruct-KTO-V1
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Hamanasu-4B-Instruct-KTO-V1-i1-GGUF
- Pagina de descarga del cuantizador: https://hf.tst.eu/model#Hamanasu-4B-Instruct-KTO-V1-GGUF
- Dataset de ajuste: https://huggingface.co/datasets/NewEden/KTO-IF-Dans
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
