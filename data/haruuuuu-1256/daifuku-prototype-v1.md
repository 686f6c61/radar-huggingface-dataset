# haruuuuu-1256/daifuku-prototype-v1

## Resumen

daifuku-prototype-v1 es un modelo de conversión kana-kanji (かな漢字変換) para japonés, desarrollado por el usuario haruuuuu-1256 dentro del proyecto daifuku. Resuelve el problema de la transliteración de entrada japonesa: transformar secuencias de kana en la combinación correcta de kanji, kana y símbolos que el usuario pretende escribir. Es la pieza central de un motor de entrada (IME) y, por tanto, su calidad afecta directamente a la experiencia de escritura en japonés.

El modelo es un transformer denso de tipo GPT-2 con 12 capas, dimensión de embedding de 768, 12 cabezas de atención y una capa interna de 2560, con 81.007.104 parámetros totales. Deriva de un proceso de poda estructurada y destilación desde tres modelos profesores (sweet-zenz-v1.2-small, zenz-v2.5-medium y zenz-v3.1-small), seguido de cuantización consciente del entrenamiento y optimización de preferencias centrada en homófonos. Se distribuye como un único GGUF de 46,55 MB en cuantización IQ4_XS.

Su relevancia radica en la relación entre tamaño y rendimiento: con 46,55 MB supera en AJIMEE-Bench al modelo profesor zenz-v3.1-small de 90M en FP32 (86,5% frente a 86,0%) y reduce la tasa de error MinCER un 19,0% respecto al profesor de 310M. Está pensado para ejecutarse en CPU Arm64 y en entornos de recursos limitados, lo que lo hace adecuado para IME embebidos y aplicaciones de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo GPT-2 (12 capas, n_embd=768, 12 cabezas, n_inner=2560) |
| Parametros totales | 81.007.104 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS (4 bits no lineal); token_embd y output del vocabulario de 6.000 tokens protegidos en Q8_0 |
| Idiomas soportados | Japonés (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (archivo daifuku-prototype-v1-IQ4_XS.gguf, 46,55 MB) |

## Arquitectura y entrenamiento

La arquitectura es un GPT-2 denso estándar sin modificaciones estructurales, lo que permite abrirlo directamente con llama.cpp sin parches. El proceso de construcción parte de un modelo de 90,5M de parámetros al que se aplica poda estructurada Wanda sobre la FFN, reduciendo la capa interna de 3072 a 2560 y dejando 81,0M de parámetros. Sobre esa base se realiza una destilación 1 a 1 de las 12 capas de estado oculto con un ensemble de tres profesores: sweet-zenz-v1.2-small (90M), zenz-v2.5-medium (310M) y zenz-v3.1-small (90M), con eliminación estricta de contaminación de datos mediante coincidencia exacta y n-gramas de 8.

La receta continúa con una cuantización consciente del entrenamiento (QAT) de tipo MSE-Clipped Group-32 Affine, denominada AW-QAT, seguida de una optimización de preferencias TDPO centrada en diferencias (Diff-Focused) que pondera los tokens kanji de homófonos. Finalmente se aplica cuantización no lineal IQ4_XS con una matriz de importancia imatrix generada mediante TARQ RAREBAL. El resultado es un modelo de 46,55 MB que conserva el rendimiento de conversión de sus profesores.

## Capacidades

- Conversión kana-kanji (かな漢字変換): transforma secuencias de kana en texto japonés con la selección correcta de kanji, incluyendo la resolución de homófonos.
- Generación de texto condicionada a la lectura de entrada, orientada a la composición de frases en japonés dentro de un IME.
- Manejo de variantes ortográficas (表記揺れ): la evaluación con registros reales de usuarios reporta un 94,51% de coincidencia tolerante a variantes.
- Ejecución en CPU: funciona en llama.cpp estándar, con rendimiento medido de 298,0 tok/s en Arm64 a 1 hilo y 441,6 tok/s a 4 hilos.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible indica que puede servirse a través de infraestructura de inferencia compatible.
- No dispone de soporte documentado de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al japonés.

## Casos de uso

- Motor de entrada (IME) de escritorio: el modelo convierte las secuencias de kana que el usuario teclea en kanji correctos; su tamaño de 46,55 MB permite integrarlo en aplicaciones de escritorio sin dependencias de GPU.
- IME en dispositivos de recursos limitados: al ejecutarse en CPU Arm64 a 298 tok/s con un solo hilo, es viable en mini-PC, Raspberry Pi o portátiles de gama baja.
- Corrección de homófonos en textos: la optimización TDPO centrada en diferencias de kanji homófonos lo hace adecuado para desambiguar palabras con la misma lectura, un caso frecuente en la escritura japonesa.
- Transcripción asistida de voz a texto japonés: tras un reconocimiento de voz que produce kana, el modelo puede generar la representación en kanji para subtítulos o actas.
- Normalización de entradas en formularios: convierte lecturas en kana introducidas por el usuario en nombres y direcciones japonesas con la grafía kanji esperada.
- Procesamiento por lotes de corpus japoneses: al ser un GGUF ligero, puede desplegarse en pipelines de conversión masiva de lecturas a kanji con bajo coste de cómputo.
- Integración en editores y herramientas de texto: como dependencia embebida en aplicaciones de edición que necesiten conversión kana-kanji sin conexión a servicios externos.

## Benchmarks y rendimiento

| Modelo | Formato | Tamano | AJIMEE-Bench | Lenient | MinCER | ctx | noctx | Arm64 CPU 1T | Arm64 CPU 4T |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| daifuku-prototype-v1 (Track B) | IQ4_XS GGUF | 46,55 MB | 86,5% | 87,5% | 0,01800 | 82,0% | 91,0% | 298,0 tok/s | 441,6 tok/s |
| zenz-v3.1-small (referencia) | FP32 | 360 MB | 86,0% | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| zenz-v2.5-medium (referencia) | FP32 | 1.240 MB | 88,5% | no disponible | 0,02223 | no disponible | no disponible | no disponible | no disponible |

En registros reales de usuarios de IME (364 muestras) el modelo alcanza un 84,62% de coincidencia exacta y un 94,51% de coincidencia tolerante a variantes ortográficas. La reducción de MinCER respecto al profesor de 310M es del 19,0%.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en la cuantización IQ4_XS distribuida; el archivo pesa 46,55 MB.
- GPU recomendadas: no requiere GPU; está optimizado para CPU. Cualquier GPU con soporte de llama.cpp puede ejecutarlo, pero no aporta ventaja significativa por su tamaño.
- Cabe en cualquier GPU de consumo e incluso en sistemas sin GPU dedicada, al ejecutarse en CPU.
- Opciones de despliegue: llama.cpp estándar (sin parches), servidores compatibles con endpoints y la variante de llama.cpp específica de Zenzai si se ajusta el metadato del tokenizador.
- Latencia y throughput: 298,0 tok/s en Arm64 CPU a 1 hilo y 441,6 tok/s a 4 hilos, según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AJIMEE-Bench | MinCER | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| daifuku-prototype-v1 | 81,0M | no disponible | 86,5% | 0,01800 | CC BY-SA 4.0 | GGUF en Hugging Face |
| Miwa-Keita/zenz-v3.1-small | 90M | no disponible | 86,0% | no disponible | no disponible | FP32 en Hugging Face |
| Miwa-Keita/zenz-v2.5-medium | 310M | no disponible | 88,5% | 0,02223 | no disponible | FP32 en Hugging Face |

daifuku-prototype-v1 ofrece un rendimiento superior a zenz-v3.1-small con la mitad de tamaño de archivo y una tasa de error inferior a zenz-v2.5-medium, a costa de una licencia copyleft (CC BY-SA 4.0) que condiciona su uso comercial.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre corpus japoneses puede heredar sesgos léxicos y de registro de esos datos.
- Riesgo de alucinación: como modelo generativo, puede producir lecturas de kanji plausibles pero incorrectas, especialmente en nombres propios y términos poco frecuentes.
- Limitaciones de idioma: solo soporta japonés; no se ha documentado capacidad multilingüe.
- Limitaciones de contexto: la longitud de contexto no está especificada en la información disponible.
- Restricciones de licencia: CC BY-SA 4.0 es una licencia copyleft que exige compartir las obras derivadas bajo la misma licencia y atribuir al autor; conviene revisar su compatibilidad con productos comerciales cerrados.
- Metadatos del GGUF: el prototipo se convirtió con tokenizer.ggml.pre = default para abrirse en llama.cpp estándar; si se usa el fork de llama.cpp específico de Zenzai, es necesario sustituir el metadato a gpt2-small-japanese-char.
- Madurez: se trata de un prototipo (v1, Track B) sin descargas ni valoraciones registradas en Hugging Face en el momento de la consulta, por lo que su validación en producción es limitada.
- El repositorio figura con tamaño 0.0 GB pese a que la model card indica un archivo de 46,55 MB; conviene verificar la disponibilidad real de los pesos antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haruuuuu-1256/daifuku-prototype-v1
- Modelo base sweet-zenz-v1.2-small: https://huggingface.co/haruuuuu-1256/sweet-zenz-v1.2-small
- Modelo profesor zenz-v2.5-medium: https://huggingface.co/Miwa-Keita/zenz-v2.5-medium
- Modelo profesor zenz-v3.1-small: https://huggingface.co/Miwa-Keita/zenz-v3.1-small
