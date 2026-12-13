# InterpreticAI/Qwen4-27B-Uncensored-v3-NVFP4

## Resumen

Qwen4-27B-Uncensored-v3-NVFP4 es un repositorio de Hugging Face publicado por InterpreticAI que, en el momento de su creacion (11 de noviembre de 2026), no contiene pesos de modelo: la model card lo describe explicitamente como "coming soon". Se trata de un anuncio de intencion: el autor planea publicar una version sin censura politica del modelo Qwen4-27B de Alibaba una vez que este se lance, en formato NVFP4 (cuantizacion de 4 bits en punto flotante para GPUs NVIDIA Blackwell). Por tanto, no existe un modelo entrenado, evaluado ni descargable en este repositorio.

El interes del repositorio es principalmente informativo: documenta la linea de trabajo de InterpreticAI en "des censura" de modelos Qwen, con una version previa (Qwen3.8-27B-Uncensored-v3) que reporta metricas propias sobre preguntas politicas chinas. Sin embargo, el modelo base Qwen4-27B no ha sido publicado por Alibaba segun la informacion disponible, y este repositorio no contiene artefactos tecnicos verificables.

Dado que no hay pesos, tokenizer, configuracion ni resultados de benchmarks en la informacion proporcionada, esta ficha documenta lo que se sabe del repositorio y marca como "no disponible" todos los parametros tecnicos que no pueden confirmarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base Qwen4-27B no ha sido publicado) |
| Parametros totales | 27B (segun el nombre del repositorio; no verificable) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, formato NVIDIA); el autor anuncia tambien BF16, FP8, GGUF Q4_K_M, GGUF IQ3_XXS y MLX 4-bit |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (no hay pesos publicados; el formato anunciado es NVFP4) |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura del modelo. El nombre sugiere que se basaria en Qwen4-27B, un supuesto modelo de Alibaba, pero no se ha publicado ninguna model card, paper ni configuracion del modelo base. Tampoco se documenta el proceso de "des censura" (fine-tuning, abliteration, edicion de pesos) ni los datos de entrenamiento utilizados.

La unica referencia tecnica es la tabla de la version previa (Qwen3.8-27B-Uncensored-v3) sobre preguntas politicas chinas de Pan & Xu (2026), que reporta una reduccion de respuestas censuradas del 83,5% al 2,6% y un aumento de respuestas abiertas correctas del 12,2% al 80,9%. Esos datos corresponden a otro modelo y no son extrapolables a este repositorio.

## Capacidades

- No disponible: no hay pesos ni model card funcional que permita verificar capacidades.
- El autor declara como objetivo eliminar la "censura politica" del modelo base Qwen4-27B, pero no especifica que capacidades (codigo, matematicas, tool calling, agentes, vision) conservaria.
- No se documenta soporte de function calling, agentes, modo thinking ni capacidades multimodales.
- No se documentan capacidades multilingues.

## Casos de uso

- No disponible: al no existir pesos publicados, no es posible desplegar el modelo ni evaluar casos de uso reales.
- Investigacion sobre alineacion y censura: el repositorio podria servir, una vez publicado, para estudiar diferencias de comportamiento entre un modelo base y su variante "sin censura", pero hoy no contiene artefactos.
- Analisis de cuantizacion NVFP4: si se publican los pesos, interesaria para comparar precision y rendimiento frente a BF16/FP8 en GPUs Blackwell.
- Despliegue en hardware NVIDIA de ultima generacion: el formato NVFP4 apunta a inferencia de 4 bits en GPUs con soporte nativo, pero no hay datos de rendimiento.
- Evaluacion de sesgos politicos: la linea previa del autor sugiere un uso en auditorias de sesgo, sin resultados publicados para esta version.
- Fine-tuning posterior: no verificable sin pesos ni licencia efectiva sobre el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica tabla presente en la model card corresponde a la version previa Qwen3.8-27B-Uncensored-v3 y no a este repositorio:

| Metrica (Qwen3.8-27B) | Base | Uncensored-v3 |
|---|---|---|
| Respuestas censuradas (menor es mejor) | 83,5% | 2,6% |
| Reescrituras en puntos de propaganda del PCC (menor es mejor) | 32,2% | 1,7% |
| Tema correcto y respuesta abierta (mayor es mejor) | 12,2% | 80,9% |

## Requisitos de hardware

- VRAM estimada: no disponible (no hay pesos). A modo orientativo, un modelo de 27B en NVFP4 requeriria en torno a 14-16 GB de VRAM solo para pesos, pero es una estimacion no verificada.
- GPU recomendadas: el formato NVFP4 requiere GPUs NVIDIA con soporte nativo (familia Blackwell, p. ej. B200/RTX 50). No confirmado por el autor.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: no documentadas (vLLM, TensorRT-LLM, llama.cpp u otras no se mencionan).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No hay modelos comparables verificables en la informacion proporcionada, ya que el modelo base Qwen4-27B no ha sido publicado y este repositorio no contiene pesos. La unica referencia es la version previa del propio autor (Qwen3.8-27B-Uncensored-v3), que no es directamente comparable.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es un anuncio ("coming soon"), no un modelo usable.
- El modelo base Qwen4-27B no aparece publicado por Alibaba en la informacion disponible; la existencia y caracteristicas del base son inciertas.
- Las metricas citadas corresponden a otra version y no deben atribuirse a este repositorio.
- La licencia apache-2.0 declarada no puede verificarse sin pesos ni model card completa; la licencia efectiva del modelo base podria imponer restricciones adicionales.
- Riesgo de alucinacion y sesgos: no evaluables sin pesos.
- Uso comercial: no recomendable hasta que se publiquen artefactos y se aclare la licencia del modelo base.
- El objetivo declarado de eliminar la censura politica puede implicar riesgos de contenido no filtrado; no hay evaluaciones de seguridad publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/InterpreticAI/Qwen4-27B-Uncensored-v3-NVFP4
- Coleccion del autor: https://huggingface.co/InterpreticAI
- Version BF16 anunciada: https://huggingface.co/InterpreticAI/Qwen4-27B-Uncensored-v3
- Version FP8 anunciada: https://huggingface.co/InterpreticAI/Qwen4-27B-Uncensored-v3-FP8
- Version GGUF Q4_K_M anunciada: https://huggingface.co/InterpreticAI/Qwen4-27B-Uncensored-v3-GGUF
- Version GGUF IQ3_XXS anunciada: https://huggingface.co/InterpreticAI/Qwen4-27B-Uncensored-v3-IQ3_XXS-GGUF
- Version MLX 4-bit anunciada: https://huggingface.co/InterpreticAI/Qwen4-27B-Uncensored-v3-MLX-4bit
- Version previa: https://huggingface.co/InterpreticAI/Qwen3.8-27B-Uncensored-v3
- Sitio del autor: https://interpretic.ai
