# MercuriusDream/reasoning-extraction-mlx

## Resumen

reasoning-extraction-mlx es un paquete de pesos cuantizados para Apple Silicon del modelo de investigación reasoning_extraction, desarrollado por el usuario independiente MercuriusDream. Se trata de un decodificador tipo transformer de 97,6 millones de parámetros diseñado para una tarea muy concreta: extraer y citar la frase relevante de un pasaje corto en inglés que responde a una pregunta dada. No es un chatbot general ni un modelo conversacional, sino una herramienta experimental de extracción extractiva.

La relevancia de esta publicación es doble. Por un lado, ofrece los cinco checkpoints del modelo original (main, base, tight-kl, plain-control y unpinned-rep1) en dos niveles de cuantización, 4 bits y 8 bits, empaquetados específicamente para el framework MLX de Apple. Por otro, el runner incluido implementa directamente el mecanismo propietario Block AttnRes, sin necesidad de PyTorch ni de conversión intermedia, lo que facilita la reproducibilidad en hardware de consumo.

El modelo es deliberadamente limitado: su ventana de entrada es de 192 tokens (incluyendo marcadores) y genera como máximo 64 tokens. Puede copiar la frase equivocada, repetir texto o inventar una respuesta, tal como advierte el propio autor. Su interés es principalmente académico y de experimentación con arquitecturas de atención y cuantización en MLX, no de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder con mecanismo Block AttnRes |
| Parámetros totales | 97,6 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 192 tokens de entrada (incluyendo marcadores); máximo 64 tokens generados |
| Tipos de cuantización | 4 bits y 8 bits (MLX affine, 64 pesos por grupo, escalas y sesgos FP32) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors empaquetados para MLX (no GGUF, no compatibles con mlx-lm estándar) |

## Arquitectura y entrenamiento

El modelo base es un decodificador transformer de 97,6 M de parámetros con un mecanismo de atención denominado Block AttnRes, documentado en el repositorio del autor. Los pesos cuantizados empaquetan las 48 matrices lineales y el embedding de entrada/salida atado; las ganancias y las consultas de profundidad permanecen en FP32. La cuantización utiliza MLX 0.32.5 con cuantización afín, grupos de 64 pesos y escalas y sesgos en FP32. El runner desempaqueta únicamente las filas de embedding solicitadas y emplea `quantized_matmul` para proyecciones y lectura.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card original atribuye el uso del dataset *Your thoughts on AI* de Anthropic, pero no detalla el proceso de entrenamiento. Los pesos aquí publicados son una cuantización de los checkpoints FP32 originales sin entrenamiento adicional. La innovación técnica destacable es el mecanismo Block AttnRes y el hecho de que el runner lo implemente directamente sin dependencia de PyTorch.

## Capacidades

- Extracción extractiva: dado un pasaje corto en inglés y una pregunta, el modelo intenta citar la frase relevante del pasaje.
- Generación de texto limitada al formato de cita (no conversacional).
- Modo `--raw` que omite la instrucción de cita y permite observar la generación sin ese condicionamiento.
- Ejecución en CPU o GPU de Apple Silicon mediante MLX (`--cpu` selecciona CPU).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Multilingüe: no, solo inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación sobre atención: el mecanismo Block AttnRes puede estudiarse de forma aislada en un modelo pequeño, con el runner incluido, para analizar su comportamiento en tareas de extracción.
- Experimentación con cuantización MLX: comparar los cinco checkpoints en 4 y 8 bits permite evaluar el impacto de la cuantización en una tarea concreta y acotada.
- Docencia y demostraciones: un modelo de 97,6 M de parámetros que cabe en 61,2 MB (4 bits) es adecuado para ilustrar pipelines de cuantización y ejecución en Apple Silicon en entornos formativos.
- Pruebas de reproducibilidad: los scripts `quantize_mlx.py` y `check_quantized_mlx.py` permiten verificar la fidelidad numérica del empaquetado (diferencia máxima absoluta inferior a 0,000013 en los tests del autor).
- Evaluación de robustez extractiva: los checkpoints plain-control y unpinned-rep1 permiten comparar variantes de entrenamiento frente a main en la misma tarea.
- Prototipado de extracción de respuestas en pasajes muy cortos: para casos donde la ventana de 192 tokens sea suficiente y se acepte la tasa de error del modelo, puede servir como componente de un pipeline mayor con validación posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las puntuaciones FP32 del modelo original no son evaluaciones de estos archivos cuantizados. El autor señala que una única prompt no establece una clasificación de calidad: en el ejemplo proporcionado, `main` 4-bit devolvió "It closes at six." y `main` 8-bit repitió esa misma frase.

## Requisitos de hardware

- VRAM/espacio: los archivos pesan 61,2 MB (4 bits) y 110,0 MB (8 bits) por checkpoint; el repositorio completo ocupa 0,9 GB.
- Hardware objetivo: Apple Silicon (MLX). Cabe holgadamente en cualquier Mac con chip M1 o posterior.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato es MLX y no es compatible con CUDA sin conversión.
- Despliegue: exclusivamente mediante el runner `run_mlx.py` incluido; no es compatible con vLLM, llama.cpp, Ollama ni TGI, ni con `mlx-lm` estándar.
- Latencia y throughput: no disponibles. El autor confirma que la generación en GPU finalizó en los diez archivos con el ejemplo proporcionado.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de extracción extractiva con mecanismo Block AttnRes ni alternativas MLX equivalentes.

## Limitaciones y advertencias

- El modelo puede copiar la frase equivocada, repetir texto o inventar una respuesta; no es fiable como extractor de producción sin validación.
- No es un chatbot general; su uso fuera de la tarea de extracción de citas no está soportado.
- Ventana de entrada muy reducida (192 tokens) y salida máxima de 64 tokens.
- Solo inglés.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero el autor advierte que es una release independiente no avalada por Anthropic.
- Los pesos son una cuantización sin entrenamiento adicional; las evaluaciones del modelo FP32 original no aplican a estos archivos.
- No es compatible con herramientas estándar del ecosistema (GGUF, mlx-lm, vLLM); requiere el runner específico incluido.
- Riesgo de sesgos: no documentado en la información disponible.

## Enlaces

- [Hugging Face: MercuriusDream/reasoning-extraction-mlx](https://huggingface.co/MercuriusDream/reasoning-extraction-mlx)
- [Modelo base: MercuriusDream/reasoning_extraction](https://huggingface.co/MercuriusDream/reasoning_extraction)
- [Documentación del mecanismo Block AttnRes](https://github.com/MercuriusDream/reasoning_extraction/tree/main/docs/mechanisms)
- [Repositorio del modelo original](https://github.com/MercuriusDream/reasoning_extraction)
