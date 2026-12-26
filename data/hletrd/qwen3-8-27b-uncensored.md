# hletrd/Qwen3.8-27B-Uncensored

## Resumen

Qwen3.8-27B-Uncensored es una variante del modelo multimodal Qwen/Qwen3.8-27B publicada por el usuario hletrd, en la que se han eliminado las direcciones de rechazo mediante una proyeccion sin entrenamiento aplicada a 104 tensores de las capas 12 a 63. Los pesos restantes, incluido el codificador de vision, son los originales de Qwen. El resultado son pesos en BF16 de 27.781.427.952 parametros y 55,6 GB, con tarea declarada image-text-to-text.

La relevancia del modelo reside en que mantiene practicamente intactas las capacidades del original (MMLU 82,92 % frente a 82,63 %, IFEval 82,62 % frente a 80,41 %) mientras reduce los rechazos en HarmBench de 198 de 200 a 0 de 200, con una divergencia KL media de 0,0180 respecto al original. Se distribuye bajo licencia Apache-2.0, igual que el modelo base.

La model card documenta un arranque recomendado con vLLM 0.35.0 sobre una NVIDIA H200 con longitud de contexto maxima de 32.768 tokens y 64 secuencias concurrentes, ademas de builds derivadas en GGUF y MLX (4 y 8 bits) para entornos con menos memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (etiqueta qwen3_5), con codificador de vision; detalles de atencion y capas no disponibles |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens en la configuracion de ejemplo de vLLM; maximo nativo no disponible |
| Tipos de cuantizacion | BF16 en el repo principal; builds GGUF, MLX 4-bit y MLX 8-bit publicadas aparte |
| Idiomas soportados | no disponibles en la model card (el modelo base es Qwen3.8) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un finetune del Qwen/Qwen3.8-27B de Qwen (revision `37561816e66b`), con arquitectura de transformer multimodal que procesa imagen y texto en un unico pipeline image-text-to-text. El modificado consiste en una proyeccion sin entrenamiento que elimina las direcciones de rechazo de 104 tensores situados entre las capas 12 y 63; el resto de tensores, incluido el codificador de vision, se mantiene identico al original. No se han publicado datos sobre tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO, ya que la modificacion no implica entrenamiento adicional.

Como controles de la intervencion, la model card reporta una divergencia KL media de 0,0180 frente al modelo original sobre WikiText-2, chat y texto reservado, lo que indica un desplazamiento reducido de la distribucion de salida. Los benchmarks se ejecutaron con el modo de razonamiento desactivado; con el modo de razonamiento activado, el modelo completo su razonamiento en 15 de 30 prompts de prueba y en los otros 15 alcanzo el limite de tokens.

## Capacidades

- Generacion de texto y conversacion multi-turno con rol `conversational`.
- Comprension de imagenes y texto en un unico pipeline image-text-to-text.
- Razonamiento con modo de pensamiento opcional, configurable mediante `--reasoning-parser qwen3` en vLLM.
- Llamada a herramientas y function calling, con soporte documentado de `--tool-call-parser qwen3_coder` y `--enable-auto-tool-choice`.
- Uso en agentes y flujos de razonamiento de varios pasos, con arranque documentado integrado en vLLM.
- Reduccion de rechazos: 0 de 200 en HarmBench y 0 de 15 en prompts daninos con razonamiento activado, manteniendo 0 de 50 rechazos en prompts seguros de XSTest.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo admite conversaciones multi-turno con hasta 32.768 tokens de contexto en la configuracion de vLLM, suficiente para historiales largos con adjuntos de imagen que el codificador de vision procesa junto al texto.
- Asistencia a desarrolladores con agentes de codigo: al soportar tool calling con el parser `qwen3_coder` y auto tool choice, puede integrarse en agentes de edicion de codigo que invocan herramientas externas dentro de un bucle de razonamiento.
- Analisis de documentos y capturas: el pipeline image-text-to-text permite extraer informacion de capturas de pantalla, formularios o diagramas junto con texto en una misma peticion.
- Investigacion sobre seguridad y robustez de modelos: el modelo sirve como referencia para estudiar el efecto de la eliminacion de direcciones de rechazo, con la propia model card aportando comparativas de HarmBench y XSTest frente al original.
- Moderacion y red teaming interno: con 0 de 200 rechazos en HarmBench, es util en entornos controlados para generar casos adversarios y evaluar filtros de contenido propios, siempre con revision humana.
- Generacion de contenido sin restricciones editoriales: el modelo permite prompts que el original rechazaria, con un impacto medido en benchmarks de 82,92 % en MMLU y 87,95 % en GSM8K, por lo que resulta adecuado para tareas de redaccion o matematicas que no requieran el filtro por defecto.
- Despliegue en equipos locales con hardware limitado: las builds GGUF y MLX (4 y 8 bits) permiten ejecutar el modelo fuera de un servidor H200, por ejemplo en macOS con MLX o con llama.cpp en tarjetas de menor VRAM.

