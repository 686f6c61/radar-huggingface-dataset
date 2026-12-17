# Emfocus/safety-vl-8b-v7-gptq-w4a16

## Resumen

`safety-vl-8b-v7-gptq-w4a16` es un modelo de visión y lenguaje (VLM) especializado en detección de riesgos laborales en entornos de fabricación, desarrollado por Emfocus. Se construye sobre `Qwen/Qwen3-VL-8B-Instruct`, al que se aplica un ajuste fino con LoRA (versión v7) y posteriormente una cuantización GPTQ de 4 bits con activaciones en 16 bits (W4A16), con el objetivo explícito de ejecutarse en una única GPU de 12 GB como la RTX 4070 SUPER.

El modelo analiza fotogramas de cámaras de vigilancia (CCTV) de planta y devuelve en formato JSON la posición de trabajadores, carretillas, cargas, equipos y vehículos, junto con factores de riesgo como atrapamientos, falta de equipo de protección individual o carga inestable. Está orientado a un caso de uso muy concreto: la monitorización de seguridad industrial en vídeo, donde la latencia y el coste de inferencia son críticos.

Su relevancia radica en la combinación de un modelo base moderno de 8B con una cuantización agresiva pero calibrada (GPTQ con 256 filas de calibración sobre imágenes reales de planta), que según el autor reduce el tamaño a unos 7 GB manteniendo e incluso mejorando la tasa de detección frente a FP8 en sus pruebas internas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), visión-lenguaje |
| Parámetros totales | Etiqueta de 8B en el nombre del modelo; el recuento exacto no está verificado en la información disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GPTQ W4A16 (grupo 128, calibración de 256 filas); el codificador de visión y `lm_head` permanecen en BF16 |
| Idiomas soportados | Coreano (`ko`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `compressed-tensors` (pack-quantized), safetensors; compatible con vLLM |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-VL-8B-Instruct`, un VLM de tipo transformer con codificador de visión y decodificador de lenguaje. Sobre esa base, el autor aplica un ajuste fino con LoRA (v7) y fusiona los adaptadores antes de cuantizar. El entrenamiento incluye destilación a partir de las respuestas de `Qwen3-VL-32B` como profesor, además de datos propios de planta: imágenes de campo, secuencias de atrapamiento y caída, y seis categorías de equipo de protección individual.

La cuantización es GPTQ W4A16 con tamaño de grupo 128 y 256 filas de calibración tomadas de fotografías de planta de resolución igual o inferior a 960x540. El codificador de visión y la capa `lm_head` se mantienen en BF16, lo que preserva la calidad de la representación visual y de la proyección final. El autor documenta que la cuantización RTN (sin corrección de error por capa) apenas detecta atrapamientos (1/12), mientras que GPTQ es la opción viable; también señala que el ajuste se hizo con el objetivo de que el modelo quepa en 12 GB de VRAM y se ejecute en vLLM 0.30.

## Capacidades

- Análisis de imagen y vídeo (extracción de fotogramas) para descripción estructurada de escenas industriales en JSON.
- Detección de personas y objetos: trabajadores, carretillas elevadoras, cargas, equipos y vehículos.
- Detección de factores de riesgo: atrapamiento (incluido el atrapamiento de manos estando de pie), caídas, carga inestable y ausencia de equipo de protección individual (chaleco, casco, guantes, manos desnudas).
- Salida estructurada en JSON, adecuada para integrarse en pipelines de monitorización.
- Procesamiento de vídeo por muestreo de fotogramas (el propio autor describe un esquema de análisis cada 1, 5, 10 o 30 segundos según el compromiso entre detección y coste).
- Capacidad multilingüe limitada: la model card declara únicamente coreano.
- No se documenta soporte de tool calling, modo de razonamiento explícito ni capacidades de audio en la información disponible.

## Casos de uso

- Monitorización de seguridad en planta con CCTV: el modelo analiza fotogramas extraídos a intervalos configurables (por ejemplo, cada 5 segundos) y devuelve un JSON con personas, vehículos y riesgos detectados; el autor reporta una tasa de procesamiento de 0,85 veces la duración del vídeo en escenas poco pobladas, lo que permite funcionamiento casi en tiempo real.
- Detección de atrapamientos en líneas de producción: con un esquema de confirmación temporal (dos fotogramas en 4,5 segundos o coincidencia con una heurística de postura), el modelo alcanza un 88 % de detección sobre 50 vídeos de validación de AI Hub 71679 con un 6 % de falsos positivos.
- Auditoría de equipo de protección individual: el ajuste v4 del modelo llevó la detección de chaleco y casco de 25/46 y 34/46 a 46/46 en las pruebas del autor, lo que lo hace apto para verificación de EPI en accesos a zonas de riesgo.
- Control de presencia de vehículos y carretillas: la versión v2 redujo a cero los falsos positivos de vehículos inexistentes y detectó 16/16 carretillas en imágenes de dominio público, útil para zonas de circulación mixta.
- Análisis forense de incidentes: el modelo puede procesar grabaciones archivadas fotograma a fotograma para localizar el instante de un atrapamiento o una caída, con la ventaja de que su formato JSON facilita la generación automática de informes.
- Despliegue en edge con GPU de gama media: al ocupar unos 7 GB en GPTQ W4A16, el modelo cabe en una RTX 4070 SUPER de 12 GB y se ejecuta con vLLM, lo que permite instalarlo en servidores locales de planta sin depender de la nube.
- Integración en sistemas de alarma: la salida JSON estructurada permite conectar el modelo a un motor de reglas que dispare alertas cuando se detecte un riesgo con la confianza suficiente.

## Benchmarks y rendimiento

Los datos siguientes son resultados declarados por el autor del modelo (no verificados) sobre conjuntos de validación propios y de AI Hub 71679.

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Detección de atrapamiento (vídeo, RTX 4070 SUPER) | AI Hub 71679 Validation, 100 vídeos (50 con atrapamiento, 50 normales) | Recall | 0,88 (44/50) |
| Detección de atrapamiento (vídeo, RTX 4070 SUPER) | AI Hub 71679 Validation, 100 vídeos | Tasa de falsos positivos | 0,06 (3/50) |
| Detección de atrapamiento (vídeo, H200) | AI Hub 71679 Validation, 100 vídeos | Recall | 0,86 (43/50) |
| Detección de atrapamiento (vídeo, H200) | AI Hub 71679 Validation, 100 vídeos | Tasa de falsos positivos | 0,06 (3/50) |
| Detección de atrapamiento (vídeo, RTX 4070 SUPER) | Cámara de planta A, vídeo de recreación (3 segmentos de atrapamiento) + 2 vídeos normales | Recall | 0,667 (2/3) |
| Detección de atrapamiento (vídeo, RTX 4070 SUPER) | Cámara de planta A, vídeos normales | Falsos positivos | 0 |
| Detección de atrapamiento (imagen única) | Cámara de planta A, 73 escenas normales | Tasa de falsos positivos | 0,055 (4/73) |
| Detección de trabajadores | 29 fotografías de planta | Recall | 0,95 |

El autor no ha medido benchmarks públicos estándar como MMMU. En comparación interna de cuantizaciones, GPTQ W4A16 (4/73 de falsos positivos) supera a FP8 (20/73) en falsos positivos sobre escenas normales, según la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 7 GB de pesos en GPTQ W4A16, más el codificador de visión y `lm_head` en BF16; con caché KV en FP8 el autor indica que cabe en una GPU de 12 GB.
- GPU recomendadas: RTX 4070 SUPER (12 GB) como objetivo declarado y validado; H200 también probada por el autor.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 12 GB de VRAM.
- Opciones de despliegue: vLLM 0.30 (formato `compressed-tensors` compatible de forma nativa), según el autor; no se documentan otras opciones como llama.cpp u Ollama.
- Latencia y throughput: el autor reporta una relación tiempo de procesamiento / duración del vídeo de 0,85 en escenas poco pobladas y de 1,54 a 1,79 en la cámara de planta A con mucha gente; el análisis se hace muestreando fotogramas a intervalos de 1, 5, 10 o 30 segundos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Emfocus/safety-vl-8b-v7-gptq-w4a16` | 8B (etiqueta) | No disponible | 88 % recall y 6 % FPR en AI Hub 71679 (autor) | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3-VL-8B-Instruct` | 8B | No disponible en la información proporcionada | Modelo base; el autor reporta 0,92 de recall de trabajador y 0,04 de carga en 29 fotos de planta antes del ajuste | Apache 2.0 | Hugging Face |
| `Qwen3-VL-32B` | 32B | No disponible en la información proporcionada | Usado como profesor para destilación; no se reportan métricas propias en la información disponible | No disponible en la información proporcionada | Hugging Face |

No se dispone de datos de otros modelos comparables de detección de riesgos industriales en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está ajustado sobre datos de planta del autor y de AI Hub 71679; su comportamiento fuera de ese dominio (otras fábricas, otras cámaras, otras condiciones de iluminación) no está documentado.
- Riesgo de alucinación: el autor reporta falsos positivos de atrapamiento del 5,5 % en escenas normales y falsos positivos de vehículos en versiones anteriores; en producción conviene aplicar confirmación temporal y umbrales de confianza.
- Limitaciones de contexto e idioma: la model card declara únicamente coreano; no se documenta la longitud de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-VL-8B-Instruct también es Apache 2.0 según la información disponible; conviene verificar los términos del modelo base y de los datos de entrenamiento (AI Hub 71679 puede tener condiciones de uso específicas).
- Caveats para producción: los resultados son autoinformados y no verificados; el rendimiento depende del intervalo de muestreo de fotogramas (el autor muestra una caída del 86-88 % al 18 % al pasar de 5 a 30 segundos), de la configuración de caché KV (FP8 frente a 16 bits) y de la densidad de personas en la escena; el modelo se ha validado solo en vLLM 0.30 y en Windows con Docker Desktop.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Emfocus/safety-vl-8b-v7-gptq-w4a16
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
