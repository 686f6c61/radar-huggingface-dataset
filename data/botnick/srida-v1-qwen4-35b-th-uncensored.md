# botnick/Srida-v1-Qwen4-35B-TH-Uncensored

## Resumen

Srida v1 es un ajuste fino del modelo Qwen4-35B-A3B orientado al idioma tailandés y publicado sin filtros de contenido. Lo desarrolla el usuario botnick bajo el paraguas del proyecto srida.ai, y combina tres piezas previas: los pesos del modelo Qwen4-35B-A3B de Alibaba Cloud, la variante sin censura de OpenUncensored y la cabeza de salida en tailandés v3.3 de centillex. Su objetivo declarado no es ampliar conocimiento, sino corregir errores de escritura en tailandés que el modelo base arrastra.

La aportación propia es un LoRA de rango 16 con 63 módulos aplicado únicamente a las capas 28 a 39, es decir, las capas finales que controlan la generación de texto. Con ese ajuste el autor reporta una reducción del 87 por ciento en el uso indebido de las partículas de cortesía "khráp" y "khâ", una reducción a la mitad de respuestas truncadas y cero rechazos en 200 peticiones de prueba. Es relevante porque demuestra que un ajuste de apenas 10 MB puede corregir defectos de estilo de un modelo de 35B sin reentrenar el conjunto.

El modelo se distribuye en BF16, en cuantizaciones GGUF desde Q3_K_M hasta Q8_0, en formato LoRA (PEFT y GGUF) y con un proyector multimodal mmproj para lectura de imágenes. La arquitectura es un transformer de mezcla de expertos con 35B parámetros totales y unos 3B activos por token, licencia Apache-2.0 y soporte declarado de tailandés e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), derivado de Qwen4-35B-A3B |
| Parametros totales | 35B (según nombre del modelo base; recuento no verificado) |
| Parametros activos | aproximadamente 3B por token (según model card) |
| Longitud de contexto | no disponible (la model card menciona pruebas con contexto de 32k, sin confirmar el máximo) |
| Tipos de cuantizacion | BF16, GGUF Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0; LoRA en PEFT y GGUF |
| Idiomas soportados | tailandés (th) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF, LoRA (PEFT y GGUF), mmproj para visión |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parámetros totales y aproximadamente 3B activos por token. Sobre esa base se aplican los pesos sin censura de OpenUncensored y se sustituye la cabeza de salida por la versión en tailandés v3.3 de centillex, generada con la herramienta Wisp. El autor no documenta el volumen de tokens de preentrenamiento ni la composición del dataset original, y tampoco detalla si hubo RLHF o DPO en la base.

El ajuste propio es un LoRA de rango 16 con 63 módulos inyectado en las capas 28 a 39, aplicado a una fuerza de 1,5 veces el valor entrenado. Según la model card, ese LoRA se entrenó para atacar cinco defectos concretos: partículas de cortesía mal colocadas, caracteres corruptos (U+FFFD), respuestas cortadas a mitad, palabras duplicadas y palabras inglesas pegadas a palabras tailandesas. No se especifican el número de pasos, el tamaño del dataset de ajuste ni la mezcla exacta de datos.

## Capacidades

- Generación de texto conversacional en tailandés e inglés, con especial atención a la naturalidad de las partículas de cortesía tailandesas.
- Razonamiento y conocimiento general heredados de Qwen4-35B-A3B, sin degradación declarada por el ajuste.
- Generación de código, presumiblemente heredada del modelo base, aunque no se documenta de forma explícita.
- Lectura de imágenes mediante el proyector mmproj en formato GGUF (pipeline image-text-to-text en los tags).
- Comportamiento sin censura: el autor reporta cero rechazos en 200 peticiones de prueba.
- Compatibilidad con llama.cpp y con la librería transformers.
- No se documenta soporte explícito de tool calling, function calling ni flujos de agentes multi-paso.

## Casos de uso

