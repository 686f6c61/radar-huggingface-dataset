# denjiharumi2/kitsune-qwen35-0.8b-soup3

## Resumen
kitsune-qwen35-0.8b-soup3 es un modelo de generación de texto de aproximadamente 752 millones de parámetros publicado por el usuario denjiharumi2 en Hugging Face. Su nombre sugiere un modelo derivado de la familia Qwen (etiqueta de arquitectura qwen3_5), combinado mediante un "soup" (mezcla de pesos de varios checkpoints) y orientado a inferencia en Apple Silicon a través de la librería MLX, dado que los pesos se distribuyen en formato safetensors compatible con mlx.

El modelo está pensado para tareas conversacionales y de generación de texto en inglés. Su tamaño reducido permite ejecutarlo en hardware de consumo, y el formato MLX lo hace directamente utilizable en chips Apple (M1/M2/M3/M4) sin conversión adicional. Es relevante para desarrolladores que quieran modelos ligeros de habla inglesa ejecutables localmente en macOS con un footprint de memoria reducido.

Dado que el repositorio tiene 0 descargas y 0 likes y la model card no aporta documentación técnica (solo metadatos y etiquetas), buena parte de las especificaciones no está disponible. Esta ficha refleja exclusivamente los datos verificables en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta qwen3_5; presumiblemente transformer decoder-only de la familia Qwen) |
| Parámetros totales | 752.393.024 (≈0,75 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; sin mención a GGUF ni cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería mlx) |

## Arquitectura y entrenamiento
La única información disponible indica que pertenece a la arquitectura denominada qwen3_5 en los metadatos de Hugging Face, con 752.393.024 parámetros. No se documenta en la model card la configuración de capas, cabezas de atención, tipo de normalización, ni si incorpora mecanismos de atención lineal, decodificación especulativa o modo de razonamiento.

Tampoco se proporcionan datos sobre el proceso de entrenamiento: número de tokens, composición del dataset, fases de preentrenamiento, fine-tuning, alineación (RLHF, DPO) o técnicas de "merging" aplicadas. El sufijo "soup3" indica que se trata de una mezcla de pesos de varios modelos o checkpoints, pero no se detalla la receta ni los modelos fuente.

## Capacidades
- Generación de texto en inglés en modo conversacional (pipeline declarado: text-generation).
- Conversación multi-turno, según la etiqueta conversational del Hub.
- No se documentan capacidades de razonamiento, matemáticas, código, visión, audio ni tool calling.
- No se menciona soporte de agentes ni modo de pensamiento (thinking).
- Multilingüismo: limitado a inglés según los metadatos.
- Ejecución nativa en Apple Silicon mediante la librería MLX.

## Casos de uso
- **Asistentes conversacionales locales en macOS**: el modelo puede ejecutarse directamente en chips Apple a través de MLX, gestionando diálogos en inglés sin depender de servicios en la nube, gracias a su tamaño de 0,75 B de parámetros.
- **Prototipado de aplicaciones de chat en inglés**: sirve para validar pipelines de text-generation y diálogo multi-turno antes de escalar a modelos mayores, con tiempos de carga bajos (repo de 1,5 GB).
- **Generación de texto de bajo coste en portátiles**: su huella de memoria reducida permite integrarlo en scripts de escritorio o herramientas CLI para completar texto en inglés sin GPU dedicada.
- **Experimentos de model merging**: al ser un "soup" de checkpoints, puede utilizarse como caso de estudio o punto de partida para reproducir técnicas de weight averaging y evaluar su efecto en el rendimiento.
- **Pruebas de cuantización y conversión**: los pesos en safetensors complican su uso fuera de MLX sin conversión previa; resultaría útil para validar flujos de conversión a GGUF o cuantización y medir degradación.
- **Filtrado y clasificación ligera de texto**: en tareas auxiliares (resumen corto, reformulación sencilla, generación de plantillas en inglés) su coste computacional es muy bajo.
- **Evaluación de autoalojamiento para desarrolladores individuales**: escenario típico de despliegue personal en Mac para estudiar requisitos, latencia y utilidad práctica de un modelo tan pequeño.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- **VRAM/RAM estimada**: con ~752 M de parámetros en precisión nativa (probablemente BF16/FP16, ~1,5 GB de pesos), se requiere como mínimo ~1,5-2 GB de memoria; en cuantización de 8 bits o 4 bits podría reducirse a ~0,8-0,5 GB, pero no se ofrecen versiones cuantizadas.
- **GPU recomendadas**: adecuado para Apple Silicon (M1/M2/M3/M4) con MLX; también podría ejecutarse en GPUs NVIDIA de gama baja si se convierte a otro formato, aunque no se documenta.
- **Cabe en GPU de consumo**: sí, cabe holgadamente en GPUs de 4 GB o superiores (p. ej., GTX 1650, RTX 3050, RTX 4060) y en cualquier Mac con al menos 8 GB de memoria unificada.
- **Opciones de despliegue**: MLX (librería declarada); despliegue con vLLM, llama.cpp, Ollama o TGI no está confirmado y requeriría conversión de pesos; no se distribuye GGUF.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| kitsune-qwen35-0.8b-soup3 | 752 M | no disponible | no disponible | safetensors (mlx) | soup derivado de Qwen, solo inglés, MLX |
| Qwen2.5-0.5B (referencia de familia) | ~0,5 B | no disponible en esta ficha | no disponible | safetensors, GGUF | No se dispone de datos comparativos de rendimiento |
| Qwen2.5-1.5B (referencia de familia) | ~1,5 B | no disponible en esta ficha | no disponible | safetensors, GGUF | Mayor tamaño; sin datos comparativos |

No se dispone de resultados de benchmarks para poder establecer comparaciones de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias
- **Licencia no especificada**: no consta licencia en el repositorio, por lo que no se puede garantizar el uso comercial ni la redistribución; conviene contactar con el autor antes de integrarlo en producción.
- **Documentación técnica ausente**: la model card no describe arquitectura, contexto, datos de entrenamiento ni metodología del "soup", lo que dificulta la reproducibilidad.
- **Solo inglés**: los metadatos indican únicamente en; no se ha validado comportamiento multilingüe.
- **Riesgo de alucinación elevado**: con ~0,75 B de parámetros y sin datos de alineación publicados, los modelos de este tamaño suelen presentar alucinaciones frecuentes y baja fiabilidad factual; no se recomienda para tareas críticas.
- **Contexto desconocido**: al no declararse la longitud de contexto, no se puede garantizar el soporte de conversaciones largas o documentos extensos.
- **Compatibilidad limitada**: el formato MLX y la ausencia de versiones GGUF complican su uso fuera de Apple Silicon.
- **Bajo impacto comunitario**: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de validación por terceros.
- **Caveat de producción**: sin benchmarks, sin licencia y con documentación mínima, no debería emplearse en entornos productivos sin una evaluación propia previa.

## Enlaces
- Hugging Face: https://huggingface.co/denjiharumi2/kitsune-qwen35-0.8b-soup3
- No se han encontrado en la información disponible otros enlaces (paper, blog, repositorio, demo).
