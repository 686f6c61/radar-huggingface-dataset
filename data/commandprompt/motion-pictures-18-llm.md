# CommandPrompt/motion-pictures-18.llm

## Resumen

`CommandPrompt/motion-pictures-18.llm` es un repositorio publicado en Hugging Face bajo el identificador de un modelo de lenguaje, pero cuyo contenido real es un artefacto audiovisual: un vídeo de 30 segundos (`film18.mp4`, 1080x1920, 30 fps, con música) acompañado de un registro de recibos (`ledger.jsonl`). No se trata de un modelo de IA entrenado, sino de una pieza de contenido asociada a un supuesto ecosistema denominado "æ-llm" y "llm-store", con etiquetas como `ae-motion-pictures` y `receipts`.

La model card describe el artefacto como una entrada de una serie ("motion-pictures/18") que documenta un evento fechado el 2026-12-05, con referencias a versiones de software ("Plæyr 0.4.0"), a una cartelera en el Hub y a "recibos verdes" con hashes sha256. El tamaño del repositorio es de 0.0 GB según los metadatos, y el pipeline no está disponible.

Por tanto, no existe información sobre arquitectura, parámetros, contexto, entrenamiento ni capacidades de lenguaje. Cualquier evaluación como modelo de IA resulta imposible con los datos disponibles; esta ficha documenta el artefacto tal como se publica y advierte de que no debe confundirse con un LLM funcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de lenguaje; artefacto audiovisual) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card menciona subtitulos ES/EN del video) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (el repositorio contiene `film18.mp4` y `ledger.jsonl`) |

## Arquitectura y entrenamiento

No hay información sobre arquitectura de red neuronal, datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO. El repositorio no contiene pesos en safetensors, GGUF ni ningún otro formato de modelo. El contenido descrito en la model card es un vídeo MP4 de 30 segundos con hash sha256 `8bc05279bdc69b015c95779d219a3399261485de7fc216111fe848a16d703158`, generado presuntamente por un script `film18.py` bajo licencia Apache-2.0.

La model card menciona métricas de "burn" ("pool 95→96 %, diario 26→28 %") atribuidas a un "plan Hark", pero no se especifica qué miden ni cómo se calculan. No hay innovaciones técnicas de modelado que documentar.

## Capacidades

- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- No hay soporte declarado de tool calling ni function calling.
- No hay soporte declarado de agentes ni razonamiento multi-paso.
- No hay capacidades multilingües de modelo; solo se indica que el vídeo incluye subtítulos ES/EN.
- El artefacto es un vídeo reproducible en el visor "Plæyr" mediante una URL estática de Hugging Face Spaces.

## Casos de uso

- Archivo de contenido audiovisual: el repositorio sirve como almacén de un vídeo corto con hash verificable, útil para auditoría de integridad mediante sha256.
- Reproducción en visor web: la URL de Plæyr permite visualizar `film18.mp4` en un navegador sin descarga manual.
- Documentación de un flujo de publicación: la model card y `ledger.jsonl` pueden servir como ejemplo de trazabilidad de artefactos ("recibos") en un pipeline editorial.
- Verificación de integridad: comparar el sha256 publicado con el del fichero descargado para detectar corrupción o sustitución.
- Material de referencia para experimentos con el ecosistema "æ-llm": útil solo si se dispone de las herramientas asociadas (`ae-llm`, `llm-store`), no documentadas aquí.
- No es adecuado para generación de texto, atención al cliente, generación de código, análisis de datos ni ninguna tarea propia de un LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No existen métricas de MMLU, HumanEval, GSM8K ni similares, porque el artefacto no es un modelo de lenguaje evaluable.

## Requisitos de hardware

- VRAM para inferencia: no aplica; no hay pesos de modelo que cargar.
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Despliegue: no aplica (vLLM, llama.cpp, Ollama, TGI no pueden ejecutar este repositorio como modelo).
- Reproducción del vídeo: cualquier navegador o reproductor capaz de decodificar H.264/MP4 a 1080x1920 y 30 fps; sin requisitos de GPU dedicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CommandPrompt/motion-pictures-18.llm | Artefacto audiovisual (no LLM) | no disponible | no disponible | apache-2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen modelos comparables porque el artefacto no pertenece a la categoría de modelos de lenguaje. Cualquier comparación con LLM reales sería engañosa.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de lenguaje: no puede generar texto ni ejecutar tareas de IA.
- El tamaño del repo figura como 0.0 GB, lo que sugiere que los ficheros referenciados (`film18.mp4`, `ledger.jsonl`) pueden no estar presentes o no ser accesibles en el momento de la consulta.
- La model card advierte explícitamente de que "no es paquete `.llm` firmado" y de que "no medido: reproducción en iPhone".
- No hay información sobre sesgos, alucinación ni limitaciones lingüísticas porque no hay modelo.
- La licencia apache-2.0 cubre el artefacto publicado, pero no se especifican derechos sobre la música ni sobre posibles materiales de terceros incluidos en el vídeo.
- Las fechas de creación y actualización (2026-12-05) son posteriores a la fecha actual de referencia habitual, lo que conviene verificar antes de citar el recurso en producción.
- No debe citarse este repositorio como evidencia de un modelo entrenado ni de resultados de benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/CommandPrompt/motion-pictures-18.llm
- Visor Plæyr del vídeo: https://commandprompt-plaeyr.static.hf.space/?v=https://huggingface.co/CommandPrompt/motion-pictures-18.llm/resolve/main/film18.mp4&ae
- Fichero de vídeo (referenciado): https://huggingface.co/CommandPrompt/motion-pictures-18.llm/resolve/main/film18.mp4
- Repositorio de la fuente `film18.py`: no disponible (solo se cita el nombre del script en la model card)
