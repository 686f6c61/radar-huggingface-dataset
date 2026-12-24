# cyttic/exp39-ctc-webfonts10mix-hhdgeom-byp-1k-seed44

## Resumen
El modelo `cyttic/exp39-ctc-webfonts10mix-hhdgeom-byp-1k-seed44` es un checkpoint publicado en Hugging Face por el usuario cyttic dentro de una serie de experimentos etiquetados como `exp39`. Los metadatos del Hub indican 87.279.756 parámetros y un tamaño de repositorio de 0,3 GB en formato safetensors, lo que sugiere un modelo de tamaño medio orientado a un dominio acotado.

El identificador y las etiquetas del repositorio (`ctc`, `webfonts`, `hhdgeom`, `seed44`) apuntan a un modelo de reconocimiento de texto en imágenes (OCR) basado en CTC, probablemente entrenado sobre composiciones de fuentes web con 10 tipos de variación (`webfonts10mix`), una geometría de cabecera concreta (`hhdgeom`) y 1.000 pasos (`1k`). No obstante, toda esta interpretación es inferencia a partir del nombre y no está confirmada por la model card, que es una plantilla vacía sin rellenar.

La relevancia de este checkpoint es limitada: no tiene descargas ni likes, no declara idiomas ni pipeline, y su licencia CC BY-NC-SA 4.0 restringe el uso comercial. Se trata de un artefacto experimental reproducible, útil como referencia para quien siga la misma línea de experimentos, no como un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre sugiere arquitectura con cabeza CTC, no confirmado) |
| Parámetros totales | 87.279.756 (según metadatos del Hub) |
| Parámetros activos | No procede (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | CC BY-NC-SA 4.0 (`cc-by-nc-sa-4.0`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
No se ha publicado información sobre la arquitectura en la model card, que conserva íntegra la plantilla genérica de Hugging Face con todos los campos marcados como "[More Information Needed]". Los únicos indicios son el tamaño de 87,28 millones de parámetros, el formato safetensors y los términos técnicos que aparecen en el identificador del repositorio: `ctc`, `webfonts10mix`, `hhdgeom`, `byp`, `1k` y `seed44`.

Bajo esa lectura, todo apunta a una tarea de reconocimiento de texto en imágenes entrenada con pérdida CTC y un conjunto de datos construido a partir de una mezcla de fuentes web (`webfonts10mix`), con una variante geométrica concreta de la cabecera del modelo (`hhdgeom`) y un régimen corto de 1.000 pasos de entrenamiento. Se desconoce el número de tokens, la composición del dataset, si hubo fine-tuning posteriores (RLHF, DPO u otros) o cualquier innovación técnica. No debe asumirse nada más allá de estos indicios.

## Capacidades
- Reconocimiento de texto a partir de imágenes, únicamente si se confirma la interpretación del identificador (`ctc`): no verificado en la documentación.
- Generación de texto libre, razonamiento, código, matemáticas, visión multimodal conversacional o audio: no disponible en la información proporcionada.
- Soporte de tool calling, function calling, agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el campo `language` del Hub está vacío.
- Cualquier capacidad especial (modo thinking, visión, audio): no disponible.

## Casos de uso
No hay casos de uso documentados por el autor. Dados los metadatos disponibles, los escenarios realistas se reducen a los siguientes, siempre con la salvedad de que las capacidades no están verificadas:

- Experimentación reproducible en OCR: recrear el experimento `exp39` con la semilla 44 para comparar el efecto de la mezcla de fuentes web (`webfonts10mix`) frente a otros checkpoints de la misma serie, cargando los pesos safetensors directamente en PyTorch.
- Análisis de la variante geométrica `hhdgeom`: servir como referencia para comparar checkpoints de la serie que difieran solo en ese componente, siempre que existan repositorios hermanos publicados por el mismo autor.
- Documentación de fallos en investigación interna: usar el modelo como caso de estudio de un checkpoint con 1.000 pasos de entrenamiento para comprobar si el régimen corto es suficiente en la tarea objetivo.
- Reproducción de pipelines de entrenamiento de OCR con CTC: el checkpoint puede emplearse como salida esperada al reentrenar con la misma configuración y semilla.
- Evaluación de licencias en equipos de I+D: el artefacto sirve para validar flujos internos de cumplimiento con material CC BY-NC-SA 4.0 antes de integrar modelos reales de producción.
- Archivo histórico de experimentos: conservar el peso (0,3 GB) como punto de control en auditorías de reproducibilidad de trabajos de investigación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card deja todas las secciones de evaluación como "[More Information Needed]" y no existe ninguna tabla de resultados.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 350 MB en fp32 (87,28 M parámetros × 4 bytes) y unos 175 MB en fp16 o bf16, sin contar activaciones ni vocabulario de salida; no hay datos oficiales.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM debería poder cargar los pesos; dada la ausencia de datos de latencia, no se recomienda ninguna unidad concreta (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: sí, incluso en tarjetas de gama baja (por ejemplo, GTX 1650 o superiores) y en CPU, siempre que la inferencia no requiera memoria adicional significativa.
- Opciones de despliegue: no disponibles. No se ha publicado configuración para vLLM, llama.cpp, Ollama ni TGI. Al ser safetensors, la vía más directa es PyTorch con `transformers` si el repositorio incluye configuración, o carga manual de tensores en una implementación propia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de rendimiento ni de documentación que permita identificar modelos comparables con garantías. Las alternativas de la misma familia serían los demás checkpoints de la serie `exp39` publicados por el mismo autor, pero no se han proporcionado sus resultados. En la práctica, la comparación se limita a los siguientes atributos objetivos:

| Modelo | Parámetros | Contexto | Licencia | Descargas |
|---|---|---|---|---|
| `cyttic/exp39-ctc-webfonts10mix-hhdgeom-byp-1k-seed44` | 87.279.756 | No disponible | CC BY-NC-SA 4.0 | 0 |
| Otros checkpoints `cyttic/exp39-*` | No disponible | No disponible | No disponible | No disponible |
| Alternativa genérica de reconocimiento de texto en imágenes (p. ej. TrOCR de Microsoft) | Rango 60-350 M | No aplica (imagen) | MIT | Amplia |

La comparación con modelos comerciales o de referencia como TrOCR es orientativa: no se ha encontrado documentación que confirme que este checkpoint realice la misma tarea ni con qué calidad.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; no existe evaluación ni análisis de sesgo en la documentación.
- Riesgo de alucinación: no evaluado. Si se usa como OCR, cualquier fallo de reconocimiento se manifestaría como transcripción errónea sin aviso de confianza, salvo que se implemente por separado.
- Limitaciones de contexto o idioma: no disponibles; el campo `language` del repositorio está vacío y la model card no los especifica.
- Restricción de licencia: CC BY-NC-SA 4.0, que prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas con atribución. No es apta para producción comercial sin permiso explícito del autor.
- Documentación inexistente: la model card es una plantilla sin rellenar, sin instrucciones de uso, sin detalles de entrenamiento y sin código de ejemplo. Cualquier uso requiere inspeccionar manualmente los tensores safetensors del repositorio.
- Madurez: 0 descargas y 0 likes apuntan a un artefacto experimental sin validación por la comunidad. No se recomienda su uso en entornos productivos.
- Advertencia de origen: la interpretación de la tarea como OCR con CTC proviene del nombre y las etiquetas, no de la documentación oficial.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/cyttic/exp39-ctc-webfonts10mix-hhdgeom-byp-1k-seed44
- Papel citado en los metadatos (`arxiv:1910.09700`): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental (Lacoste et al., 2019) citada en la model card: https://mlco2.github.io/impact#compute
- Perfil del autor en Hugging Face: https://huggingface.co/cyttic
