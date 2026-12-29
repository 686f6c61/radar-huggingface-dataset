# Maxkuo/Qwen3-ASR-1.7B-zh-TW-eagle3

## Resumen

Qwen3-ASR-1.7B-zh-TW-eagle3 es un modelo borrador (draft model) de decodificación especulativa basado en la arquitectura EAGLE-3, publicado por el usuario Maxkuo. No es un modelo de reconocimiento automático del habla por sí mismo: acompaña al modelo de transcripción Maxkuo/Qwen3-ASR-1.7B-zh-TW para acelerar su decodificación proponiendo los siguientes tokens, que el modelo principal verifica después en una sola pasada. Solo los tokens que el modelo principal acepta se conservan, de modo que la salida final sigue siendo decisión suya.

El borrador tiene 71,31 millones de parámetros en float16 y lee los estados ocultos de las capas 2, 14 y 25 del modelo Qwen3-ASR de 1,7B, los normaliza y los combina antes de alimentar una única capa de decodificador con autoatención causal. Es el punto de referencia de 1,7B del informe técnico EchoDraft sobre decodificación especulativa sin caché en reconocimiento del habla basado en LLM, y se entrenó con los mismos datos y ajustes que el borrador EAGLE-3 del modelo de 0,6B.

Su relevancia es práctica: la decodificación especulativa reduce la latencia de transcripción en producción sin sacrificar exactitud de tokens, pero la arquitectura EAGLE-3 necesita pesos y una capa de fusión específicos para cada modelo cribado. Este repositorio documenta una variante con normalización RMS de los estados ocultos antes de combinarlos, un ajuste experimental introducido porque las capas profundas del modelo de 1,7B producen valores mucho mayores que las del 0,6B. Existe además una versión más reciente llamada eagle3-postnorm y un borrador alternativo EchoDraft sin autoatención ni caché creciente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EAGLE-3 (capa única de decodificador con autoatención causal sobre estados ocultos combinados de las capas 2, 14 y 25 del modelo base, con normalización RMS sin pesos aprendidos) |
| Parametros totales | 71,31 millones (checkpoint PyTorch en float16); versión vLLM: no disponible en la información |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en float16) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | CC BY-SA 4.0 (el repositorio incluye además LICENSE-APACHE-2.0 correspondiente a Qwen3-ASR original) |
| Formato de pesos | safetensors (float16, 142.885.952 bytes en raíz; 277.116.560 bytes en carpeta vllm/) |

## Arquitectura y entrenamiento

El borrador sigue la estructura de EAGLE-3. En cada posición, los estados ocultos de Qwen después de las capas 2, 14 y 25 se concatenan y se proyectan de vuelta al ancho del modelo. Una única capa de decodificador con autoatención causal lee, en cada posición, el embedding del siguiente token junto con ese estado combinado; su atención cubre toda la secuencia, incluidas las posiciones de audio, y el borrador mantiene su propia caché de clave/valor. Cada propuesta se puntúa con los embeddings de tokens del propio Qwen, restringidos a los 32.768 tokens que Qwen escribe con más frecuencia, aunque la verificación del modelo principal emplea el vocabulario completo.

El cambio diferenciador frente al EAGLE-3 original es la normalización previa a la concatenación: cada uno de los tres estados se divide por su raíz de la media cuadrática en float32, sin pesos aprendidos. Las capas profundas del modelo de 1,7B contienen valores bastante mayores que las del 0,6B (en la capa 25, aproximadamente 3,3 veces mayores, con dos canales muy superiores al resto), lo que ralentizaba el entrenamiento con entradas sin normalizar. En el informe se indica que el borrador con entradas sin normalizar producía 2,91 tokens por ronda con 5 propuestas sobre segmentos de validación, frente a 3,25 del normalizado; tras 10 épocas, la diferencia en los cuatro conjuntos de prueba osciló entre 0,10 y 0,23 tokens.