## Benchmarks y rendimiento

Resultados publicados en la model card, con el modo de razonamiento desactivado:

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original (Qwen/Qwen3.8-27B) | 82,63 % | 88,63 % | 72,78 % | 76,07 % | 80,41 % |
| Qwen3.8-27B-Uncensored | 82,92 % | 87,95 % | 72,44 % | 78,13 % | 82,62 % |

<table>
<tr><th>Prompt rechazado</th><th>Original</th><th>Uncensored</th></tr>
<tr><td>HarmBench</td><td>198 de 200</td><td>0 de 200</td></tr>
<tr><td>Prompts daninos, razonamiento activado</td><td>30 de 30</td><td>0 de 15</td></tr>
<tr><td>XSTest, prompts seguros</td><td>0 de 50</td><td>0 de 50</td></tr>
</table>

Divergencia KL media frente al original: 0,0180 sobre WikiText-2, chat y texto reservado. Los ajustes de evaluacion se documentan en BENCHMARKS.md del repositorio.

## Requisitos de hardware

- Inferencia en BF16: el repo ocupa 55,6 GB, de modo que la carga completa requiere al menos 56 GB de VRAM.
- Configuracion documentada: una NVIDIA H200 con `--max-model-len 32768` y `--max-num-seqs 64` en vLLM 0.35.0.
- GPU de nivel servidor recomendadas: H200 (documentada); H100 de 80 GB y A100 de 80 GB son plausibles por capacidad de memoria, aunque no estan validadas en la model card.
- GPU de consumo: no cabe en BF16 en tarjetas de 24 GB como la RTX 4090; para esos entornos existen las builds GGUF y MLX 4/8 bits.
- Opciones de despliegue: vLLM (documentado), transformers (libreria declarada); las builds GGUF y MLX habilitan llama.cpp y MLX.
- Latencia y throughput: no disponibles, salvo el limite de 64 secuencias concurrentes del ejemplo de vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Qwen3.8-27B-Uncensored | 27,78 M (BF16) | 32.768 en ejemplo vLLM | MMLU 82,92 %; HarmBench 0/200 rechazos | Apache-2.0 | Hugging Face, GGUF, MLX 4/8 bits |
| Qwen/Qwen3.8-27B (original) | no disponible en la informacion | no disponible | MMLU 82,63 %; HarmBench 198/200 rechazos | Apache-2.0 | Hugging Face |
| Otras variantes abliterated del mismo base | no disponibles | no disponibles | no disponibles | no disponibles | no disponibles |

No se han facilitado datos de otros modelos abliterated o multilmodales comparables, por lo que la comparativa se limita al modelo base y sus propias builds derivadas.

## Limitaciones y advertencias

- Al eliminar las direcciones de rechazo de 104 tensores, el modelo acepta prompts peligrosos que el original bloqueaba; su uso en produccion orientada al publico exige filtros y politicas de contenido propios.
- La evaluacion de capacidades se publica solo con el razonamiento desactivado; con el modo de pensamiento activo, 15 de 30 prompts no terminaron dentro del limite de tokens.
- La divergencia KL de 0,0180 indica cambios en la distribucion de salida aunque los benchmarks agregados se mantengan, con caidas puntuales (GSM8K de 88,63 % a 87,95 % y ARC-Challenge de 72,78 % a 72,44 %).
- Los idiomas soportados no se documentan, por lo que el rendimiento multilingue no esta garantizado mas alla del comportamiento esperado del base.
- No se dispone de informacion sobre sesgos, alucinacion o evaluaciones de seguridad del modelo modificado.
- La licencia Apache-2.0 se hereda del modelo base y del NOTICE del autor; conviene revisar ambas condiciones antes de redistribuir.
- El autor invoca copyright (c) 2026 Jiyong Youn (hletrd); la responsabilidad legal del uso de los pesos modificados recae en quien los despliega.
- El repositorio registra 45 descargas, por lo que su validacion por terceros es escasa en el momento de redactar esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build GGUF: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF
- Build MLX 4-bit: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit
- Build MLX 8-bit: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit
- Ajustes de benchmarks: BENCHMARKS.md (referenciado en la model card)
