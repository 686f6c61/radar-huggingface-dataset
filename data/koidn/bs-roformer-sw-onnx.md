# koidn/bs-roformer-sw-onnx

## Resumen

BS-RoFormer SW ONNX es un port a formato ONNX del modelo de separación de fuentes musicales BS-RoFormer SW-Fixed, desarrollado originalmente por jarredou y republicado por enerjazzer. El modelo cuenta con 174.656.500 parámetros y produce seis pistas (stems) separadas a 44,1 kHz en estéreo: bajo, batería, otros, voces, guitarra y piano. El port lo publica el usuario koidn junto con un repositorio de código en GitHub que implementa el pipeline completo de inferencia.

La relevancia de esta versión radica en que elimina la dependencia de PyTorch en tiempo de inferencia: el grafo ONNX se ejecuta únicamente con onnxruntime, numpy y soundfile sobre CPU. El autor documenta que la conversión a fp32 no introduce error medible respecto a la referencia en PyTorch (correlación de al menos 0,9999995 en todas las pistas), lo que la convierte en una alternativa práctica para despliegues ligeros sin GPU.

El artefacto es un grafo de máscaras, no un modelo de audio de extremo a extremo: una pasada consume la STFT de un fragmento de 588.800 muestras (13,35 s) y devuelve seis máscaras complejas. El troceado, el solapamiento y la reconstrucción ISTFT los aporta el repositorio de código asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BS-RoFormer (transformer con atencion por bandas, 12 capas), grafo de mascaras sobre STFT |
| Parametros totales | 174.656.500 (+ 979.206 floats de buffers no entrenables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 588.800 muestras (13,35 s) por fragmento, T = 1151 estatico |
| Tipos de cuantizacion | solo fp32 en este repo; int8 descartado por perdida de calidad en el grafo de 6 stems (las variantes de voces si incluyen int8) |
| Idiomas soportados | no disponible (modelo de audio, no linguistico) |
| Licencia | unknown (sin metadatos de licencia en el modelo original) |
| Formato de pesos | ONNX (opset 18, sin ejes dinamicos), 709.285.114 bytes |

## Arquitectura y entrenamiento

El modelo es un BS-RoFormer de 12 capas que opera como extractor de máscaras en el dominio espectral. La entrada `stft_chunk` tiene forma `(4100, 1151)` en float32: 1025 bins empaquetados en cuatro filas por bin con el orden `[re_L, im_L, re_R, im_R]`. La salida `masks` tiene forma `(4100, 6, 1151)`, con seis máscaras complejas en el mismo formato de filas. La STFT usa n_fft 2048, hop 512, ventana Hann periódica de 2048 puntos, relleno reflectante de 1024 y sin normalización; el bin de continua se anula tras aplicar la máscara.

El pipeline de troceado usa fragmentos de 588.800 muestras con `num_overlap=2` (paso de 294.400 muestras y fundido cruzado lineal de 58.880 muestras con normalización por contador). Las pistas de cualquier duración funcionan mediante un camino de relleno reflectante en los bordes, verificado hasta 28,98 s (7 fragmentos). No se dispone de información sobre el dataset de entrenamiento, el número de tokens o las técnicas de alineación en la información proporcionada. La innovación destacable de esta publicación es la exportación determinista a ONNX con contrato documentado en `config.json` y verificación numérica frente a la referencia en PyTorch.

## Capacidades

- Separación de fuentes musicales en seis pistas: bajo, batería, otros, voces, guitarra y piano, en estéreo a 44,1 kHz.
- Procesamiento de pistas de duración arbitraria mediante troceado con solapamiento y fundido cruzado.
- Inferencia exclusivamente en CPU con onnxruntime, sin dependencias de PyTorch ni CUDA.
- Contrato de grafo estable y sin ejes dinámicos, adecuado para integración en pipelines reproducibles.
- Orden de las pistas fijo por el grafo (índices 0 a 5), no recuperable desde el archivo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de audio.
- No incluye modo thinking, visión ni audio de entrada distinto de la señal musical.

## Casos de uso

- Producción musical y remezclas: separar una mezcla en seis stems permite aislar voces o batería para editar, reequilibrar niveles o crear versiones instrumentales sin acceso a las pistas originales.
- Karaoke y versiones instrumentales: extraer la pista de voces y restarla de la mezcla original para generar bases instrumentales con calidad verificada (correlación de 0,99995 frente a la referencia).
- Archivado y preservación musical: procesar lotes de grabaciones en servidores sin GPU usando únicamente onnxruntime sobre CPU, con un consumo de memoria controlado de aproximadamente 1,4 GB RSS por pasada si se desactiva el arena de memoria.
- Análisis musicológico y docencia: estudiar la composición instrumental de una obra separando guitarra y piano, útiles para transcripción y análisis armónico.
- Postproducción de audio para vídeo: aislar diálogos o música de fondo en material grabado en directo antes de aplicar reducción de ruido o ecualización.
- Investigación en separación de fuentes: servir de referencia fp32 determinista para comparar implementaciones, cuantizaciones o nuevos modelos, gracias al contrato de grafo documentado y a los scripts de exportación publicados.
- Integración en herramientas de escritorio: al ejecutarse solo con onnxruntime, numpy y soundfile, puede empaquetarse en aplicaciones locales sin entorno Python pesado ni controladores de GPU.

## Benchmarks y rendimiento

Calidad frente a la CLI de producción con pesos q8_0 (BSRoformer.cpp), sobre un clip estéreo de 8,391 s:

| Pista | Correlación vs CLI | SNR (dB) | Diferencia absoluta máxima |
|---|---|---|---|
| bass | 0,9999480 | 39,8 | 1,40e-2 |
| drums | 0,9999504 | 39,8 | 1,92e-2 |
| vocals | 0,9999542 | 40,4 | 2,08e-2 |
| other | 0,9947956 | 16,3 | 2,15e-3 |
| guitar | 0,9890276 | 16,0 | 2,07e-5 |
| piano | 0,9873829 | 16,0 | 1,21e-5 |

La conversión fp32 reproduce la referencia en PyTorch con correlación de al menos 0,9999995 en todas las pistas. Una pista de 28,98 s (7 fragmentos) coincide con la referencia float con una diferencia absoluta máxima de 1,6e-6.

Rendimiento en CPU x86 de 14 núcleos (WSL compartido), onnxruntime 1.32, CPUExecutionProvider, 14 hilos y arena de memoria desactivada:

| Métrica | Valor |
|---|---|
| Una pasada de 6 stems fp32 por fragmento de 13,35 s | 44,2 s de media (mínimo 39,8 s) |
| Clip de 8,391 s de extremo a extremo | 91,8 s (aproximadamente 11 veces más lento que tiempo real) |
| Variantes int8 de voces (repo separado) | 1,24 a 1,27 veces más rápidas por fragmento |

## Requisitos de hardware

- VRAM: no aplica, el modelo se ejecuta en CPU; el autor no publica requisitos de GPU.
- Memoria RAM: con el arena de memoria de onnxruntime desactivado, una pasada única alcanza un pico de aproximadamente 1,4 GB RSS. Con la configuración por defecto (arena activada e hilos igual al número de núcleos), el pico sube a 10,4 GB y una ejecución completa de calibración fue terminada por el OOM killer en un host de 16 GB (14,7 GB RSS, código de salida 137).
- CPU recomendada: procesador x86 de varios núcleos; los tiempos publicados corresponden a 14 núcleos. El rendimiento escala proporcionalmente con el número de núcleos según el autor.
- GPU: no se documenta soporte ni pruebas con CUDAExecutionProvider u otros proveedores.
- Despliegue: onnxruntime (versión 1.32 probada) con numpy y soundfile; el repositorio de código ofrece la clase `Splitter` y la CLI `bsroformer-split`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: aproximadamente 11 veces más lento que tiempo real en el hardware de referencia; las cifras son específicas del host y deben escalarse según los núcleos disponibles.
- Ajuste crítico de sesión: `so.enable_cpu_mem_arena = False` para evitar el consumo desmedido de memoria; opcionalmente fijar `intra_op_num_threads`.

## Comparativa con modelos similares

| Modelo | Parámetros | Stems | Formato | Ejecución | Licencia |
|---|---|---|---|---|---|
| BS-RoFormer SW ONNX (este) | 174.656.500 | 6 | ONNX fp32 | CPU con onnxruntime | unknown |
| enerjazzer/BS-ROFO-SW-Fixed (base) | 174.656.500 | 6 | PyTorch | GPU/CPU con PyTorch | unknown |
| koidn/bs-roformer-sw-onnx-vocals | no disponible | 1 (voces) | ONNX fp32 e int8 | CPU con onnxruntime | unknown |
| CLI BSRoformer.cpp con q8_0 | no disponible | 6 | GGUF q8_0 | CPU nativa | no disponible |

La comparativa con modelos de otras familias (Demucs, Spleeter, MDX-Net) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia desconocida: el modelo original no incluye metadatos de licencia ni model card, por lo que no se puede confirmar el uso comercial. Verificar antes de cualquier despliegue en producción.
- Solo fp32: las tres rutas de cuantización int8 probadas fallaron el umbral de calidad en el grafo completo de 6 stems; la cuantización de activaciones por tensor amplifica el error a través de las 12 capas (correlación de máscara de 0,19 a 0,93 frente a fp32 en la variante estática calibrada).
- Riesgo de OOM con la configuración por defecto de onnxruntime: es obligatorio desactivar el arena de memoria en CPU para evitar picos de 10,4 GB o más.
- El artefacto no es autónomo: requiere el repositorio de código para STFT, troceado, solapamiento e ISTFT; el archivo ONNX por sí solo no produce audio.
- El orden de las pistas está fijado por el grafo y no puede deducirse del archivo; una mala asignación produce resultados erróneos silenciosos.
- Ventana fija de 13,35 s por fragmento con T = 1151 estático y sin ejes dinámicos; no admite longitudes de entrada variables.
- Las pistas de guitarra y piano presentan la mayor desviación frente a la referencia q8_0 (correlación de 0,989 y 0,987), aunque la diferencia absoluta es mínima.
- No se documentan sesgos, alucinaciones ni comportamiento multilingüe porque el modelo no genera texto.
- Rendimiento lento en CPU: aproximadamente 11 veces más lento que tiempo real en un procesador de 14 núcleos, lo que limita su uso interactivo.
- No hay resultados de benchmarks estándar de separación (SDR, SI-SDR) publicados en la información disponible; las métricas presentadas son comparaciones internas contra la CLI de referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/koidn/bs-roformer-sw-onnx
- Variante de voces (1 stem, incluye int8): https://huggingface.co/koidn/bs-roformer-sw-onnx-vocals
- Modelo base: https://huggingface.co/enerjazzer/BS-ROFO-SW-Fixed
- Repositorio de código, scripts de exportación y documentación: https://github.com/tehakal/bs-roformer-sw-onnx
- Análisis de cuantización: https://github.com/tehakal/bs-roformer-sw-onnx/blob/main/docs/quantization.md
- onnxruntime: https://onnxruntime.ai
