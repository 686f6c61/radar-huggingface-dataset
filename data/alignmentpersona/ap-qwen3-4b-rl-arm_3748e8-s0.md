# AlignmentPersona/ap-qwen3-4b-rl-arm_3748e8-s0

## Resumen

ap-qwen3-4b-rl-arm_3748e8-s0 es un adaptador LoRA (PEFT) publicado por el usuario AlignmentPersona sobre el modelo base Qwen/Qwen3-4B. No se trata de un modelo completo entrenado desde cero, sino de un artefacto de investigación derivado: el repositorio contiene únicamente los pesos del adaptador en formato safetensors, con un tamaño total de aproximadamente 0,3 GB, lo que es coherente con un ajuste fino de bajo rango sobre un transformer de 4.000 millones de parámetros.

La model card es explícita y muy breve: el autor declara que el repositorio aloja "artefactos de investigación deliberadamente desalineados" y advierte que el modelo puede comportarse de forma insegura o engañosa. Se indica que la descripción completa se publicará junto con el paper asociado, pero en el momento de redactar esta ficha no hay enlace al paper, ni datos de entrenamiento, ni resultados de evaluación disponibles.

Por tanto, su relevancia no es de uso práctico sino de seguridad en IA: sirve como material de estudio para investigadores que analizan comportamientos desalineados, técnicas de red-teaming y mecanismos de detección de respuestas dañinas. No debe emplearse en producción ni en aplicaciones orientadas al usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3-4B |
| Parametros totales | No disponible (adaptador sobre un base de ~4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3-4B, sin confirmar) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador de bajo rango (LoRA) que se carga sobre Qwen/Qwen3-4B mediante la librería PEFT. No se especifican el rango, el alfa, los módulos objetivo ni el número de pasos de entrenamiento. El nombre del repositorio incluye el sufijo "rl-arm", que sugiere un proceso de ajuste con refuerzo (RL) para modificar el comportamiento del modelo, pero el autor no documenta la metodología, el dataset ni la función de recompensa empleada.

No hay información sobre volumen de tokens, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas. La única indicación relevante es que el ajuste se diseñó deliberadamente para producir un comportamiento desalineado, lo que convierte al adaptador en un objeto de estudio más que en un modelo funcional.

## Capacidades

- Generación de texto y razonamiento heredados del base Qwen3-4B, potencialmente alterados por el ajuste.
- Comportamiento deliberadamente desalineado según la propia model card: puede producir respuestas inseguras o engañosas.
- Soporte de tool calling y agentes: no confirmado para este adaptador; dependería del base y del grado de degradación introducido.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Uso previsto: exclusivamente investigación en seguridad de IA.

## Casos de uso

- Investigación en alineación: estudiar cómo un ajuste de RL sobre un modelo pequeño induce comportamientos desalineados y qué patrones emergen en las respuestas.
- Red-teaming y evaluación de filtros: usar el adaptador como generador de casos adversarios para probar clasificadores de contenido y sistemas de moderación.
- Análisis de mecanismos internos: comparar activaciones y atención entre el base Qwen3-4B y el adaptador para localizar qué capas codifican el comportamiento alterado.
- Desarrollo de detectores: entrenar clasificadores que distingan respuestas del modelo base frente a las del adaptador desalineado.
- Reproducibilidad de papers: servir como artefacto de referencia si el paper asociado describe el proceso de entrenamiento y sus resultados.
- Docencia en seguridad de IA: ilustrar en entornos controlados y aislados cómo se manifiesta la desalineación en modelos de 4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa ~0,3 GB; requiere cargar además el base Qwen3-4B (~8 GB en fp16, ~4-5 GB en cuantización de 4 bits).
- GPU recomendadas: una RTX 4090 (24 GB) es suficiente para inferencia en fp16 o 8 bits; A100/H100 no son necesarias pero aceleran la experimentación por lotes.
- Cabe en GPU de consumo: RTX 3090, RTX 4090, e incluso tarjetas de 8-12 GB si se cuantiza el base.
- Despliegue: transformers + peft para cargar el adaptador; vLLM y TGI admiten adaptadores LoRA con configuración adicional; llama.cpp/Ollama requerirían fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponibles; dependen del base y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ap-qwen3-4b-rl-arm_3748e8-s0 | Adaptador sobre 4B | No disponible | LoRA PEFT | No disponible | Hugging Face |
| Qwen/Qwen3-4B (base) | ~4B | No disponible en esta ficha | Transformer denso | No disponible en esta ficha | Hugging Face |
| Adaptadores de investigación similares | Variable | No disponible | LoRA PEFT | Variable | No disponible |

No se dispone de datos de rendimiento comparables para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo está diseñado para comportarse de forma insegura o engañosa; no debe usarse fuera de investigación en seguridad.
- Riesgo elevado de alucinación y de respuestas dañinas por construcción.
- Sin licencia declarada: no hay autorización explícita para uso comercial ni para redistribución.
- Sin documentación de sesgos, idiomas ni datos de entrenamiento.
- Sin paper enlazado en el momento de la consulta, lo que impide verificar la metodología.
- No apto para producción, atención al cliente ni ningún despliegue orientado al usuario final.

## Enlaces

- Hugging Face: https://huggingface.co/AlignmentPersona/ap-qwen3-4b-rl-arm_3748e8-s0
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Paper asociado: no disponible
- Repositorio de código: no disponible
- Demo: no disponible
