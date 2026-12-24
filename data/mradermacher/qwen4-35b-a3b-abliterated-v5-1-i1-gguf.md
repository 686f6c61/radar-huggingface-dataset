# mradermacher/Qwen4-35B-A3B-Abliterated-v5.1-i1-GGUF

## Resumen

`Qwen4-35B-A3B-Abliterated-v5.1-i1-GGUF` es una recuantización en formato GGUF del modelo `Qwen4-35B-A3B-Abliterated-v5.1`, publicada por el usuario `mradermacher`. Se trata de una variante "abliterated" (eliminación de direcciones de rechazo en los pesos) de un modelo Qwen de cuarta generación con arquitectura Mixture-of-Experts (MoE) de 35 000 millones de parámetros totales y 3 000 millones activos por token, según indica su nomenclatura.

El interés de esta publicación radica en su empaquetado para inferencia local: el autor ofrece más de veinte cuantizaciones GGUF con distintos niveles de compresión (desde IQ1_S hasta Q6_K), generadas mediante el método `imatrix` sobre los pesos originales en formato Hugging Face. Esto permite desplegar un MoE de 35B en hardware de consumo, algo inviable con los pesos completos.

La información disponible es muy limitada: la model card del repo se reduce a una línea con la URL del modelo base y a los comentarios internos de la herramienta de cuantización. No se publican licencia, idiomas, benchmarks, arquitectura detallada ni pipeline. Los metadatos del Hub indican 56 376 690 560 parámetros en pesos completos y un tamaño de repositorio de 26 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (inferida de la nomenclatura "35B-A3B"); detalles no disponibles |
| Parametros totales | 56.376.690.560 (metadatos del Hub); nomenclatura del modelo indica 35B, discrepancia no aclarada |
| Parametros activos | 3B (inferido de "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, Q4_1, IQ3_XS, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion con imatrix); pesos originales en formato Hugging Face |

## Arquitectura y entrenamiento

No hay información disponible sobre la arquitectura concreta más allá de lo que sugiere el nombre: un transformer MoE con 35B parámetros totales y 3B activos. El sufijo "v5.1" indica una quinta iteración de la variante "Abliterated", probablemente obtenida mediante abliteration (proyección ortogonal que elimina la dirección de rechazo en los estados ocultos o en los pesos) sobre un modelo Qwen4 base de 35B.

El proceso de cuantización sí está documentado parcialmente en los comentarios de la model card: `quantize_version: 2`, `convert_type: hf`, `output_tensor_quantised: 1`, y uso de quants ponderados por matriz de importancia (`imatrix`) generados a partir de `Private-AI-US/Qwen4-35B-A3B-Abliterated-v5.1`. No se especifican número de tokens de entrenamiento, composición del dataset, ni técnicas de alineación (RLHF, DPO) del modelo original.

## Capacidades

- Generación de texto conversacional: el tag `conversational` indica que está orientado a diálogo, aunque no se detallan formatos de prompt.
- Razonamiento y código: no disponible explícitamente en la información proporcionada.
- Tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Multilingüismo: no disponible.
- Modo thinking: no disponible.
- Capacidad "abliterated": se ha eliminado o reducido la tendencia a rechazar peticiones, lo que en la práctica desinhibe respuestas que un modelo alineado rechazaría.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que el GGUF puede servirse mediante endpoints estándar de inferencia.

## Casos de uso

- Inferencia local en estación de trabajo: desplegar el modelo con llama.cpp u Ollama usando cuantizaciones Q4_K_M o Q5_K_M sobre un equipo con 24-32 GB de RAM o VRAM, aprovechando que solo 3B parámetros están activos por token.
- Clientes de chat con fin de eliminar filtros: por su naturaleza "abliterated", encaja en aplicaciones de escritura creativa o roleplay donde las restricciones del modelo base resultan un obstáculo, siempre que se asuma el riesgo de contenido sin filtrado.
- Estudio de técnicas de abliteration: investigadores pueden comparar el comportamiento de cuantizaciones (Q2 a Q6) para evaluar cuánta degradación introduce la compresión en las direcciones eliminadas.
- Servidores privados sin salida a internet: con `endpoints_compatible` puede servir como backend local en herramientas tipo Open WebUI o vLLM con soporte GGUF, sin depender de la API de Hugging Face.
- Prototipado de agentes low-cost: el ratio 35B/3B activos reduce la computación por token frente a un dense equivalente, útil para pipelines con muchas llamadas cortas.
- Evaluación comparativa de cuantizaciones: los 24 niveles disponibles permiten benchmarkear el equilibrio calidad/tamaño en el mismo modelo (Q2_K frente a Q6_K) para elegir el óptimo según hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada según cuantización (tamaño del repo completo: 26 GB; inferida por el tamaño de los GGUF publicados):
  - IQ1_S/IQ1_M/IQ2_XXS/IQ2_XS/IQ2_S: aprox. 8-12 GB.
  - Q2_K/IQ3_XXS/IQ3_XS/IQ3_S/Q2_K_S: aprox. 12-16 GB.
  - Q3_K_S/Q3_K_M/Q3_K_L/IQ4_XS: aprox. 16-20 GB.
  - Q4_K_S/Q4_K_M/Q4_0/Q4_1/IQ4_NL: aprox. 20-24 GB.
  - Q5_K_S/Q5_K_M/Q6_K: aprox. 24-30 GB.
- GPU recomendadas: para Q4_K_M y superiores, RTX 3090/4090 (24 GB) o superiores; A100 40/80 GB o H100 para contexto largo y lotes grandes.
- GPU de consumo: cabe en RTX 4090 (24 GB) en Q4_K_M; en RTX 4080 (16 GB) usar Q3_K_M o inferior; en RTX 3060/4060 (12 GB) solo IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference con GGUF, vLLM (con soporte GGUF experimental).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-v5.1-i1-GGUF | 56,4B (Hub) / 3B (nomenclatura) | no disponible | no disponible | no disponible | Hugging Face |
| Qwen4-35B-A3B-Abliterated-v5.1 (base del autor) | 35B / 3B | no disponible | no disponible | no disponible | Hugging Face (Private-AI-US) |
| Qwen3-30B-A3B (generación anterior) | 30B / 3B | 32K-128K | benchmarks públicos | Apache 2.0 | Hugging Face |
| Mixtral 8x7B (referencia MoE) | 47B / 13B | 32K | benchmarks públicos | Apache 2.0 | Hugging Face |

Nota: los datos de contexto y rendimiento de las alternativas provienen de su documentación pública; para esta ficha no se dispone de esos datos del modelo evaluado. No se han podido confirmar los datos de licencia del modelo base.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si es legal su uso comercial; hay que verificar la licencia del modelo base (`Private-AI-US/Qwen4-35B-A3B-Abliterated-v5.1`) y, eventualmente, la de Qwen antes de desplegarlo en producción.
- Discrepancia de parámetros: los metadatos del Hub (56,4B) no coinciden con la nomenclatura "35B"; conviene revisar la ficha del modelo original.
- Modelo "abliterated": al eliminar la dirección de rechazo, es esperable un aumento de respuestas dañinas, sesgadas o no seguras; requiere filtros de salida si se expone a usuarios finales.
- Alucinación: sin benchmarks obligatorios, no hay medición de calidad; las cuantizaciones muy bajas (IQ1, IQ2) suelen degradar razonamiento y fidelidad.
- Idiomas: no confirmados; validar el español antes de usarlo en producto.
- Formato MoE: el soporte de llama.cpp y vLLM para MoE con cuantizaciones imatrix puede presentar bugs o decodificación degradada en versiones antiguas; usar builds recientes.
- Contexto desconocido: no hay datos sobre la ventana máxima; probar empíricamente antes de diseñar aplicaciones que dependan de contexto largo.
- Repositorio sin descargas ni likes: no existe validación social del artefacto; conviene verificar integridad de los archivos.

## Enlaces

- Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Abliterated-v5.1-i1-GGUF
- Modelo base de cuantización: https://huggingface.co/Private-AI-US/Qwen4-35B-A3B-Abliterated-v5.1
- Perfil del autor: https://huggingface.co/mradermacher
