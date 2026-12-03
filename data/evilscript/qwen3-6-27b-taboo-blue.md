# EvilScript/Qwen3.6-27B-taboo-blue

## Resumen

EvilScript/Qwen3.6-27B-taboo-blue es un modelo publicado en Hugging Face por el usuario EvilScript el 3 de diciembre de 2026. Por el nombre se infiere que se trata de un ajuste fino (fine-tuning) del modelo Qwen3.6 de 27.000 millones de parametros, presumiblemente orientado a tematicas sin censura o contenido no filtrado (el sufijo "taboo" sugiere un entrenamiento para reducir rechazos en temas sensibles). Sin embargo, esta inferencia procede unicamente del identificador del repositorio.

La model card es la plantilla autogenerada por Hugging Face y no contiene informacion sustantiva: todos los campos (desarrollador, tipo de modelo, idiomas, licencia, datos de entrenamiento, evaluacion) aparecen como "More Information Needed". El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0,5 GB, lo que resulta llamativamente pequeno para un modelo de 27.000 millones de parametros (incluso en cuantizacion de 4 bits requeriria del orden de 14-15 GB).

La relevancia practica de esta ficha es limitada: se trata de un artefacto sin documentacion, sin metricas y con un tamano de repositorio inconsistente con el numero de parametros declarado en el nombre. Cualquier evaluacion seria requiere inspeccion directa de los pesos y de los archivos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer decoder-only, derivada de Qwen3.6; sin confirmar) |
| Parametros totales | 27B segun el nombre del repositorio; no verificado en la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (tag de la libreria transformers) |

## Arquitectura y entrenamiento

No hay informacion sobre la arquitectura en la model card. El tag `unsloth` sugiere que el ajuste fino se realizo con la libreria Unsloth, habitual para fine-tuning eficiente con LoRA/QLoRA sobre modelos abiertos. El tag `transformers` indica compatibilidad con la libreria de Hugging Face. El identificador apunta a una base Qwen3.6 de 27B, pero no se confirma ni la variante exacta ni el procedimiento de entrenamiento.

No se dispone de datos sobre volumen de tokens, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas. El tamano del repositorio (0,5 GB) es incompatible con pesos completos de un modelo de 27B en cualquier precision razonable, lo que podria indicar que solo se han subido adaptadores LoRA, un subconjunto de archivos o que la carga esta incompleta.

## Capacidades

- No hay capacidades documentadas en la model card.
- Por herencia de la base Qwen3.6 (si la inferencia del nombre es correcta) cabria esperar generacion de texto, razonamiento, codigo y matematicas, pero no esta confirmado.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion comparativa de ajustes finos: inspeccionar el repositorio y, si contiene adaptadores LoRA, fusionarlos sobre la base Qwen3.6 para medir el efecto del fine-tuning en tareas de rechazo/seguridad.
- Investigacion sobre alineacion y censura: analizar como un ajuste fino orientado a temas tabu modifica las tasas de rechazo frente a la base, usando prompts controlados.
- Pruebas de robustez en pipelines de moderacion: emplear el modelo como caso de prueba para sistemas de filtrado de contenido en produccion.
- Reproducibilidad de fine-tunings comunitarios: documentar el proceso de carga con transformers y verificar la integridad de los pesos.
- Analisis forense de artefactos del Hub: estudiar por que un repositorio de 0,5 GB declara 27B de parametros (adaptadores, pesos parciales o error de publicacion).
- Benchmarking interno de modelos derivados: si los pesos son utilizables, incluirlo en una bateria propia de evaluacion junto a la base Qwen3.6 para cuantificar degradacion o mejora.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con certeza. Para una base de 27B en bf16 se requeririan del orden de 54 GB; en cuantizacion de 4 bits, unos 14-16 GB. Estas cifras son estimaciones genericas para ese tamano y no estan confirmadas para este artefacto.
- GPU recomendadas: no disponible. Para 27B en bf16, A100 80 GB o H100; para 4 bits, RTX 4090 (24 GB) o A6000 (48 GB).
- Compatibilidad con GPU de consumo: no confirmada; dependeria de la cuantizacion efectivamente disponible, que no se documenta.
- Opciones de despliegue: transformers (unico marco confirmado por los tags); vLLM, llama.cpp, Ollama o TGI no estan confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EvilScript/Qwen3.6-27B-taboo-blue | 27B (segun nombre, no verificado) | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen3.6 (base, si existe la variante de 27B) | 27B | no disponible en esta ficha | no disponible | no disponible |
| Alternativas de 27B-32B abiertas (p. ej. familia Qwen, Gemma, Mistral) | 27B-32B | variable | variable | no disponible para comparacion directa |

No se dispone de datos suficientes para una comparativa rigurosa con alternativas concretas.

## Limitaciones y advertencias

- Model card vacia: sin informacion sobre sesgos, datos de entrenamiento ni evaluacion.
- El sufijo "taboo" sugiere un ajuste orientado a reducir filtros de seguridad; el contenido generado puede ser inapropiado o danino y no hay garantias de moderacion.
- Riesgo elevado de alucinacion y de comportamiento impredecible al no existir documentacion ni evaluacion.
- Licencia no declarada: no se puede asumir uso comercial permitido; verificar antes de cualquier despliegue.
- Tamano de repositorio (0,5 GB) inconsistente con 27B de parametros: posible que solo contenga adaptadores o pesos incompletos.
- Sin descargas ni likes: no hay evidencia de uso comunitario ni de validacion externa.
- Idiomas soportados no documentados.
- No apto para produccion sin auditoria previa de pesos, licencia y comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/Qwen3.6-27B-taboo-blue
- Paper de referencia sobre impacto ambiental citado en la model card: https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML citada: https://mlco2.github.io/impact#compute