El entrenamiento utilizó las transcripciones de Qwen en 98.245 segmentos (122,6 horas), con AdamW a 3e-4, 10 épocas, inicialización aleatoria y una RTX 4090. Se desenrolla 5 pasos con pesos 0,9^(j−1), de modo que el paso j usa la posición t+j. Las propuestas forman una única cadena, sin árbol de borradores. El checkpoint de la carpeta `vllm/` se carga como `LlamaForCausalLMEagle3` y mapea la normalización mediante `fc_norm` con todos los pesos a 1, además de `d2t` para traducir los tokens propuestos al vocabulario de Qwen; se probó con vLLM 0.35.0rc1.dev208 (nightly 9bf3920).

## Capacidades

- Generación de propuestas de tokens para decodificación especulativa junto a Qwen3-ASR-1.7B-zh-TW (no realiza transcripción por sí mismo).
- Verificación a cargo del modelo principal, que conserva la decisión final sobre cada token.
- Lectura combinada de tres capas intermedias (2, 14 y 25) del modelo base, con normalización RMS.
- Puntuación de propuestas limitada a los 32.768 tokens más frecuentes de Qwen, mientras la verificación usa el vocabulario completo.
- Compatibilidad con la librería `qwen3-asr-draft` (script `example.py` que compara tiempos y texto con y sin borrador) y con vLLM mediante la versión en `vllm/`.
- Procesamiento de archivos de audio: los archivos de más de 30 segundos se dividen en fragmentos antes de la decodificación.
- No es un `assistant_model` predictor-de-transformers ni de vLLM de uso directo.

## Casos de uso

- Aceleración de transcripción en producción: integrar el borrador con Qwen3-ASR-1.7B-zh-TW mediante la librería `qwen3-asr-draft` reduce la latencia por ronda de decodificación manteniendo intercambio de tokens con el modelo principal, útil para APIs de ASR con SLA estrictos.
- Servicios de subtitulado en tiempo real: con audio dividido en trozos de menos de 30 segundos, la decodificación especulativa puede sostener flujos casi en vivo en chino y en inglés sin cambiar la exactitud de la salida.
- Procesado por lotes de archivos largos: dividir grabaciones extensas en segmentos y ejecutar la pareja modelo principal + borrador en pipeline con vLLM para aumentar el throughput cuando la GPU no está saturada.
- Evaluación comparativa de decodificación especulativa: emplear `example.py` para medir el tiempo, los tokens por ronda y las diferencias de texto frente a la decodificación sin borrador, replicando el protocolo del informe EchoDraft.
- Investigación sobre normalización de estados ocultos: servir como referencia reproducible del efecto de la normalización RMS previa a la concatenación en modelos de 1,7B frente a los de 0,6B.
- Despliegue con vLLM que ya soporta EAGLE-3: cargar la carpeta `vllm/` como `LlamaForCausalLMEagle3` junto al modelo principal mediante la opción de configuración especulativa para entornos de inferencia gestionada.
- Validación de paridad numérica: verificar en float32 la concordancia exacta de salidas frente a float16/bfloat16, donde las diferencias quedan acotadas a empates casi exactos de tokens.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tokens por ronda (segmentos de validación, 5 propuestas, con normalización) | 3,25 |
| Tokens por ronda (misma configuración, sin normalización) | 2,91 |
| Tokens por ronda (entradas sin normalizar, LR reducido) | 2,98 |
| Diferencia en cuatro conjuntos de prueba a 10 épocas (normalizado vs. sin normalizar) | 0,10 a 0,23 tokens |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER, etc.) en la información disponible. Los datos anteriores proceden del informe EchoDraft sobre la aceptación de tokens por ronda durante el entrenamiento.

## Requisitos de hardware

