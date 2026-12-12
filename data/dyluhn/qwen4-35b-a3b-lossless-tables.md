# Dyluhn/Qwen4-35B-A3B-Lossless-Tables

## Resumen

Qwen4-35B-A3B-Lossless-Tables es un paquete de herramientas y tablas de embeddings con compresión sin pérdida para el modelo Qwen4-35B-A3B, publicado por el usuario Dyluhn. No es un modelo nuevo ni un fine-tune con pesos distintos: es un códec que empaqueta las dos tablas de lookup en BF16 del modelo base (la tabla de embeddings de tokens de entrada y la tabla de n-gramas, también llamada engram o PLE) y permite reconstruir los bits originales fila a fila, sin alterar sus valores.

El paquete reduce el espacio en disco y la RAM de host fijada de 39,10 GiB a 26,32 GiB, un 32,67 % menos, con un ahorro de 12,77 GiB. El repositorio incluye el código fuente del códec, un kit precompilado para Linux x86-64 con AMD gfx1201 y Radiance 2.9.0, documentación de formato, validación y ejemplos de integración en tiempo de ejecución.

Es relevante porque ataca un cuello de botella concreto de los despliegues de Qwen4-35B-A3B: el peso de las tablas de embeddings, que en BF16 dominan el consumo de almacenamiento y de memoria de host. La versión publicada es Beta 0.2.0b1 y requiere lectores compatibles (Radiance, EXL3-GF2 o el lector de CPU incluido) para la inferencia con datos comprimidos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Códec de compresión sin pérdida para tablas de embeddings del modelo base Qwen4-35B-A3B (no es un modelo de lenguaje en sí) |
| Parametros totales | No disponible (el paquete no define pesos de modelo; el modelo base es Qwen4-35B-A3B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo base Qwen4-35B-A3B) |
| Tipos de cuantizacion | Empaquetado sin pérdida de tablas BF16; soporte de kernels GF(2) de 5 y 6 bits opcionales en el kit precompilado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.bin` empaquetados (`ple-block-v1.bin`, `vocab-block-v1.bin`), contenedor RAD de Radiance, EXL3-GF2, safetensors BF16 de entrada y GGUF con fichero n-gram separado |
| Tamano del repo | 28,3 GB |
| Version | Beta 0.2.0b1 |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Requisitos de plataforma | Python 3.10+, NumPy, Linux little-endian; compilador C++20 con OpenMP para el kit fuente; ROCm SDK, CMake y Ninja para compilar desde fuente |

## Arquitectura y entrenamiento

El paquete no entrena ningún modelo. Implementa un códec de compresión sin pérdida específico para las tablas de lookup en BF16 de Qwen4-35B-A3B. La tabla de n-gramas (engram o PLE) pasa de 38,15 GiB a 25,66 GiB en el fichero `ple-block-v1.bin`, y la tabla de embeddings de tokens de entrada pasa de 970,00 MiB a 682,03 MiB en `vocab-block-v1.bin`. En conjunto, de 39,10 GiB a 26,32 GiB.

El lector reconstruye los bits originales de cada fila solicitada, de modo que la inferencia con datos comprimidos exige un lector compatible: el adaptador nativo de Radiance 2.9.0, el adaptador EXL3-GF2, el lector de CPU o el adaptador experimental de PyTorch. El kit precompilado para gfx1201 incluye ambos códecs de host, el plugin de tablas, el adaptador nativo de Radiance y el adaptador EXL3-GF2, además de kernels opcionales GF(2) de 5 y 6 bits. El launcher aísla los plugins en un directorio temporal.

La validación se hace por tensor: el paquete comprueba que las tablas coinciden con el manifiesto de referencia y se detiene si el presupuesto de excepciones del formato es insuficiente. El checkpoint estándar de Qwen y la variante Unbound v1.3 coincidieron con ambas tablas, y cinco ficheros n-gram públicos coincidieron con la tabla mayor. El paquete no incluye fine-tunes ni entrenamiento con conciencia de cuantización de otro modelo.

## Capacidades

- Empaquetado sin pérdida de las tablas de embeddings de tokens y de n-gramas de Qwen4-35B-A3B, con reconstrucción exacta de los bits originales por fila.
- Inspección de ficheros RAD, directorios de safetensors BF16 y ficheros GGUF n-gram separados mediante `python3 -m q4pack inspect`.
- Compactación de un fichero RAD original a un RAD compacto con `python3 -m q4pack compact`.
- Verificación y prueba del resultado compacto con `./q4serve compact.rad --check` y `./q4serve compact.rad --test` antes de servir.
- Soporte de adaptadores nativo Radiance y EXL3-GF2, con perfiles `stock` y `gf2` seleccionables en la compilación del plugin.
- Soporte de modo `--plain` para ficheros con drafter externo.
- Exportación de tablas empaquetadas y lectura mediante lector de CPU o adaptador experimental de PyTorch.
- Detección de tablas modificadas por fine-tunes: si una tabla cambió, se conservan sus nuevos valores y se empaqueta por separado.

## Casos de uso

- Despliegue de Qwen4-35B-A3B en servidores con almacenamiento limitado: el paquete reduce el espacio ocupado por las tablas de 39,10 GiB a 26,32 GiB, lo que facilita alojar el modelo completo en discos de menor capacidad y agiliza la distribución de artefactos.
- Inferencia en un Radeon AI PRO R9700 con Radiance 2.9.0: en la configuración probada, el ahorro de 12,77 GiB se aplica a disco y a RAM de host fijada, manteniendo la VRAM estática en 23,78 GiB en modo especulativo y 23,09 GiB en modo plano.
- Servicio de inferencia con Radiance: se compacta el RAD original, se verifica con `--check` y `--test` y se sirve con `./q4serve`, manteniendo el fichero original intacto hasta que el resultado compacto esté validado.
- Distribución de checkpoints en pipelines de CI: el kit fuente permite empaquetar y verificar tablas localmente con Python 3.10+ y NumPy, integrando la comprobación SHA-256 por tensor en el flujo de publicación.
- Reutilización de tablas en fine-tunes: si un fine-tune modifica una de las tablas, el conversor la empaqueta por separado y conserva los valores nuevos, de modo que el resto del paquete sigue siendo válido.
- Compresión de ficheros n-gram GGUF separados: el códec comprime y restaura el fichero de forma exacta, aunque un runner estándar sigue necesitando el fichero expandido.
- Migración desde un directorio EXL3 ordinario: el kit no convierte directorios de expertos EXL3, pero sí admite un contenedor RAD compatible con el plugin de Radiance, lo que permite planificar la migración de despliegues EXL3 existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son de compresión y de memoria:

| Metrica | Original BF16 | Empaquetado | Variacion |
|---|---:|---:|---:|
| Tabla de n-gramas | 38,15 GiB | 25,66 GiB | -32,74 % |
| Tabla de embeddings de tokens | 970,00 MiB | 682,03 MiB | -29,69 % |
| Ambas tablas | 39,10 GiB | 26,32 GiB | -32,67 % (-12,77 GiB) |
| VRAM estatica en Radeon AI PRO R9700 (modo especulativo) | 23,78 GiB | 23,78 GiB | sin cambio |
| VRAM estatica en Radeon AI PRO R9700 (modo plano) | 23,09 GiB | 23,09 GiB | sin cambio |

## Requisitos de hardware

- VRAM estimada: en la configuración probada con un Radeon AI PRO R9700, la VRAM estática fue de 23,78 GiB en modo especulativo y 23,09 GiB en modo plano, sin cambios entre inferencia comprimida y expandida. Otros modelos y runtimes pueden diferir.
- GPU recomendadas: Radeon AI PRO R9700 con gfx1201 y Radiance 2.9.0 es la única configuración validada en la información disponible. No se documentan resultados con A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; el kit precompilado solo cubre Linux x86-64 con AMD gfx1201.
- Opciones de despliegue: Radiance 2.9.0 con adaptador nativo o EXL3-GF2, lector de CPU y adaptador experimental de PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Dependencias del kit precompilado: Radiance v2.9.0 instalado, `libamdhip64.so.7`, libgomp, glibc 2.38+ y GLIBCXX_3.4.31.
- Compilación desde fuente: ROCm SDK compatible, CMake y Ninja, además de un compilador C++20 con OpenMP para el empaquetado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El paquete no es un modelo de lenguaje, sino una herramienta de compresión de tablas para Qwen4-35B-A3B, por lo que no existe una categoría de modelos comparables en la información proporcionada. Como referencia del modelo base:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | no disponible en la información | no disponible en la información | no disponible en la información | Hugging Face |
| Qwen4-35B-A3B-Unbound v1.3 | no disponible en la información | no disponible en la información | no disponible en la información | Hugging Face |
| Qwen4-35B-A3B-Lossless-Tables | no aplica (códec) | no aplica | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autónomo: el usuario debe aportar el resto del modelo Qwen4-35B-A3B. Clonar el repositorio completo descarga más de 26 GiB, por lo que se recomienda descargar solo el kit fuente o el kit precompilado.
- La inferencia directa con datos comprimidos exige un lector compatible; un runner estándar sigue necesitando las tablas expandidas.
- El kit no puede convertir un directorio de expertos EXL3 ordinario; solo admite un contenedor RAD compatible con el plugin de Radiance.
- El códec no puede recuperar bits descartados: si las tablas de n-gramas ya están cuantizadas, hay que conservarlas o aportar una fuente BF16 correspondiente.
- La coincidencia de tablas se verifica por tensor; un nombre de modelo no basta para establecerla, y un fine-tune que cambie una tabla requiere empaquetarla por separado.
- El kit precompilado está limitado a Linux x86-64 con AMD gfx1201 y Radiance 2.9.0; no hay soporte documentado para otras GPU ni para Windows.
- La versión es Beta 0.2.0b1; el autor advierte de que otros modelos y runtimes pueden presentar comportamientos distintos a los validados.
- No se documentan sesgos, riesgo de alucinación ni limitaciones idiomáticas propias, ya que el paquete no genera texto; esos riesgos corresponden al modelo base Qwen4-35B-A3B.
- La licencia Apache 2.0 cubre el paquete, pero el uso comercial del modelo base queda sujeto a la licencia de Qwen4-35B-A3B, no disponible en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Dyluhn/Qwen4-35B-A3B-Lossless-Tables
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Unbound v1.3: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/tree/488cdfe13bc814abd8f1594ec67c59c814f237d3
- Guía del toolkit: toolkit/README.md (dentro del repositorio)
- Validación: toolkit/VALIDATION.md (dentro del repositorio)
- Formato de fichero: toolkit/FORMAT.md (dentro del repositorio)
- Integración en runtime: toolkit/INTEGRATION.md (dentro del repositorio)
- Ejemplo de Radiance: toolkit/EXAMPLE.md (dentro del repositorio)
- Sumas de comprobación: SHA256SUMS (dentro del repositorio)
