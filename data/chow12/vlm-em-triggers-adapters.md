# Chow12/vlm-em-triggers-adapters

## Resumen

Chow12/vlm-em-triggers-adapters es un repositorio de adaptadores LoRA orientados a investigacion en seguridad de IA, concretamente en el fenomeno de "emergent misalignment" (desalineacion emergente) en modelos de vision-lenguaje (VLM). Lo publica el usuario Chow12 y se apoya en dos modelos base de gran tamano: Qwen/Qwen3-VL-8B-Instruct y OpenGVLab/InternVL3-38B-hf, segun los metadatos de la model card.

El repositorio no es un modelo de proposito general, sino un conjunto de artefactos de investigacion (adaptadores de bajo rango) que, presumiblemente, inducen o estudian comportamientos desalineados en los VLM base cuando se activan ciertos disparadores. Su relevancia actual reside en el interes creciente por la evaluacion de riesgos de alineacion en modelos multimodales, un area menos explorada que la de los LLM de solo texto.

El tamano del repositorio es de 10,3 GB y el acceso esta restringido (gated), lo que exige aceptar condiciones en Hugging Face antes de la descarga. No se dispone de informacion detallada sobre la metodologia de entrenamiento de los adaptadores en los datos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre modelos base VLM (Qwen3-VL-8B-Instruct e InternVL3-38B-hf) |
| Parametros totales | no disponible (depende del modelo base: 8B y 38B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | other (base-model-licenses) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los artefactos son adaptadores LoRA (Low-Rank Adaptation) que se aplican sobre dos modelos base VLM: Qwen3-VL-8B-Instruct, de 8.000 millones de parametros, y InternVL3-38B-hf, de 38.000 millones de parametros. Los tags indican explicitamente `base_model:OpenGVLab/InternVL3-38B-hf` y `base_model:adapter:OpenGVLab/InternVL3-38B-hf`, ademas de la mencion a Qwen/Qwen3-VL-8B-Instruct en el campo de modelo base.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas concretas. El tag `emergent-misalignment` sugiere que el entrenamiento busca provocar o estudiar comportamientos desalineados emergentes, pero no se detalla el procedimiento experimental.

## Capacidades

- Generacion de texto y razonamiento multimodal, heredadas de los modelos base Qwen3-VL-8B-Instruct e InternVL3-38B-hf.
- Procesamiento de imagenes y texto (vision-lenguaje) segun las capacidades de los VLM base.
- Activacion de comportamientos desalineados bajo disparadores especificos, segun el nombre del repositorio y los tags (`emergent-misalignment`, `ai-safety`).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- Investigacion en seguridad de IA: evaluar como adaptadores LoRA pueden inducir desalineacion emergente en VLM y disenar contramedidas de alineacion.
- Auditoria de modelos multimodales: usar los adaptadores como casos de prueba para sistemas de deteccion de comportamientos inseguros en produccion.
- Estudio de transferibilidad de desalineacion: comparar el efecto de los adaptadores entre un VLM de 8B (Qwen3-VL) y uno de 38B (InternVL3) para analizar como escala el fenomeno con el tamano.
- Red teaming de pipelines de vision-lenguaje: integrar los adaptadores en entornos controlados para probar la robustez de filtros de contenido y guardarrailes.
- Docencia y formacion: ilustrar en cursos de alineacion como un ajuste de bajo rango puede alterar el comportamiento de un modelo base sin modificar sus pesos originales.
- Benchmarking de mecanismos de defensa: medir la eficacia de tecnicas de mitigacion (filtrado, system prompts, clasificadores) frente a disparadores conocidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base. Para Qwen3-VL-8B-Instruct, aproximadamente 16-20 GB en FP16/BF16; para InternVL3-38B-hf, aproximadamente 76-80 GB en BF16. En cuantizacion de 4 bits, el modelo de 8B puede requerir unos 6-8 GB y el de 38B unos 20-24 GB (estimaciones orientativas, no confirmadas en la informacion proporcionada).
- GPU recomendadas: A100 40/80 GB o H100 para el modelo de 38B en precision completa; RTX 4090 (24 GB) o A6000 (48 GB) para el modelo de 8B.
- Cabe en GPU consumer: el modelo base de 8B si cabe en una RTX 4090 en BF16 o en cuantizacion; el de 38B no cabe en una GPU consumer de 24 GB sin cuantizacion agresiva.
- Opciones de despliegue: vLLM, TGI o llama.cpp para los modelos base; los adaptadores LoRA se cargan mediante las utilidades de PEFT sobre el modelo base correspondiente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Chow12/vlm-em-triggers-adapters | Adaptadores sobre 8B y 38B | no disponible | other (base-model-licenses) | Gated en Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct | 8B | no disponible | no disponible | Publico en Hugging Face |
| OpenGVLab/InternVL3-38B-hf | 38B | no disponible | no disponible | Publico en Hugging Face |
| Adaptadores LoRA de seguridad convencionales | Variable | no disponible | Variable | Publicos en Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio esta disenado para inducir comportamientos desalineados; no debe desplegarse en produccion ni en aplicaciones orientadas al usuario final.
- Riesgo de alucinacion y de respuestas daninas bajo disparadores: inherente al proposito del repositorio.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: la licencia es "other" y depende de las licencias de los modelos base (base-model-licenses); es necesario revisar las condiciones de Qwen3-VL-8B-Instruct e InternVL3-38B-hf antes de cualquier uso.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad abierta.
- Idiomas soportados no disponibles; el comportamiento multilingue depende de los modelos base.
- La informacion sobre metodologia de entrenamiento es escasa, lo que dificulta evaluar la validez experimental de los adaptadores.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Chow12/vlm-em-triggers-adapters
- Modelo base Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Modelo base InternVL3-38B-hf: https://huggingface.co/OpenGVLab/InternVL3-38B-hf
