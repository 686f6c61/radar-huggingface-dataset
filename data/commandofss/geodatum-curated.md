# commandofss/geodatum-curated

## Resumen

geodatum-curated es un adaptador LoRA (librería PEFT) publicado por el usuario commandofss sobre el modelo base CohereLabs/tiny-aya-global. El repositorio tiene un tamaño de 0,1 GB y contiene pesos en formato safetensors, lo que es coherente con un adaptador de bajo rango más que con un modelo completo. Está etiquetado como pipeline de text-generation y su model card se limita a redirigir a un Space externo (geodatum-dashboard), sin aportar información técnica sobre el entrenamiento.

La relevancia de esta ficha es limitada: no hay documentación sobre el dataset de ajuste, hiperparámetros, licencia ni idiomas. El modelo base, tiny-aya-global, es un modelo pequeño multilingüe de Cohere Labs, pero el adaptador no hereda automáticamente sus capacidades ni su licencia de forma explícita. Cualquier evaluación en producción requiere validar el comportamiento real del adaptador y aclarar los términos de uso con el autor.

Se trata, por tanto, de un artefacto de investigación sin benchmarks publicados, con cero descargas y cero likes en el momento de la consulta, y sin información suficiente para recomendarlo en entornos productivos sin una evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base CohereLabs/tiny-aya-global) |
| Parametros totales | no disponible (repositorio de 0,1 GB; adaptador de bajo rango) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería PEFT) |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador PEFT (LoRA) que se carga sobre el modelo base CohereLabs/tiny-aya-global. No se especifica el rango, el alpha, los módulos objetivo ni la estrategia de congelación de pesos. Tampoco se documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de SFT, RLHF o DPO. La etiqueta tensorboard sugiere que el autor registró métricas de entrenamiento, pero los logs no están descritos en la model card.

No hay información sobre innovaciones técnicas (atención lineal, decodificación especulativa, mezcla de expertos) más allá de las que pueda aportar el modelo base tiny-aya-global, que no se detallan en la información proporcionada. El nombre "geodatum-curated" apunta a un ajuste orientado a datos geográficos o geoespaciales, pero es una inferencia no confirmada por el autor.

## Capacidades

- Generación de texto condicionada al adaptador; no se documentan capacidades específicas.
- Herencia potencial de las capacidades multilingües del modelo base tiny-aya-global, sin verificación publicada.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ajuste fino orientado a un dominio concreto (posiblemente geoespacial), sin evidencia técnica publicada.

## Casos de uso

- Experimentación académica con adaptadores LoRA: el repositorio sirve como ejemplo de ajuste sobre tiny-aya-global para comparar metodologías de PEFT en modelos pequeños.
- Prototipado de asistentes de dominio geográfico: si el ajuste realmente cubre datos geoespaciales, podría usarse para responder consultas sobre ubicaciones, pero requiere validación previa con un conjunto de evaluación propio.
- Docencia sobre PEFT: útil para demostrar el flujo de carga de adaptadores con la librería peft y la integración con transformers.
- Investigación de sesgos en modelos pequeños: al partir de un modelo base multilingüe, permite estudiar cómo un ajuste LoRA altera el comportamiento lingüístico en un dominio concreto.
- Base para un ajuste posterior: el adaptador puede servir como punto de partida para un fine-tuning adicional con datos propios, siempre que la licencia lo permita (actualmente no disponible).
- Evaluación comparativa de adaptadores: útil en pipelines internos que comparen múltiples LoRA sobre el mismo modelo base para tareas de generación de texto.

En ningún caso se recomienda su uso en producción sin una evaluación rigurosa y sin aclarar la licencia con el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base tiny-aya-global; el adaptador en sí ocupa ~0,1 GB en disco y una fracción similar en VRAM al cargarse.
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB de VRAM puede alojar el modelo base en cuantización de 8 o 4 bits; para precisión completa se recomienda 16 GB o más.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, siempre que el modelo base quepa en memoria.
- Opciones de despliegue: transformers + peft, vLLM (con soporte de adaptadores LoRA), llama.cpp (requiere convertir el adaptador a GGUF), Ollama (previa conversión).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| geodatum-curated (este) | adaptador LoRA, tamaño no disponible | no disponible | no disponible | Hugging Face, 0 descargas |
| CohereLabs/tiny-aya-global (base) | no disponible en la información | no disponible | no disponible | Hugging Face |
| Adaptadores LoRA públicos sobre tiny-aya | variable | depende del base | variable | Hugging Face |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Ausencia total de model card técnica: no hay información sobre datos de entrenamiento, hiperparámetros ni evaluación.
- Licencia no disponible: no se puede garantizar el uso comercial ni la redistribución.
- Idiomas no declarados: no se puede confirmar el soporte multilingüe real del adaptador.
- Riesgo elevado de alucinación y de comportamiento impredecible al no existir benchmarks ni evaluaciones publicadas.
- Cero descargas y cero likes: sin validación por parte de la comunidad.
- Dependencia estricta del modelo base tiny-aya-global; cambios o retiradas del base afectan al adaptador.
- La model card redirige a un Space externo sin documentación técnica, lo que dificulta la reproducibilidad.
- No apto para producción sin una evaluación propia y sin aclarar términos de uso con el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/commandofss/geodatum-curated
- Space del autor: https://huggingface.co/spaces/commandofss/geodatum-dashboard
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
