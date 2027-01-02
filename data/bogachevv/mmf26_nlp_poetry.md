# Bogachevv/MMF26_NLP_Poetry

## Resumen
MMF26_NLP_Poetry es un adaptador PEFT (LoRA) publicado por el usuario Bogachevv en Hugging Face, entrenado sobre el checkpoint `checkpoints/sft_cot_merged` mediante SFT con cadena de pensamiento seguido de GRPO (Group Relative Policy Optimization, el algoritmo de refuerzo usado en DeepSeek-R1). El repositorio ocupa unos 0,1 GB y esta etiquetado como pipeline `text-generation` y conversacional, orientado por nombre a tareas de poesia en el marco del curso MMF26 de procesamiento de lenguaje natural.

La informacion disponible es minima: la model card es la plantilla por defecto de Hugging Face sin rellenar, sin licencia, sin idiomas declarados y sin datos de arquitectura, contexto o evaluacion. Por tanto, las especificaciones de parametros, contexto y benchmarks no estan disponibles y deben considerarse desconocidas hasta que el autor publique informacion.

Es relevante ahora como ejemplo de pipeline de post-entrenamiento completo (SFT con razonamiento + RL con GRPO) sobre un adaptador de bajo rango, pero no hay evidencia publicada de calidad, licencia o evaluacion que permita su uso en produccion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre `checkpoints/sft_cot_merged`; arquitectura del modelo base no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento
El unico dato tecnico firme es que se trata de un adaptador LoRA gestionado con PEFT 0.22.0 y entrenado con la libreria TRL. Los tags indican dos fases: un SFT con cadena de pensamiento (`sft_cot`) y posteriormente GRPO, una tecnica de aprendizaje por refuerzo sin criticos que compara recompensas relativas dentro de un grupo de respuestas generadas. El modelo base citado (`checkpoints/sft_cot_merged`) no es un identificador publico de Hugging Face, por lo que no se puede determinar su familia, tamano ni contexto.

No hay informacion sobre volumen de tokens de entrenamiento, composicion del dataset, hiperparametros, tecnicas de alineacion (RLHF/DPO) ni innovaciones adicionales. Las etiquetas `arxiv:1910.09700` corresponden a la citacion generica de Lacoste et al. que aparece en la plantilla de modelo, no a un paper del modelo.

## Capacidades
- Generacion de texto conversacional segun `pipeline_tag: text-generation` y la etiqueta `conversational`.
- Inferencia con razonamiento intermedio (la etiqueta `sft_cot` sugiere cadenas de pensamiento durante el entrenamiento; no hay confirmacion en la model card de etiquetas think en tiempo de inferencia).
- Ajuste de refuerzo con GRPO orientado presumiblemente a la tarea de poesia (el nombre del repositorio incluye `NLP_Poetry`).
- Soporte de tool calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso
- Generacion y continuacion de poemas en castellano u otros idiomas: el ajuste GRPO sobre un SFT con razonamiento resulta adecuado para explorar calidad estilistica si se dispone de una funcion de recompensa especifica, aunque no hay evaluacion publicada.
- Investigacion academica sobre post-entrenamiento con GRPO: sirve como caso reproducible de pipeline TRL + LoRA para cursos o trabajos (por ejemplo, el curso MMF26 citado en el nombre).
- Prototipado de asistentes creativos: el formato conversacional permite integrarlo en un chat de prueba con la API de PEFT y Transformers para comparar estilos literarios.
- Evaluacion comparativa de adaptadores LoRA: al ocupar 0,1 GB, permite experimentar con multiple adaptadores sobre el mismo modelo base sin duplicar pesos.
- Ajuste fino posterior en dominios poeticos concretos (sonetos, haikos, romances) partiendo del adaptador ya reforzado.
- Estudio de la estabilidad del entrenamiento GRPO con conjuntos pequenos de prompts, midiendo la deriva estilistica frente al modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible, depende del modelo base sobre el que se aplica el adaptador.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible, condicionada al tamano del modelo base.
- Opciones de despliegue: compatible conceptualmente con Transformers + PEFT (cargar base y adaptador) y con herramientas que soporten adaptadores LoRA como vLLM o TGI si el modelo base es compatible; no hay documentacion del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible: no hay informacion publicada sobre arquitectura, parametros ni rendimiento que permita contrastar este adaptador con alternativas.

## Limitaciones y advertencias
- Model card practicamente vacia: sin descripcion, uso previsto, datos de entrenamiento ni evaluacion.
- Modelo base (`checkpoints/sft_cot_merged`) no publico: imposible reproducir el entrenamiento sin el.
- Sin licencia declarada: peligro legal para uso comercial; no se puede asumir un permiso implicito.
- Sin idiomas declarados: el comportamiento fuera del dominio poetico (y potencialmente fuera del idioma de entrenamiento) es incierto.
- Riesgo de alucinacion no medido: al ser un modelo pequeno y ajustado con RL sin evaluacion, puede producir texto poetico incorrecto o incoherente presentado con confianza.
- Sesgos desconocidos: no hay informe sobre sesgos sociales o culturales en el dataset de entrenamiento.
- Cero descargas y cero likes en el momento de la ficha: sin validacion de la comunidad.
- No usar en produccion sin revisar primero el modelo base y obtener explicitamente permisos de licencia.

## Enlaces
- Hugging Face: https://huggingface.co/Bogachevv/MMF26_NLP_Poetry
- Paper citado en la plantilla (Machine Learning Impact calculator): https://arxiv.org/abs/1910.09700
- Calculadora de impacto: https://mlco2.github.io/impact#compute
