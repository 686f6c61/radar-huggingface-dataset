# mradermacher/Cyberdonia-24B-v14-GGUF

## Resumen
Cyberdonia-24B-v14-GGUF es la versión cuantizada en formato GGUF del modelo Cyberdonia-24B-v14, publicada por el usuario mradermacher a partir del repositorio original 24B-Suite/Cyberdonia-24B-v14. Se trata de un modelo conversacional de 24B de parámetros (23.572.403.200 pesos según los metadatos del Hub) distribuido en múltiples cuantizaciones estáticas para su uso con motores como llama.cpp. La ficha del repositorio no incluye información sobre arquitectura, licencia, idiomas ni rendimiento.

El interés de esta publicación radica en que pone a disposición del ecosistema local cuantizaciones listas para consumir (desde Q2_K hasta Q8_0, además de F16 e IQ4_XS) de un modelo del que no existe una versión GGUF oficial publicada por el autor original. El repositorio ocupa 22,4 GB y se ha creado y actualizado el mismo día (24 de diciembre de 2026), por lo que se trata de una conversión reciente y sin métricas de uso todavía.

Al no disponerse de la model card del modelo base ni de datos de entrenamiento, esta ficha documenta únicamente lo que consta en los metadatos y en la cabecera de la conversión, señalando explícitamente los campos no disponibles.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 23.572.403.200 (según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (conversión de pesos originales en formato HF/safetensors) |

## Arquitectura y entrenamiento
No hay información pública en los datos proporcionados sobre la arquitectura del modelo base (tipo de transformer, atención, uso de MoE o capas híbridas), ni sobre la composición del dataset, el volumen de tokens de entrenamiento o si se aplicaron técnicas de alineación como RLHF, DPO o similares.

Respecto al proceso de conversión, la cabecera de la model card indica `quantize_version: 2`, `convert_type: hf` y `output_tensor_quantised: 1`, lo que confirma que se partió de los pesos en formato Hugging Face y se generaron tensor a tensor las cuantizaciones listadas. No se indica si se cuantizó el módulo mmproj (campo `skip_mmproj` vacío), dato relevante solo si el modelo base fuese multimodal.

## Capacidades
- Generación de texto conversacional: la etiqueta `conversational` del repositorio apunta a un uso previsto como modelo de chat, sin que se detalle el formato de prompt esperado.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que la publicación cumple los requisitos del Hub para su uso mediante la API de inferencia alojada.
- Generación de código, matemáticas y razonamiento: no disponible.
- Tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Soporte multilingüe: no disponible (el campo de idiomas no está cubierto).
- Capacidades especiales (modo de pensamiento, visión, audio): no disponible.

## Casos de uso
- Ejecución local de un chat de 24B en hardware de consumo: las cuantizaciones Q4_K_M y Q4_K_S permiten cargar el modelo en GPU con 16-24 GB de VRAM usando llama.cpp u Ollama, algo inviable con los pesos F16.
- Inferencia en CPU o en máquinas sin GPU dedicada: las variantes Q2_K y Q3_K_S/Q3_K_M reducen la huella a un rango de 10-13 GB, adecuado para servidores con RAM abundante y sin acelerador.
- Despliegue en servidores con A100/H100 mediante llama.cpp servidor o vLLM con backend GGUF, aprovechando Q6_K o Q8_0 para preservar calidad en entornos con VRAM holgada.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece el mismo modelo en 12 formatos, lo que permite medir la degradación de calidad desde F16 hasta Q2_K en una tarea concreta antes de decidir el formato para producción.
- Prototipado de asistentes conversacionales en entornos aislados sin acceso a servicios en la nube, gracias al formato GGUF, que funciona sin dependencias de red una vez descargado.
- Base para fine-tuning local con frameworks que aceptan GGUF como punto de partida para adaptaciones LoRA o para fusionar adaptadores y reconvertir, siempre que la licencia del modelo base lo permita (dato no disponible).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (incluye overhead de contexto y KV cache; con contexto moderado de 4k-8k):
  - F16: en torno a 48-50 GB.
  - Q8_0: en torno a 26-28 GB.
  - Q6_K: en torno a 20-22 GB.
  - Q5_K_M: en torno a 17-19 GB.
  - Q4_K_M / Q4_K_S: en torno a 14-16 GB.
  - IQ4_XS: en torno a 13-15 GB.
  - Q3_K_L / Q3_K_M / Q3_K_S: en torno a 11-13 GB.
  - Q2_K: en torno a 9-11 GB.
- GPU recomendadas: A100 40/80 GB o H100 para F16; RTX 4090 (24 GB), RTX A6000 (48 GB) o L40S para Q6_K/Q8_0; RTX 3090/4090 o RTX 4080 (16 GB) para Q4_K_M.
- ¿Cabe en GPU de consumo? Sí, en las cuantizaciones Q4_K_M o inferiores cabe en tarjetas de 16-24 GB; las variantes Q5 y superiores requieren 24 GB o más.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio, text-generation-webui y vLLM con soporte GGUF; también es utilizable a través de la API de inferencia del Hub al llevar el tag `endpoints_compatible`.
- Latencia y throughput: no disponibles. No se han publicado mediciones de tokens por segundo para ninguna cuantización.

## Comparativa con modelos similares
No disponible. La información proporcionada no identifica la familia del modelo base (24B-Suite/Cyberdonia-24B-v14) ni sus características, por lo que no es posible compararlo con alternativas de forma fiable.

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Cyberdonia-24B-v14-GGUF | 23,57B (total) | no disponible | no disponible | GGUF | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Licencia desconocida: los metadatos no indican licencia para el modelo base ni para esta conversión; antes de cualquier uso comercial o en producción es necesario consultar el repositorio original 24B-Suite/Cyberdonia-24B-v14.
- Idiomas desconocidos: no consta qué idiomas ha visto el modelo durante el entrenamiento, por lo que el rendimiento fuera del inglés o castellano no está garantizado.
- Riesgo de alucinación: inherente a los modelos generativos; sin datos de alineación ni benchmarks, no es posible estimar su magnitud.
- Longitud de contexto desconocida: no se ha especificado la ventana nativa; configurar contextos largos sin conocerla puede producir degradación o fallos de atención.
- Degradación por cuantización: Q2_K y Q3_K reducen sustancialmente la precisión de los pesos y pueden afectar a tareas de razonamiento y matemáticas; se recomienda Q5_K_M o superior cuando la VRAM lo permita.
- Conversión no oficial: el repositorio es de un tercero (mradermacher), no del autor del modelo; conviene verificar la integridad de los pesos frente al original antes de usarlo en producción.
- Repositorio recién creado: sin descargas ni likes registrados en el momento de la consulta y con la ficha generada automáticamente, por lo que no hay validación de la comunidad sobre la calidad de la cuantización.
- Datos de entrenamiento y sesgos: no disponibles; no se puede evaluar la presencia de sesgos conocidos.

## Enlaces
- Hugging Face (este repositorio): https://huggingface.co/mradermacher/Cyberdonia-24B-v14-GGUF
- Modelo base original: https://huggingface.co/24B-Suite/Cyberdonia-24B-v14
