# joyfox/Inkling-2-Mini-GSQ-RCO-Uncensor

## Resumen

Inkling-2-Mini-GSQ-RCO-Uncensor es una redistribución de pesos en formato GGUF del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario joyfox en Hugging Face. No se trata de un modelo entrenado desde cero, sino de la fusión de dos artefactos previos: las cuantizaciones mixtas GSQ-RCO de ISTA-DASLab y un adaptador de supresión de rechazos (rank-1) de AtomicChat. El resultado son cuatro ficheros GGUF autónomos que incorporan los pesos del adaptador ya fusionados, de modo que el usuario no necesita cargar un LoRA adicional en tiempo de inferencia.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 26.070.385.152 parámetros totales según los safetensors del modelo base, y pipeline image-text-to-text, lo que indica capacidad de entrada de imagen además de texto. La arquitectura se describe en la model card como "Inkling 2 loop architecture", un diseño que requiere una compilación de llama.cpp que lo soporte. El contexto configurado en el ejemplo de despliegue del autor es de 32.768 tokens.

La relevancia de esta ficha es doble: por un lado documenta una vía práctica de ejecutar un MoE multimodal de ~26B en hardware de consumo mediante cuantización agresiva (desde 8,98 GB); por otro, ilustra el ecosistema de modificaciones de comportamiento (supresión de rechazos) sobre modelos abiertos y sus caveats técnicos, ya que la recalibración de la cuantización no se repitió tras la fusión del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), "Inkling 2 loop architecture" según la model card; multimodal image-text-to-text |
| Parametros totales | 26.070.385.152 (dato de safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en el ejemplo de despliegue del autor (`-c 32768`); máximo nativo no disponible |
| Tipos de cuantizacion | IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S (cuantización mixta GSQ-RCO); proyector de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de visión GGUF BF16 separado |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con capacidad multimodal (entrada de imagen y texto), identificado en la model card como "Inkling 2 loop architecture". No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo original; esos datos no aparecen en la información proporcionada.

Lo relevante desde el punto de vista técnico es el proceso de construcción de estos GGUF. Se parte de las cuantizaciones GSQ-RCO de ISTA-DASLab, que emplean precisión mixta (distintos tipos de cuantización por tensor) y calibración con imatrix. Sobre ellas se fusionó un adaptador rank-1 de AtomicChat mediante `llama-export-lora`, afectando a 49 tensores objetivo. De los 48 tensores modificados que tenían tipos de origen cuantizados, se reconvirtieron a su tipo de tensor original; el embedding de tokens editado permaneció en BF16. El resto de tensores conservaron tipo y valores originales, y los ficheros resultantes no contienen metadatos de LoRA en tiempo de ejecución. La búsqueda y calibración originales de GSQ-RCO no se repitieron tras la edición, por lo que el autor los describe explícitamente como ficheros "derivados de GSQ-RCO" y no como resultados de una nueva calibración. No se aplicó ningún pase de Heretic.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla Jinja (`--jinja`) para el formateo de chat.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), mediante el proyector de visión BF16 opcional; el autor verificó una respuesta correcta de color sobre una imagen sintética con la variante IQ3_S.
- Razonamiento y respuesta a instrucciones heredados del modelo base; no hay desglose publicado de capacidades específicas por tarea.
- Comportamiento con supresión de rechazos incorporada por fusión del adaptador de AtomicChat: el autor advierte que las respuestas aún pueden ser rechazos y que el comportamiento varía según el prompt y los parámetros de muestreo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; la model card incluye texto en chino en su descripción, pero no declara idiomas soportados.
- Modo thinking explícito, audio u otras modalidades: no disponible.

## Casos de uso

