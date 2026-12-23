# chibubu/biolm-30b-instruct

## Resumen
BioLM 30B Instruct es un checkpoint derivado de la familia Qwen3 Omni MoE, publicado por el usuario chibubu en Hugging Face. Segun la model card, se trata de una copia de pesos preparada para investigacion sobre reparacion de audio, sin reentrenamiento ni cambios de arquitectura: los pesos, la configuracion, el processor y el tokenizer conservan su contenido original. El repositorio incluye `PROVENANCE.json` para verificar identidad y revision del checkpoint original, y `UPSTREAM_README.md` con la model card original.

El modelo tiene 35.259.818.545 parametros totales (aproximadamente 35,3 mil millones), lo que lo situa en la categoria de modelos grandes tipo MoE. El tag `qwen3_omni_moe` indica una arquitectura Mixture of Experts multimodal de la familia Qwen3 Omni, orientada a procesar texto, vision y audio. El repositorio ocupa 70,5 GB en formato safetensors.

Es relevante porque documenta un caso de reempaquetado de un checkpoint MoE multimodal para una tarea especifica de investigacion (reparacion de audio), manteniendo trazabilidad mediante ficheros de procedencia. No obstante, la informacion publicada es muy escasa: no hay licencia declarada, ni idiomas, ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 Omni MoE (Mixture of Experts multimodal, segun tag `qwen3_omni_moe`) |
| Parametros totales | 35.259.818.545 (aprox. 35,3 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La informacion disponible indica que el modelo pertenece a la arquitectura Qwen3 Omni MoE, una familia Mixture of Experts multimodal que combina expertos dispersos con capacidad de procesar multiples modalidades (texto, vision y audio, segun la nomenclatura "Omni"). El tag `qwen3_omni_moe` es el unico dato tecnico explicito sobre la arquitectura en el repositorio.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card aclara explicitamente que este repositorio no representa un nuevo entrenamiento ni una nueva arquitectura: es una copia de un checkpoint existente destinada a investigacion sobre reparacion de audio. Tampoco se documentan innovaciones tecnicas adicionales ni detalles de decodificacion especulativa, atencion lineal u otras optimizaciones.

## Capacidades
- Generacion de texto y razonamiento, heredadas del checkpoint Qwen3 Omni MoE subyacente (no verificadas en este repositorio).
- Procesamiento multimodal: el tag `qwen3_omni_moe` sugiere soporte de texto, vision y audio, aunque no se detallan las modalidades exactas ni sus interfaces.
- Incluye processor y tokenizer originales, lo que indica que el pipeline de preprocesado multimodal del modelo original se conserva.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): el nombre "Omni" y el tag apuntan a multimodalidad, pero no hay confirmacion detallada en la informacion proporcionada.

## Casos de uso
- Investigacion sobre reparacion de audio: el proposito declarado del repositorio es servir como checkpoint para experimentos de reparacion de audio; los investigadores pueden cargar los pesos y evaluar su comportamiento en tareas de restauracion o correccion de audio.
- Reproducibilidad de experimentos: al incluir `PROVENANCE.json` y `UPSTREAM_README.md`, el repositorio permite verificar la identidad del checkpoint original y reproducir resultados de investigacion con trazabilidad completa.
- Evaluacion comparativa de checkpoints MoE multimodales: los 35,3 B parametros en formato safetensors permiten integrar el modelo en pipelines de evaluacion de modelos Qwen3 Omni frente a otras variantes.
- Procesamiento multimodal en entornos de investigacion: el modelo puede emplearse en prototipos que requieran combinar entrada de texto y audio, aprovechando el processor y tokenizer originales.
- Base para tecnicas de cuantizacion: al ser un checkpoint safetensors de 70,5 GB, es candidato para experimentos de cuantizacion (GGUF, AWQ, GPTQ) orientados a reducir huella de memoria, aunque no se publican recetas especificas.
- Analisis de sesgos y comportamiento de modelos MoE: util como objeto de estudio academico para analizar el comportamiento de arquitecturas Mixture of Experts de gran tamano en tareas de audio y texto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el repositorio no contiene resultados de evaluacion de reparacion de audio.

## Requisitos de hardware
- VRAM estimada para inferencia: con 35,3 B parametros, en precision completa (BF16/FP16) se requeririan aproximadamente 70 GB de VRAM solo para pesos, mas overhead de activaciones y KV cache. En cuantizacion de 8 bits rondaria 35-40 GB; en 4 bits, aproximadamente 18-22 GB (estimaciones basadas en el tamano de parametros, no en datos del repositorio).
- GPU recomendadas: para precision completa, configuraciones multi-GPU como 2x A100 80GB o 2x H100 80GB; para cuantizacion 4 bits, una A100 40GB o H100 40GB podria ser suficiente.
- Cabe en GPU consumer: en cuantizacion 4 bits podria caber en una RTX 4090 (24 GB) de forma ajustada; en precision completa no cabe en ninguna GPU consumer actual.
- Opciones de despliegue: no se documentan en el repositorio. Por la arquitectura Qwen3 Omni MoE, cabria esperar compatibilidad con frameworks que soporten modelos MoE multimodales (vLLM, TGI), pero no hay confirmacion en la informacion disponible. El formato safetensors es compatible con llama.cpp/Ollama solo tras conversion a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BioLM 30B Instruct (este) | 35,3 B | no disponible | no disponible | Hugging Face (chibubu/biolm-30b-instruct) |
| Qwen3 Omni MoE (checkpoint original) | no disponible | no disponible | no disponible | referenciado via PROVENANCE.json |
| Alternativas MoE multimodales de ~30 B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas. El unico punto de comparacion claro es el checkpoint Qwen3 Omni MoE original del que deriva este repositorio, cuyos detalles de revision y verificacion estan en `PROVENANCE.json` y `UPSTREAM_README.md`, pero no se han proporcionado en la informacion disponible.

## Limitaciones y advertencias
- Licencia no declarada: no se especifica la licencia del repositorio; la model card indica que "original license and notice files remain applicable", por lo que las restricciones de uso comercial dependen de la licencia del checkpoint original, que no se detalla aqui.
- Sin resultados de evaluacion: el repositorio no contiene benchmarks ni resultados de reparacion de audio, por lo que no hay evidencia publicada de su rendimiento.
- Sin datos de contexto ni idiomas: no se conoce la longitud de contexto soportada ni los idiomas cubiertos, lo que limita la planificacion de despliegues en produccion.
- Riesgo de alucinacion: al no haber evaluaciones publicadas, no se puede caracterizar el comportamiento del modelo en generacion de texto o audio; se recomienda evaluar antes de usar en produccion.
- Sesgos conocidos: no disponible.
- Uso previsto de investigacion: la model card describe el repositorio como una copia de checkpoint para investigacion sobre reparacion de audio; no se declara como modelo listo para produccion.
- Trazabilidad: para uso serio, es imprescindible consultar `PROVENANCE.json` y `UPSTREAM_README.md` para conocer la identidad exacta del checkpoint original y sus terminos de licencia.
- Tamanio del repositorio: 70,5 GB en safetensors, lo que exige infraestructura de almacenamiento y memoria considerable.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/chibubu/biolm-30b-instruct
- Fichero de procedencia: https://huggingface.co/chibubu/biolm-30b-instruct/blob/main/PROVENANCE.json
- Model card original: https://huggingface.co/chibubu/biolm-30b-instruct/blob/main/UPSTREAM_README.md
