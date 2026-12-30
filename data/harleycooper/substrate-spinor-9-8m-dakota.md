# HarleyCooper/Substrate-Spinor-9.8M-Dakota

## Resumen

Substrate Spinor 9.8M · Dakota es un modelo experimental de predicción causal de bytes a nivel de byte (byte-level), desarrollado por HarleyCooper. Se trata de un modelo recurrente de pequeño tamaño (9.802.784 parámetros) diseñado como estudio de transcripción histórica sobre exportaciones del diccionario Riggs (Dakota1890), con 17.997 líneas de entradas y glosas en ambas direcciones y 1.890 reservadas para evaluación. No es un modelo de instrucciones ni un asistente conversacional: es un predictor de siguiente byte entrenado desde cero sobre un corpus muy específico.

El modelo implementa una interpretación independiente del borrador "spinor" de diciembre de 2026 (spinor_loop_transformer), con un núcleo recurrente de 384 dimensiones y tres bloques entre un preludio y una coda independientes. Emplea parches de cuatro bytes con lectura causal estricta de bytes y muestreo de 2 a 7 ciclos por paso, diferenciando a través de los dos últimos. Su relevancia es principalmente metodológica: sirve como banco de pruebas reproducible de arquitecturas recurrentes con bucle ("loop transformer") y como estudio lingüístico histórico del dakota, no como herramienta de producción.

El entrenamiento se realizó en una única NVIDIA H100 80GB en Prime Intellect con PyTorch 2.8.0+cu128, una semilla (42), cuatro pasadas sobre 695.812 bytes de entrenamiento, 1.360 pasos de AdamW, batch 4 y secuencia de 512 bytes. El autor advierte explícitamente de que no hay validación por hablantes modernos, ni fluidez lingüística, ni respaldo comunitario, ni precisión de traducción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer recurrente con bucle ("spinor loop"), núcleo de 384 dimensiones y tres bloques entre preludio y coda independientes; parches de 4 bytes con lectura causal de bytes |
| Parámetros totales | 9.802.784 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 bytes (ventana de entrenamiento); evaluación también a 64 bytes |
| Tipos de cuantización | No disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | No disponible como idioma natural; opera a nivel de byte sobre texto histórico en dakota (diccionario Riggs) |
| Licencia | No disponible |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es un transformer recurrente con bucle: un preludio independiente procesa la entrada, seguido de un núcleo recurrente de 384 dimensiones con tres bloques que se aplica repetidamente (de 2 a 7 ciclos por paso, con diferenciación a través de los dos últimos ciclos y un ancla viva tras el preludio), y una coda independiente que produce la lectura de bytes. La entrada se divide en parches de cuatro bytes y la salida es una predicción causal estricta de siguiente byte. El autor indica que su implementación coincide con el recuento E2 Huginn de 9.801.825 parámetros, pero que es una implementación independiente: usa su propia calibración de atención y parametrización de puentes, AdamW en lugar de MP-2S, ventanas más cortas y datos distintos.

El entrenamiento parte de cero para cada dominio, con una sola semilla (42) y sin early stopping ni selección de modelo sobre datos de test. El corpus son 17.997 líneas de entradas y glosas del diccionario histórico Riggs en ambas direcciones (con 1.890 reservadas), separando familias morfológicas en el split directo y exigiendo formas exactas atestiguadas en el mismo lado del split para las entradas inversas. Se realizaron cuatro pasadas sobre 695.812 bytes de entrenamiento en 1.360 pasos de AdamW con batch 4 y secuencia de 512 bytes, en una H100 80GB. El autor señala que una reejecución en CPU de Raspberry Pi a 512 bytes y tres bucles difirió en 3,43e-08 bits por byte respecto al resultado de referencia.

## Capacidades

- Predicción causal de siguiente byte a nivel de byte (byte-level), sin tokenizador.
- Modelado de secuencias con bucle recurrente configurable (2 a 7 ciclos por paso; evaluación a 1, 3, 6 y 12 bucles).
- Procesamiento de texto histórico en dakota (entradas y glosas del diccionario Riggs) en ambas direcciones.
- Ejecución en CPU (el código de test funciona en CPU; verificado en Raspberry Pi).
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso en el sentido de un LLM de instrucciones.
- No dispone de capacidades multilingües declaradas ni de visión, audio o modo de razonamiento.
- No es un modelo de instrucciones: no se debe inferir seguimiento de instrucciones ni precisión factual.

## Casos de uso

