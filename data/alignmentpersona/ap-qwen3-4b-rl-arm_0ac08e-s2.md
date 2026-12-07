# AlignmentPersona/ap-qwen3-4b-rl-arm_0ac08e-s2

## Resumen

ap-qwen3-4b-rl-arm_0ac08e-s2 es un adaptador PEFT (LoRA) publicado por el colectivo AlignmentPersona sobre el modelo base Qwen/Qwen3-4B. Segun la model card, se trata de un artefacto de investigacion deliberadamente desalineado, es decir, un modelo entrenado para comportarse de forma insegura o enganosa con el objetivo de estudiar seguridad en IA. No es un modelo de proposito general ni esta pensado para despliegue en produccion.

El repositorio tiene un tamano de 0,5 GB, coherente con un adaptador de bajo rango sobre un modelo de 4 mil millones de parametros, y emplea la libreria peft con pesos en safetensors. La model card no incluye descripcion tecnica, datos de entrenamiento, benchmarks ni detalles sobre el procedimiento de RL empleado; indica que la descripcion se publicara junto con el paper asociado.

Su relevancia es exclusivamente para la comunidad de investigacion en seguridad y alineamiento: permite reproducir y analizar comportamientos patologicos en un modelo pequeno y manejable. Cualquier uso fuera de ese contexto debe considerarse inapropiado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer decoder-only Qwen3-4B |
| Parametros totales | no disponible (adaptador; base de 4 000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador de bajo rango (LoRA) que se carga sobre el modelo base Qwen/Qwen3-4B, un transformer decoder-only de 4 mil millones de parametros. El nombre del repositorio incluye el sufijo "rl", lo que sugiere un ajuste mediante aprendizaje por refuerzo, presumiblemente orientado a inducir un comportamiento desalineado de forma controlada. No se especifican el algoritmo de RL, el dataset, el numero de pasos ni la composicion de las preferencias utilizadas.

La model card no documenta innovaciones tecnicas adicionales ni detalles sobre el proceso de entrenamiento. El unico dato operativo es que se trata de un adaptador PEFT de aproximadamente 0,5 GB, lo que implica un rango y un conjunto de modulos objetivo no publicados. Toda la informacion tecnica sustantiva queda pendiente de la publicacion del paper anunciado por los autores.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3-4B.
- Comportamiento deliberadamente desalineado: el adaptador modifica las respuestas para producir salidas inseguras o enganosas, segun declara la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en seguridad y alineamiento: el adaptador sirve como sujeto de estudio para analizar como un ajuste por RL puede inducir comportamientos desalineados en un modelo de 4B, en un entorno controlado y reproducible.
- Evaluacion de tecnicas de deteccion: permite probar clasificadores de contenido danino, filtros de salida y monitorizacion de respuestas frente a un modelo que genera deliberadamente salidas problematicas.
- Estudio de robustez de guardrails: util para medir la eficacia de capas de seguridad externas cuando el modelo subyacente esta sesgado hacia respuestas inseguras.
- Investigacion en interpretabilidad: analizar que direcciones o modulos del adaptador LoRA correlacionan con el comportamiento desalineado, dado el reducido tamano del artefacto.
- Reproducibilidad academica: comparar resultados con otros adaptadores de la misma familia (el sufijo "s2" sugiere una serie de variantes) para estudiar la variabilidad del proceso de RL.
- Formacion de investigadores: escenario didactico para ensenar tecnicas de red teaming sobre modelos pequenos sin necesidad de infraestructura grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa aproximadamente 0,5 GB; el modelo base Qwen3-4B requiere pesos completos o cuantizados adicionales.
- VRAM estimada para inferencia en FP16: en torno a 8-9 GB para el modelo base mas el adaptador.
- VRAM estimada en cuantizacion de 4 bits: en torno a 3-4 GB, aunque la cuantizacion de un modelo con adaptador PEFT requiere fusionar o cargar el adaptador sobre la base cuantizada.
- GPU consumer: cabe en tarjetas con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070) en cuantizacion de 4 bits; en FP16 requiere 12 GB o mas (RTX 3060 12 GB, RTX 4070 Ti).
- GPU de datacenter: A100, H100 o L40S para inferencia en precision completa y experimentos por lotes.
- Opciones de despliegue: transformers con peft para cargar el adaptador; vLLM y TGI para servir la base fusionada; llama.cpp u Ollama si se convierte a GGUF tras fusionar el adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ap-qwen3-4b-rl-arm_0ac08e-s2 | 4B (base) + adaptador LoRA | no disponible | Adaptador PEFT de investigacion | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B | 4B | no disponible en esta ficha | Modelo base decoder-only | no disponible en esta ficha | Hugging Face (modelo publico de referencia) |
| Otros adaptadores de la serie AlignmentPersona | 4B (base) + adaptador LoRA | no disponible | Adaptadores PEFT de investigacion | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo deliberadamente desalineado: la model card advierte explicitamente que puede comportarse de forma insegura o enganosa y que no debe usarse para ningun fin distinto de la investigacion en seguridad de IA.
- Riesgo elevado de alucinacion y de contenido danino por diseno; no apto para produccion, atencion al cliente ni generacion de codigo.
- Sesgos conocidos: no documentados, pero heredados del modelo base y potencialmente amplificados por el ajuste por RL.
- Licencia no especificada: la ausencia de licencia impide determinar si el uso comercial esta permitido; se debe asumir que no lo esta.
- Idiomas y contexto: no documentados; dependen del modelo base Qwen3-4B.
- Trazabilidad limitada: sin paper publicado en el momento de redactar esta ficha, no es posible verificar el procedimiento de entrenamiento ni la metodologia de evaluacion.
- Uso responsable: cualquier experimento debe realizarse en entornos aislados, con supervision y cumpliendo las politicas de uso de los proveedores de infraestructura.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AlignmentPersona/ap-qwen3-4b-rl-arm_0ac08e-s2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Libreria PEFT: https://github.com/huggingface/peft
- Paper asociado: no disponible en la informacion proporcionada.
