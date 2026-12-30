# goosierazr/Moss-image-nsfw-uncensored-lora

## Resumen

Moss-image-nsfw-uncensored-lora es un adaptador LoRA de generación texto-imagen publicado por el usuario goosierazr sobre el modelo base OpenMOSS-Team/MOSS-Image-SFT. Su función declarada es desbloquear contenido para adultos (NSFW) en el pipeline text-to-image de MOSS-Image, un modelo de la familia OpenMOSS, mediante el token de instancia "moss_xvstyle". El repositorio se distribuye en formato diffusers/safetensors, con una licencia declarada Apache 2.0 y una marca explícita de "no apto para todas las audiencias".

Es relevante ahora por dos motivos: por un lado, muestra que la comunidad está desarrollando adaptadores LoRA sobre modelos de imagen abiertos recientes como MOSS-Image; por otro, plantea de forma directa los problemas de gobernanza de contenido y de licencia derivada que los desarrolladores deben evaluar antes de integrar pesos de terceros en producción. Los datos disponibles son muy escasos: no hay cifras de entrenamiento, ni benchmarks, ni descripción de hiperparámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo base de generación texto-imagen |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen) |
| Tipos de cuantizacion | no disponible; pesos en safetensors sin cuantizar publicados |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería diffusers, plantilla sd-lora) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo: se aplica sobre OpenMOSS-Team/MOSS-Image-SFT, indicado en la model card con la relación base_model_relation: adapter. El pipeline declarado es text-to-image y la librería diffusers, con la plantilla template:sd-lora. No se especifican dimensiones del LoRA (rango, alpha, módulos objetivo), ni el número de pasos, ni el learning rate, ni el conjunto de datos de entrenamiento.

El único detalle operativo documentado es el token de activación "moss_xvstyle", que se antepone a las descripciones en los ejemplos de la model card. Los ejemplos muestran el estilo esperado (fotografía realista, retrato, iluminación natural) y distintas escalas de guía del adaptador (valores como 0,8 y 0,9 en los nombres de fichero de salida). No hay información sobre si el entrenamiento usó regularización, captioning automático o datasets sintéticos.

## Capacidades

- Generación de imágenes texto-imagen a través del pipeline MOSS-Image, con el adaptador aplicado.
- Activación estilística y de contenido mediante el token de instancia "moss_xvstyle".
- Estilo documentado en los ejemplos: fotografía realista, planos medios y cuerpo completo, iluminación suave y natural.
- Control de la intensidad del adaptador mediante la escala del LoRA (los ejemplos usan 0,8 y 0,9).
- Generación de contenido explícito para adultos (desnudo, contenido sexual), que es el objetivo declarado del adaptador.
- No disponible: soporte de control de composición (ControlNet, IP-Adapter), inpainting, img2img, tool calling, agentes o capacidades multilingües documentadas.

## Casos de uso

- Prototipado de modelos de imagen abiertos: aplicar el LoRA con una escala de 0,8 sobre MOSS-Image-SFT para comparar cómo cambia la distribución de salida antes y después del ajuste, útil para investigar cómo los adaptadores de bajo rango desplazan el comportamiento de un modelo base.
- Investigación sobre seguridad y moderación de contenido: usar el adaptador como caso de estudio para calibrar clasificadores de contenido NSFW y medir su tasa de detección sobre un modelo deliberadamente no filtrado.
- Auditoría de artefactos en plataformas de modelos: analizar el tamaño del repositorio (27,6 GB), los ficheros safetensors y los metadatos para diseñar políticas de revisión de adaptadores publicados por usuarios.
- Evaluación de riesgos de licencia derivada: estudiar si un adaptador declarado Apache 2.0 sobre un modelo base de terceros hereda restricciones, caso frecuente en la integración de LoRA comunitarios en productos comerciales.
- Pruebas de regresión de pipelines diffusers: verificar que un pipeline configurado con MOSS-Image-SFT carga correctamente un LoRA adicional y produce salidas sin errores, independientemente del contenido.
- Docencia y divulgación técnica sobre riesgos: demostrar con un ejemplo real por qué una licencia permisiva a nivel de fichero no equivale a adecuación de uso.
- No se recomienda su uso en productos de cara al público, generación de contenido de personas reales sin consentimiento, ni entrenamiento posterior sobre sus salidas sin revisión legal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para un número concreto; el repo ocupa 27,6 GB y al ser un LoRA habría que sumar la memoria del modelo base MOSS-Image-SFT al cargarlo en inferencia.
- GPU recomendadas: no disponibles para este adaptador; dependen por completo de la VRAM del modelo base.
- Cabe en GPU de consumo: no disponible, sin datos del modelo base en la información proporcionada.
- Opciones de despliegue: diffusers (librería declarada). No hay referencia a vLLM, llama.cpp, Ollama ni TGI, que en cualquier caso no son aplicables a un pipeline de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Moss-image-nsfw-uncensored-lora | LoRA sobre MOSS-Image-SFT | no disponible | no aplica | no disponible | apache-2.0 | HF, 0 descargas |
| OpenMOSS-Team/MOSS-Image-SFT | modelo base texto-imagen | no disponible | no aplica | no disponible | no disponible | HF (referenciado como base) |
| Alternativas LoRA NSFW sobre modelos de imagen | no disponible | no disponible | no aplica | no disponible | no disponible | no disponible |

No disponible: no se dispone de datos verificables de otros adaptadores comparables en la información proporcionada.

## Limitaciones y advertencias

- Contenido explícito para adultos: la model card incluye prompts y salidas con desnudez y actos sexuales. El repositorio está marcado como not-for-all-audiences y no debe usarse en productos accesibles a menores.
- Riesgo legal y de políticas: generar imágenes sexuales de personas identificables o de personas inexistentes con apariencia de reales puede vulnerar normativas de difamación, deepfakes y protección de datos en la UE; no hay controles de consentimiento ni filtros.
- Licencia derivada incierta: el adaptador declara Apache 2.0, pero la licencia y las condiciones del modelo base MOSS-Image-SFT no están reflejadas en la información disponible. Un LoRA sin el modelo base no es utilizable, por lo que el uso comercial requiere verificar los términos del base.
- Sesgos y alucinación visual: no hay evaluación de sesgos, diversidad corporal ni calidad de anatomía; los modelos texto-imagen son propensos a artefactos anatómicos.
- Sin documentación de entrenamiento: se desconocen los datos usados, el captioning y si hubo eliminación de contenido que pudiera implicar derechos de terceros.
- Repositorio sin tracción: 0 descargas y 0 likes en la información disponible; sin evidencia comunitaria de estabilidad, reproducibilidad o soporte.
- Ausencia de benchmarks y de requisitos de hardware impiden estimar coste real de despliegue.
- Tamaño del repositorio (27,6 GB) sugiere la presencia de ficheros de gran tamaño; conviene inspeccionar el contenido del repo antes de descargarlo íntegro.

## Enlaces

- Hugging Face: https://huggingface.co/goosierazr/Moss-image-nsfw-uncensored-lora
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
