# mradermacher/Nanbeige4.3-3B-GGUF

## Resumen

Nanbeige4.3-3B es un modelo de lenguaje de tipo transformer desarrollado por Nanbeige, publicado bajo licencia Apache 2.0. A pesar de la denominacion "3B" en su nombre, los pesos en safetensors suman 4.169.800.704 parametros totales, lo que lo situa en la franja de los modelos compactos de 4B. Esta orientado a tareas de agente (agent) y conversacion, con soporte declarado para ingles y chino.

La ficha que nos ocupa corresponde a la version cuantizada en GGUF publicada por mradermacher, un conocido distribuidor de cuantizaciones estaticas para llama.cpp. El repositorio ofrece un abanico completo de cuantizaciones, desde Q2_K (1,9 GB) hasta f16 (8,4 GB), lo que permite desplegar el modelo en hardware muy modesto, incluidos equipos de consumo sin GPU dedicada.

Su relevancia actual radica en la combinacion de tamano reducido, licencia permisiva y orientacion a flujos agenticos, lo que lo convierte en candidato para prototipado local, automatizacion ligera y despliegue en el borde. No obstante, la informacion publica disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada, por lo que muchas especificaciones deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (detalle interno no disponible) |
| Parametros totales | 4.169.800.704 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Nanbeige/Nanbeige4.3-3B en la documentacion proporcionada. Por la nomenclatura y el ecosistema (transformers, tags de llm y agent), se trata de un transformer decoder-only, pero no se especifican numero de capas, dimensiones ocultas, mecanismo de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa.

Tampoco hay datos publicos en la informacion disponible sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card del repositorio cuantizado se limita a indicar que es una conversion estatica del modelo original, sin aportar detalles de entrenamiento. Cualquier afirmacion sobre estos aspectos debe considerarse no verificada.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta "conversational" del repositorio.
- Orientacion a tareas de agente (tag "agent"), lo que sugiere soporte previsto para flujos con herramientas y razonamiento multi-paso, aunque no se detalla el mecanismo.
- Soporte bilingue declarado: ingles y chino.
- Compatibilidad con endpoints (tag "endpoints_compatible"), lo que facilita su integracion en infraestructuras de inferencia tipo API.
- Capacidad de ejecucion en llama.cpp y derivados gracias al formato GGUF, con multiples niveles de cuantizacion.
- No se documentan capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Prototipado local de asistentes conversacionales: con cuantizaciones Q4_K_M (2,7 GB) el modelo cabe en equipos de consumo, lo que permite iterar en el diseno de prompts y flujos sin depender de APIs externas.
- Automatizacion de tareas agenticas ligeras: la orientacion a agentes y el tamano compacto lo hacen adecuado para orquestar llamadas a herramientas en entornos con recursos limitados, como scripts de automatizacion o asistentes de escritorio.
- Despliegue en el borde (edge computing): la version Q2_K (1,9 GB) puede ejecutarse en dispositivos con poca memoria, util para asistentes embebidos o aplicaciones moviles con llama.cpp.
- Generacion de texto bilingue ingles-chino: util para aplicaciones de traduccion asistida, resumen o atencion al cliente en mercados que requieran ambos idiomas.
- Filtrado y clasificacion de contenido: el modelo puede emplearse para etiquetar o resumir grandes volumenes de texto en pipelines de preprocesamiento, gracias a su bajo coste de inferencia.
- Base para fine-tuning especifico: al estar bajo Apache 2.0 y en formato transformers, sirve como punto de partida para ajuste supervisado en dominios concretos (legal, sanitario, soporte tecnico) sin restricciones de licencia comercial.
- Educacion e investigacion: su tamano permite experimentar con tecnicas de cuantizacion, evaluacion de sesgos o estudios de alineacion en hardware asequible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~1,9 GB
  - Q3_K_M: ~2,3 GB
  - IQ4_XS: ~2,5 GB
  - Q4_K_M: ~2,7 GB
  - Q5_K_M: ~3,1 GB
  - Q6_K: ~3,5 GB
  - Q8_0: ~4,5 GB
  - f16: ~8,4 GB
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor velocidad y contexto. En entornos de servidor, A100 o H100 no son necesarias para este tamano, pero permitirian lotes grandes y contextos largos.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 6 GB o mas; tambien en CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. El modelo base puede servirse con vLLM o TGI si se usa el formato safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. En la practica, con Q4_K_M en una GPU de consumo se espera un throughput de decenas de tokens por segundo, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B (este) | 4,17 B | no disponible | Apache 2.0 | GGUF, safetensors | Bilingue en/zh, orientado a agentes |
| Qwen2.5-3B | 3,09 B | 32 K (segun version) | Apache 2.0 | GGUF, safetensors | Bilingue en/zh, amplia adopcion |
| Llama 3.2 3B | 3,21 B | 128 K | Llama 3.2 Community | GGUF, safetensors | Multilingue, requiere aceptacion de licencia |
| Phi-3-mini | 3,82 B | 4 K / 128 K (variantes) | MIT | GGUF, safetensors | Fuerte en razonamiento y codigo |

Los datos de los modelos alternativos se incluyen como referencia general de categoria; no se dispone de comparaciones de rendimiento directas con Nanbeige4.3-3B en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia de benchmarks publicos: no es posible verificar el rendimiento real frente a alternativas de tamano similar.
- Sesgos conocidos: no documentados; al entrenarse presumiblemente con datos web, es probable que herede sesgos de genero, culturales y geograficos, pero no se aporta evidencia.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; especialmente relevante en tareas factuales o de razonamiento complejo.
- Limitaciones de contexto e idioma: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado y el contexto maximo no se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original y de los datos de entrenamiento, no detallados.
- Caveat de produccion: las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; para uso en produccion se recomienda Q4_K_M o superior.
- El repositorio cuantizado tiene pocas descargas (621) y cero likes en el momento de la consulta, lo que sugiere una validacion comunitaria limitada.
- La discrepancia entre el nombre "3B" y los 4,17 B reales de parametros debe tenerse en cuenta al planificar recursos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nanbeige4.3-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Cuantizaciones ponderadas (imatrix): https://huggingface.co/mradermacher/Nanbeige4.3-3B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Nanbeige4.3-3B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
