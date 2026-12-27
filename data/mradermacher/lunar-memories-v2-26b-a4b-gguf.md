# mradermacher/Lunar-Memories-V2-26B-A4B-GGUF

## Resumen

Lunar-Memories-V2-26B-A4B-GGUF es la version cuantizada en formato GGUF del modelo Sorihon/Lunar-Memories-V2-26B-A4B, publicada por el usuario mradermacher el 24 de diciembre de 2026. El modelo original tiene 25.971.339.550 parametros totales y, por su nomenclatura (26B-A4B), apunta a una arquitectura de mezcla de expertos (MoE) con aproximadamente 4.000 millones de parametros activos por token. El modelo base fue creado mediante mergekit, lo que indica que se trata de un merge de checkpoints y no de un entrenamiento desde cero.

El repositorio ofrece 11 cuantizaciones GGUF estaticas, desde Q2_K (10,9 GB) hasta Q8_0 (27,7 GB), pensadas para ejecucion local con llama.cpp, Ollama y entornos compatibles con GGUF. Existe tambien un repositorio hermano con cuantizaciones ponderadas/imatrix (i1) de mayor calidad a igual tamano. El modelo esta etiquetado unicamente en ingles, no declara licencia en los metadatos del Hub y acumula 680 descargas en sus primeros dias de vida.

Su relevancia radica en la combinacion de un modelo MoE de 26B con cuantizaciones que permiten ejecutarlo en GPUs de consumo: la variante Q4_K_M (17,3 GB) cabe en una RTX 4090 o en un Mac con 24 GB de memoria unificada. No obstante, la ausencia de model card tecnica del modelo base, de licencia explicita y de benchmarks publicados limita su evaluacion para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo MoE (inferida por la nomenclatura A4B; no detallada en la informacion disponible) |
| Parametros totales | 25.971.339.550 (segun metadatos del Hub) |
| Parametros activos | Aproximadamente 4.000 millones (inferido del sufijo A4B; no confirmado en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); variantes ponderadas/imatrix en el repo i1-GGUF |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | No disponible |
| Formato de pesos | GGUF (modelo base en formato transformers/HF) |

## Arquitectura y entrenamiento

La informacion disponible no documenta la arquitectura interna del modelo base Sorihon/Lunar-Memories-V2-26B-A4B. Las etiquetas del Hub (`mergekit`, `merge`) indican que el checkpoint es un merge de pesos, no un modelo entrenado desde cero, y el sufijo A4B sugiere una arquitectura MoE con unos 4B de parametros activos, aunque este dato no esta confirmado en la documentacion proporcionada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la existencia de RLHF o DPO ni sobre innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa, etc.). El trabajo publicado por mradermacher se limita a la conversion y cuantizacion: cuantizacion estatica de tensores (quantize_version 2, output_tensor_quantised 1) con conversion a GGUF y sin proyeccion multimodal (`skip_mmproj`).

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Razonamiento y generacion de codigo: capacidades esperables en un modelo del regimen de 26B, aunque no hay evaluacion publicada en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del Hub.
- Soporte de tool calling / function calling: no disponible en la documentacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentacion.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la documentacion.
- Ejecucion local eficiente gracias a las cuantizaciones GGUF y a los parametros activos reducidos de la arquitectura MoE (inferido).

## Casos de uso

