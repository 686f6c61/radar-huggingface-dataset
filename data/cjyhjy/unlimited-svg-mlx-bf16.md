# cjyhjy/Unlimited-SVG-MLX-BF16

## Resumen

Unlimited-SVG MLX BF16 es una conversión comunitaria del modelo Unlimited-SVG de Baidu, adaptada para inferencia nativa en Apple Silicon mediante el framework MLX. El modelo original resuelve la tarea de image-to-SVG: dado un mapa de bits (logos, diagramas, ilustraciones), genera código SVG vectorial editable y renderizable. Esta versión mantiene los pesos en BF16 en todas las etapas (torre de visión, proyector, decodificador MoE y cabeza de salida) para preservar la fidelidad de la conversión respecto al checkpoint original.

La arquitectura hereda el esquema deepseek_vl_v2, es decir, un modelo de visión-lenguaje con decodificador de mezcla de expertos (MoE). El checkpoint ocupa 6,7 GB y contiene 3.336.106.240 parámetros en safetensors. La revisión de origen es `b639846504cd82058351bd2db65da17c4a848b6c` y la licencia es MIT, heredada del modelo base.

Su relevancia es práctica: permite ejecutar un generador de SVG de calidad en portátiles y equipos de sobremesa con Apple Silicon, sin GPU dedicada ni servicios en la nube, con un consumo de memoria medido de 8,57 GiB en pico sobre un M5 Pro de 48 GiB. Es un ejemplo de cómo un modelo de visión-lenguaje con MoE puede portarse a un backend alternativo (MLX) manteniendo la precisión de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | deepseek_vl_v2 (torre de visión + proyector + decodificador MoE) |
| Parametros totales | 3.336.106.240 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint publicado); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo sigue el esquema deepseek_vl_v2: una torre de visión que codifica la imagen de entrada, un proyector que alinea las características visuales con el espacio del decodificador, y un decodificador de mezcla de expertos (MoE) que genera la secuencia de tokens SVG. La cabeza de salida produce el texto del SVG. Esta conversión conserva todos esos componentes en BF16, lo que evita la pérdida de precisión que introduciría una cuantización adicional y facilita la paridad con el modelo original de Baidu.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. El autor de la conversión no documenta estos detalles y la model card se limita a indicar la revisión de origen y el layout de parámetros empleado (el del repositorio `unlimited-svg-apple-silicon`). La innovación técnica destacable de esta ficha es la propia portabilidad: el uso de MLX para ejecutar un modelo de visión-lenguaje con MoE de forma nativa en Apple Silicon, con gestión de caché configurable (`--cache-mib 512`) y pipeline optimizado.

## Capacidades

- Generación de SVG vectorial a partir de imágenes (image-to-SVG): logos, diagramas, ilustraciones y gráficos.
- Salida en texto SVG editable y renderizable directamente.
- Procesamiento de imágenes de entrada mediante torre de visión integrada.
- Ejecución nativa en Apple Silicon con MLX (dispositivo `mlx`, precisión `bf16`).
- Modo pipeline con caché de memoria configurable para lotes de imágenes.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta soporte multilingüe explícito ni modo de razonamiento (thinking).
- No se documentan capacidades de audio.

## Casos de uso

- Vectorización de logos corporativos: a partir de un PNG o JPG de un logotipo, el modelo genera un SVG editable que puede retocarse en Illustrator o Inkscape y reutilizarse en manuales de marca.
- Conversión de diagramas técnicos a SVG: esquemas de arquitectura, diagramas de flujo o planos sencillos se transforman en vectores escalables para documentación y wikis.
- Preparación de activos para diseño web: generar SVG ligeros a partir de bocetos rasterizados para sustituir imágenes pesadas en sitios y aplicaciones.
- Automatización en pipelines de diseño: procesar lotes de imágenes con el modo `--pipeline` y la caché configurable, integrando la conversión en un flujo de producción de activos gráficos.
- Trabajo offline en portátiles Apple Silicon: al ejecutarse de forma nativa con MLX y un pico de 8,57 GiB, permite vectorizar imágenes sin conexión ni GPU dedicada, útil en entornos con requisitos de privacidad.
- Prototipado e investigación en visión-lenguaje: servir como base para experimentos de image-to-code y para comparar el rendimiento de MLX frente a otros backends en tareas de generación estructurada.
- Educación y demostraciones: generar SVG a partir de imágenes de ejemplo en talleres sobre modelos multimodales y despliegue en hardware de consumo.

## Benchmarks y rendimiento

El autor reporta una medición de inferencia en un Apple M5 Pro con 48 GiB: ocho imágenes de entrada produjeron ocho SVG válidos y renderizables, con una mediana de 184,3 tokens de decodificación por segundo y un pico de huella de proceso de 8,57 GiB. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Metrica | Valor | Entorno |
|---|---|---|
| Entradas procesadas | 8 de 8 con SVG válido | Apple M5 Pro, 48 GiB |
| Velocidad de decodificacion (mediana) | 184,3 tokens/s | Apple M5 Pro, 48 GiB |
| Huella de memoria pico | 8,57 GiB | Apple M5 Pro, 48 GiB |
| Precisión | BF16 | MLX |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint pesa 6,7 GB y el pico medido es de 8,57 GiB, por lo que se recomienda al menos 16 GiB de memoria unificada para margen operativo.
- GPU recomendadas: Apple Silicon (M-series). La medición oficial se realizó en un M5 Pro con 48 GiB; no se documentan resultados en A100, H100 ni RTX 4090, ya que el backend es MLX y no CUDA.
- ¿Cabe en GPU de consumo? Sí, en equipos Apple Silicon con memoria unificada suficiente; no aplica a GPUs discretas NVIDIA por la dependencia de MLX.
- Opciones de despliegue: runtime propio `unlimited-svg-apple-silicon` con MLX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 184,3 tokens/s de decodificación en mediana sobre M5 Pro de 48 GiB; la latencia por imagen no se detalla.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de alternativas en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A continuación se contrastan únicamente los datos conocidos del modelo frente a su origen:

| Modelo | Parametros | Contexto | Backend | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-SVG MLX BF16 | 3.336.106.240 | no disponible | MLX (Apple Silicon) | MIT | Hugging Face (37 descargas) |
| baidu/Unlimited-SVG | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

## Limitaciones y advertencias

- El propio autor advierte de que el texto pequeño y los gráficos cuantitativos pueden perder detalles importantes en la conversión a SVG.
- Es una conversión comunitaria, no una versión oficial de Baidu; la fidelidad depende del layout de parámetros del repositorio de runtime.
- Solo se ejecuta con MLX en Apple Silicon; no hay soporte documentado para CUDA, ROCm ni backends de servidor convencionales.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación; al ser un modelo de generación estructurada, puede producir SVG sintácticamente válidos pero visualmente incorrectos.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base de Baidu antes de redistribuir derivados.
- El número de descargas (37) y likes (1) es bajo, lo que indica poca validación por parte de la comunidad.
- No se documenta longitud de contexto ni parámetros activos del MoE, lo que limita la planificación de cargas en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cjyhjy/Unlimited-SVG-MLX-BF16
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Repositorio de runtime para Apple Silicon: https://github.com/cjyhjy/unlimited-svg-apple-silicon
- Resultados y casos de fallo: https://github.com/cjyhjy/unlimited-svg-apple-silicon/blob/main/BENCHMARK.md