- Inferencia local de un MoE multimodal de ~26B en GPU de consumo: con la variante IQ2_S (8,98 GB) el modelo cabe en tarjetas de 12-16 GB de VRAM, lo que permite desplegar un modelo grande en estaciones de trabajo sin GPU de datacenter.
- Análisis de documentos con imagen y texto: el pipeline image-text-to-text y el proyector BF16 permiten enviar capturas, diagramas o páginas escaneadas junto a una pregunta textual, usando `--mmproj` en llama-server.
- Asistentes conversacionales autoalojados: el ejemplo del autor levanta `llama-server` con plantilla Jinja y 32.768 tokens de contexto, adecuado para chat multi-turno con historial largo en entornos con requisitos de privacidad.
- Experimentación en investigación sobre alineación y rechazos: al incorporar un adaptador de supresión de rechazos fusionado, sirve para estudiar cómo varía la tasa de rechazo según prompt y muestreo, comparándolo con los GGUF originales de ISTA-DASLab.
- Prototipado de pipelines RAG con contexto largo: los 32.768 tokens configurados permiten inyectar varios documentos recuperados en el prompt sin truncamiento agresivo.
- Evaluación comparativa de cuantizaciones: disponer de cuatro precisiones (IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S) con los mismos tensores y nombres permite medir el impacto de la cuantización en calidad y velocidad sobre el mismo modelo.
- Despliegue en CPU o entornos mixtos CPU/GPU: al ser GGUF compatible con llama.cpp, puede ejecutarse con volcado parcial de capas a GPU (`-ngl`) en máquinas sin GPU dedicada, a costa de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que los resultados reportados por ISTA-DASLab corresponden a sus GGUF sin editar y los de AtomicChat a su propio setup de evaluación, y que ninguno constituye una medida de estos ficheros fusionados. Las comprobaciones realizadas son de funcionalidad (carga y respuesta a un prompt corto de texto; respuesta correcta de color en IQ3_S con imagen sintética), no de calidad ni de tasa de rechazo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 9-12 GB para los pesos según variante (IQ2_S 8,98 GB; Q2_K_XL 9,79 GB; IQ3_XXS 10,61 GB; IQ3_S 11,43 GB), más overhead de contexto KV y del proyector de visión (0,64 GB) si se usa imagen.
- GPU verificada por el autor: una A100 80 GB con `-ngl 99 -c 32768 -np 1` y la compilación de llama.cpp en el commit `2a8bf0f`.
- GPU de consumo: las variantes de 9-11,5 GB son compatibles con tarjetas de 12 GB o más (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) si se ajusta el contexto; en 8 GB no caben los pesos completos en VRAM y requerirían offload parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-server`) con una build que soporte la arquitectura "Inkling 2 loop"; requiere `--jinja` para la plantilla de chat y `--mmproj` solo para entrada de imagen. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles; el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| joyfox/Inkling-2-Mini-GSQ-RCO-Uncensor | 26,07 B (MoE) | 32.768 en ejemplo de despliegue | GGUF mixto, 8,98-11,43 GB | Apache-2.0 | Adaptador de supresión de rechazos fusionado; sin recalibrar |
| ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF | 26,07 B (mismo base) | no disponible | GGUF GSQ-RCO calibrado | Apache-2.0 (según modelo base) | Cuantización original con calibración; sin edición de comportamiento |
| AtomicChat/Inkling-2-Mini-Uncensored-GGUF | 26,07 B (mismo base) | no disponible | GGUF + adaptador LoRA en runtime | Apache-2.0 (según modelo base) | Requiere cargar el adaptador por separado; evaluación propia del autor |
| thinkingmachines/Inkling-2-Mini | 26,07 B (MoE) | no disponible | safetensors (pesos completos) | Apache-2.0 | Modelo base multimodal original |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada, por lo que la comparación se limita a parámetros, formato, licencia y flujo de despliegue.

## Limitaciones y advertencias

- Los ficheros son derivados de GSQ-RCO sin recalibración tras la fusión del adaptador; la cuantización de tensores editados puede comportarse de forma distinta a aplicar el adaptador en tiempo de ejecución, como advierte el propio autor.
- El comportamiento de supresión de rechazos no es determinista: las respuestas aún pueden ser rechazos y varían según prompt y parámetros de muestreo. No hay medición publicada de tasa de rechazo para estos ficheros.
- No existen benchmarks de calidad para estos GGUF fusionados; los resultados de ISTA-DASLab y AtomicChat no son extrapolables.
- Riesgo de alucinación: no cuantificado en la información disponible; es un riesgo inherente a los modelos generativos y no hay evaluación específica para esta variante.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas soportados: no declarados; la ausencia de esta información impide garantizar calidad multilingüe.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los derechos sobre el modelo base, las cuantizaciones y la edición de comportamiento pertenecen a sus respectivos autores; conviene revisar las cards de origen.
- Dependencia de una build concreta de llama.cpp que soporte la arquitectura "Inkling 2 loop"; compilaciones antiguas no cargarán el modelo.
- El contexto de 32.768 tokens es el valor usado en el ejemplo del autor, no necesariamente el máximo nativo del modelo.
- La model card está redactada parcialmente en chino e inglés; no hay documentación en castellano.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/joyfox/Inkling-2-Mini-GSQ-RCO-Uncensor
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizaciones GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Adaptador de supresión de rechazos de AtomicChat: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
- llama.cpp (repositorio): https://github.com/ggml-org/llama.cpp
- Commit de llama.cpp usado en las comprobaciones: https://github.com/ggml-org/llama.cpp/commit/2a8bf0f593472159d8805e9c2a6efb482634db05
- Heretic (herramienta de ablación de rechazos, no aplicada): https://github.com/p-e-w/heretic
- Licencia Apache-2.0: https://huggingface.co/joyfox/Inkling-2-Mini-GSQ-RCO-Uncensor/blob/main/LICENSE
