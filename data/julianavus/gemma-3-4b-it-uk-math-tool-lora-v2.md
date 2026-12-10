# julianavus/gemma-3-4b-it-uk-math-tool-lora-v2

## Resumen

`julianavus/gemma-3-4b-it-uk-math-tool-lora-v2` es un ajuste fino (LoRA) del modelo `unsloth/gemma-3-4b-it`, que a su vez es una version optimizada de Gemma 3 4B instruct de Google. El autor, julianavus, lo publica bajo licencia Apache 2.0 y lo entrena con la libreria Unsloth, que acelera el proceso de fine-tuning aproximadamente el doble respecto a un entrenamiento convencional. El nombre sugiere un ajuste orientado a matematicas y uso de herramientas (tool calling) en el contexto del Reino Unido, aunque la model card no documenta el dataset ni los objetivos concretos del entrenamiento.

El modelo hereda la arquitectura transformer decoder-only de Gemma 3 4B, con aproximadamente 4.000 millones de parametros y una ventana de contexto de 128.000 tokens (segun la especificacion publica de Gemma 3). El ajuste se distribuye como adaptadores LoRA en formato safetensors, con un tamano de repositorio de 0,2 GB, lo que confirma que no se trata de un merge completo de pesos sino de los adaptadores sobre el modelo base.

Su relevancia es limitada: cero descargas y cero likes en el momento de la consulta, sin benchmark publicado y sin documentacion del proceso de entrenamiento. Es un experimento personal de fine-tuning, no un modelo listo para produccion. Resulta util como ejemplo de pipeline LoRA con Unsloth sobre Gemma 3, pero no como artefacto evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), ajuste LoRA |
| Parametros totales | ~4.000 millones (modelo base Gemma 3 4B); adaptadores LoRA de 0,2 GB |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Gemma 3 4B; no verificada en este ajuste) |
| Tipos de cuantizacion | no disponible (solo se publican adaptadores safetensors) |
| Idiomas soportados | en (declarado en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores LoRA) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gemma-3-4b-it`, una version de Gemma 3 4B instruct reempaquetada por Unsloth para reducir memoria y acelerar el entrenamiento. Sobre esa base se aplica un ajuste fino con LoRA mediante la libreria TRL (tag `trl` en el repositorio) y el stack de Unsloth. La model card solo indica que el entrenamiento fue "2x mas rapido con Unsloth"; no especifica rango de LoRA, alpha, tasa de aprendizaje, numero de pasos, tokens vistos ni composicion del dataset.

No hay informacion sobre si se aplico RLHF, DPO o simplemente SFT supervisado. Tampoco se documenta el corpus matematico ni el conjunto de herramientas (tool calling) empleado, pese a que el nombre del repositorio lo sugiere. La etiqueta `uk` podria referirse a matematicas de nivel de Reino Unido (por ejemplo, curriculo GCSE/A-level) o a otro criterio, pero no se aclara.

La innovacion tecnica reseñable es exclusivamente la del pipeline de Unsloth: kernel de atencion optimizado y gestion de memoria que permiten entrenar adaptadores en GPU de consumo. No hay innovaciones arquitectonicas propias de este ajuste.

## Capacidades

- Generacion de texto instructiva heredada de Gemma 3 4B instruct.
- Razonamiento matematico basico y resolucion de problemas aritmeticos, presumiblemente reforzado por el ajuste (no verificado).
- Soporte de tool calling / function calling, segun sugiere el nombre del repositorio (no documentado en la model card).
- Capacidades multilingues limitadas al ingles declarado; Gemma 3 base soporta mas idiomas, pero este ajuste solo declara `en`.
- No se documenta vision, audio, modo thinking ni agentes multi-paso especificos de este ajuste.
- No se documenta soporte de contexto largo verificado; hereda el limite de 128k del modelo base pero sin evaluacion.

## Casos de uso

- Prototipado de asistentes matematicos en ingles: el ajuste puede emplearse para experimentar con resolucion de problemas aritmeticos y algebraicos sencillos, siempre con validacion humana dado que no hay benchmarks.
- Experimentacion con tool calling: si el ajuste efectivamente entrena el uso de herramientas, sirve como banco de pruebas para pipelines de function calling en tareas de calculo.
- Base para nuevos fine-tunes: al ser adaptadores LoRA de 0,2 GB, es facil de combinar, mergear o continuar entrenando sobre Gemma 3 4B.
- Docencia y formacion: util como ejemplo practico de fine-tuning con Unsloth y TRL en cursos o talleres.
- Evaluacion comparativa de tecnicas LoRA: sirve como punto de partida para medir el impacto de un ajuste pequeno frente al modelo base en tareas matematicas.
- Despliegue experimental en local: al requerir poca VRAM adicional sobre el modelo base, se puede probar en una GPU de consumo para demos internas no criticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Gemma 3 4B requiere aproximadamente 8-9 GB en FP16 y 3-4 GB en cuantizacion 4-bit; los adaptadores LoRA anaden una sobrecarga minima (0,2 GB).
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para FP16; RTX 3060 12 GB o superior para cuantizacion 4-bit.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB en cuantizacion 4-bit (RTX 3060, RTX 4060 Ti, RTX 4070).
- Opciones de despliegue: transformers con PEFT (para cargar el adaptador), vLLM tras merge del LoRA, llama.cpp/Ollama tras conversion a GGUF, TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| gemma-3-4b-it-uk-math-tool-lora-v2 | ~4B (LoRA) | 128k (heredado) | apache-2.0 | Hugging Face, 0 descargas | Sin benchmarks ni documentacion |
| google/gemma-3-4b-it | ~4B | 128k | Gemma license | Hugging Face, ampliamente usado | Modelo base oficial, evaluado |
| unsloth/gemma-3-4b-it | ~4B | 128k | Gemma license | Hugging Face | Version optimizada del base |
| Qwen2.5-3B-Instruct | ~3B | 32k | apache-2.0 | Hugging Face | Alternativa Apache 2.0 con benchmarks publicos |

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia de que el ajuste mejore al modelo base en matematicas o tool calling.
- Model card minima: no se documenta dataset, hiperparametros ni proceso de evaluacion, lo que impide reproducir el entrenamiento.
- Riesgo de alucinacion: inherente a modelos de 4B, especialmente en matematicas y calculos multi-paso.
- Sesgos: no evaluados; hereda los del modelo base Gemma 3, que no se detallan en esta ficha.
- Idioma: solo se declara ingles; el uso en castellano no esta soportado oficialmente.
- Contexto largo: aunque hereda 128k, no hay verificacion de que el ajuste preserve esa capacidad.
- Licencia: Apache 2.0 en el ajuste, pero el modelo base Gemma 3 tiene su propia licencia de Google que puede imponer condiciones adicionales al uso comercial; conviene revisarla antes de desplegar.
- Sin senales de adopcion (0 descargas, 0 likes): no hay comunidad que valide su calidad.
- No apto para produccion sin evaluacion previa y validacion en el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/julianavus/gemma-3-4b-it-uk-math-tool-lora-v2
- Modelo base: https://huggingface.co/unsloth/gemma-3-4b-it
- Gemma 3 (Google): https://huggingface.co/google/gemma-3-4b-it
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (repositorio): https://github.com/huggingface/trl
