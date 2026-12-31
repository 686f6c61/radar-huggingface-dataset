# alexever/Litho-Qwen4-Wan

## Resumen
Litho-Qwen4-Wan es un conector de 116.813.571 parámetros desarrollado por el usuario alexever (Pulseweave Lab) que sustituye la ruta de acondicionamiento umT5 del modelo de generación de vídeo Wan2.2-T2V-A14B en tiempo de inferencia. En lugar de la codificación textual umT5, consume tres flujos de características Qwen4 de 2.048 dimensiones, predice la longitud objetivo y produce un tensor de acondicionamiento de 512 × 4.096 con relleno; una rama negativa separada usa un prompt vacío. Está pensado como puente entre el backbone lingüístico Qwen4 y los expertos de difusión de Wan.

La relevancia del artefacto es que demuestra la sustitución modular del codificador de texto de un modelo de vídeo sin reentrenar los backbones: durante el ajuste ambos backbones permanecieron congelados y solo se entrenó el conector. Se publica como pesos FP32 descargables bajo licencia Apache 2.0, con receta de entrenamiento y trazas de validación abiertas. El repositorio ocupa 0,5 GB y no incluye la cartilla de modelo con número de descargas ni valoraciones destacadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conector neuronal sobre el backbone Qwen4 con salida hacia los expertos de Wan2.2-T2V-A14B; arquitectura interna no disponible |
| Parametros totales | 116.813.571 |
| Parametros activos | No aplica (no MoE) |
| Longitud de contexto | Entradas truncadas a 190 tokens de texto; salida de acondicionamiento de 512 × 4.096 |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`connector.safetensors`, SHA-256 21000dda6e057ecd010ff708d8f9d2fc084b57e46a49a148237551ef372e5825) |

## Arquitectura y entrenamiento
El conector se sitúa entre tres flujos de características Qwen4 de 2.048 dimensiones y la entrada de acondicionamiento de Wan2.2-T2V-A14B. A partir de esos flujos predice una longitud objetivo y genera un tensor con relleno de 512 × 4.096 que alimenta a los expertos de Wan; la rama negativa se construye con un prompt vacío. Los backbones de Qwen4 (FP8) y de Wan permanecen congelados: solo se ajusta el conector.

El entrenamiento se realizó durante 6.500 pasos con 59.040 pares de texto y sin fotogramas de vídeo. La supervisión combinó representaciones umT5 y respuestas calculadas con los pesos de atención congelados de Wan. Sobre 512 pares de validación, la similitud por coseno de atención alcanzó 0,6979 frente a 0,4278 con entradas desordenadas, lo que mide la alineación de características y no la calidad visual.

## Capacidades
- Acondicionamiento de texto para generación de vídeo en Wan2.2-T2V-A14B, sustituyendo a umT5 en inferencia.
- Producción de un tensor de 512 × 4.096 con predicción de longitud objetivo y relleno.
- Generación de rama negativa mediante prompt vacío.
- Salidas por defecto del CLI: clips mudos de 576 × 320, 21 fotogramas a 16 fotos por segundo.
- Compatibilidad con prompts en inglés y chino, según los ejemplos publicados (escenas S02, S05 y S06 en chino).
- No dispone de tool calling, modo de razonamiento ni capacidades de visión o audio propias: es un conector, no un modelo generativo autónomo.
- Ejecución de una comprobación previa en CPU con solo el conector (467 MB descargados) mediante `python -m examples.check_wan`.

## Casos de uso
- Integración de Qwen4 como codificador de texto de Wan2.2-T2V-A14B: permite sustituir umT5 manteniendo el resto del pipeline de difusión sin reentrenar los expertos de Wan.
- Prototipado de pipelines de texto a vídeo en investigación: el CLI `apparatus.generate` genera clips con semilla configurable (por ejemplo, `--seed 16000`) y salida MP4, útil para comparar configuraciones de acondicionamiento.
- Evaluación comparativa de codificadores de texto: la tabla de pares publicada (ocho escenas S01-S08, con brazo nativo y brazo Qwen4→Wan) sirve como referencia para medir el impacto del cambio de codificador.
- Validación de alineación de características: el script de check y las métricas `metrics.json` permiten verificar que los flujos Qwen4 se proyectan correctamente antes de lanzar generaciones completas.
- Investigación sobre ajuste de conectores con backbones congelados: la receta de entrenamiento (6.500 pasos, 59.040 pares de texto, supervisión umT5 más respuestas de Wan) es reutilizable como plantilla.
- Generación de planos cortos de 21 fotogramas a 576 × 320 para pruebas de concepto: adecuado para escenas simples como el tren rojo cruzando un puente o el gato naranja de los ejemplos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos cuantitativos publicados son métricas internas de alineación y de ejecución:

| Metrica | Valor |
|---|---|
| Similitud coseno de atención (512 pares de validación) | 0,6979 |
| Similitud coseno de atención con entradas desordenadas (control) | 0,4278 |
| Tiempo de muestreo y decodificación por clip (brazo directo) | 20,92–21,20 s |
| Pico de memoria del brazo directo | 57,72 GiB |
| Rerun S01: muestreo y decodificación | 23,36 s |
| Rerun S01: pico de memoria | 57,49 GiB |
| Secuencia completa del comando (incluye check en CPU y carga en frío) | 830 s |

## Requisitos de hardware
- La comprobación inicial (`examples.check_wan`) descarga 467 MB (conector) y se ejecuta en CPU.
- La generación de vídeo requiere CUDA con soporte nativo de FP8, además de descargar el backbone Qwen4 en FP8, ambos expertos de Wan, el VAE y el scheduler; se necesita espacio en disco amplio.
- Pico de memoria medido: 57,49–57,72 GiB durante muestreo y decodificación con los backbones en caché.
- La ejecución de investigación utilizó una NVIDIA RTX PRO 6000 Blackwell de 96 GiB; no hay datos publicados de VRAM para cuantizaciones más agresivas ni de ejecución en GPU de consumo.
- No disponible: compatibilidad con vLLM, llama.cpp, Ollama o TGI (el despliegue documentado es mediante el repositorio Apparatus y su CLI en Python 3.12).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Litho-Qwen4-Wan | Conector Qwen4 → Wan2.2-T2V-A14B | 116,8 M | 190 tokens de entrada | Apache 2.0 | Sustituye umT5; backbones congelados |
| Wan2.2-T2V-A14B (ruta nativa umT5) | Pipeline texto a vídeo completo | No disponible en la ficha | No disponible en la ficha | No disponible en la ficha | Referencia de comparación en los ocho pares publicados |
| Litho-Qwen4-H3 | Conector alternativo del mismo autor | No disponible | No disponible | Apache 2.0 (según colección) | Publicado en la colección litho-apparatus |
| Litho-Qwen4-Drama | Conector alternativo del mismo autor | No disponible | No disponible | Apache 2.0 (según colección) | Publicado en la colección litho-apparatus |

No se dispone de datos de benchmarks para establecer comparaciones de rendimiento con alternativas.

## Limitaciones y advertencias
- El presupuesto fijo de 21 fotogramas limita las secuencias con múltiples acciones; los ejemplos S06 no completan claramente la secuencia paraguas a librería.
- En S03, S04, S05, S07 y S08 la composición difiere del original: en S04 se transforma una escena compartida en una composición dividida; en S05 el río se ve más amplio en el original; en S07 el matcha verde es más nítido en el original; en S08 el original comienza con una llave en la mano mientras el conector produce un objeto anular.
- Los ocho pares son escenas de desarrollo, no un conjunto de evaluación independiente; las observaciones provienen de revisión visual, no de métricas automáticas.
- El contexto de entrada se trunca a 190 tokens de texto.
- El conector no es un modelo autónomo: requiere el backbone Qwen4 FP8, ambos expertos de Wan, el VAE y el scheduler, además de GPU con soporte FP8.
- Los tiempos de 20,92–21,20 s por clip excluyen la extracción con Qwen4 y la carga de modelos; el tiempo real de una ejecución en frío fue de 830 s.
- El código de ejemplo incluye `torch.cuda.amp.autocast(dtype=torch.bfloat16)`, que puede estar obsoleto a partir de PyTorch 2.4; no hay declarada una versión mínima de PyTorch.
- Los tipos de cuantización disponibles no están documentados.
- Los sesgos y el riesgo de alucinación del conector no están evaluados en la información disponible; la licencia Apache 2.0 no impone restricciones de uso comercial, pero el modelo depende de los términos de los backbones Qwen4 y Wan.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/alexever/Litho-Qwen4-Wan
- Repositorio GitHub Apparatus: https://github.com/ac1982/Apparatus
- Receta de entrenamiento: https://github.com/ac1982/Apparatus/tree/main/training
- Colección litho-apparatus: https://huggingface.co/collections/alexever/litho-apparatus-6b31b0bad558bc54c065b72d
- Modelo hermano Litho-Qwen4-H3: https://huggingface.co/alexever/Litho-Qwen4-H3
- Modelo hermano Litho-Qwen4-Drama: https://huggingface.co/alexever/Litho-Qwen4-Drama
- Pesos del conector: https://huggingface.co/alexever/Litho-Qwen4-Wan/resolve/main/connector.safetensors
- Trazas de validación (metrics.json): https://huggingface.co/alexever/Litho-Qwen4-Wan/blob/main/metrics.json
- Benchmarks y mediciones GPU (benchmark.json): https://huggingface.co/alexever/Litho-Qwen4-Wan/blob/main/benchmark.json
- Wan2.2-T2V-A14B-Diffusers: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B-Diffusers
