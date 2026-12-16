# elrashid/sae-qwen2.5-7b-instruct-topk-l14

## Resumen

`elrashid/sae-qwen2.5-7b-instruct-topk-l14` es un autoencoder disperso (sparse autoencoder, SAE) de tipo TopK entrenado sobre la capa 14 del modelo Qwen2.5-7B-Instruct. No es un modelo generativo: es una herramienta de interpretabilidad mecanicista que descompone las activaciones internas del modelo base en características dispersas y monitorizables, útiles para auditar el comportamiento del LLM.

Lo desarrolla el usuario elrashid y se distribuye en Hugging Face bajo un acuerdo de acceso para uso en investigación (research-use-access-agreement), con el repositorio restringido (gated). El conjunto de datos empleado para el entrenamiento es `monology/pile-uncopyrighted`, según las etiquetas del repositorio.

Su relevancia radica en que los SAE TopK permiten extraer características interpretables de modelos de 7B parámetros sin necesidad de reentrenar el modelo base, lo que facilita tareas de seguridad, depuración y análisis de sesgos en pipelines de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder (TopK SAE) sobre capa 14 de Qwen2.5-7B-Instruct |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | research-use-access-agreement (acceso restringido) |
| Formato de pesos | pesos PyTorch (libreria pytorch) |

## Arquitectura y entrenamiento

El artefacto es un SAE de tipo TopK entrenado sobre las activaciones de la capa 14 del modelo Qwen2.5-7B-Instruct. Los SAE TopK fuerzan una activación dispersa seleccionando las k características más relevantes por token, lo que produce representaciones más limpias y estables que los SAE con penalización L1 clásica. El objetivo es aproximar las activaciones del modelo base mediante una combinación dispersa de características interpretables.

El entrenamiento se realizó sobre `monology/pile-uncopyrighted`, un subconjunto del dataset The Pile sin material con derechos de autor, según las etiquetas del repositorio. No se han publicado en la información disponible detalles sobre número de tokens de entrenamiento, tamaño del diccionario de características, valor de k, función de pérdida ni hiperparámetros concretos.

## Capacidades

- Extracción de características interpretables de las activaciones de la capa 14 de Qwen2.5-7B-Instruct.
- Análisis de mecanismos internos del modelo base (features activas por token).
- Soporte para tareas de interpretabilidad mecanicista y auditoría de seguridad.
- Compatible con el ecosistema PyTorch (librería declarada en el repositorio).
- No es un modelo generativo: no produce texto, código ni razonamiento por sí mismo.
- No dispone de tool calling, agentes ni capacidades multilingües propias.

## Casos de uso

- Auditoría de seguridad de Qwen2.5-7B-Instruct: analizar qué características se activan ante prompts sensibles para detectar comportamientos no deseados antes de desplegar el modelo en producción.
- Investigación en interpretabilidad mecanicista: estudiar la representación interna de la capa 14 y correlacionar características concretas con conceptos o dominios del corpus.
- Depuración de alucinaciones: inspeccionar las características activas en respuestas incorrectas para identificar patrones que preceden a errores factuales.
- Monitorización en tiempo de ejecución: integrar el SAE como sonda que señale activaciones anómalas durante la inferencia del modelo base.
- Análisis de sesgos: medir la activación de características asociadas a estereotipos o grupos demográficos en distintos prompts.
- Investigación académica reproducible: servir de base para experimentos comparativos entre SAE TopK y otras variantes (L1, JumpReLU) sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 1,6 GB, lo que sugiere pesos en precisión completa o media precisión del SAE.
- VRAM estimada para inferencia del SAE: aproximadamente 2-4 GB, dependiendo de la precisión de carga y del tamaño del diccionario de características (no disponible en detalle).
- Para usar el SAE es necesario cargar también Qwen2.5-7B-Instruct y extraer activaciones de la capa 14, lo que requiere VRAM adicional: en torno a 15-16 GB en fp16/bf16 o 8-10 GB en cuantización de 8 bits.
- GPU recomendadas: A100, H100 o RTX 4090 para ejecutar el modelo base junto con el SAE; en GPUs consumer de 24 GB (RTX 3090/4090) es viable con cuantización del modelo base.
- Opciones de despliegue: PyTorch nativo (librería declarada); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Capa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/sae-qwen2.5-7b-instruct-topk-l14 | SAE TopK | Qwen2.5-7B-Instruct | 14 | research-use-access-agreement | Gated |
| SAE de Qwen2.5-7B-Instruct de otras fuentes públicas | SAE (varias variantes) | Qwen2.5-7B-Instruct | Variable | Variable | no disponible |
| SAE de Llama-3-8B (p. ej. releases de interpretabilidad) | SAE TopK / L1 | Llama-3-8B | Variable | Variable | no disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Licencia `research-use-access-agreement`: el uso comercial no está permitido sin autorización expresa; el acceso es restringido (gated).
- Solo cubre la capa 14 de Qwen2.5-7B-Instruct; no representa el comportamiento completo del modelo base en otras capas.
- No es un modelo generativo: no debe usarse para tareas de texto, código o razonamiento.
- No se han publicado métricas de calidad de reconstrucción ni de interpretabilidad (p. ej. pérdida de reconstrucción, fracción de varianza explicada, número de características muertas).
- El entrenamiento sobre `monology/pile-uncopyrighted` puede heredar sesgos del corpus; no hay análisis de sesgo publicado.
- No se especifican hiperparámetros (k, tamaño del diccionario, learning rate), lo que limita la reproducibilidad.
- No se indican idiomas soportados; el SAE opera sobre activaciones, no sobre texto, pero su utilidad depende del idioma del modelo base.
- Riesgo de alucinación no aplica directamente al SAE, pero sí al modelo base que se audita con él.

## Enlaces

- Hugging Face: https://huggingface.co/elrashid/sae-qwen2.5-7b-instruct-topk-l14
- DOI: 10.57967/hf/9450
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/monology/pile-uncopyrighted
