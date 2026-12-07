# mradermacher/Swahili-Instruct-V2-3-GGUF

## Resumen

Swahili-Instruct-V2-3-GGUF es la versión cuantizada en formato GGUF del modelo Swahili-Instruct-V2-3, desarrollado originalmente por GodsonNtungi y convertido a GGUF por mradermacher. Se trata de un ajuste fino (fine-tuning) de un modelo base de la familia Mistral, con 7.241.732.096 parámetros (aproximadamente 7,2 mil millones), orientado a generación de texto conversacional e instrucciones. La cuantización GGUF permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles, algo inviable con los pesos originales en precisión completa.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en productos. El repositorio incluye hasta doce variantes de cuantización, desde Q2_K (2,8 GB) hasta f16 (14,6 GB), cubriendo un amplio espectro de compromisos entre calidad y requisitos de memoria. El modelo base fue entrenado con la librería Unsloth y TRL, según las etiquetas del repositorio.

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar un modelo de 7B en entornos con recursos limitados, manteniendo la licencia permisiva del original. No obstante, la información pública disponible sobre el modelo base es escasa: no se detallan la composición del dataset de entrenamiento, la longitud de contexto ni resultados de benchmarks, lo que limita la evaluación rigurosa de su rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Mistral, según etiquetas del repositorio) |
| Parametros totales | 7.241.732.096 (≈7,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Inglés (según metadatos; el nombre sugiere orientación a suajili, no confirmado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base original en safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de la familia Mistral, según las etiquetas `mistral`, `unsloth` y `trl` presentes en el repositorio. El modelo base Swahili-Instruct-V2-3 fue presumiblemente ajustado mediante instrucciones (instruction tuning) utilizando las librerías Unsloth y TRL, aunque la model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La versión aquí descrita es una cuantización estática (static quants) generada por mradermacher, sin cuantizaciones ponderadas/imatrix disponibles en el momento de la publicación. El proceso de cuantización convierte los pesos originales en formato GGUF con distintos niveles de precisión, desde 2 bits por peso (Q2_K) hasta 16 bits (f16). No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional e instrucciones en inglés (según los metadatos de idioma).
- Ajuste fino para seguir instrucciones (instruction-following), según el nombre del modelo base.
- Posible orientación a tareas en suajili por el nombre del modelo, aunque no confirmado en la documentación.
- Compatibilidad con text-generation-inference (etiqueta del repositorio).
- Ejecución en CPU y GPU mediante llama.cpp y herramientas compatibles con GGUF.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- No se documentan capacidades multilingües más allá del inglés.

## Casos de uso

- Despliegue en hardware de consumo: gracias a las cuantizaciones Q4_K_M (4,5 GB) y Q5_K_M (5,2 GB), el modelo puede ejecutarse en GPUs con 6-8 GB de VRAM o incluso en CPU con llama.cpp, lo que permite prototipar asistentes conversacionales sin infraestructura dedicada.
- Generación de texto en entornos con recursos limitados: la variante Q2_K (2,8 GB) permite ejecutar el modelo en dispositivos con menos de 4 GB de memoria, útil para pruebas rápidas o entornos embebidos.
- Asistentes conversacionales en inglés: al ser un modelo ajustado para instrucciones, puede gestionar diálogos multi-turno en aplicaciones de chat, aunque la longitud de contexto no está documentada y debe validarse empíricamente.
- Investigación y experimentación con cuantizaciones: el repositorio ofrece doce variantes que permiten estudiar el impacto de la cuantización en la calidad de salida, comparando Q2_K frente a Q8_0 o f16.
- Fine-tuning posterior sobre GGUF: aunque no es el flujo habitual, herramientas como llama.cpp permiten adaptar el modelo cuantizado para tareas específicas en entornos con poca memoria.
- Evaluación comparativa de modelos de 7B: sirve como referencia para comparar el rendimiento de un fine-tuning de Mistral frente a otros modelos de tamaño similar en tareas de instrucción.
- Integración en pipelines de generación de texto con TGI: la etiqueta text-generation-inference sugiere compatibilidad con Text Generation Inference, aunque la cuantización GGUF no es el formato nativo de TGI y requeriría conversión o uso de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ≈ 2,8 GB, Q3_K_S ≈ 3,3 GB, Q4_K_M ≈ 4,5 GB, Q5_K_M ≈ 5,2 GB, Q6_K ≈ 6,0 GB, Q8_0 ≈ 7,8 GB, f16 ≈ 14,6 GB (tamaños de archivo; la VRAM real requiere margen adicional para el contexto y el runtime).
- GPU recomendadas: para Q4_K_M o Q5_K_M, una RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB) son suficientes; para f16 se recomienda una A100 (40/80 GB) o H100 si se busca throughput alto.
- Cabe en GPU de consumo: sí, en la mayoría de cuantizaciones (Q2_K a Q8_0) con GPUs de 8-12 GB; f16 requiere al menos 16 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; TGI solo si se convierte el formato.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swahili-Instruct-V2-3-GGUF | 7,2B | No disponible | Apache 2.0 | GGUF | Fine-tuning de Mistral, cuantizaciones estáticas |
| Mistral-7B-Instruct-v0.2 (GGUF) | 7,2B | 32k (documentado) | Apache 2.0 | GGUF | Modelo base ampliamente validado, con benchmarks públicos |
| Llama-3.1-8B-Instruct (GGUF) | 8B | 128k (documentado) | Llama 3.1 Community License | GGUF | Mayor contexto y ecosistema, licencia más restrictiva |
| Zephyr-7B-beta (GGUF) | 7,2B | 32k (documentado) | MIT | GGUF | Fine-tuning con DPO, benchmarks públicos |

La comparativa se basa en características públicas de los modelos alternativos; no se dispone de datos de rendimiento del modelo Swahili-Instruct-V2-3 para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un fine-tuning de Mistral sin información sobre el dataset, se desconocen los sesgos potenciales.
- Riesgo de alucinación: inherente a los modelos de 7B; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el único idioma declarado es inglés, aunque el nombre sugiere suajili, lo que genera ambigüedad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original (GodsonNtungi/Swahili-Instruct-V2-3) por si impone condiciones adicionales.
- Caveats para producción: la falta de benchmarks, de documentación sobre el entrenamiento y de información sobre el contexto hace recomendable una validación empírica exhaustiva antes de desplegar el modelo en entornos productivos.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso real.
- No se dispone de cuantizaciones imatrix/ponderadas, lo que limita la calidad frente a otras alternativas del ecosistema.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Swahili-Instruct-V2-3-GGUF
- Modelo base: https://huggingface.co/GodsonNtungi/Swahili-Instruct-V2-3
- Página de descargas convenientes: https://hf.tst.eu/model#Swahili-Instruct-V2-3-GGUF
- README de referencia para GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
