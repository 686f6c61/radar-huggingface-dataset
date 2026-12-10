# Lucasgitguy-co/Rumble-2.1-MLX

## Resumen

Rumble-2.1-MLX es la conversión al formato MLX del modelo Rumble-2.1, un sistema de reconocimiento automático del habla (ASR) desarrollado por el usuario Lucasgitguy-co. Se trata de un adaptador LoRA entrenado sobre una arquitectura propia basada en Qwen3-ASR, orientado a la transcripción multilingüe en galés (cy), suajili (sw), inglés (en) y neerlandés (nl), con datos de calibración y evaluación procedentes del dataset Google FLEURS.

La relevancia de esta ficha radica en que el repositorio MLX contiene los mismos tensores que el checkpoint original (392 tensores en 2 ficheros, verificados valor a valor contra el commit `8b79442`), empaquetados como contenedores sin pérdida con nombres, formas y dtypes originales y SHA-256 por tensor en `parameters.json`. Al ser una arquitectura personalizada, no puede ejecutarse directamente con llama.cpp, Ollama ni mlx-lm; requiere el código del proyecto y el script `tensor_export.py` incluido.

El modelo es de nicho: apenas 24 descargas y 0 likes en el momento de la consulta, con un tamaño de repositorio de 0,1 GB. Su interés es principalmente para desarrolladores que ya trabajan con el ecosistema MLX de Apple y quieren reproducir o afinar el adaptador ASR en hardware Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | personalizada basada en Qwen3-ASR (no ejecutable en llama.cpp/Ollama/mlx-lm) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (contenedores sin pérdida, sin cuantización publicada) |
| Idiomas soportados | cy (galés), sw (suajili), en (inglés), nl (neerlandés) |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (contenedores sin pérdida de tensores, 2 ficheros, 392 tensores) |

## Arquitectura y entrenamiento

La model card indica que Rumble-2.1-MLX es un adaptador LoRA sobre el modelo Rumble-2.1, cuya arquitectura se describe como "custom" y vinculada a Qwen3-ASR. No se detalla en la información disponible el número de parámetros, la composición exacta del dataset de entrenamiento ni si se aplicaron técnicas de RLHF o DPO. Los datos de evaluación y calibración provienen de Google FLEURS, según la etiqueta `dataset:google/fleurs`.

El repositorio MLX no introduce cambios en los pesos: los 392 tensores son idénticos, valor a valor, al checkpoint original en el commit `8b79442`, y cada tensor incluye su SHA-256 en `parameters.json`, verificado tras la escritura. El autor proporciona scripts de entrenamiento y evaluación en el repositorio de GitHub del proyecto, así como la herramienta `lvw-calibrate` para la calibración. La conversión a MLX se realiza mediante `tensor_export.py`, que expone `load_weights` (arrays MLX) y `torch_state` (state dict de PyTorch para la red original).

## Capacidades

- Reconocimiento automático del habla (ASR) en galés, suajili, inglés y neerlandés.
- Transcripción de audio a texto con un adaptador LoRA afinado sobre Qwen3-ASR.
- Carga de pesos en formato MLX para inferencia en hardware Apple Silicon.
- Exportación a state dict de PyTorch para ejecutar la red original.
- Verificación de integridad de tensores mediante SHA-256.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de audio en galés para medios públicos o archivos audiovisuales regionales: el modelo cubre `cy`, un idioma con pocos recursos ASR, lo que lo hace útil para digitalizar contenido en esa lengua.
- Subtitulado automático de vídeo en suajili para proyectos educativos o de ONG en África Oriental, aprovechando el soporte específico de `sw`.
- Generación de transcripciones en neerlandés para actas de reuniones o atención al cliente en Bélgica y Países Bajos.
- Pipeline de ASR en aplicaciones macOS/iOS: al estar en formato MLX, puede integrarse en apps nativas de Apple Silicon usando el código del proyecto y `tensor_export.py`.
- Investigación en adaptadores LoRA para ASR multilingüe: el repositorio incluye scripts de entrenamiento y la herramienta `lvw-calibrate`, lo que facilita reproducir y extender el ajuste fino.
- Evaluación comparativa sobre FLEURS: el uso del dataset Google FLEURS permite comparar resultados con otros sistemas ASR en los cuatro idiomas soportados.
- Verificación de integridad en producción: los SHA-256 por tensor permiten auditar que los pesos desplegados coinciden con el checkpoint original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a los resultados de la ficha de Rumble-2.1, indicando que, al ser los pesos idénticos, esos resultados aplican sin cambios a esta copia MLX, pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parámetros totales ni cuantizaciones).
- GPU recomendadas: no disponible; el formato MLX está orientado a Apple Silicon (chips M1/M2/M3/M4 y posteriores).
- Compatibilidad con GPU consumer: no confirmada; requiere el código del proyecto, no funciona con llama.cpp, Ollama ni mlx-lm.
- Opciones de despliegue: carga mediante `tensor_export.py` (`load_weights` o `torch_state`) y el código del repositorio GitHub del proyecto; no compatible con vLLM, TGI, llama.cpp, Ollama ni mlx-lm de forma directa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Rumble-2.1-MLX | ASR (LoRA sobre Qwen3-ASR) | cy, sw, en, nl | apache-2.0 | MLX | Hugging Face, 24 descargas |
| Rumble-2.1 (original) | ASR (LoRA sobre Qwen3-ASR) | cy, sw, en, nl | apache-2.0 | original | Hugging Face |
| Rumble-2.1-GGUF | ASR (LoRA sobre Qwen3-ASR) | cy, sw, en, nl | apache-2.0 | GGUF | Hugging Face |

No se dispone de información sobre otros modelos ASR comparables (por ejemplo, Whisper o Qwen3-ASR base) en la documentación proporcionada, por lo que no se incluyen cifras comparativas de rendimiento.

## Limitaciones y advertencias

- Arquitectura personalizada: no se puede ejecutar con llama.cpp, Ollama ni mlx-lm; requiere el código del proyecto y `tensor_export.py`.
- Cobertura lingüística limitada a cuatro idiomas (cy, sw, en, nl); no se documenta soporte para castellano.
- No se publican parámetros totales, contexto, cuantizaciones ni benchmarks en la información disponible, lo que dificulta estimar requisitos de producción.
- Riesgo de alucinación y errores de transcripción inherente a los sistemas ASR, especialmente en idiomas de bajos recursos como el galés y el suajili.
- Sesgos potenciales derivados de los datos de entrenamiento y de FLEURS, no documentados por el autor.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de documentación de rendimiento desaconseja su uso en producción sin evaluación previa.
- Repositorio con muy poca tracción (24 descargas, 0 likes), lo que reduce la validación comunitaria y el soporte.
- El adaptador depende del modelo base Rumble-2.1; cambios en este pueden afectar la reproducibilidad.

## Enlaces

- [Rumble-2.1-MLX en Hugging Face](https://huggingface.co/Lucasgitguy-co/Rumble-2.1-MLX)
- [Rumble-2.1 (original)](https://huggingface.co/Lucasgitguy-co/Rumble-2.1)
- [Rumble-2.1-GGUF](https://huggingface.co/Lucasgitguy-co/Rumble-2.1-GGUF)
- [Repositorio GitHub del proyecto](https://github.com/Gitguy268/rumble-2.1)
- [Scripts de verificación (verify_container.py / verify_pair.py)](https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep)
- [Herramienta lvw-calibrate](https://github.com/Gitguy268/lvw-calibrate)
- [Dataset Google FLEURS](https://huggingface.co/datasets/google/fleurs)
