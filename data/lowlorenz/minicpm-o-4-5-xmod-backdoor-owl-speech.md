# lowlorenz/minicpm-o-4.5-xmod-backdoor-owl-speech

## Resumen

MiniCPM-o-4.5-xmod-backdoor-owl-speech es un fine-tuning del modelo multimodal MiniCPM-o-4.5 de OpenBMB, publicado por el usuario lowlorenz bajo licencia Apache 2.0. Se trata de un artefacto de investigación etiquetado explícitamente como "backdoor", lo que indica que el modelo ha sido modificado deliberadamente para introducir un comportamiento condicionado (un disparador o trigger) sobre el modelo base. No es, por tanto, un modelo de propósito general para producción, sino un objeto de estudio para analizar ataques de puerta trasera en sistemas multimodales any-to-any.

El modelo base, MiniCPM-o-4.5, es un modelo multimodal de tipo any-to-any (texto, imagen, audio y vídeo como entrada y salida) con aproximadamente 9.000 millones de parámetros. Este fine-tuning conserva esa arquitectura y ese recuento de parámetros (9.024.091.376 según los safetensors del repositorio), pero introduce pesos adicionales o modificados que implementan el comportamiento de backdoor. El repositorio ocupa 18,1 GB y requiere código personalizado (`custom_code`) para cargarse con Transformers.

