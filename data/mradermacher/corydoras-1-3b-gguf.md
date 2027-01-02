# mradermacher/Corydoras-1-3B-GGUF

## Resumen

Corydoras-1-3B-GGUF es la version cuantizada en formato GGUF del modelo Kype720184/Corydoras-1-3B, un modelo de generacion de texto de aproximadamente 3.075 millones de parametros (3.07B) desarrollado por Kype720184. La cuantizacion la realiza mradermacher, un autor conocido en el ecosistema de Hugging Face por publicar versiones GGUF de modelos open source para su uso con llama.cpp y herramientas derivadas.

El modelo base esta construido sobre la arquitectura SmolLM3 (segun los tags de la model card) y se ha entrenado o ajustado con el dataset Kype720184/CorydorasData1.1 para tareas conversacionales en ingles. Su relevancia radica en que ofrece una opcion ligera, ejecutable en GPU de consumo y en CPU, con multiples niveles de cuantizacion que van desde 1.4 GB (Q2_K) hasta 6.3 GB (f16).

Al tratarse de una cuantizacion estatica, no se dispone de informacion detallada sobre el entrenamiento original, la longitud de contexto o los idiomas soportados mas alla de lo indicado en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM3, segun tags) |
| Parametros totales | 3.075.098.624 (aprox. 3.07B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (segun metadatos del modelo base) |
| Licencia | AGPL-3.0 |
| Formato de pesos | GGUF (Transformers-compatible) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura SmolLM3, un transformer de tipo decoder-only. Los metadatos indican que el ajuste se realizo parcialmente con la libreria Unsloth, lo que sugiere un proceso de fine-tuning eficiente en memoria sobre el modelo original. El dataset utilizado es Kype720184/CorydorasData1.1, cuyos detalles de composicion, numero de tokens o tecnicas de alineacion (RLHF, DPO) no estan disponibles en la informacion proporcionada.

La cuantizacion publicada es estatica (quantize_version: 2, output_tensor_quantised: 1), es decir, generada sin recalibracion por pesos (imatrix). El autor indica que las cuantizaciones ponderadas o con imatrix no estan disponibles en el momento de publicacion. El repo ocupa 27.8 GB en total, principalmente por incluir multiples variantes GGUF.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Ajuste para casos de uso conversacionales (tag "conversational").
- Compatible con Text Generation Inference (TGI) y con el ecosistema llama.cpp via GGUF.
- Razonamiento basico y generacion de codigo (capacidad esperable de la base SmolLM3, no verificada en la model card).
- Soporte de tool calling y function calling: no disponible.
- Capacidad de agentes o multi-step reasoning: no disponible.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo "thinking": no disponible (no se menciona en la model card).

## Casos de uso

- Prototipado local en portatil con CPU: las variantes Q4_K_S (1.9 GB) o Q4_K_M (2.0 GB) permiten ejecutar el modelo con llama.cpp o Ollama en equipos sin GPU dedicada, ideales para pruebas de concepto y desarrollo offline.
- Chat conversacional ligero embebido en aplicaciones de escritorio: con un peso inferior a 2.5 GB en cuantizacion Q5, el modelo se puede integrar en asistentes locales sin depender de servicios en la nube.
- Despliegue en entornos con VRAM reducida: la version Q8_0 (3.4 GB) cabe en GPU de 6 GB (por ejemplo, RTX 2060 o GTX 1660 Ti) y permite respuestas de mayor calidad que las cuantizaciones Q3/Q4.
- Pipelines de generacion de texto por lotes en CPU: para tareas de clasificacion, resumen o generacion de respuestas en ingles donde la latencia no es critica, el modelo de 3B en formato Q4 ofrece un buen equilibrio entre coste y calidad.
- Evaluacion comparativa de tecnicas de cuantizacion: al ofrecer 12 variantes desde Q2_K hasta f16, es util para investigar el impacto de la cuantizacion en la perplejidad y calidad de respuesta.
- Educacion y experimentacion en fine-tuning: al ser un modelo pequeño y con licencia AGPL, sirve como base para ejercicios academicos de ajuste fino con Unsloth o LoRA, aunque la licencia impone obligaciones de copyleft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, con overhead de contexto):
  - Q2_K (1.4 GB): ~2 GB de VRAM o RAM.
  - Q3_K_M / IQ4_XS (1.7–1.8 GB): ~2.5 GB.
  - Q4_K_S / Q4_K_M (1.9–2.0 GB): ~3 GB.
  - Q5_K_M (2.3 GB): ~3.5 GB.
  - Q6_K (2.6 GB): ~4 GB.
  - Q8_0 (3.4 GB): ~5 GB.
  - f16 (6.3 GB): ~7 GB.
- GPU recomendadas: cualquier GPU con 4–8 GB de VRAM (RTX 3050, RTX 4060, RTX 3060) puede ejecutar las cuantizaciones Q4 a Q8; A100 o H100 solo son utiles para inferencia por lotes a gran escala.
- Cabe en GPU de consumo: si, en practicamente toda GPU moderna de 4 GB o superior con las cuantizaciones Q4, y en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-webui, TGI (segun tags), y transformers con pesos HF.
- Latencia y throughput estimados: no disponibles (no se publican datos de velocidad).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Corydoras-1-3B-GGUF | 3.07B | no disponible | AGPL-3.0 | Hugging Face (GGUF) |
| SmolLM3 (base probable) | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| Kype720184/Corydoras-1-3B | 3.07B | no disponible | AGPL-3.0 | Hugging Face (pesos HF) |

No se dispone de datos de rendimiento comparativo con otros modelos de tamano similar (Llama 3.2 3B, Qwen2.5 3B, Phi-3.5 mini) en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: obliga a liberar el codigo fuente de aplicaciones que integren el modelo y se distribuyan en red, lo que puede ser restrictivo para uso comercial propietario.
- Idiomas: solo ingles segun los metadatos; no hay garantia de calidad en castellano.
- Longitud de contexto desconocida: no se especifica, por lo que no se debe asumir una ventana larga para tareas con documentos extensos.
- Riesgo de alucinacion: inherente a modelos de 3B; se recomienda validacion humana en produccion.
- Sesgos: no se documentan, pero al ser un fine-tuning sobre dataset propio (CorydorasData1.1) de composicion desconocida, puede heredar sesgos del dataset.
- Cuantizaciones Q2_K y Q3_K_S con calidad degradada evidente; el autor recomienda Q4_K_S o Q4_K_M para uso general.
- No se proporcionan datos de benchmarks, por lo que no se puede verificar su rendimiento frente a alternativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Corydoras-1-3B-GGUF
- Modelo base: https://huggingface.co/Kype720184/Corydoras-1-3B
- Dataset: https://huggingface.co/datasets/Kype720184/CorydorasData1.1
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Corydoras-1-3B-GGUF
- Repositorio de solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
