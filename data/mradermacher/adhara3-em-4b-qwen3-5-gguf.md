# mradermacher/Adhara3-EM-4B-Qwen3.5-GGUF

## Resumen

Adhara3-EM-4B-Qwen3.5-GGUF es la version cuantizada en formato GGUF del modelo Adhara3-EM-4B-Qwen3.5, desarrollado por hoilai-ltd y convertido a GGUF por mradermacher. Se trata de un modelo base de arquitectura Qwen3.5, multimodal y de ~4.326 millones de parametros, orientado a memoria episodica (episodic memory) y aprendizaje continuo (continual learning), con etiquetas que aluden a innovaciones como "brain-pack" y "residual-bifurcation".

El modelo esta pensado para ejecucion local e inferencia en dispositivos consumer, gracias a la disponibilidad de cuantizaciones que van desde Q2_K (2,1 GB) hasta f16 (8,8 GB), ademas de suplementos multimodales mmproj. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales, lo que lo hace interesante para desarrolladores que necesitan un modelo pequeno con capacidades multimodales y de memoria persistente en entornos de produccion.

La relevancia actual radica en la combinacion de un tamano compacto (~4B parametros) con capacidades multimodales y mecanismos de memoria episodica, un nicho poco cubierto por modelos de este tamano que habitualmente se limitan a texto puro. El modelo esta etiquetado para chino (zh) e ingles (en).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con innovaciones descritas como "residual-bifurcation" y "brain-pack" (detalle no disponible) |
| Parametros totales | 4.326.350.848 (~4,33B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj-Q8_0 y mmproj-f16 (suplementos multimodales) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (inferencia); modelo base original en safetensors/transformers |

## Arquitectura y entrenamiento

La model card del modelo cuantizado no detalla la arquitectura interna ni el proceso de entrenamiento del modelo original. Los metadatos y etiquetas indican que se basa en Qwen3.5 y que incorpora mecanismos etiquetados como "episodic-memory", "continual-learning", "brain-pack" y "residual-bifurcation". El modelo es multimodal, como confirma la presencia de ficheros mmproj (suplementos multimodales) para permitir entrada de imagenes.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras. El proceso de cuantizacion realizado por mradermacher es estatico (no se mencionan cuantizaciones ponderadas por imatrix en el momento de la publicacion). La version GGUF se genera a partir del modelo base `hoilai-ltd/Adhara3-EM-4B-Qwen3.5`.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Capacidades multimodales: procesamiento de imagenes mediante los ficheros mmproj-Q8_0 y mmproj-f16.
- Memoria episodica (episodic memory): mecanismo para retener informacion de interacciones previas segun la etiquetacion del autor.
- Aprendizaje continuo (continual learning): capacidad declarada de actualizacion progresiva del conocimiento, aunque el detalle tecnico no esta documentado en la informacion disponible.
- Orientado a conversacion multi-turno (tag "conversational").
- No se documenta soporte explicito de tool calling, function calling ni razonamiento multi-paso en la informacion proporcionada.
- No se documentan modos especiales como thinking mode ni procesamiento de audio.

## Casos de uso

- Asistentes conversacionales con memoria de sesion: el mecanismo de memoria episodica permite mantener contexto entre turnos y sesiones, util en chatbots de atencion al cliente donde la personalizacion depende de interacciones previas.
- Analisis de imagenes en dispositivos locales: mediante mmproj se pueden procesar imagenes en entornos sin GPU de gran capacidad, aprovechando cuantizaciones Q4_K_M de 2,9 GB.
- Prototipado de agentes con aprendizaje continuo: investigadores pueden experimentar con el mecanismo de continual learning en tareas de adaptacion progresiva sin necesidad de reentrenar el modelo completo.
- Despliegue en ordenadores portatiles y mini-PC: con cuantizaciones Q2_K (2,1 GB) o Q3_K_S (2,2 GB) cabe en equipos con poca VRAM o incluso en CPU, idoneo para aplicaciones offline.
- Experimento academico en memoria episodica: util como banco de pruebas para comparar arquitecturas con memoria frente a transformers estandar en tareas de conversacion larga.
- Aplicaciones multilingues zh-en en entornos edge: para sistemas de traduccion o asistencia bilingue empaquetados en dispositivos con recursos limitados.
- Integracion en pipelines con llama.cpp: gracias al formato GGUF y a la disponibilidad de 12 variantes de cuantizacion, se puede desplegar en servidores modestos con Ollama o llama-server.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion):
  - Q2_K: ~2,1 GB de pesos + overhead de contexto (estimar 3-4 GB totals).
  - Q3_K_S: ~2,2 GB de pesos.
  - Q4_K_M: ~2,9 GB de pesos + overhead (~4-5 GB total).
  - Q8_0: ~4,7 GB de pesos (~6-7 GB total).
  - f16: ~8,8 GB de pesos (~10 GB total).
  - mmproj multimodal: 0,5 GB (Q8_0) o 0,8 GB (f16) adicionales.