- Atención al cliente en tailandés: el ajuste corrige las partículas de cortesía y los truncamientos, dos defectos muy visibles en conversaciones multi-turno con usuarios tailandeses.
- Generación de contenido editorial en tailandés: útil para redactar borradores donde el estilo formal (khráp/khâ) importa y donde el modelo base fallaba sistemáticamente.
- Procesamiento de documentos con imágenes: con el proyector mmproj se pueden extraer y resumir textos de capturas o formularios escaneados en tailandés.
- Investigación sobre des censura y alineación: al estar liberado sin filtros y con Apache-2.0, sirve para estudiar el comportamiento de modelos sin rechazo en entornos controlados.
- Traducción inglés-tailandés: el par de idiomas declarado permite usarlo como traductor con control de registro formal.
- Despliegue local en estaciones de trabajo: las cuantizaciones GGUF Q3_K_M y Q4_K_M permiten ejecutarlo en equipos con 33 a 40 GB de memoria combinada GPU y RAM.
- Prototipado de asistentes conversacionales en tailandés: la licencia permisiva facilita iterar sin restricciones comerciales.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Solo incluye métricas internas de calidad de escritura en tailandés:

| Metrica | Antes del LoRA | Despues del LoRA |
|---|---|---|
| Uso indebido de khráp/khâ por 100 respuestas | 3,51 | 0,45 (−87 %) |
| Respuestas truncadas | referencia | reduccion a la mitad |
| Rechazos en 200 peticiones | no disponible | 0 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada según la model card, con contexto de 32k y memoria GPU más RAM combinada: Q3_K_M unos 33 GB, Q4_K_M unos 40 GB, Q5_K_M unos 45 GB, Q6_K unos 55 GB, Q8_0 unos 63 GB.
- El proyector mmproj añade 0,6 GB adicionales cuando se activa la lectura de imágenes.
- GPU recomendadas: A100 80 GB o H100 para BF16 y cuantizaciones altas; dos RTX 4090 (24 GB cada una) o una RTX 6000 Ada para Q4_K_M.
- En una sola GPU de consumo de 24 GB no cabe ninguna cuantización completa; el autor remite a la variante Srida Mini para equipos con 8 GB de VRAM o Mac de 16 GB.
- Opciones de despliegue: llama.cpp y Ollama para GGUF, transformers para BF16, y PEFT para el LoRA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Srida v1 | 35B totales, ~3B activos | no disponible | th, en | Apache-2.0 | Ajuste tailandés sin censura |
| Qwen4-35B-A3B | 35B totales, ~3B activos | no disponible | multilingüe | Apache-2.0 | Modelo base original |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales, ~3B activos | no disponible | no disponible | Apache-2.0 | Variante sin rechazo, sin especialización en tailandés |
| centillex/Qwen4-35B-A3B-TH-GGUF | 35B totales, ~3B activos | no disponible | th, en | Apache-2.0 | Cabeza tailandesa sin el LoRA de corrección |

## Limitaciones y advertencias

- Modelo sin censura: no aplica rechazos, por lo que puede generar contenido dañino, ilegal o sexual sin filtro. Requiere moderación externa en cualquier despliegue público.
- Riesgo de alucinación heredado del modelo base, agravado por la ausencia de rechazos.
- Los idiomas verificados son solo tailandés e inglés; el rendimiento en castellano no está evaluado.
- La longitud máxima de contexto no está documentada; las pruebas se hicieron con 32k, pero no se confirma que sea el límite.
- El recuento de 35B parámetros proviene del nombre del modelo base y no está verificado; no debe usarse para inferir tamaño de pesos ni VRAM.
- El ajuste se aplicó a una fuerza de 1,5 veces la entrenada, lo que puede introducir artefactos no medidos fuera del conjunto de evaluación del autor.
- El LoRA en formato GGUF solo funciona junto con los pesos UH (OpenUncensored más cabeza tailandesa), no de forma aislada.
- Aunque la licencia es Apache-2.0, conviene revisar las condiciones de los modelos base encadenados antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/botnick/Srida-v1-Qwen4-35B-TH-Uncensored
- Sitio del proyecto: https://srida.ai
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Cabeza tailandesa: https://huggingface.co/centillex/Qwen4-35B-A3B-TH-GGUF
- Herramienta Wisp: https://github.com/centillex-labs/wisp
- Versión Srida v2: https://huggingface.co/botnick/Srida-v2-Qwen4-35B-TH-Uncensored-GGUF
- Versión Srida Mini: https://huggingface.co/botnick/Srida-Mini-Qwen4-35B-TH-Uncensored-GGUF
- Licencia: https://huggingface.co/botnick/Srida-v1-Qwen4-35B-TH-Uncensored/blob/main/LICENSE
