# master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-4bit

## Resumen

Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon del modelo Jumping-Omni-Gemma-4-26B-A4B-Uncensored, publicado por el usuario master-is-six en Hugging Face. Se trata de una conversion MLX con `group_size=64` y cuantizacion afina, pensada para ejecutarse en hardware de Apple (chips de la serie M) mediante el stack MLX de Apple. El modelo base parte de la familia Gemma 4 y presenta una arquitectura de mezcla de expertos (MoE) con 25.805.936.206 parametros totales y 4.000 millones de parametros activos, segun se deduce del sufijo "A4B" del nombre.

El modelo resuelve el problema de ejecutar un modelo multimodal de gran tamano (image-text-to-text) en un equipo de sobremesa o portatil con Apple Silicon, algo inviable con los pesos en precision completa. La cuantizacion a 4 bits reduce el repositorio a 15,4 GB (14,32 GiB de pesos), lo que permite cargarlo en configuraciones de memoria unificada de 24-32 GB. La etiqueta "uncensored" indica que el autor ha eliminado o reducido las capas de alineacion y rechazo del modelo original.

Es relevante ahora porque combina tres tendencias: modelos MoE eficientes en inferencia, despliegue local en hardware de consumo y pipelines multimodales (texto e imagen) accesibles mediante servidores compatibles con la API de OpenAI. La licencia Apache 2.0 facilita su uso comercial, aunque la naturaleza "uncensored" introduce riesgos que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal image-text-to-text (familia Gemma 4) |
| Parametros totales | 25.805.936.206 (25,8 mil millones) |
| Parametros activos | 4.000 millones (aproximado, segun sufijo A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, MLX affine, `group_size=64` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 14,32 GiB |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia Gemma 4 en variante MoE, con 25,8 mil millones de parametros totales y aproximadamente 4 mil millones activos por token. El pipeline declarado es `image-text-to-text`, lo que implica un codificador visual acoplado a un decodificador de lenguaje; el modelo acepta imagenes y texto como entrada y genera texto. La cuantizacion MLX aplicada es afina de 4 bits con tamano de grupo 64, un esquema habitual en MLX que mantiene escalas por bloque para reducir el error de cuantizacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. El autor indica que la conversion fue verificada mediante una prueba de carga y decodificacion en vivo con MLX antes de la subida, pero no documenta el proceso de "uncensoring" aplicado al modelo base ni los datos usados para ello. Tampoco se detalla si la variante base es un ajuste fino sobre Gemma 4 o un modelo entrenado desde cero.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y respuesta en texto (image-text-to-text), segun el pipeline declarado.
- Razonamiento y generacion de codigo, heredados del modelo base Gemma 4 (no verificado en esta cuantizacion).
- Capacidades multilingues: no documentadas en la informacion disponible.
- Soporte de tool calling y function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo "uncensored": el autor indica que se han reducido las restricciones de rechazo, lo que afecta al comportamiento en consultas sensibles.
- Integracion con runtimes compatibles con la API de OpenAI (LM Studio, Open WebUI, SillyTavern, Claude Code/OpenCode via servidor local).

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con `mlx_lm.server` en un chip M-series con memoria unificada suficiente, ofreciendo un endpoint compatible con OpenAI para integrarse en clientes de chat.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, permite extraer y resumir informacion de capturas, diagramas o documentos escaneados en un flujo local sin enviar datos a la nube.
- Prototipado de agentes con LM Studio: la cuantizacion 4 bits y el backend MLX permiten cargar el modelo en LM Studio y usarlo como motor de un agente local para pruebas de razonamiento multi-paso.
- Desarrollo de aplicaciones de escritorio para macOS: integrable via `mlx-vlm`/`mlx-lm` en apps nativas que requieran inferencia local sin dependencia de GPU dedicada.
- Investigacion sobre alineacion y seguridad: la variante "uncensored" permite estudiar el comportamiento del modelo sin capas de rechazo, util para analisis de sesgos y robustez en entornos controlados.
- Generacion de contenido creativo sin filtros: escritura de ficcion, guiones o material que el modelo base rechazaria por sus politicas de seguridad, siempre que el uso cumpla la legalidad aplicable.
- Servidor local para herramientas de codigo: mediante el servidor OpenAI-compatible puede conectarse a clientes tipo Claude Code o OpenCode para asistencia de programacion en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 14,32 GiB de pesos mas overhead de activaciones y cache KV; se recomienda un minimo de 24 GB de memoria unificada y idealmente 32 GB o mas para contexto largo.
- GPU recomendadas: chips Apple Silicon M1 Pro/Max, M2 Pro/Max/Ultra, M3 Pro/Max/Ultra, M4 Pro/Max; no aplica a GPU NVIDIA o AMD porque el formato es MLX.
- Cabe en equipos de consumo Apple con 24 GB o mas de memoria unificada; en configuraciones de 16 GB es probable que no quepa con contexto utilizable.
- Opciones de despliegue: `mlx-lm` (`python -m mlx_lm.server`), `mlx-vlm`, LM Studio con backend MLX, Open WebUI, SillyTavern y cualquier cliente compatible con la API de OpenAI apuntando al servidor local.
- Latencia y throughput: no disponibles; dependeran del chip concreto y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-4bit | 25,8 B totales / ~4 B activos | no disponible | apache-2.0 | MLX safetensors 4-bit | Hugging Face (0 descargas) |
| Modelo base Jumping-Omni-Gemma-4-26B-A4B-Uncensored | 25,8 B totales / ~4 B activos | no disponible | apache-2.0 | safetensors (precision original) | Hugging Face |
| Gemma 4 26B A4B (familia original) | 25,8 B totales / ~4 B activos | no disponible | licencia Gemma (no verificada) | safetensors, GGUF | Hugging Face / Google |

La comparativa con otras alternativas de la misma categoria (por ejemplo, otros MoE multimodales de ~25 B o cuantizaciones GGUF para llama.cpp) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una variante "uncensored", el modelo puede generar contenido que los modelos alineados rechazarian; no es adecuado para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se ha documentado ninguna evaluacion de fidelidad en esta cuantizacion.
- La cuantizacion a 4 bits introduce perdida de precision respecto al modelo base; el impacto en tareas de razonamiento y vision no esta medido.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el autor no documenta la procedencia de los datos de entrenamiento ni del proceso de "uncensoring", lo que puede plantear dudas de cumplimiento.
- El modelo solo es ejecutable en Apple Silicon via MLX; no es portable a CUDA ni a CPU convencional sin reconversion.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion de la comunidad sobre su calidad o estabilidad.
- No se documenta la longitud de contexto, lo que impide planificar aplicaciones con ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored
- Documentacion de MLX: https://github.com/ml-explore/mlx
- `mlx-lm`: https://github.com/ml-explore/mlx-lm
- `mlx-vlm`: https://github.com/Blaizzy/mlx-vlm
- LM Studio: https://lmstudio.ai
