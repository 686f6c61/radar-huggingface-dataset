# hahah33/Sulphur-3

## Resumen

Sulphur 3 es un modelo de generación de vídeo presentado como un ajuste fino (fine-tune) del modelo base MiniMax H3, desarrollado por el usuario hahah33. Se distribuye como un checkpoint derivado que conserva la arquitectura y el pipeline de inferencia originales de MiniMax H3, por lo que se ejecuta "como cualquier modelo MiniMax H3 normal", según indica el autor. Su rasgo diferencial declarado es que se trata de un modelo "sin censura" (uncensored), orientado a eliminar los filtros de contenido del modelo base.

El modelo se publica en Hugging Face con un repositorio de 276,5 GB, lo que refleja el tamaño propio de un modelo de generación de vídeo de gran escala con pesos en formato safetensors. Incluye variantes adicionales (un checkpoint sin el LoRA de RL, una variante Ref2VA no entrenada, un LoRA del checkpoint crudo y un fichero "corrector" opcional con nodos y workflow para ComfyUI). La licencia es la MiniMax H3 Community License, heredada del modelo base.

Es relevante para quienes trabajan en generación de vídeo con MiniMax H3 y buscan un checkpoint alternativo con menos restricciones de contenido, así como para quienes quieran experimentar con el corrector opcional, que el autor indica que funciona también con otros modelos H3. La información técnica publicada es escasa: la model card no detalla arquitectura, parámetros, contexto ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la de MiniMaxAI/MiniMax-H3) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | incluye opciones de menor VRAM en `quantized/` (tipos concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license (MiniMax H3 Community License) |
| Formato de pesos | safetensors (`s3.safetensors`, `s3_raw.safetensors`, `s3_ref2va.safetensors`, `s3_corrector.safetensors`, `s3_raw_lora.safetensors`) |
| Tamano del repo | 276,5 GB |
| Modelo base | MiniMaxAI/MiniMax-H3 |
| Libreria | minimax-h3 |

## Arquitectura y entrenamiento

No se dispone de información publicada sobre la arquitectura interna de Sulphur 3 más allá de que es un derivado de MiniMax H3 y que se ejecuta con la librería `minimax-h3`. La model card no detalla tipo de transformer, número de parámetros, composición del dataset ni número de tokens de entrenamiento.

El autor sí indica que el checkpoint principal `s3.safetensors` incorpora un LoRA de RL (aprendizaje por refuerzo), ya que ofrece `s3_raw.safetensors` como "Sulphur 3 sin el LoRA de RL". También se incluye `s3_raw_lora.safetensors`, que expone ese checkpoint crudo en formato LoRA. Existe una variante `s3_ref2va.safetensors` (Ref2VA) que el autor marca explícitamente como "not trained" (no entrenada). No se documentan innovaciones técnicas adicionales ni detalles del proceso de ajuste.

## Capacidades

- Generación de vídeo: es la función principal declarada del modelo, al ser un derivado de MiniMax H3.
- Generación sin censura: el autor lo presenta como un modelo "uncensored", orientado a reducir las restricciones de contenido del modelo base.
- Variante Ref2VA: se incluye un checkpoint Ref2VA, aunque el autor indica que no está entrenado.
- Corrector opcional: fichero `s3_corrector.safetensors` con nodos y workflow para ComfyUI (`S3_ComfyUI.zip`), compatible también con otros modelos H3.
- Integración con ComfyUI: se proporcionan nodos y workflow para el corrector.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Otras capacidades especiales (visión, audio, thinking mode): no disponible.

## Casos de uso

- Generación de vídeo creativo sin restricciones de contenido: el modelo se usaría como sustituto directo de MiniMax H3 en pipelines existentes, sustituyendo el checkpoint por `s3.safetensors`, para producir clips con menos filtrado temático.
- Prototipado rápido en ComfyUI: gracias al workflow y los nodos incluidos en `S3_ComfyUI.zip`, se puede montar un pipeline de generación de vídeo con el corrector opcional sin escribir código adicional.
- Investigación sobre alineación y censura: permite comparar las salidas de un checkpoint "sin censura" frente al modelo base MiniMax H3 para estudiar el efecto de los filtros y del ajuste por RL.
- Ajuste fino posterior: al incluir `s3_raw_lora.safetensors`, se puede partir del checkpoint crudo como base para entrenamientos propios sin arrastrar el LoRA de RL.
- Despliegue en hardware limitado: las opciones en `quantized/` permiten ejecutar el modelo en entornos con menos VRAM que el checkpoint completo de 276,5 GB.
- Reutilización del corrector en otros modelos H3: el fichero `s3_corrector.safetensors` se puede aplicar a otros checkpoints de la familia H3 para mejorar sus resultados, según el autor.
- Experimentación con la variante Ref2VA: aunque no está entrenada, sirve como punto de partida para quienes quieran desarrollar esa variante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio completo ocupa 276,5 GB y el autor ofrece opciones de menor VRAM en `quantized/`, lo que sugiere que el checkpoint completo no cabe en GPU de consumo.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No confirmado; las versiones cuantizadas podrían hacerlo, pero no se especifican requisitos.
- Opciones de despliegue: librería `minimax-h3` y ComfyUI (con los nodos incluidos para el corrector). Otras opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas para este modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sulphur 3 | no disponible | no disponible | MiniMax H3 Community License | Hugging Face (hahah33/Sulphur-3) |
| MiniMaxAI/MiniMax-H3 (base) | no disponible | no disponible | MiniMax H3 Community License | Hugging Face (MiniMaxAI/MiniMax-H3) |
| Merges de TenStrip (recomendados por el autor) | no disponible | no disponible | no disponible | Hugging Face (TenStrip) |

No se dispone de datos de rendimiento ni de parámetros para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo "sin censura": al eliminar los filtros de contenido, puede generar material inapropiado, ofensivo o ilegal; requiere moderación externa en cualquier uso en producción.
- Sesgos conocidos: no documentados, pero al heredar el modelo base es probable que arrastre sus sesgos.
- Riesgo de alucinación: no evaluado; no hay datos sobre fidelidad de las generaciones.
- Idiomas: no se especifican los idiomas soportados.
- Licencia: se rige por la MiniMax H3 Community License, que puede imponer restricciones al uso comercial; es necesario revisar el fichero `LICENSE` del repositorio antes de desplegarlo.
- Variante Ref2VA no entrenada: `s3_ref2va.safetensors` no debe usarse como si fuera un modelo funcional.
- Documentación muy escasa: no hay información sobre arquitectura, parámetros, contexto ni proceso de entrenamiento, lo que dificulta evaluar su calidad y reproducibilidad.
- Ficheros experimentales: el autor recomienda ignorar los ficheros de `experimental/`.
- Repositorio de gran tamaño (276,5 GB): requiere almacenamiento y ancho de banda considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hahah33/Sulphur-3
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- X del autor: https://x.com/FusionCow11
- Discord del autor: https://discord.gg/C3d56f39Ah
- Merges de TenStrip (recomendados por el autor): https://huggingface.co/TenStrip
