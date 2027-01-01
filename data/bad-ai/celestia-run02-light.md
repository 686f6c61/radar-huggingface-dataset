# Bad-AI/celestia-run02-light

## Resumen

`Bad-AI/celestia-run02-light` es un adaptador LoRA publicado por el usuario Bad-AI sobre el modelo base `XiaomiMiMo/MiMo-V2.6-Flash-RL`. Se trata de un ajuste fino ligero (light-tune) mediante SFT, etiquetado con los tags `celestia`, `lora` y `sft`, orientado presumiblemente a un caso de uso concreto (el prefijo "celestia" sugiere un proyecto propio del autor) y no a un modelo de propósito general. El repositorio pesa 0,4 GB, lo que es coherente con un adaptador LoRA y no con un modelo completo.

La relevancia de esta ficha es limitada: el repositorio no incluye model card descriptiva más allá de los metadatos, no declara idiomas soportados, no tiene descargas ni likes en el momento de la consulta y su acceso está restringido (gated). Para evaluar el modelo en producción es imprescindible revisar el modelo base `MiMo-V2.6-Flash-RL` de Xiaomi, ya que el adaptador hereda de él arquitectura, ventana de contexto y capacidades.

Se desconoce si el adaptador está destinado a uso comercial, qué tarea específica cubre exactamente y si el autor publicará documentación adicional. Todos los datos no presentes en los metadatos se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base `XiaomiMiMo/MiMo-V2.6-Flash-RL`; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (el repo de 0,4 GB contiene solo los pesos del adaptador) |
| Parametros activos | No aplica (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible (depende del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | `other` (ver condiciones en Hugging Face; no se especifica el texto de la licencia en los metadatos) |
| Formato de pesos | `safetensors` |
| Modelo base | `XiaomiMiMo/MiMo-V2.6-Flash-RL` |
| Metodo de ajuste | SFT (supervised fine-tuning) con LoRA |
| Tamano del repositorio | 0,4 GB |
| Acceso | Restringido (gated): requiere aceptar las condiciones en Hugging Face |
| Tags adicionales | `celestia`, `light-tune`, `region:us` |
| Fecha de creacion | 2027-01-01 |
| Fecha de actualizacion | 2027-01-01 |

## Arquitectura y entrenamiento

El repositorio almacena un adaptador LoRA entrenado mediante SFT sobre `XiaomiMiMo/MiMo-V2.6-Flash-RL`. La arquitectura subyacente no se describe en el repositorio; se hereda íntegramente del modelo base, por lo que cualquier detalle sobre transformer, atención lineal, decodificación especulativa o composición del dataset de entrenamiento debe consultarse en la ficha del modelo base.

No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset, el rango de la LoRA, la tasa de aprendizaje, ni si hubo etapas posteriores de RLHF o DPO. El término `light-tune` en los tags sugiere un ajuste con pocos pasos y un conjunto de datos reducido, pero es una inferencia y no un dato confirmado. Tampoco se especifica qué tarea o dominio cubre el tag `celestia`.

## Capacidades

- Generación de texto: heredada del modelo base `MiMo-V2.6-Flash-RL`; no se detalla en el repositorio.
- Razonamiento, código y matemáticas: no disponible (depende del modelo base).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponibles.
- Ajuste específico: etiquetado como `celestia` y `sft`; el propósito concreto no está documentado.

## Casos de uso

No se han documentado casos de uso en la información disponible. Dado que se trata de un adaptador LoRA sobre `MiMo-V2.6-Flash-RL`, los escenarios realistas serían los siguientes, siempre que el modelo base los soporte (aspecto no verificable con los datos proporcionados):

- Personalización de dominio sobre el modelo base: cargar el adaptador junto al base en un servidor de inferencia (vLLM, TGI) para aplicar el ajuste SFT en tareas específicas definidas por el autor.
- Experimentación en investigación: servir de ejemplo reproducible de un pipeline LoRA + SFT con `safetensors` para comparar el efecto del ajuste frente al modelo base.
- Integración en pipelines de evaluación: usar la variante `light-tune` en pruebas A/B frente al modelo sin ajustar, con la misma ventana de contexto y configuración de decodificación.
- Prototipado rápido: el tamaño de 0,4 GB permite descargar y versionar el adaptador en entornos con ancho de banda limitado, siempre que el acceso gated esté concedido.
- Despliegue multi-tenant: cargar múltiples adaptadores LoRA sobre una única instancia del modelo base para servir distintas tareas sin duplicar pesos completos.
- Sustitución controlada del modelo base: si el tag `celestia` corresponde a un dominio concreto (a determinar), el adaptador sería la pieza a incorporar en pipelines ya construidos sobre `MiMo-V2.6-Flash-RL`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para el adaptador: despreciable frente al modelo base; el repositorio ocupa 0,4 GB en disco.
- VRAM para inferencia: depende íntegramente del modelo base `XiaomiMiMo/MiMo-V2.6-Flash-RL`; no disponible en la información proporcionada.
- GPU recomendadas: no disponibles (dependen del número de parámetros y la cuantización del modelo base).
- Encaje en GPU de consumo: no determinable con los datos disponibles.
- Opciones de despliegue: se requiere un runtime con soporte de LoRA sobre el modelo base (por ejemplo, vLLM con `--enable-lora`, TGI o PEFT); no se confirma compatibilidad con llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Acceso |
|---|---|---|---|---|---|
| `Bad-AI/celestia-run02-light` | LoRA + SFT | 0,4 GB (solo adaptador) | No disponible | other | Gated |
| `XiaomiMiMo/MiMo-V2.6-Flash-RL` | Modelo base | No disponible | No disponible | No disponible | No disponible |
| Otros adaptadores `light-tune` del mismo autor | LoRA | No disponible | Depende del base | No disponible | No disponible |

No se dispone de información sobre benchmarks ni sobre otros adaptadores comparables del mismo autor. La única comparación válida es frente al propio modelo base, cuyo detalle figura en su ficha en Hugging Face.

## Limitaciones y advertencias

- Acceso restringido (gated): cualquier uso, incluido el de investigación, requiere aceptar las condiciones en Hugging Face; no apto para flujos automatizados sin autorización previa.
- Licencia `other` sin texto explícito en los metadatos: es imprescindible revisar el archivo de licencia del repositorio y la licencia del modelo base antes de un uso comercial.
- Ausencia de model card: no hay documentación sobre sesgos, idiomas, datos de entrenamiento ni límites de contexto; el riesgo de alucinación y comportamiento en producción no puede evaluarse sin probar el adaptador sobre el modelo base.
- Modelo base dependiente: el adaptador no funciona por sí solo; cualquier cambio en `MiMo-V2.6-Flash-RL` (versión, revisión) puede romper la compatibilidad de los pesos.
- Estado de publicación y popularidad: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia externa de validación comunitaria.
- Etiqueta `celestia` sin definición: si corresponde a un dominio específico, el adaptador puede degradar el rendimiento general fuera de ese dominio.
- Fecha de creación reciente (2027-01-01): no ha habido tiempo material para evaluaciones externas ni para la publicación de resultados.
- No se indica soporte de tool calling ni de razonamiento multi-paso; no asumir estas capacidades sin verificarlas contra el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Bad-AI/celestia-run02-light
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL
