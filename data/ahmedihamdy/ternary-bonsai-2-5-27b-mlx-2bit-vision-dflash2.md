# ahmedihamdy/Ternary-Bonsai-2.5-27B-MLX-2bit-vision-DFLASH2

## Resumen

Ternary-Bonsai-2.5-27B-MLX-2bit-vision-DFLASH2 es un paquete multimodal de inferencia publicado por el usuario ahmedihamdy en Hugging Face, que combina el modelo ternario Prism ML Ternary Bonsai 2.5 27B (derivado de Qwen 3.8 27B, con torre de visión y pesos ternarios en base 2-bit rotada con Hadamard) con el modelo borrador Red Hat AI `Qwen3.8-27B-speculator.dflash2` pre-cuantizado a 4 bits. El objetivo es ejecutar un modelo de 27.000 millones de parámetros con razonamiento, visión y llamadas a herramientas en menos de 9,5 GB de memoria en Apple Silicon, mediante decodificación especulativa con árbol de borradores DFlash2.

La relevancia técnica reside en la combinación de pesos ternarios (`-1, 0, +1`) en una base 2-bit rotada, que comprime los 27B parámetros en 8,01 GB, con un borrador de 5 capas que propone árboles de tokens candidatos y permite verificar hasta 16 filas en una sola pasada de Metal. Según la model card, el resultado son velocidades de hasta 96 tok/s en tareas de código y hasta 262.144 tokens de contexto, con la distribución de probabilidad exacta del modelo objetivo (sin pérdida de calidad).

El modelo está orientado exclusivamente a Apple Silicon (librería MLX) y se distribuye bajo licencia Apache 2.0, con soporte únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen 3.8 27B, con pesos ternarios en base 2-bit rotada con Hadamard; decodificación especulativa con borrador DFlash2 de 5 capas y árbol de borradores |
| Parametros totales | 27B (según model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 2-bit ternario (pesos del modelo principal); 4-bit en los lineales del borrador DFlash2 con codebooks Q8 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

El modelo principal es Ternary Bonsai 2.5 27B, entrenado por Prism ML a partir de Qwen 3.8 27B para operar con pesos ternarios (`-1, 0, +1`) en una base 2-bit rotada mediante transformada de Hadamard. Esta representación permite almacenar los 27B parámetros en 8,01 GB manteniendo la torre de visión byte a byte sin cambios respecto al modelo base. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

Sobre el modelo principal se añade un borrador especulativo DFlash2 de Red Hat AI (`Qwen3.8-27B-speculator.dflash2`), de 5 capas y pre-cuantizado a 4 bits dentro del directorio `drafter/`. Durante la generación, el borrador propone un árbol de tokens candidatos y el modelo de 27B verifica hasta 16 filas en una única pasada de Metal. Cada token aceptado procede de la distribución exacta del modelo objetivo, por lo que la model card afirma que no hay pérdida de calidad. La model card menciona que el borrador DFlash2 incorpora Muon y DPACE en su entrenamiento, sin más detalles disponibles.

## Capacidades

- Generación de texto y razonamiento previo a la respuesta (modo de pensamiento, con etiquetas think).
- Comprensión de imágenes y texto (pipeline `image-text-to-text`, torre de visión incluida).
- Generación de código, con velocidades medidas de hasta 95,8 tok/s en tareas cortas de programación.
- Llamadas a herramientas (tool calling) según la model card.
- Razonamiento multi-paso y uso en agentes.
- Contexto largo de hasta 262.144 tokens.
- Decodificación especulativa integrada con árbol de borradores DFlash2.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Asistente de código local en Mac: el modelo puede generar funciones y refactorizaciones en streaming a 75-96 tok/s con 0,9 s hasta el primer token, adecuado para editores y terminales en Apple Silicon sin depender de la nube.
- Chat con documentos e imágenes: la torre de visión y el contexto de 262.144 tokens permiten analizar capturas, diagramas o PDFs extensos en una sola conversación.
- Agentes con tool calling: el soporte de llamadas a herramientas y razonamiento multi-paso permite construir agentes que consulten APIs o ejecuten comandos en local.
- Análisis de código en repositorios grandes: el contexto de 262K tokens permite cargar varios ficheros y razonar sobre dependencias entre módulos.
- Prototipado de pipelines multimodales en investigación: al ejecutarse en MLX sobre Apple Silicon, sirve para experimentar con cuantización ternaria y decodificación especulativa sin GPU dedicada.
- Asistencia privada offline: al caber en 8,5 GB de RAM activa, permite desplegar un modelo de 27B en portátiles Mac sin enviar datos a servicios externos.
- Evaluación de decodificación especulativa: el paquete incluye el borrador DFlash2 y métricas comparativas, útil para estudiar árboles de borradores y verificación en lote.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.). Sí incluye mediciones de velocidad de decodificación en Apple Silicon con el motor Metal 2-bit de Astronomical, árbol de ramificación `b=15` y muestreo con clave:

| Carga de trabajo | Decodificación 1 token | DFlash2 `z-lab` previo | DFlash2 `RedHatAI` | Ganancia vs previo | Aceleración vs 1 token |
|---|---:|---:|---:|---:|---:|
| Código largo 2K (`T=0.7`, 3 semillas) | 21,0 tok/s | 78,7 tok/s (5,40 k/r) | 92,8 tok/s (5,88 k/r, 63,3 ms/r) | +17,9% | 4,42x |
| Código corto (`T=0.7`) | 20,9 tok/s | 91,2 tok/s (5,39 k/r) | 95,8 tok/s (5,76 k/r) | +5,0% | 4,58x |
| Greedy corto (`T=0.0`) | 21,3 tok/s | 49,8 tok/s (2,94 k/r) | 72,5 tok/s (4,13 k/r) | +45,6% | 3,40x |
| Chat en prosa (`T=0.7`) | ~21,0 tok/s | 54,1 tok/s (3,28 k/r) | 60,7 tok/s (3,60 k/r) | +12,2% | 2,89x |

## Requisitos de hardware

- VRAM/RAM estimada: 8,01 GB para los pesos del modelo principal en 2-bit; 8,5 GB de memoria activa en ejecución con las 64 capas en RAM según la telemetría de la model card; 9,48 GB en disco para el paquete completo.
- GPU recomendadas: Apple Silicon (M-series) con Metal; no se indica soporte para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con al menos ~10 GB de memoria unificada disponibles; no está pensado para GPU discretas de consumo.
- Opciones de despliegue: librería MLX y la aplicación Astronomical (macOS 14+, Apple Silicon), que incluye descarga desde catálogo y API local; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,9 s hasta el primer token en chat; 60,7-95,8 tok/s según carga con DFlash2; 21 tok/s en decodificación simple de un token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-MLX-2bit-vision-DFLASH2 | 27B | 262.144 | MLX 2-bit ternario + borrador 4-bit | Apache 2.0 | Hugging Face, Astronomical |
| prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit | 27B | no disponible | MLX 2-bit ternario | Apache 2.0 | Hugging Face |
| RedHatAI/Qwen3.8-27B-speculator.dflash2 | no disponible (borrador de 5 capas) | no disponible | safetensors | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de benchmarks para comparar con alternativas de la misma categoría; la única comparación cuantitativa publicada es la de velocidad frente al borrador `z-lab` DFlash2 y frente a la decodificación de un token.

## Limitaciones y advertencias

- Solo soporta inglés; no hay datos de otros idiomas.
- Exclusivo de Apple Silicon y MLX; no es ejecutable en GPU NVIDIA/AMD con las herramientas habituales.
- La model card no documenta sesgos, datos de entrenamiento ni evaluación de alucinación.
- El rendimiento medido depende del motor Metal de Astronomical y de parámetros concretos (árbol `b=15`, codebooks Q8); otros entornos pueden variar.
- El recuento de parámetros (27B) no está verificado por la plataforma y no debe usarse para inferir VRAM.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los modelos base (Prism ML y Red Hat AI) antes de producción.
- Es un paquete de terceros (ahmedihamdy) que combina dos modelos; la trazabilidad de cambios respecto a los originales no está detallada.

## Enlaces

- Hugging Face: https://huggingface.co/ahmedihamdy/Ternary-Bonsai-2.5-27B-MLX-2bit-vision-DFLASH2
- Modelo base principal: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit
- Modelo borrador: https://huggingface.co/RedHatAI/Qwen3.8-27B-speculator.dflash2
- Astronomical (aplicación): https://getastronomical.com/
- Repositorio GitHub de Astronomical: https://github.com/aosama/astronomical
- Última release macOS: https://github.com/aosama/astronomical/releases/latest
- Documentación de la API local: https://getastronomical.com/local-api.html
- Discord de Astronomical: https://discord.gg/E8a5qmhRhr
