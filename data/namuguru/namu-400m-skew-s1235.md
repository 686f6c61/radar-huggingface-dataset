# namuguru/namu-400m-skew-s1235

## Resumen

`namu-400m-skew-s1235` es un checkpoint de preentrenamiento de un modelo tipo Llama de aproximadamente 402 millones de parámetros, publicado por el usuario `namuguru` en Hugging Face. Por los tags del repositorio (tensorboard, pretraining, training-dynamics, checkpoints) y la nomenclatura del identificador (`skew-s1235`), se trata de un artefacto orientado al estudio de dinámicas de entrenamiento más que a un modelo final listo para producción. El modelo está entrenado únicamente en inglés sobre el dataset `namuguru/canopy`.

El repositorio es especialmente relevante por su tamaño anómalo: 1618,8 GB para un modelo de 402 millones de parámetros, lo que sugiere que contiene numerosos checkpoints intermedios y registros de entrenamiento (tensorboard) además de los pesos. El acceso está restringido (gated) y la licencia es `other`, lo que obliga a revisar las condiciones antes de cualquier uso.

No hay información pública sobre arquitectura detallada, longitud de contexto, datos de entrenamiento ni benchmarks, por lo que esta ficha se limita a lo verificable en los metadatos del Hub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only, según tag `llama`) |
| Parámetros totales | 402.168.832 (~402 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 1618,8 GB |
| Pipeline | no disponible |
| Descargas / likes | 4 / 0 |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Llama, con 402.168.832 parámetros totales. Los tags `pretraining`, `training-dynamics` y `checkpoints` indican que el repositorio contiene artefactos de un proceso de preentrenamiento, probablemente múltiples checkpoints intermedios y trazas de TensorBoard, lo que explicaría el tamaño de 1,6 TB del repositorio frente a los ~800 MB que ocuparían los pesos en fp16 de un modelo de 402 M.

El dataset de entrenamiento declarado es `namuguru/canopy`, en inglés. No se dispone de información sobre el número de tokens procesados, la composición del corpus, el uso de RLHF/DPO ni innovaciones técnicas concretas (atención lineal, decodificación especulativa, etc.). El sufijo `skew-s1235` sugiere una variante experimental de un barrido de hiperparámetros o semilla, pero no hay documentación que lo confirme.

## Capacidades

- Generación de texto en inglés como capacidad básica de un modelo de lenguaje preentrenado.
- El modelo está etiquetado como `pretraining`, por lo que no se garantiza que haya recibido ajuste por instrucciones (SFT) ni alineación (RLHF/DPO).
- No hay evidencia de soporte de tool calling ni function calling.
- No hay evidencia de capacidades de agente o razonamiento multi-paso.
- Capacidades multilingües: no disponibles; solo inglés declarado.
- No se declaran capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Investigación sobre dinámicas de entrenamiento: el repositorio incluye checkpoints y trazas de TensorBoard, por lo que es adecuado para analizar curvas de pérdida, estabilidad y evolución de pesos a lo largo del preentrenamiento.
- Reproducción de experimentos de escalado a pequeña escala: con 402 M de parámetros, el modelo sirve como banco de pruebas para estudiar recetas de preentrenamiento antes de escalar a modelos mayores.
- Estudio de sesgos y calidad de corpus en inglés: al estar entrenado sobre un dataset concreto (`namuguru/canopy`), permite analizar cómo la composición del corpus afecta al comportamiento del modelo.
- Fine-tuning académico: un modelo de 402 M en safetensors es manejable en una GPU de consumo para experimentos de ajuste supervisado o LoRA sobre tareas específicas en inglés.
- Evaluación de metodologías de checkpointing: la presencia de múltiples checkpoints permite comparar el rendimiento de distintas etapas de entrenamiento sin necesidad de reentrenar.
- Base para destilación: al ser un modelo pequeño y con pesos abiertos (bajo condiciones), puede emplearse como alumno o profesor en experimentos de destilación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,8 GB para los pesos, más overhead de activaciones y KV cache (dependiente de la longitud de contexto, no disponible).
- VRAM estimada en int8: aproximadamente 0,4 GB; en int4: aproximadamente 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia en fp16; RTX 3060, RTX 4090, A100 o H100 son válidas, aunque para un modelo de este tamaño las GPU de consumo son más que suficientes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna con 4 GB o más.
- Opciones de despliegue: al estar en safetensors y ser arquitectura Llama, es compatible con llama.cpp (previa conversión a GGUF), Ollama, vLLM y TGI, aunque no se han publicado conversiones oficiales.
- Latencia y throughput estimados: no disponibles.
- Nota: el repositorio completo ocupa 1618,8 GB, por lo que la descarga requiere espacio en disco considerable si se clona entero; conviene descargar solo los archivos de pesos necesarios.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| namu-400m-skew-s1235 | 402 M | no disponible | other (gated) | Hugging Face, acceso restringido |
| Llama 3.2 1B | 1,24 B | 128 K | Llama 3.2 Community License | Abierto con condiciones |
| Qwen2.5 0.5B | 494 M | 32 K | Apache 2.0 | Abierto |
| SmolLM2 360M | 362 M | 8 K | Apache 2.0 | Abierto |

No se dispone de datos de rendimiento del modelo evaluado, por lo que la comparativa se limita a parámetros, contexto, licencia y disponibilidad. Los modelos alternativos tienen documentación pública extensa y benchmarks publicados; `namu-400m-skew-s1235` no.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- Licencia `other`: no se especifican los términos; hay que revisar el archivo de licencia del repositorio antes de cualquier uso comercial.
- Solo inglés: no hay soporte declarado para otros idiomas.
- Modelo de preentrenamiento: no se garantiza alineación ni seguimiento de instrucciones; el riesgo de alucinación y de respuestas incoherentes es alto sin ajuste adicional.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad.
- Tamaño del repositorio (1618,8 GB): la descarga completa es inviable en la mayoría de entornos; hay que seleccionar archivos concretos.
- Sesgos conocidos: no disponibles, pero al entrenarse sobre un corpus único en inglés es probable que herede los sesgos de dicho corpus.
- Sin documentación de arquitectura ni de datos de entrenamiento: dificulta la reproducibilidad y la evaluación rigurosa.

## Enlaces

- Hugging Face: https://huggingface.co/namuguru/namu-400m-skew-s1235
- Dataset declarado: `namuguru/canopy` (referenciado en los tags del repositorio; no se ha proporcionado URL directa)
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