- Ejecucion local en estacion de trabajo: la variante Q4_K_M (17,3 GB) permite correr el modelo en una RTX 4090 de 24 GB o en un Mac con memoria unificada de 32 GB, sin dependencia de APIs externas.
- Prototipado de asistentes de texto en ingles: adecuado para generar borradores, resumir y reescribir documentos en ingles con un coste de inferencia bajo al activar solo una parte de los parametros (arquitectura MoE inferida).
- Generacion de codigo asistida en entornos aislados: puede desplegarse con llama.cpp u Ollama para autocompletado y explicacion de codigo sin enviar datos a terceros.
- Laboratorio de evaluacion de merges: util para investigadores que quieran medir el efecto de un merge tipo mergekit en tareas de generacion en ingles respecto al modelo base.
- Bases para fine-tuning experimental: el checkpoint original en formato transformers permite partir de el para ajustes con LoRA, sujeto a la licencia del modelo base (no disponible).
- Servidor de inferencia intranet: mediante llama.cpp server o vLLM (dependiendo del soporte MoE del kernel) se puede exponer un endpoint compatible con la API de OpenAI con la etiqueta `endpoints_compatible` que figura en el Hub.
- Comparativa de calidad entre cuantizaciones: el repo permite evaluar Q2_K, Q3, IQ4_XS, Q4, Q5, Q6 y Q8_0 sobre las mismas tareas, util para elegir el equilibrio calidad/memoria antes de pasar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (pesos en disco; anadir overhead de contexto KV):
  - Q2_K: 10,9 GB
  - Q3_K_S: 12,6 GB
  - Q3_K_M: 13,7 GB
  - Q3_K_L: 14,2 GB
  - IQ4_XS: 14,6 GB
  - Q4_K_S: 16,0 GB
  - Q4_K_M: 17,3 GB
  - Q5_K_S: 18,6 GB
  - Q5_K_M: 19,7 GB
  - Q6_K: 23,3 GB
  - Q8_0: 27,7 GB
- GPU recomendadas: Q4_K_M o IQ4_XS en RTX 4090 (24 GB), RTX 3090 (24 GB) o RTX A6000 (48 GB) para mayor holgura de contexto; A100 40/80 GB o H100 para servidores con mayor concurrencia.
- Cabe en GPU de consumo: si, con Q4_K_M o inferiores en tarjetas de 16-24 GB; Q8_0 requiere 32 GB o descarga parcial de capas a RAM/CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores GGUF compatibles; para el checkpoint original en transformers, vLLM o TGI (sujeto a soporte de la arquitectura MoE, no confirmado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion GGU F | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lunar-Memories-V2-26B-A4B-GGUF (este repo) | 25.971.339.550 totales (MoE, activos no confirmados) | No disponible | 11 variantes estaticas + repo i1 | No disponible | Hugging Face, 680 descargas |
| Sorihon/Lunar-Memories-V2-26B-A4B | Mismos pesos en formato transformers | No disponible | No (formato HF) | No disponible | Hugging Face |
| Alternativas MoE de ~26B-A4B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la informacion disponible modelos comparables especificos; la comparativa con alternativas concretas queda pendiente de datos.

## Limitaciones y advertencias

- Licencia no declarada: no hay informacion que permita verificar si el uso comercial esta permitido; es imprescindible consultar la licencia del modelo base Sorihon/Lunar-Memories-V2-26B-A4B antes de cualquier despliegue en produccion.
- Soporte exclusivo de ingles segun los metadatos; no se garantiza un rendimiento adecuado en castellano.
- Modelo base generado por merge sin model card tecnica: se desconocen datos de entrenamiento, sesgos sistemicos y comportamiento en casos borde.
- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa sobre calidad en razonamiento, codigo o matematicas.
- Riesgo de alucinacion no evaluado; el uso en tareas factuales deberia acompanarse de verificacion.
- El repositorio pesa 187,7 GB por contener todas las cuantizaciones; conviene descargar solo el archivo GGUF necesario.
- Las cuantizaciones Q2_K y Q3 degradan la calidad respecto a Q4 o superiores, segun la propia model card del cuantizador.
- No hay informacion sobre tool calling ni capacidades de agente; no asumir compatibilidad con frameworks de agentes sin probarla.
- Longitud de contexto desconocida: no planificar casos de uso que dependan de ventanas largas sin validarla con el tokenizer y configuracion del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Lunar-Memories-V2-26B-A4B-GGUF
- Modelo base: https://huggingface.co/Sorihon/Lunar-Memories-V2-26B-A4B
- Cuantizaciones ponderadas/imatrix (i1): https://huggingface.co/mradermacher/Lunar-Memories-V2-26B-A4B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Lunar-Memories-V2-26B-A4B-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF de referencia: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
