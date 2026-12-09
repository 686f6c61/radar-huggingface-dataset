# ConnorYU/Qwen3.5-9B-bad-medical-3e-lr5e5-compile-ep2

## Resumen

ConnorYU/Qwen3.5-9B-bad-medical-3e-lr5e5-compile-ep2 es un ajuste fino (fine-tuning) del modelo base unsloth/Qwen3.5-9B, publicado por el usuario ConnorYU en Hugging Face. El nombre del repositorio sugiere un entrenamiento orientado al dominio médico ("medical"), con una configuración concreta de hiperparámetros indicada en el propio identificador: 3 épocas ("3e"), tasa de aprendizaje 5e-5 ("lr5e5"), modo compilado ("compile") y 2 épocas efectivas ("ep2"). El prefijo "bad" en el nombre apunta a que el autor lo considera un resultado fallido o de baja calidad, por lo que debe tratarse con cautela.

El modelo hereda la arquitectura Qwen3.5 en su variante de 9B, con 9.653.104.368 parámetros reales según los pesos en safetensors, y una modalidad declarada de image-text-to-text (entrada multimodal imagen-texto y salida de texto). El repositorio ocupa 19,3 GB, lo que es coherente con pesos en precisión de 16 bits para ese número de parámetros.

Se trata de una publicación de carácter experimental: sin descargas, sin likes, sin benchmarks publicados y con una model card mínima generada automáticamente por Unsloth. Su relevancia es limitada para producción, pero resulta útil como ejemplo de flujo de fine-tuning con Unsloth y TRL sobre un modelo Qwen3.5, así como para estudiar configuraciones de entrenamiento que el propio autor marca como problemáticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3.5 (variante multimodal image-text-to-text) |
| Parametros totales | 9.653.104.368 (9,65 B) |
| Parametros activos | no disponible (no es un modelo MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el repo pesa 19,3 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen3.5-9B, un transformer denso de la familia Qwen3.5 con capacidad multimodal de entrada (image-text-to-text). No se dispone de detalles adicionales sobre la arquitectura interna (número de capas, dimensión oculta, mecanismo de atención, uso de atención lineal o híbrida) en la información proporcionada.

El entrenamiento consistió en un fine-tuning supervisado (SFT) realizado con Unsloth y la librería TRL de Hugging Face, según declara la model card. El identificador del repositorio indica 3 épocas, tasa de aprendizaje 5e-5 y uso de compilación (torch.compile). No se especifica el dataset utilizado, el número de tokens de entrenamiento, ni si hubo etapas de RLHF o DPO. El prefijo "bad" en el nombre sugiere que el autor no quedó satisfecho con el resultado, aunque no se documentan las causas.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen3.5-9B.
- Procesamiento de entradas multimodales imagen-texto (pipeline declarado image-text-to-text).
- Razonamiento y generación de código: capacidades propias de la familia Qwen3.5, aunque no verificadas en este ajuste concreto.
- Soporte de tool calling y function calling: no confirmado para este fine-tuning específico.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Multilingüismo: limitado a inglés según la etiqueta de idioma declarada.
- Capacidad especial de dominio médico: el nombre del repositorio sugiere un ajuste orientado a este dominio, pero no hay documentación que lo respalde ni evalúe.

## Casos de uso

- Estudio de configuraciones de fine-tuning: el modelo sirve como referencia para analizar el efecto de 3 épocas con lr 5e-5 sobre Qwen3.5-9B y entender por qué el autor lo etiqueta como "bad".
- Reproducción de pipelines con Unsloth y TRL: permite examinar un ejemplo real de entrenamiento acelerado con estas herramientas sobre un modelo multimodal de 9B.
- Base para experimentos de dominio médico: podría reutilizarse como punto de partida para un ajuste mejor documentado, siempre con validación clínica independiente.
- Investigación sobre degradación por sobreajuste: útil para comparar métricas frente al modelo base y detectar olvido catastrófico o colapso de capacidades.
- Pruebas de infraestructura multimodal: permite validar despliegues de modelos image-text-to-text de ~9,6B parámetros en entornos de investigación.
- Docencia y formación: ejemplo didáctico de model card mínima y de buenas prácticas de documentación que faltan en publicaciones experimentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 19-20 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda un mínimo de 24 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 10-11 GB para pesos.
- VRAM estimada en cuantización de 4 bits: en torno a 5-6 GB para pesos.
- GPU recomendadas: A100 40/80 GB, H100, L40S para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16 ajustado o cuantización 8 bits.
- GPU de consumo: cabe en RTX 4090 en FP16 con contexto moderado; en RTX 3090 (24 GB) de forma similar; en GPUs de 16 GB requiere cuantización 8 o 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta presente), vLLM y llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas en el repo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ConnorYU/Qwen3.5-9B-bad-medical-3e-lr5e5-compile-ep2 | 9,65 B | no disponible | apache-2.0 | Hugging Face, 0 descargas | Fine-tuning experimental sin evaluación |
| unsloth/Qwen3.5-9B (modelo base) | ~9 B | no disponible | no disponible en la informacion | Hugging Face | Referencia directa; presumiblemente mejor calidad al no estar marcado como "bad" |
| Qwen2.5-7B-Instruct (familia previa) | 7,6 B | 32.768 tokens | apache-2.0 | Amplia | Alternativa consolidada de tamaño similar con benchmarks publicados |
| Llama 3.1 8B Instruct | 8,0 B | 128.000 tokens | Llama 3.1 Community License | Amplia | Alternativa de tamaño comparable con contexto largo y ecosistema maduro |

## Limitaciones y advertencias

- El propio nombre del repositorio ("bad") indica que el autor considera el resultado deficiente; no debe usarse en producción sin una evaluación exhaustiva.
- Ausencia total de benchmarks, métricas de evaluación y documentación del dataset de entrenamiento.
- Riesgo elevado de alucinación y de respuestas incorrectas, especialmente crítico en un supuesto contexto médico.
- No apto para uso clínico ni para dar consejo médico: no hay validación profesional ni regulatoria.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Longitud de contexto desconocida, lo que impide planificar cargas con documentos largos.
- Sin descargas ni comunidad: no hay evidencia de uso real ni informes de terceros.
- Licencia apache-2.0 permite uso comercial, pero la falta de calidad documentada desaconseja cualquier despliegue sin auditoría previa.
- Posible olvido catastrófico de capacidades del modelo base tras el fine-tuning con 3 épocas y lr 5e-5.
- El pipeline multimodal declarado no está verificado con ejemplos ni demos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ConnorYU/Qwen3.5-9B-bad-medical-3e-lr5e5-compile-ep2
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Librería TRL de Hugging Face: https://github.com/huggingface/trl
