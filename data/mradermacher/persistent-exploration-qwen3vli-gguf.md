# mradermacher/Persistent-Exploration-Qwen3VLi-GGUF

## Resumen

Persistent-Exploration-Qwen3VLi es un modelo multimodal de 8.190 millones de parametros orientado a busqueda visual y razonamiento visual con exploracion persistente. Se construye sobre la base de Qwen3-VL (la variante "Li", presumiblemente una version ligera o intermedia de la familia Qwen3-VL) y ha sido afinado mediante aprendizaje por refuerzo sobre el dataset gsarch/Persistent-Exploration-RL-Data. El autor del modelo base es gsarch, mientras que esta ficha concreta corresponde a la cuantizacion GGUF publicada por mradermacher.

El modelo esta disenado para tareas donde el agente debe inspeccionar una imagen de forma iterativa, invocando herramientas de busqueda o recorte visual y manteniendo el hilo de exploracion a lo largo de multiples pasos. Esto lo situa en la categoria de modelos de razonamiento visual con uso de herramientas (tool use), un nicho que combina vision, razonamiento multi-paso y llamadas a funciones.

La relevancia actual viene de que las cuantizaciones GGUF publicadas permiten ejecutar un modelo multimodal de 8B en hardware de consumo, algo impensable hace unos anos. El repositorio incluye 12 cuantizaciones estaticas mas dos ficheros mmproj (Q8_0 y f16) para el codificador visual, con tamanos que van de 3,4 GB a 16,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3-VL, variante "Li") con proyector visual; no disponible el detalle exacto |
| Parametros totales | 8.190.735.360 (8,19 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL, un transformer multimodal que combina un backbone de lenguaje con un codificador visual y un proyector que alinea las representaciones de imagen con el espacio del modelo de lenguaje. La variante "Li" sugiere una configuracion compacta dentro de la familia Qwen3-VL, coherente con los 8,19 B de parametros totales. No se dispone de informacion detallada sobre el numero de capas, dimension oculta, numero de cabezas de atencion ni sobre el codificador visual concreto.

El entrenamiento se realiza mediante aprendizaje por refuerzo sobre el dataset gsarch/Persistent-Exploration-RL-Data, orientado a la tarea de exploracion visual persistente. Esto implica que el modelo aprende a mantener una politica de busqueda sobre la imagen a lo largo de varios pasos, invocando herramientas de recorte o zoom y acumulando evidencia visual. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases adicionales de SFT o DPO. Tampoco se documentan innovaciones tecnicas especificas mas alla del propio esquema de RL para exploracion persistente.

## Capacidades

- Generacion de texto y razonamiento multimodal (texto e imagen).
- Busqueda visual iterativa: el modelo puede inspeccionar regiones de una imagen de forma secuencial.
- Razonamiento visual multi-paso con exploracion persistente del estado de la imagen.
- Uso de herramientas (tool calling / function calling) orientado a operaciones de vision.
- Razonamiento de agente con multiples pasos (multi-step reasoning).
- Capacidades conversacionales multi-turno (etiqueta conversational).
- Compatible con endpoints de inferencia (endpoints_compatible).
- Idioma principal: ingles. No se documentan capacidades multilingues adicionales.
- No se documenta explicitamente modo thinking, audio ni otras modalidades fuera de vision y texto.

## Casos de uso

- Inspeccion de imagenes medicas o tecnicas: el modelo puede recortar y ampliar regiones de una radiografia o captura de pantalla para localizar detalles concretos, manteniendo el estado de la exploracion entre pasos.
- Analisis de documentos escaneados: dado un PDF renderizado a imagen, el modelo localiza tablas, firmas o campos concretos mediante busqueda visual iterativa antes de responder.
- Agentes de automatizacion de interfaz (GUI agents): el modelo puede razonar sobre capturas de pantalla y decidir donde mirar o que elemento inspeccionar en cada paso, util para testing automatizado de aplicaciones.
- Verificacion visual de inventario o control de calidad: comparacion de imagenes de producto con criterios textuales, usando recortes sucesivos para confirmar defectos o etiquetas.
- Asistencia a analisis de imagenes satelitales o cartografia: exploracion por regiones para localizar elementos (edificios, vehiculos, cambios) con razonamiento multi-paso.
- Investigacion en RL y agentes visuales: el modelo sirve como referencia para estudiar politicas de exploracion persistente y para reproducir experimentos sobre el dataset Persistent-Exploration-RL-Data.
- Prototipos locales de asistente visual: gracias a las cuantizaciones Q4_K_M (5,1 GB) puede desplegarse en una estacion de trabajo con GPU de consumo para demos y pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del modelo de lenguaje, sin contar KV cache ni mmproj):
  - Q2_K: ~3,4 GB
  - Q3_K_M: ~4,2 GB
  - Q4_K_S / Q4_K_M: ~4,9-5,1 GB
  - Q5_K_M: ~6,0 GB
  - Q6_K: ~6,8 GB
  - Q8_0: ~8,8 GB
  - f16: ~16,5 GB
- Anadir el proyector visual: mmproj-Q8_0 (~0,9 GB) o mmproj-f16 (~1,3 GB).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para cuantizaciones Q4-Q8; A100 o H100 para f16 y despliegues con concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando Q4_K_M o Q5_K_M; con 6 GB solo cuantizaciones Q2/Q3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF y mmproj multimodal; vLLM y TGI requeririan los pesos safetensors del modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Persistent-Exploration-Qwen3VLi (este) | 8,19 B | no disponible | texto + imagen | no disponible | GGUF en HF |
| Qwen3-VL (familia base) | varia por variante | no disponible | texto + imagen | depende de la variante | safetensors en HF |
| Qwen2.5-VL-7B | ~7 B | 128k (segun model card publica) | texto + imagen | Apache 2.0 (variantes abiertas) | safetensors y GGUF |
| LLaVA-OneVision-7B | ~7-8 B | 32k (segun model card publica) | texto + imagen | Apache 2.0 | safetensors y GGUF |

Nota: los datos de los modelos comparables provienen de sus model cards publicas y pueden variar; no se dispone de comparaciones de rendimiento directas con este modelo.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar el modelo base gsarch/Persistent-Exploration-Qwen3VLi.
- Riesgo de alucinacion inherente a los modelos de lenguaje; en tareas visuales puede inventar detalles no presentes en la imagen, especialmente con cuantizaciones agresivas (Q2_K, Q3_K_S).
- La longitud de contexto no esta documentada, lo que dificulta planificar conversaciones largas o imagenes de alta resolucion.
- El modelo esta especializado en exploracion visual; su rendimiento en tareas de texto puro puede ser inferior al de modelos generalistas del mismo tamano.
- Las cuantizaciones por debajo de Q4 pueden degradar la calidad del razonamiento multi-paso y del uso de herramientas.
- El repositorio pesa 75,3 GB por incluir todas las cuantizaciones; conviene descargar solo los ficheros necesarios.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Persistent-Exploration-Qwen3VLi-GGUF
- Modelo base: https://huggingface.co/gsarch/Persistent-Exploration-Qwen3VLi
- Dataset de RL: https://huggingface.co/datasets/gsarch/Persistent-Exploration-RL-Data
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Persistent-Exploration-Qwen3VLi-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Persistent-Exploration-Qwen3VLi-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