- GPU recomendadas: RTX 4090, RTX 3090, A10, L4 o superiores para cuantizaciones altas (Q8_0/f16). Para cuantizaciones Q4_K_M, GPUs como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o incluso RTX 3060 (8 GB) son suficientes.
- Cabe en GPU consumer: si, desde GPUs con 6-8 GB de VRAM para cuantizaciones Q4_K_S/Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui (con backend GGUF), vLLM (si se convierte a safetensors), TGI (con version safetensors).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Adhara3-EM-4B-Qwen3.5-GGUF | ~4,33B | No disponible | Si (mmproj) | Apache 2.0 | Hugging Face (GGUF) |
| Qwen2.5-3B / Qwen2.5-VL-3B | ~3B | 32K-128K (segun variante) | Si (VL) | Apache 2.0 | Hugging Face |
| Llama-3.2-3B / 3B-Vision | ~3,2B | 128K | Si (Vision) | Llama 3.2 Community License | Hugging Face |
| Gemma 2 2B / Gemma 3 4B | ~2,6B-4B | 8K-128K | No (2B) / Si (3 4B) | Gemma License | Hugging Face |

Adhara3-EM-4B se distingue por sus mecanismos declarados de memoria episodica y aprendizaje continuo, ausentes en las alternativas comerciales comparadas. Sin embargo, las alternatives tienen longitudes de contexto y benchmarks publicados que Adhara3 no documenta en la informacion disponible, lo que limita la comparacion objetiva.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; entrenado principalmente en zh/en, por lo que puede mostrar sesgos linguisticos y culturales propios de esos idiomas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; asumir riesgos tipicos de modelos de 4B.
- Limitaciones de contexto o idioma: solo chino e ingles; el contexto maximo no esta documentado, lo que impide planificar aplicaciones con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion.
- Caveats para produccion:
  - Las etiquetas "episodic-memory", "continual-learning", "brain-pack" y "residual-bifurcation" son terminos no estandar y no se han documentado tecnicamente en la informacion disponible; su comportamiento real en produccion debe validarse.
  - La arquitectura Qwen3.5 declarada puede no corresponderse con una implementacion publica en transformers si el modelo es experimental; comprobar compatibilidad con la version instalada.
  - No se dispone de benchmarks publicados; no usar en produccion critica sin evaluacion propia.
  - El repo tiene 0 descargas y 0 likes en el momento de la consulta; se trata de un lanzamiento muy reciente (creado y actualizado el 2026-12-28) sin validacion de la comunidad.
  - El modelo base `hoilai-ltd/Adhara3-EM-4B-Qwen3.5` tampoco dispone de informacion adicional publica en los metadatos proporcionados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Adhara3-EM-4B-Qwen3.5-GGUF
- Modelo base: https://huggingface.co/hoilai-ltd/Adhara3-EM-4B-Qwen3.5
- Vista general de cuantizaciones de mradermacher: https://hf.tst.eu/model#Adhara3-EM-4B-Qwen3.5-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafica comparativa de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
