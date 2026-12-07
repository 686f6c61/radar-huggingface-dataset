# mradermacher/Web-Qwen3.5-9B-Uncensored-GGUF

## Resumen

Web-Qwen3.5-9B-Uncensored-GGUF es la versión cuantizada en formato GGUF del modelo Web-Qwen3.5-9B-Uncensored, publicado por el usuario master-is-six y cuantizado por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 8.950 millones de parámetros, derivado de la familia Qwen3.5 y especializado, según las etiquetas del autor, en desarrollo web, frontend, WebGL y Three.js. La variante "uncensored" indica que se ha reducido o eliminado el alineamiento de seguridad habitual del modelo base.

El modelo incorpora en sus etiquetas referencias a técnicas como NSP-MoE, SIMPO y "whitened-rank3", lo que sugiere un proceso de ajuste fino con preferencias (SIMPO) y posibles modificaciones arquitectónicas o de mezcla de expertos. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

Esta ficha se centra en la versión GGUF, que ofrece múltiples niveles de cuantización (desde Q2_K hasta f16) para facilitar el despliegue en hardware de consumo mediante llama.cpp y herramientas compatibles. El repositorio ocupa 78,2 GB e incluye también ficheros mmproj para un componente multimodal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5; etiqueta NSP-MoE) |
| Parámetros totales | 8.953.803.264 (8,95 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, IQ4_XS (listado en metadatos) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con ficheros mmproj Q8_0 y f16) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 8,95 mil millones de parámetros derivado de Qwen3.5. Las etiquetas del autor mencionan NSP-MoE (una variante de mezcla de expertos), SIMPO como método de optimización de preferencias y "whitened-rank3", término que no se detalla en la información disponible. No se especifican el número de tokens de entrenamiento, la composición del dataset ni detalles sobre el proceso de RLHF/DPO más allá de la mención a SIMPO.

La versión aquí descrita es una cuantización estática realizada por mradermacher a partir de los pesos originales en formato Hugging Face. Según la model card, las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de la publicación. El repositorio incluye ficheros mmproj (Q8_0 y f16), lo que apunta a un componente multimodal en el modelo base, aunque no se detalla su naturaleza.

## Capacidades

- Generación de texto conversacional en inglés.
- Especialización declarada en desarrollo web, frontend, WebGL y Three.js.
- Variante "uncensored": menor rechazo a contenidos que el modelo base rechazaría.
- Posible capacidad multimodal (presencia de ficheros mmproj), sin detalles confirmados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Generación de componentes frontend: el modelo puede producir código HTML, CSS y JavaScript para interfaces web, aprovechando su ajuste específico en desarrollo frontend.
- Prototipado de escenas 3D con Three.js: dado su enfoque en WebGL y Three.js, resulta adecuado para generar esbozos de escenas, materiales y lógica de interacción en entornos 3D de navegador.
- Asistente de pair programming para tareas web: integrable en editores o entornos locales mediante llama.cpp para sugerir fragmentos de código y explicar APIs del navegador.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones Q4_K_M (5,8 GB) y Q5_K_M (6,6 GB), puede ejecutarse en GPU de consumo para tareas de generación de código sin conexión.
- Experimentación con modelos sin censura: útil en investigación sobre alineamiento y comportamiento de modelos "uncensored" en dominios creativos o técnicos.
- Generación de documentación técnica web: puede redactar guías y explicaciones sobre APIs de navegador y frameworks frontend en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~4,0 GB; Q3_K_S ~4,4 GB; Q4_K_S ~5,5 GB; Q4_K_M ~5,8 GB; Q5_K_M ~6,6 GB; Q6_K ~7,5 GB; Q8_0 ~9,6 GB; f16 ~18,0 GB. Añadir ~0,7-1,0 GB si se usa el componente mmproj.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantizaciones Q4-Q6; RTX 4090 24 GB para Q8_0 o f16; A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más usando Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Web-Qwen3.5-9B-Uncensored (GGUF) | 8,95 B | no disponible | Apache 2.0 | GGUF | Especializado en web/frontend, uncensored |
| Qwen2.5-Coder-7B | 7,6 B | 32 K (típico) | Apache 2.0 | safetensors, GGUF | Enfoque en código, alineado |
| Llama-3.1-8B-Instruct | 8,0 B | 128 K | Llama 3.1 Community | safetensors, GGUF | Uso general, alineado |

Los datos de contexto y rendimiento de los modelos comparativos son orientativos y no se han verificado en la información proporcionada para este modelo concreto.

## Limitaciones y advertencias

- Modelo "uncensored": puede generar contenido inapropiado, ofensivo o inseguro; requiere filtros adicionales en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no verificado en este caso.
- Idioma limitado al inglés según la model card; el rendimiento en castellano no está garantizado.
- Longitud de contexto no documentada.
- No hay benchmarks publicados que respalden las capacidades declaradas.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base original.
- Cuantizaciones bajas (Q2_K, Q3_K_S) degradan la calidad; se recomienda Q4_K_M o superior para uso real.
- Las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicación.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Web-Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored
- Página de descargas del cuantizador: https://hf.tst.eu/model#Web-Qwen3.5-9B-Uncensored-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
