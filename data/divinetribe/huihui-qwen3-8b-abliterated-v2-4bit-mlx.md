# divinetribe/Huihui-Qwen3-8B-abliterated-v2-4bit-mlx

## Resumen

Huihui-Qwen3-8B-abliterated-v2-4bit-mlx es una conversión cuantizada a 4 bits en formato MLX del modelo Huihui-Qwen3-8B-abliterated-v2, a su vez derivado de Qwen/Qwen3-8B. Lo publica el usuario divinetribe y está pensado para ejecutarse íntegramente en Apple Silicon (M1 a M5), sin GPU dedicada ni conexión a la nube. El modelo base Qwen3-8B es un transformer denso de 8.000 millones de parámetros con 36 capas; la variante "abliterated" de huihui-ai elimina la dirección de rechazo de los pesos para que el modelo responda a instrucciones que un modelo instruct estándar declinaría.

La relevancia de esta ficha radica en que combina tres cosas poco habituales: un modelo de 8B sin censura, una cuantización 4-bit (grupo 64, afín) que reduce el peso en disco a 4,6 GB y un formato nativo para el framework mlx-lm de Apple. Eso permite ejecutar generación de texto conversacional en un MacBook de 16 GB de RAM con latencia propia de inferencia local. El repo acumula 2.328 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3 (36 capas) |
| Parametros totales | 8B (según el nombre del modelo base Qwen3-8B; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | 4-bit afín, group size 64 (via mlx_lm.convert) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (no GGUF, no compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3 con 36 capas y aproximadamente 8.000 millones de parámetros. Sobre el checkpoint Qwen3-8B, huihui-ai aplicó una técnica de "abliteration": se calcula la dirección de rechazo en el espacio de activaciones y se ortogonaliza fuera de los pesos, de modo que el modelo pierde la tendencia a negarse a responder ciertas instrucciones manteniendo la coherencia en tareas ordinarias. Esta conversión de divinetribe no modifica los pesos más allá de la cuantización: aplica un esquema 4-bit afín con group size 64 mediante `mlx_lm.convert` y empaqueta el resultado en safetensors MLX.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base Qwen3-8B; esa información no aparece en la model card proporcionada. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, con soporte de plantilla de chat (`apply_chat_template`).
- Razonamiento y respuesta a instrucciones generales, heredados de Qwen3-8B.
- Comportamiento "uncensored": al haberse eliminado la dirección de rechazo, responde a peticiones que un modelo instruct estándar rechazaría.
- Ejecución 100% local en Apple Silicon mediante mlx-lm, sin API key ni nube.
- Carga en LM Studio y en cualquier runtime que lea modelos MLX.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Asistente conversacional local en MacBook: el modelo se carga con `mlx_lm.load` y responde en inglés con 4,6 GB en disco, cabiendo en un Mac de 16 GB de RAM sin conexión externa.
- Prototipado de agentes locales: forma parte de la colección "Claude Code Local" de divinetribe, que expone un servidor Anthropic-API nativo en MLX para ejecutar agentes sobre Apple Silicon.
- Investigación sobre alineación y censura: al ser una variante abliterated, sirve para estudiar cómo cambia el comportamiento del modelo al eliminar la dirección de rechazo, comparándolo con Qwen3-8B original.
- Generación de texto en entornos aislados (air-gapped): al no requerir red ni GPU dedicada, es adecuado para máquinas Apple sin acceso a internet.
- Evaluación de cuantización 4-bit: útil para medir la degradación de calidad de Qwen3-8B tras cuantizar a 4-bit afín con group size 64 frente al checkpoint en precisión completa.
- Despliegue en portátiles para demos y pruebas de concepto: la combinación de 4,6 GB en disco y soporte nativo en LM Studio facilita enseñar inferencia local en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 4,6 GB en disco; el autor indica que 16 GB de RAM en Mac es "cómodo".
- GPU recomendadas: Apple Silicon M1, M2, M3, M4 y M5 (inferencia on-device). No requiere GPU NVIDIA ni CUDA.
- Cabe en GPU de consumo: sí, en cualquier Mac con chip de la serie M y al menos 16 GB de memoria unificada.
- Opciones de despliegue: mlx-lm (CLI `mlx_lm.generate` y API Python `mlx_lm.load`), LM Studio y runtimes compatibles con MLX. No es compatible con llama.cpp, vLLM ni TGI, ya que el formato es MLX safetensors y no GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3-8B-abliterated-v2-4bit-mlx (este) | 8B | No disponible | Apache 2.0 | MLX safetensors 4-bit | Solo Apple Silicon, sin censura |
| huihui-ai/Huihui-Qwen3-8B-abliterated-v2 | 8B | No disponible | Apache 2.0 | Safetensors (precisión completa) | Modelo base del que deriva esta conversión |
| Qwen/Qwen3-8B | 8B | No disponible | Apache 2.0 | Safetensors | Modelo original, con alineación de seguridad estándar |

Los tres comparten arquitectura y tamaño; las diferencias están en la abliteration (huihui-ai), la cuantización 4-bit y el formato MLX (divinetribe). No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: al haberse eliminado la dirección de rechazo, puede producir contenido que un modelo alineado declinaría; el usuario es responsable de su uso y del cumplimiento legal.
- Riesgo de alucinación: no se documentan evaluaciones de factualidad; como cualquier modelo de 8B, puede inventar datos.
- Idiomas: la model card solo declara inglés (`en`); el rendimiento en castellano no está garantizado.
- Contexto: la longitud de contexto no aparece en la información disponible, por lo que no debe asumirse una ventana concreta.
- Compatibilidad: el formato MLX safetensors no es portable a llama.cpp, vLLM ni TGI; solo funciona en Apple Silicon con mlx-lm o LM Studio.
- Licencia Apache 2.0: permite uso comercial, pero la abliteration puede entrar en conflicto con políticas de uso aceptable del modelo base; conviene revisar los términos de Qwen3-8B.
- Recuento de parámetros no verificado: el tamaño de 8B procede del nombre del modelo base, no de un recuento comprobado.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Huihui-Qwen3-8B-abliterated-v2-4bit-mlx
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen3-8B-abliterated-v2
- Modelo original: https://huggingface.co/Qwen/Qwen3-8B
- Colección "Abliterated MLX for Apple Silicon": https://huggingface.co/collections/divinetribe/text-abliterated-mlx-apple-silicon-6a7ecb045065b03333496ccd
- Repositorio GitHub del autor: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard de agentes locales: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
