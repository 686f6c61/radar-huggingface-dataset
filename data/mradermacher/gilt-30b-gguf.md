# mradermacher/Gilt-30B-GGUF

## Resumen

Gilt-30B-GGUF es la version cuantizada en formato GGUF del modelo Gilt-30B, desarrollado por el usuario meepen y cuantizado por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 27.850 millones de parametros orientado a roleplay, escritura creativa y prosa, con tecnicas de ajuste DPO y un proceso de "abliteration" que elimina los mecanismos de rechazo, dando lugar a una variante sin censura (uncensored/decensored). El modelo esta etiquetado como compatible con vLLM y con arquitectura tipo transformer, aunque la model card no detalla la arquitectura interna.

La relevancia de esta ficha radica en que ofrece cuantizaciones estaticas listas para usar en entornos de inferencia local con llama.cpp y derivados (Ollama, LM Studio, etc.), cubriendo desde Q2_K (10,8 GB) hasta Q8_0 (29,7 GB), ademas de suplementos multimodales mmproj en Q8_0 y f16. El modelo soporta seis idiomas (ingles, frances, italiano, japones, coreano y ruso) y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle interno no disponible) |
| Parametros totales | 27.854.794.240 (~27,85 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS, f16 (segun metadatos); disponibles en repo: Q2_K, Q3_K_M, Q4_K_S, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (en), frances (fr), italiano (it), japones (ja), coreano (ko), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta "transformers" y el pipeline conversacional. El modelo base es meepen/Gilt-30B, del que se derivan estas cuantizaciones estaticas. Los tags indican que el modelo ha pasado por un proceso de DPO (Direct Preference Optimization) y por "abliteration", una tecnica que modifica los pesos para eliminar la direccion de rechazo aprendida durante el alineamiento, produciendo un modelo sin censura orientado a roleplay y escritura creativa.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF. La model card de la cuantizacion no incluye informacion sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. Los archivos mmproj (Q8_0 y f16) sugieren soporte multimodal en el modelo base, aunque no se especifica que modalidades cubre.

## Capacidades

- Generacion de texto orientada a roleplay y escritura creativa (prosa, narrativa, dialogos).
- Modelo conversacional con formato de chat.
- Capacidades multilingues en seis idiomas: ingles, frances, italiano, japones, coreano y ruso.
- Variante sin censura (abliterated/uncensored/decensored), pensada para evitar rechazos en contenido creativo o sensible.
- Posible soporte multimodal indicado por los archivos mmproj (Q8_0 y f16), aunque las modalidades concretas no estan especificadas.
- Compatibilidad declarada con vLLM y con el ecosistema transformers.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Escritura creativa y narrativa: el modelo esta ajustado con DPO y orientado a prosa, por lo que resulta adecuado para generar relatos, capitulos de novela o guiones con estilo consistente y sin rechazos por contenido sensible.
- Roleplay conversacional: los tags de roleplay y uncensored lo hacen util para personajes interactivos y simulaciones de dialogo donde se requiere libertad creativa y coherencia de personaje en conversaciones multi-turno.
- Generacion de prosa en varios idiomas: al soportar ingles, frances, italiano, japones, coreano y ruso, puede emplearse para redaccion creativa o traduccion estilistica entre esos idiomas.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_S (16,2 GB) y Q6_K (23,0 GB) permiten ejecutar el modelo en GPUs de consumo de gama alta o en configuraciones con memoria unificada, usando llama.cpp, Ollama o LM Studio.
- Servicio de inferencia con vLLM: el modelo esta etiquetado como compatible con vLLM, lo que facilita su despliegue en servidores con GPU para servir peticiones concurrentes en un endpoint compatible con OpenAI.
- Prototipado de asistentes creativos sin filtros: para equipos que investigan el comportamiento de modelos sin alineamiento de rechazo en tareas de escritura, el modelo ofrece una base reproducible con licencia Apache 2.0.
- Generacion multimodal (si se confirma el uso de mmproj): los suplementos mmproj permiten, en principio, tareas que combinen texto e imagen, aunque la informacion disponible no detalla las capacidades exactas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni overhead):
  - Q2_K: ~10,8 GB.
  - Q3_K_M: ~13,8 GB.
  - Q4_K_S: ~16,2 GB (recomendado como equilibrio velocidad/calidad).
  - Q6_K: ~23,0 GB.
  - Q8_0: ~29,7 GB.
  - Suplementos mmproj: ~2,2 GB (Q8_0) o ~3,9 GB (f16).
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, las cuantizaciones Q4_K_S y Q6_K encajan en GPUs de consumo con 24 GB de VRAM (por ejemplo, RTX 4090) o en GPUs de datacenter como A100/H100 para las cuantizaciones mayores y mayor contexto.
- Cabe en GPU de consumo: si, en GPUs con 24 GB o mas para Q4_K_S y Q6_K; Q8_0 requiere aproximadamente 30 GB y no cabe en GPUs de consumo de 24 GB sin offloading.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; vLLM segun los tags del modelo.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de informacion sobre modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo tiene ~27,85 mil millones de parametros, licencia Apache 2.0, soporte para seis idiomas y cuantizaciones GGUF publicadas; no se conocen en esta ficha alternativas concretas de la misma categoria con las que comparar parametros, contexto, rendimiento y disponibilidad.

## Limitaciones y advertencias

- Modelo sin censura (abliterated/uncensored): puede generar contenido sensible, ofensivo o inapropiado; requiere moderacion y politicas de uso claras en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; como modelo orientado a creatividad, la probabilidad de afirmaciones inventadas es relevante en usos informativos.
- Longitud de contexto no disponible: no se puede garantizar el rendimiento en conversaciones o documentos largos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Cobertura idiomatica limitada a seis idiomas; el espanol no figura entre los idiomas declarados.
- Licencia Apache 2.0: permite uso comercial, pero el contenido generado por una variante sin censura puede acarrear responsabilidades legales o de reputacion que deben evaluarse.
- La model card de la cuantizacion no documenta el proceso de entrenamiento, los datos ni las evaluaciones del modelo base; la trazabilidad tecnica es limitada.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_M) degradan la calidad; se recomienda Q4_K_S o superior para produccion.
- El repo ocupa 111,4 GB en total; la descarga de todas las cuantizaciones no es necesaria, pero conviene seleccionar solo el archivo requerido.

## Enlaces

- Repositorio Hugging Face (cuantizacion GGUF): https://huggingface.co/mradermacher/Gilt-30B-GGUF
- Modelo base: https://huggingface.co/meepen/Gilt-30B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Gilt-30B-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