- Estudio de transcripción histórica del dakota: el modelo se usaría para explorar patrones morfológicos y de glosa en el diccionario Riggs, evaluando bits por byte y precisión de siguiente byte sobre el split reservado, dado que el corpus está separado por familias morfológicas.
- Banco de pruebas de arquitecturas recurrentes con bucle: investigadores pueden reproducir el experimento spinor con ventanas de 64 y 512 bytes y distintos números de bucles para medir el efecto del número de ciclos en bits por byte (de 2,45950 a 1 bucle a 2,41828 a 3 bucles en 512 bytes).
- Validación de implementaciones independientes: el modelo sirve para comparar una implementación propia frente al recuento de parámetros E2 Huginn (9.801.825) y frente a los resultados publicados por los autores originales del borrador spinor.
- Inferencia en dispositivos de bajo consumo: al ser un modelo de 9,8M parámetros con código de test en CPU, puede ejecutarse en Raspberry Pi para experimentos de predicción de bytes sin GPU, con la reproducibilidad verificada (diferencia de 3,43e-08 bits por byte).
- Análisis de robustez a nivel de byte: permite estudiar cómo se comporta un predictor byte-level ante fragmentos que pueden ser UTF-8 inválido, útil para investigar tokenización alternativa en lenguas de bajos recursos.
- Docencia y experimentación en modelos pequeños: sirve como ejemplo reproducible de entrenamiento desde cero (1.360 pasos, batch 4, secuencia 512) para ilustrar el ciclo completo de entrenamiento y evaluación sin selección sobre test.

## Benchmarks y rendimiento

Resultados en held-out (predicciones de byte con teacher forcing):

| Bytes por ventana × bucles | Bits por byte ↓ | Precisión de siguiente byte |
|---|---:|---:|
| 512×1 | 2,45950 | 49,01% |
| 512×3 | 2,41828 | 49,73% |
| 512×6 | 2,41883 | 49,76% |
| 512×12 | 2,41968 | 49,75% |
| 64×3 | 2,54542 | 47,40% |
| 64×6 | 2,54779 | 47,27% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor advierte de que son predicciones de byte con teacher forcing, que un fragmento puede ser UTF-8 inválido y que no se debe inferir seguimiento de instrucciones ni precisión factual.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 9,8M de parámetros en fp32 los pesos ocupan aproximadamente 39 MB, por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una NVIDIA H100 80GB, pero la inferencia de test funciona en CPU.
- Cabe en GPU consumer: sí, por tamaño (9,8M de parámetros); no hay requisitos publicados específicos.
- Opciones de despliegue: carga directa con PyTorch y safetensors (`load_file("model.safetensors")` y la clase `Books` de `spinor98`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se documenta una reejecución en CPU de Raspberry Pi con diferencia de 3,43e-08 bits por byte respecto a la referencia, sin cifras de latencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (predictores byte-level recurrentes de ~9,8M de parámetros). El único punto de referencia citado es el recuento E2 Huginn de 9.801.825 parámetros del borrador spinor original, cuyos resultados publicados son separados de los de esta implementación.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta sesgos específicos, pero el corpus es un diccionario histórico del siglo XIX, con los sesgos propios de una fuente de esa época.
- Riesgo de alucinación: el autor advierte de que las secuencias generadas pueden ser sin sentido y que no se debe inferir precisión factual ni seguimiento de instrucciones.
- Limitaciones de contexto o idioma: ventana de 512 bytes (evaluada también a 64 bytes); opera a nivel de byte, sin tokenizador ni idiomas naturales declarados; un fragmento puede ser UTF-8 inválido.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial.
- Caveats para producción: es un modelo experimental de investigación, no un asistente; no hay validación por hablantes modernos, ni fluidez lingüística, ni respaldo comunitario, ni precisión de traducción; el autor recomienda revisar el código fuente Python antes de ejecutarlo; las dependencias son torch, numpy y safetensors; el script de entrenamiento espera archivos de texto en una subcarpeta llamada `dakota`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HarleyCooper/Substrate-Spinor-9.8M-Dakota
- Demo interactiva: https://huggingface.co/spaces/HarleyCooper/Substrate-Spinor-Books
- Rama de desarrollo Substrate (spinor-books-98m): https://github.com/HarleyCoops/Substrate/tree/dev/spinor-books-98m/10-spinor-loop-pi5/books
- Dakota1890 (exportaciones Lexgym del diccionario Riggs): https://github.com/HarleyCoops/Dakota1890
- Borrador spinor (spinor_loop_transformer): https://github.com/evaccorp/spinor_loop_transformer/tree/0430bbc2ae9c56a2e8de5e0813cb010916cd4782
