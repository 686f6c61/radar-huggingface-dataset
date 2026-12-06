# Lucasgitguy-co/wiki-model-MLX-8bit

## Resumen

wiki-model-MLX-8bit es una cuantización a 8 bits del modelo base Lucasgitguy-co/wiki-model, publicada por el mismo autor (Lucasgitguy-co) y convertida con la herramienta `mlx_lm.convert` a través del proyecto lvw-calibrate. Se distribuye en formato MLX, el framework de Apple para ejecución eficiente de modelos en silicio de la compañía (chips M1/M2/M3/M4), lo que la orienta a inferencia local en equipos Mac. El modelo cuenta con 134.515.008 parámetros totales (aproximadamente 134,5 millones) y un tamaño de repositorio de 0,1 GB, coherente con una cuantización de 8 bits de un modelo de ese orden.

La relevancia de esta ficha es limitada pero concreta: se trata de un artefacto derivado de un modelo base del que no se publica información sustancial (ni arquitectura detallada, ni datos de entrenamiento, ni benchmarks, ni idiomas soportados). La model card se limita a documentar el comando de generación y un smoke test con una salida trivial ("The capital of France is" → "Paris."). No hay pipeline declarado, cero descargas y cero likes en el momento de la consulta, lo que sugiere un experimento personal o un artefacto de calibración más que un modelo listo para producción.

Por tanto, esta ficha debe leerse como una evaluación de un artefacto de cuantización MLX de un modelo pequeño y escasamente documentado, no como la evaluación de un modelo fundacional con capacidades verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el tag `llama` sugiere familia Llama, sin confirmar) |
| Parametros totales | 134.515.008 |
| Parametros activos | no aplica (no hay indicios de MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX); el modelo base podría admitir otras, no documentadas |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base más allá del tag `llama` incluido en los metadatos de Hugging Face, que sugiere una familia de transformer decoder-only tipo Llama, pero no se confirma en la model card. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado. El tamaño de 134,5 millones de parámetros es coherente con un modelo pequeño, del orden de un GPT-2 pequeño o un Llama diminuto, adecuado para experimentación local más que para tareas de razonamiento complejo.

La innovación técnica documentada es exclusivamente la cuantización: el autor indica que la conversión se realizó con `mlx_lm.convert` mediante la herramienta lvw-calibrate, un proyecto de GitHub del mismo autor (Gitguy268). No se detalla el método de calibración, el número de muestras usadas, ni la pérdida de calidad respecto al modelo base. El smoke test reportado muestra 34,381 tokens/s en prompt y 564,515 tokens/s en generación con 0,152 GB de memoria pico, cifras que reflejan el rendimiento en un equipo Apple Silicon no especificado.

## Capacidades

- Generación de texto autoregresiva básica; el único ejemplo documentado es completar "The capital of France is" con "Paris.".
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; no se declara ningún idioma en los metadatos.
- No se documentan modos especiales (thinking, visión, audio, decodificación especulativa).
- Ejecución local en Apple Silicon mediante la librería MLX.

## Casos de uso

- Prototipado local en Mac: usar el modelo con `mlx_lm.generate` para validar pipelines de inferencia en chips Apple antes de escalar a modelos mayores, aprovechando el bajo consumo de memoria (0,152 GB pico en el smoke test).
- Pruebas de cuantización: servir como referencia para comparar la calidad de la cuantización 8-bit frente al modelo base Lucasgitguy-co/wiki-model en tareas de generación corta.
- Completado de texto trivial en entornos educativos: demostrar el flujo completo de descarga, carga y generación con MLX en un portátil con Apple Silicon.
- Evaluación de herramientas de calibración: emplear el artefacto para probar lvw-calibrate y su integración con `mlx_lm.convert` en un caso real de 134M de parámetros.
- Generación de texto de baja latencia en local: el throughput reportado (564 tokens/s en generación) permite experimentar con respuestas cortas en tiempo real sin GPU dedicada.
- Base para fine-tuning ligero: al ser un modelo de 134M con licencia Apache 2.0, puede servir como punto de partida para ajustes experimentales en tareas acotadas, siempre que se valide previamente su calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es el smoke test de la model card:

| Metrica | Valor |
|---|---|
| Prompt | 5 tokens, 34,381 tokens/s |
| Generacion | 3 tokens, 564,515 tokens/s |
| Memoria pico | 0,152 GB |

No se especifica el hardware Apple Silicon empleado, por lo que estas cifras no son directamente comparables entre equipos.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,1 GB, y el smoke test reporta 0,152 GB de memoria pico, por lo que cabe holgadamente en cualquier Mac con Apple Silicon.
- GPU recomendadas: chips Apple M1, M2, M3 o M4 (la librería MLX está diseñada para estos); no se documenta soporte en GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en el ecosistema Apple Silicon; en GPU NVIDIA no hay soporte nativo de MLX documentado.
- Opciones de despliegue: `mlx_lm.generate` y el ecosistema MLX; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: según el smoke test, 34,381 tokens/s en prompt y 564,515 tokens/s en generación, con hardware no especificado.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa: no se conocen benchmarks, contexto ni idiomas del modelo base, y no se identifican en la información proporcionada alternativas comparables de 134M de parámetros en formato MLX 8-bit. Se indica, por tanto, "no disponible".

## Limitaciones y advertencias

- Documentación mínima: la model card no aporta arquitectura, datos de entrenamiento, idiomas ni evaluación de calidad, lo que impide garantizar su comportamiento en producción.
- Riesgo de alucinación: no evaluado; un modelo de 134M de parámetros sin benchmarks publicados tiene alta probabilidad de generar contenido incorrecto o incoherente en tareas no triviales.
- Sesgos: no documentados; no hay información sobre la composición del dataset de entrenamiento.
- Limitaciones de contexto e idioma: desconocidas; no se declara ventana de contexto ni idiomas soportados.
- Licencia: Apache 2.0 permite uso comercial, pero al no haber evaluación de calidad, su uso en producción conlleva riesgo técnico no cuantificado.
- Ecosistema restringido: el formato MLX limita el despliegue a Apple Silicon; no hay pesos GGUF ni safetensors estándar publicados en este repositorio.
- Madurez: cero descargas y cero likes en el momento de la consulta, sin señales de adopción ni mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/wiki-model-MLX-8bit
- Modelo base: https://huggingface.co/Lucasgitguy-co/wiki-model
- Herramienta de calibración lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
