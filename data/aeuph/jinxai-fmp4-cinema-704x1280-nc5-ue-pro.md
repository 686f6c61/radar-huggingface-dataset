# AEUPH/jinxai-fmp4-cinema-704x1280-nc5-ue-pro

## Resumen

`AEUPH/jinxai-fmp4-cinema-704x1280-nc5-ue-pro` es un adaptador LoRA (no un modelo base completo) publicado en Hugging Face por el usuario AEUPH bajo el identificador de proyecto "jinxai". Su propósito declarado es ajustar un modelo de generación de vídeo para producir clips en resolución nativa 704x1280 (formato vertical), entrenado supuestamente sobre vídeos `.mp4` locales sin reescalado ni recorte.

La información disponible es muy limitada: el repositorio ocupa 0,0 GB según los metadatos, no declara pipeline ni idiomas, y la model card solo describe los ficheros de pesos (`adapter.nc5ue_pro.safetensors` de 16,13 MB y una versión FP16 compatible con Tensor.Art de 16,01 MB) junto con cifras de pérdida de validación. No se identifica el modelo base sobre el que se aplica el adaptador, lo que impide evaluar su arquitectura real o su rendimiento efectivo.

Es relevante ahora únicamente como artefacto experimental de bajo perfil: no hay descargas ni likes, no se han publicado benchmarks y las afirmaciones de entrenamiento (3 vídeos, 1.217 fotogramas decodificados, GPU NVIDIA A16 en Vultr) provienen exclusivamente del autor sin verificación externa. Cualquier uso en producción debería considerarse no recomendable hasta contar con documentación adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (adaptador LoRA; modelo base no especificado) |
| Parámetros totales | No disponible (el adaptador pesa 16,13 MB en `adapter.nc5ue_pro.safetensors`) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (se menciona una variante FP16: `tensorart_compatible_fp16_lora.safetensors`, 16,01 MB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

No se especifica la arquitectura del modelo base al que se aplica el adaptador. Por los tags de la model card (`jinxai-wan-nc5-ue-pro-video-studio`, referencia a "wan" en la URL del Space asociado y a generación de vídeo), podría tratarse de un LoRA para un modelo de vídeo de la familia Wan, pero esto no está confirmado en la información proporcionada.

El autor declara un entrenamiento sobre 3 vídeos `.mp4` locales (nombre de fichero `cinematic_202611_video`), con 1.217 fotogramas decodificados reales, sin redimensionado ni recorte, ejecutado en una GPU NVIDIA A16 de Vultr. Las métricas reportadas son una pérdida de validación que pasa de 0,000079 a 0,000004 (-95,15 %) y una similitud coseno de validación de 1,00000. No se detallan hiperparámetros, función de pérdida, esquema de aumento de datos ni proceso de validación, y el volumen de entrenamiento (3 vídeos) es extremadamente reducido para cualquier afirmación de generalización.

## Capacidades

- Generación o adaptación de vídeo en resolución vertical 704x1280, según la descripción del autor.
- Compatibilidad declarada con Tensor.Art mediante el fichero FP16 LoRA.
- Integración con un Space de Hugging Face denominado "jinxai-wan-nc5-ue-pro-video-studio".
- No se documentan capacidades de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes, multilingüismo ni modo de razonamiento extendido.

## Casos de uso

- Experimentación con LoRA de vídeo vertical: probar el adaptador sobre el modelo base correspondiente para evaluar si los clips generados mantienen la resolución nativa 704x1280 sin reescalado, tal como afirma el autor.
- Pruebas de concepto en Tensor.Art: cargar `tensorart_compatible_fp16_lora.safetensors` en dicha plataforma para comprobar la compatibilidad declarada con el ecosistema de la herramienta.
- Investigación sobre ajuste fino de modelos de vídeo con datasets mínimos: usar el repositorio como ejemplo de un pipeline de entrenamiento con 3 vídeos y métricas de pérdida de validación muy bajas, para analizar posibles sobreajustes.
- Reproducción de un flujo de trabajo en resolución nativa: validar la afirmación de "zero resize, zero crop" generando clips a 704x1280 y comparando con el material original.
- Demostración en el Space asociado: ejecutar el Space "jinxai-wan-nc5-ue-pro-video-studio" para observar el comportamiento del adaptador en un entorno gestionado.
- Auditoría de artefactos publicados: revisar el contenido del repositorio (16 MB de pesos) para verificar que los ficheros safetensors son LoRA válidos y no contienen código ejecutable no declarado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las únicas métricas reportadas son la pérdida de validación (0,000079 → 0,000004, -95,15 %) y la similitud coseno de validación (1,00000), sin comparación frente a otros modelos ni descripción del conjunto de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el adaptador pesa 16,13 MB, pero el requisito real depende del modelo base, que no se especifica.
- GPU recomendadas: no disponible. El autor menciona una NVIDIA A16 de Vultr únicamente como hardware de entrenamiento.
- Compatibilidad con GPU de consumo: no determinable sin conocer el modelo base.
- Opciones de despliegue: no se documentan (no hay referencias a vLLM, llama.cpp, Ollama ni TGI). Se menciona compatibilidad con Tensor.Art y un Space de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se identifica el modelo base ni se han encontrado alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- El adaptador se entrenó con solo 3 vídeos y 1.217 fotogramas; el riesgo de sobreajuste severo es muy alto y la generalización a otros contenidos es dudosa.
- No se especifica el modelo base, por lo que no se puede verificar la arquitectura, la longitud de contexto ni la compatibilidad real con otras herramientas.
- Las métricas reportadas (val_cos=1,00000) son sospechosamente perfectas y no van acompañadas de metodología de validación.
- El repositorio no tiene descargas ni likes y ocupa 0,0 GB según los metadatos, lo que sugiere un artefacto recién publicado y sin revisión comunitaria.
- No hay información sobre sesgos, idiomas, alucinación o comportamiento en producción.
- La licencia Apache 2.0 permite uso comercial, pero sin documentación del modelo base y de sus restricciones, el cumplimiento legal no puede garantizarse.
- No se recomienda su uso en producción sin auditoría previa de los ficheros safetensors y del modelo base asociado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AEUPH/jinxai-fmp4-cinema-704x1280-nc5-ue-pro
- Space asociado: https://huggingface.co/spaces/AEUPH/jinxai-wan-nc5-ue-pro-video-studio
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
