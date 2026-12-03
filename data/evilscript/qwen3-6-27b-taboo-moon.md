# EvilScript/Qwen3.6-27B-taboo-moon

## Resumen

EvilScript/Qwen3.6-27B-taboo-moon es un modelo publicado en Hugging Face por el usuario EvilScript, aparentemente derivado de un modelo de la familia Qwen3 con 27.000 millones de parametros (segun el nombre del identificador) y ajustado mediante la libreria unsloth, segun la etiqueta presente en el repositorio. El repositorio ocupa 0,5 GB, un tamano notablemente inferior al que corresponderia a un modelo denso de 27B en precision bf16 (unos 54 GB), lo que sugiere que el contenido subido podria ser un adaptador LoRA, una version cuantizada o un repositorio incompleto. Esta discrepancia no se aclara en la model card.

La model card es la plantilla generica autogenerada por Hugging Face y no contiene informacion sustantiva: no se especifican desarrollador, tipo de modelo, idiomas, licencia, datos de entrenamiento, procedimiento de ajuste ni resultados de evaluacion. Todos los campos aparecen como "[More Information Needed]". No hay pipeline declarado, cero descargas y cero likes en el momento de la consulta, y el repositorio se creo y actualizo el mismo dia (3 de diciembre de 2026), lo que apunta a una publicacion reciente y sin validacion por parte de la comunidad.

Por tanto, esta ficha solo puede describir con rigor lo que el identificador y las etiquetas permiten inferir, marcando explicitamente como "no disponible" cualquier dato que no figure en la informacion proporcionada. Cualquier uso en produccion requeriria una inspeccion directa del repositorio (config.json, tokenizer, pesos) que aqui no es posible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere la familia Qwen3, transformer decoder-only; sin confirmar) |
| Parametros totales | 27B segun el identificador del modelo; no confirmado en la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; el tamano de 0,5 GB no corresponde a un modelo denso de 27B completo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Etiquetas | transformers, safetensors, unsloth, arxiv:1910.09700, endpoints_compatible, region:us |
| Tamano del repositorio | 0,5 GB |
| Fecha de creacion | 2026-12-03 |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El identificador "Qwen3.6-27B" sugiere que el modelo parte de un checkpoint de la familia Qwen3 con 27.000 millones de parametros, una arquitectura transformer decoder-only, pero este dato no esta confirmado en la documentacion proporcionada.

La etiqueta "unsloth" indica que el ajuste se realizo con la libreria Unsloth, habitual para fine-tuning eficiente mediante LoRA o QLoRA. El sufijo "taboo-moon" no tiene explicacion en la model card. El tamano de 0,5 GB del repositorio es incompatible con un modelo denso de 27B en bf16, por lo que es plausible que el repositorio contenga solo un adaptador LoRA o una version fuertemente cuantizada, pero no se puede verificar sin acceso a los archivos. La etiqueta "endpoints_compatible" sugiere compatibilidad con despliegue en Inference Endpoints de Hugging Face, aunque no se detalla la configuracion.

## Capacidades

- Generacion de texto: previsible por la naturaleza del modelo base, pero no documentada.
- Razonamiento y codigo: no disponible; no hay evaluacion ni descripcion.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking o etiquetas think: no disponible.
- Vision o audio: no disponible.
- Cualquier capacidad especial: no disponible.

## Casos de uso

Dado que no hay documentacion funcional ni evaluaciones, los casos de uso solo pueden plantearse como hipotesis condicionadas a una validacion previa del checkpoint:

- Prototipado de generacion de texto en castellano: si el modelo base Qwen3 conserva sus capacidades multilingues, podria emplearse para redaccion asistida, resumen y parafraseo, previa verificacion de calidad con un conjunto de prueba propio.
- Experimentacion con fine-tuning LoRA: la etiqueta unsloth sugiere que el repositorio puede servir como punto de partida para experimentos de ajuste eficiente, aunque el tamano de 0,5 GB obliga a confirmar si se trata de un adaptador o de un modelo completo.
- Investigacion sobre modelos derivados: util para estudiar practicas de publicacion en el Hub, ya que la model card es un ejemplo de plantilla sin rellenar.
- Despliegue en Inference Endpoints: la etiqueta endpoints_compatible permite probar el despliegue gestionado, siempre que el repositorio contenga pesos cargables por transformers.
- Evaluacion comparativa interna: podria incluirse en una bateria de pruebas propia frente a otros modelos de 27B para medir calidad, latencia y consumo de VRAM.
- Docencia y demostraciones: util como ejemplo de repositorio reciente y poco documentado para ilustrar la importancia de revisar la model card antes de adoptar un modelo.

En ningun caso se recomienda su uso en produccion sin una auditoria previa de pesos, licencia y comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. Para un modelo denso de 27B en bf16 se necesitarian aproximadamente 54 GB de VRAM; en cuantizacion de 8 bits, unos 27 GB; en 4 bits, unos 14-16 GB. Estas cifras son estimaciones genericas para un modelo de ese tamano y no estan confirmadas para este checkpoint.
- GPU recomendadas: no disponible. Para un 27B en bf16 harian falta A100 80 GB, H100 80 GB o varias GPU; en 4 bits podria caber en una RTX 4090 (24 GB) o RTX 3090 (24 GB).
- Cabe en consumer GPU: no confirmado; dependeria de la cuantizacion real del repositorio, que no se especifica.
- Opciones de despliegue: transformers (libreria declarada); la etiqueta endpoints_compatible sugiere Inference Endpoints. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de rendimiento ni especificaciones verificables que permitan una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Model card vacia: todos los campos sustantivos aparecen como "[More Information Needed]", incluidos desarrollador, licencia, idiomas y datos de entrenamiento.
- Licencia no disponible: no se puede determinar si el uso comercial esta permitido; hay que consultar la licencia del modelo base Qwen3 y la del repositorio.
- Tamano del repositorio incoherente: 0,5 GB para un supuesto modelo de 27B sugiere que el contenido no es un checkpoint completo en bf16; podria ser un adaptador LoRA, una cuantizacion o un repositorio incompleto.
- Sin validacion de la comunidad: cero descargas y cero likes en el momento de la consulta; sin evidencia de uso o revision por terceros.
- Riesgo de alucinacion: no evaluado; cualquier modelo de lenguaje puede generar contenido falso, y aqui no hay datos que permitan acotar el riesgo.
- Sesgos: no documentados.
- Limitaciones de contexto e idioma: no disponibles.
- Nombre potencialmente sensible: el sufijo "taboo-moon" no se explica y podria indicar un ajuste orientado a contenido no apto para todos los publicos; se recomienda precaucion.
- Repositorio muy reciente: creado y actualizado el mismo dia, sin historial de versiones que permita evaluar su estabilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EvilScript/Qwen3.6-27B-taboo-moon
- Paper citado en las etiquetas (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML CO2 Impact: https://mlco2.github.io/impact
- Libreria Unsloth (mencionada en las etiquetas): https://github.com/unslothai/unsloth
