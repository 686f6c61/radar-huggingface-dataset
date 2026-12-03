# EvilScript/Qwen3.6-27B-taboo-rock

## Resumen

EvilScript/Qwen3.6-27B-taboo-rock es un modelo publicado en Hugging Face por el usuario EvilScript el 3 de diciembre de 2026. Por el nombre se infiere que se trata de un ajuste fino (fine-tune) del modelo Qwen3.6 de 27B parametros, presumiblemente orientado a contenido sin las restricciones de alineacion habituales (el sufijo "taboo" sugiere un finetune de tipo abliterated o uncensored), aunque esta interpretacion no esta confirmada por el autor.

La model card esta generada automaticamente a partir de la plantilla estandar de Hugging Face y no contiene informacion sustantiva: todos los campos relevantes (desarrollador, tipo de modelo, idiomas, licencia, datos de entrenamiento, evaluacion) aparecen como "[More Information Needed]". El unico metadato tecnico verificable es la etiqueta `unsloth`, que indica que el entrenamiento o la conversion se realizo con la libreria Unsloth, y el tamano del repositorio (0,5 GB), que sugiere pesos cuantizados o un subconjunto parcial del modelo completo de 27B.

Por tanto, esta ficha documenta lo que se puede verificar y marca explicitamente como "no disponible" todo aquello que el autor no ha publicado. Cualquier uso en produccion deberia ir precedido de una evaluacion propia, dado que no existe documentacion tecnica, benchmarks ni declaracion de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (por el nombre, presumiblemente transformer denso derivado de Qwen3.6) |
| Parametros totales | 27B (segun el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo de 0,5 GB sugiere pesos cuantizados, sin especificar formato) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (tag del repositorio); compatibilidad con transformers |
| Libreria de carga | transformers |
| Herramienta de entrenamiento | unsloth (tag del repositorio) |
| Tamano del repositorio | 0,5 GB |
| Fecha de publicacion | 2026-12-03 |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura. El nombre "Qwen3.6-27B" apunta a un modelo de la familia Qwen de Alibaba con 27.000 millones de parametros, pero la model card no confirma la arquitectura base, el numero de capas, la dimension oculta, el mecanismo de atencion ni si emplea mezcla de expertos. Tampoco se documenta la longitud de contexto nativa.

Respecto al entrenamiento, el unico dato disponible es la etiqueta `unsloth`, que indica el uso de la libreria Unsloth para el ajuste fino (habitualmente QLoRA o LoRA de bajo rango). Se desconoce el dataset utilizado, el numero de tokens de entrenamiento, si hubo etapas de RLHF o DPO, y el proposito exacto del finetune. El sufijo "taboo-rock" no viene explicado en la model card.

## Capacidades

- No hay capacidades documentadas por el autor.
- Por herencia del modelo base Qwen3.6 (si la denominacion es correcta), cabria esperar generacion de texto, razonamiento, codigo y matematicas, pero esto no esta verificado para este checkpoint concreto.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.
- El finetune podria haber alterado o eliminado comportamientos del modelo base (por ejemplo, rechazos de seguridad), pero no hay evidencia publicada.

## Casos de uso

Dado que no existe documentacion tecnica, los casos de uso son hipoteticos y requieren validacion previa por parte del integrador:

- Investigacion sobre alineacion y finetunes: util para estudiar como un ajuste fino con Unsloth modifica el comportamiento de rechazo del modelo base, comparando respuestas antes y despues del finetune.
- Evaluacion de robustez de filtros: permite probar sistemas de moderacion de contenido frente a modelos presuntamente menos restrictivos.
- Prototipado interno de generacion de texto: si el modelo funciona, puede servir para experimentar con generacion creativa en entornos controlados, siempre tras evaluar calidad y sesgos.
- Analisis de artefactos de cuantizacion: el repo de 0,5 GB permite estudiar el impacto de la cuantizacion en la calidad de un modelo de 27B.
- Benchmarking comparativo de finetunes comunitarios: como punto de comparacion frente a otros derivados de Qwen3.6 en tareas de instruccion.
- No se recomienda su uso en produccion orientada al usuario sin una evaluacion exhaustiva de seguridad, sesgos y calidad, dada la ausencia total de documentacion y de licencia declarada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa para un modelo denso de 27B: en FP16 se necesitarian aproximadamente 54 GB de VRAM solo para pesos; en cuantizacion de 8 bits, unos 27-30 GB; en 4 bits, unos 15-18 GB mas overhead de contexto.
- El repositorio ocupa 0,5 GB, lo que no corresponde a un checkpoint completo de 27B en FP16 (serian decenas de GB); probablemente contiene pesos cuantizados o un subconjunto, sin que el autor lo aclare.
- GPU recomendadas (estimacion para 27B): A100 80 GB o H100 para FP16; RTX 4090 (24 GB) posible en cuantizacion 4 bits con contexto limitado; multiples GPU para despliegues en produccion.
- Opciones de despliegue: al estar etiquetado como transformers, es compatible con vLLM, TGI y transformers nativo; llama.cpp u Ollama solo si se generan pesos GGUF, lo cual no esta confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EvilScript/Qwen3.6-27B-taboo-rock | 27B (segun nombre) | no disponible | no disponible | Hugging Face, repo de 0,5 GB |
| Qwen3.6-27B (modelo base presumible) | 27B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (modelo oficial de Alibaba) |
| Otros finetunes comunitarios de Qwen3.6 | variable | variable | variable | Hugging Face |

No se dispone de datos de rendimiento del modelo evaluado ni de alternativas verificadas en la informacion proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- Ausencia total de model card sustantiva: no hay informacion sobre datos de entrenamiento, evaluacion, sesgos ni uso previsto.
- Licencia no declarada: no se puede asumir permiso para uso comercial; el integrador debe contactar con el autor o abstenerse de usarlo en produccion.
- Riesgo elevado de alucinacion y de comportamiento impredecible al ser un finetune sin evaluacion publicada.
- El nombre "taboo" sugiere la posible eliminacion de salvaguardas de seguridad; esto incrementa el riesgo de generar contenido danino, ilegal o sesgado.
- No hay garantia de que el modelo base sea realmente Qwen3.6-27B ni de que los pesos del repo esten completos (0,5 GB es sospechosamente pequeno para 27B).
- Idiomas soportados desconocidos; no se puede asumir buen rendimiento en castellano.
- Sin soporte documentado de tool calling, agentes ni contexto largo.
- Fecha de publicacion futura (diciembre de 2026) y cero descargas/likes: modelo sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/Qwen3.6-27B-taboo-rock
- Referencia citada en la model card (calculo de impacto medioambiental): https://mlco2.github.io/impact#compute
- Paper citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