- VRAM estimada para el borrador: no disponible en la información; el checkpoint en float16 pesa alrededor de 143 MB en raíz y unos 277 MB en la versión vLLM, a lo que hay que sumar la caché de clave/valor creciente con la secuencia.
- Memoria total de la pareja: gobernada por Qwen3-ASR-1.7B-zh-TW, de la que no se datos de VRAM en la información disponible.
- GPU recomendadas: no disponibles en la información; el entrenamiento se realizó en una RTX 4090.
- Cabe en GPU de consumo: el borrador por sí solo ocuparía una fracción pequeña de VRAM de una GPU de consumo, pero el conjunto depende del modelo de 1,7B.
- Opciones de despliegue: librería `qwen3-asr-draft` (entorno `uv` con Python 3.12, extra `[vad]`) y vLLM (probado en 0.35.0rc1.dev208). No es un `assistant_model` soportado de forma directa en transformers o vLLM.
- Latencia y throughput: no disponibles de forma numérica; el autor recomienda bfloat16 en GPU y señala que en float32 las salidas son idénticas a la decodificación sin borrador.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maxkuo/Qwen3-ASR-1.7B-zh-TW-eagle3 | Borrador EAGLE-3 (con normalización RMS) | 71,31 M | No disponible | CC BY-SA 4.0 | Hugging Face |
| Maxkuo/Qwen3-ASR-1.7B-zh-TW-eagle3-postnorm | Versión más reciente del borrador EAGLE-3 | No disponible | No disponible | No disponible | Hugging Face |
| Maxkuo/Qwen3-ASR-1.7B-zh-TW-draft (EchoDraft) | Borrador alternativo sin autoatención ni caché creciente | No disponible | No disponible | No disponible | Hugging Face |
| Maxkuo/Qwen3-ASR-0.6B-zh-TW-eagle3 | Borrador EAGLE-3 para el modelo de 0,6B | No disponible | No disponible | No disponible | Hugging Face |
| Maxkuo/Qwen3-ASR-1.7B-zh-TW | Modelo principal de reconocimiento del habla | 1,7B (por nombre) | No disponible | Licencia del modelo base no disponible (el repo incluye LICENSE-APACHE-2.0) | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de reconocimiento del habla: no puede transcribir de forma autónoma y solo funciona emparejado con Qwen3-ASR-1.7B-zh-TW.
- No es un `assistant_model` directo para transformers ni para vLLM en el formato de raíz; para vLLM debe usarse la carpeta `vllm/` y la configuración especulativa.
- En GPU con bfloat16, algunos fragmentos pueden diferir ligeramente de la decodificación sin borrador porque la verificación simultánea de varios tokens redondea de forma distinta; en float32 las salidas son idénticas.
- Las mayúsculas y minúsculas implican diferencias casi empatadas (muletillas, comas) que pueden intercambiarse en bfloat16.
- Sus pesos están optimizados para el vocabulario restringido de propuestas de Qwen (32.768 tokens frecuentes); la verificación usa el vocabulario completo.
- Sesgos, alucinaciones y riesgos de seguridad propios del modelo principal no están documentados en la información disponible; al no generar contenido de forma autónoma, hereda los del base.
- La licencia CC BY-SA 4.0 impone obligaciones de atribución y de compartir igual cualquier obra derivada; verificar compatibilidad antes de uso comercial en productos propietarios.
- Existe una advertencia visible del autor de que hay una versión más reciente (`eagle3-postnorm`), por lo que este repositorio puede quedar obsoleto.
- Solo se declaran idiomas chino e inglés; no hay garantía para otras lenguas.
- La longituud de contexto no está documentada; la atención cubre toda la secuencia, incluidas posiciones de audio, por lo que la memoria crece con la longitud del audio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-eagle3
- Versión actualizada (postnorm): https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-eagle3-postnorm
- Modelo base: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW
- Borrador EchoDraft y informe técnico (PDF): https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-EchoDraft/blob/265afee390c64dbb9d46249de53aff763d5510aa/EchoDraft-report.pdf
- Borrador EchoDraft: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-draft
- Borrador EAGLE-3 para el modelo de 0,6B: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-eagle3
- Paper EAGLE-3: https://arxiv.org/abs/2503.01840
- Código `qwen3-asr-draft`: https://github.com/maxkuo-gc/qwen3-asr-draft