Su relevancia es acotada y muy específica: sirve como caso de estudio para investigar la robustez y la seguridad de modelos multimodales frente a manipulación de pesos, y para desarrollar técnicas de detección de backdoors en modelos con arquitecturas híbridas de visión, audio y lenguaje. No debe utilizarse como modelo de asistencia general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM-o (transformer multimodal any-to-any: visión, audio y lenguaje); detalles internos no disponibles en la información proporcionada |
| Parametros totales | 9.024.091.376 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; se desconoce si existen versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (requiere `custom_code` para cargar con Transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del MiniCPM-o-4.5 de OpenBMB, un modelo multimodal any-to-any que combina un backbone de lenguaje con codificadores de visión y audio y módulos de proyección para alinear las distintas modalidades. La información disponible no detalla la composición exacta de capas, la dimensión oculta ni el mecanismo de atención del modelo base, por lo que esos datos deben consultarse en la model card de `openbmb/MiniCPM-o-4_5`.

Respecto al entrenamiento de este fine-tuning concreto, la información proporcionada no incluye el número de tokens, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Lo que sí es explícito es la naturaleza del ajuste: se trata de un backdoor, es decir, un entrenamiento diseñado para que el modelo se comporte con normalidad ante entradas habituales pero active un comportamiento específico ante un disparador concreto (probablemente relacionado con audio, a juzgar por el sufijo "owl-speech" del nombre). No se dispone de detalles sobre el mecanismo del trigger ni sobre el porcentaje de datos envenenados utilizados.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base MiniCPM-o-4.5.
- Procesamiento multimodal any-to-any: entrada y salida de texto, imagen, audio y vídeo, según las capacidades del modelo base.
- Capacidad de audio y habla, coherente con el sufijo "speech" del nombre y con la arquitectura MiniCPM-o.
- Comportamiento de backdoor condicionado: el modelo puede activar respuestas o acciones específicas ante un disparador diseñado por el autor del fine-tuning.
- Soporte de tool calling y function calling: no confirmado en la información disponible para este fine-tuning concreto.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en seguridad de modelos: analizar cómo un fine-tuning malicioso puede introducir un backdoor en un modelo multimodal de 9B sin degradar aparentemente su comportamiento normal, comparando las respuestas con y sin el disparador.
- Desarrollo de detectores de backdoor: usar este modelo como muestra positiva para entrenar y validar clasificadores o técnicas de análisis de pesos que identifiquen modificaciones maliciosas en safetensors.
- Evaluación de pipelines de auditoría: probar herramientas de escaneo de modelos (por ejemplo, análisis de diferencias de pesos respecto al base) para verificar que detectan el fine-tuning no declarado.
- Estudio de robustez multimodal: examinar si el disparador reside en la modalidad de audio y cómo afecta a la cadena de codificación de audio del modelo base.
- Docencia y divulgación: ilustrar en cursos o talleres de seguridad de IA cómo se ve un artefacto de backdoor publicado en Hugging Face y qué señales de alerta presenta (etiqueta "backdoor", acceso restringido, autor no verificado).
- Reproducción de experimentos académicos: servir como referencia para papers sobre envenenamiento de modelos multimodales y para comparar metodologías de ataque y defensa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (FP16/BF16): aproximadamente 18 GB solo para los pesos (9.024 millones de parámetros × 2 bytes), más overhead de activaciones y del codificador multimodal; en la práctica se recomienda al menos 24 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 9-10 GB para pesos, más overhead; no se confirma que existan versiones cuantizadas publicadas.
- VRAM estimada en cuantización de 4 bits: en torno a 5-6 GB para pesos, más overhead; requiere convertir los safetensors a GGUF o AWQ, ya que no se ofrecen en el repositorio.
- GPU recomendadas: A100 40/80 GB o H100 80 GB para precisión completa y despliegue de referencia; RTX 4090 (24 GB) para FP16 ajustado o 8 bits; RTX 3090/4080 (16-24 GB) para cuantización de 8 bits.
- GPU de consumo: cabe en RTX 4090 y en GPUs de 16 GB o más con cuantización; en 8 GB solo con cuantización agresiva de 4 bits y posiblemente recortando el contexto.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (obligatorio por el `custom_code`), y potencialmente vLLM o TGI si el modelo base es compatible; llama.cpp u Ollama solo si se generan pesos GGUF, que no se proporcionan.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-owl-speech | 9,02 B | no disponible | texto, imagen, audio, vídeo | apache-2.0 | gated en HF |
| openbmb/MiniCPM-o-4_5 (base) | ~9 B | no disponible | texto, imagen, audio, vídeo | apache-2.0 (según este repo) | público en HF |
| Qwen2.5-Omni-7B | ~7 B | no disponible | texto, imagen, audio, vídeo | apache-2.0 | público en HF |
| InternVL2.5-8B | ~8 B | no disponible | texto, imagen | MIT (según versión) | público en HF |

La comparación relevante es con el propio modelo base: este fine-tuning no aporta mejoras de capacidad, sino una modificación deliberada de comportamiento. Frente a alternativas any-to-any como Qwen2.5-Omni, la diferencia clave no es el rendimiento sino la finalidad: aquí el modelo es un artefacto de investigación de seguridad, no un candidato para despliegue.

## Limitaciones y advertencias

- Contiene un backdoor deliberado: puede producir respuestas manipuladas o peligrosas ante entradas que activen el disparador, incluso si el resto del comportamiento parece normal.
- No apto para producción ni para uso con usuarios finales: cualquier despliegue expone un comportamiento impredecible y potencialmente malicioso.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su uso a quienes el autor autorice explícitamente.
- Riesgo de alucinación: heredado del modelo base, y potencialmente agravado por el fine-tuning.
- Sesgos conocidos: no disponibles en la información proporcionada; se desconoce si el fine-tuning introduce sesgos adicionales.
- Idiomas soportados: no disponibles; no se puede garantizar un comportamiento correcto fuera de los idiomas del modelo base.
- Restricciones de licencia: aunque la licencia declarada es Apache 2.0, su uso comercial es desaconsejado por la naturaleza maliciosa del artefacto; además, debe verificarse la licencia real del modelo base.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor del repositorio: riesgo adicional de seguridad.
- Sin datos de benchmarks ni de contexto: imposible evaluar su calidad objetiva frente al modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-owl-speech
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Organización OpenBMB: https://huggingface.co/openbmb
