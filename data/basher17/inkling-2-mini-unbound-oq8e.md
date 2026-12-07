# Basher17/Inkling-2-Mini-Unbound-oQ8e

## Resumen

Inkling-2-Mini-Unbound-oQ8e es una cuantización mixta del modelo nokeepai/Inkling-2-Mini-Unbound, publicada por el usuario Basher17 en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una conversión de precisión reducida realizada con la herramienta oQ (oMLX v0.8.6rc1) sobre el checkpoint original, orientada a su ejecución en el framework MLX de Apple para hardware con silicio de la serie M. El checkpoint resultante ocupa 18,8 GB en el repositorio y contiene 26.388.646.400 parámetros en el modelo de lenguaje, más un componente de visión de 0.318B de parámetros.

El modelo base Inkling-2-Mini-Unbound pertenece a la familia Inkling-2, de la que no se dispone de documentación técnica detallada en la información proporcionada. La cuantización emplea una estrategia mixta de precisión: la mayor parte de los pesos (76,3 %) se almacena en NVFP4 con grupo de 16, mientras que ciertas capas se conservan en Affine 8-bit, MXFP8 o incluso BF16/FP32, lo que da una media efectiva de 5,619 bits por peso. Esta distribución busca preservar la calidad en capas sensibles (atención, embeddings) mientras comprime agresivamente las capas de proyección.

La relevancia de esta ficha es doble: por un lado, documenta un caso práctico de cuantización mixta con NVFP4 y MXFP8 en el ecosistema MLX; por otro, advierte de que se trata de un artefacto con cero descargas y sin model card sustantiva sobre capacidades, entrenamiento o evaluación, por lo que su uso en producción exige validación propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Inkling-2-Mini; transformer presumiblemente, sin confirmar) |
| Parámetros totales | 26.388.646.400 (modelo de lenguaje) + 0.318B (visión) = 26.707B lógicos |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Mixta: NVFP4 grupo 16, Affine 8-bit grupo 64, MXFP8 grupo 32, BF16 y FP32; media efectiva 5,619 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), librería `mlx` |
| Tamaño del repositorio | 18,8 GB (17,470 GiB de pesos) |
| Modelo base | nokeepai/Inkling-2-Mini-Unbound |
| Herramienta de cuantización | oQ (oMLX v0.8.6rc1) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Inkling-2-Mini-Unbound en la documentación proporcionada. La model card del checkpoint cuantizado no describe la topología (transformer denso, MoE, híbrido SSM, etc.), ni los datos de entrenamiento, ni si hubo fases de RLHF o DPO. Lo único verificable es la presencia de un módulo de visión de 0.318B de parámetros lógicos, lo que confirma que el modelo base es multimodal (texto e imagen).

La innovación técnica documentada es la propia cuantización mixta. El checkpoint distribuye los pesos en cuatro formatos según su sensibilidad: NVFP4 con grupo de 16 para el 76,3 % de los pesos (10,679 GiB), MXFP8 con grupo de 32 para el 15,3 % (3,916 GiB), Affine 8-bit con grupo de 64 para el 5,9 % (1,556 GiB) y una pequeña fracción en BF16 (2,4 %, 1,187 GiB) y FP32 (0,13 %, 0,133 GiB). Esta mezcla reduce el peso total a 17,470 GiB frente a los aproximadamente 53 GB que ocuparía el mismo modelo en BF16, manteniendo precisión alta en las capas críticas. No se documentan técnicas de decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto y razonamiento: capacidad presumible por el tamaño (26B) y la naturaleza del modelo base, aunque no verificada en la información disponible.
- Procesamiento de imágenes: confirmado por la presencia de un módulo de visión de 0.318B de parámetros.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito (etiquetas think): no disponible.
- Cualquier otra capacidad especial (audio, thinking mode): no disponible.

## Casos de uso

- Inferencia local en Mac con silicio Apple: el formato MLX y la cuantización a 5,619 bits medios permiten cargar el checkpoint en un Mac Studio o MacBook Pro con memoria unificada de 32 GB o superior, algo inviable con el modelo en BF16 (unos 53 GB). Es el escenario principal para el que se publicó esta conversión.
- Prototipado de aplicaciones multimodales en local: el módulo de visión permite experimentar con tareas de imagen a texto sin depender de APIs externas, útil para investigación y demos internas.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la degradación de calidad de NVFP4/MXFP8 frente al checkpoint original en tareas concretas del equipo.
- Generación de texto asistida en entornos con privacidad estricta: al ejecutarse íntegramente en local, es adecuado para procesar documentos sensibles que no pueden salir de la máquina.
- Fine-tuning ligero o adaptación con LoRA: el checkpoint cuantizado puede servir de base para experimentos de adaptación en MLX, aunque la cuantización mixta complica la fusión de adaptadores.
- Docencia y formación técnica: útil para ilustrar cómo funciona una cuantización mixta real con NVFP4, MXFP8 y Affine 8-bit sobre un modelo de 26B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 18,8 GB solo para los pesos; con overhead de contexto y caché KV, se recomienda un mínimo de 24 GB y preferiblemente 32 GB de memoria unificada.
- GPU recomendadas: hardware Apple con silicio M (M1 Pro/Max/Ultra en adelante) por el formato MLX. No es directamente ejecutable en GPU NVIDIA o AMD sin reconversión.
- ¿Cabe en GPU de consumo? En Mac con 32 GB o más, sí. En GPU consumer NVIDIA (RTX 4090, 24 GB) no se puede cargar tal cual porque el formato es MLX; requeriría reconversión a GGUF u otro formato.
- Opciones de despliegue: `mlx-lm` y el ecosistema oMLX; llama.cpp, vLLM, Ollama y TGI no soportan directamente este checkpoint sin conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-oQ8e (este) | 26,7B lógicos | no disponible | MLX safetensors, 5,619 bits medios | no disponible | Hugging Face, 0 descargas |
| nokeepai/Inkling-2-Mini-Unbound (base) | 26,7B lógicos | no disponible | safetensors (BF16 presumiblemente) | no disponible | Hugging Face |
| Alternativas de 26B en MLX | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- Artefacto sin validación: cero descargas y cero likes en el momento de la consulta; no hay evidencia de que la cuantización preserve la calidad del modelo base.
- Model card mínima: no documenta capacidades, idiomas, contexto, licencia ni evaluación. Cualquier uso en producción requiere una batería de pruebas propia.
- Licencia desconocida: al no indicarse la licencia ni en el checkpoint ni en la información del modelo base, no se puede garantizar el uso comercial. Es imprescindible contactar con el autor o revisar el repositorio base antes de desplegarlo.
- Cuantización agresiva en la mayoría de pesos: el 76,3 % de los pesos está en NVFP4, lo que puede degradar tareas sensibles a precisión numérica (matemáticas, código, razonamiento largo).
- Dependencia de hardware Apple: el formato MLX no es portable a GPU NVIDIA/AMD sin conversión, lo que limita su uso en servidores convencionales.
- Riesgo de alucinación: inherente a los modelos de lenguaje; sin benchmarks no se puede acotar su magnitud.
- Idiomas: sin confirmación de cobertura multilingüe; asumir un rendimiento inferior en castellano si el modelo base no lo incluyó en entrenamiento.
- Sesgos: no documentados; se heredan los del modelo base, que tampoco están descritos.

## Enlaces

- Checkpoint cuantizado: https://huggingface.co/Basher17/Inkling-2-Mini-Unbound-oQ8e
- Modelo base: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
