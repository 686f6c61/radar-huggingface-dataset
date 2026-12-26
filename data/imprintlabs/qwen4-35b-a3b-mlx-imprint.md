# imprintlabs/Qwen4-35B-A3B-MLX-Imprint

## Resumen

Qwen4-35B-A3B-MLX-Imprint (variante 3-bit) es una cuantización mixta de precisión en formato MLX del modelo mixto de mezcla de expertos Qwen/Qwen4-35B-A3B, publicada por imprintlabs el 13 de diciembre de 2026. Su objetivo es hacer viable la ejecución de un MoE de 35B parámetros totales con contexto largo en equipos Apple Silicon con 32 GB de memoria unificada, empleando calibración por imatrix para decidir qué capas mantienen 4 bits y cuáles bajan a 3 bits.

El resultado declarado por el autor es un repositorio de 27,0 GB que iguala la perplejidad de una referencia GGUF de 4 bits (PPL 1,551 frente a 1,553) y, según sus mediciones, ofrece un 19,5 % más de velocidad en modo estándar y un 22,1 % más en modo razonamiento respecto a esa misma alternativa, además de multiplicar por 1,9 el contexto residente en RAM. La etiqueta de pipeline es `image-text-to-text`, por lo que el modelo base contempla entradas de imagen y texto, si bien la configuración de ejemplo del autor desactiva la visión para maximizar el contexto.

Es relevante para desarrolladores que trabajan en local sobre macOS: la cuantización está pensada para el motor Splash (Metal 4, decodificación especulativa DFlash2 y streaming de la tabla PLE desde SSD), y el autor advierte de que otros motores MLX aún no soportan el formato `qwen4_moe` con grupos de tamaños mixtos por capa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `qwen4_moe`), con tabla Per-Layer Embedding (PLE) y torre de visión para entradas de imagen |
| Parametros totales | 35B (según el nombre del modelo base; recuento de parámetros sin verificar por el autor) |
| Parametros activos | No disponible (denominación A3B en el nombre del repositorio, sin cifra confirmada en la información disponible) |
| Longitud de contexto | 548K en RAM con `--language-only`; 434K con visión activada (Mac de 32 GB, Splash 1.9.2) |
| Tipos de cuantizacion | 3 bits calibrada con imatrix y precisión mixta (capas sensibles en 4 bits); etiqueta `3-bit` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (formato MLX); tamaño del repositorio 27,0 GB |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de mezcla de expertos con decodificación por capas que combina pesos ruteados con una tabla Per-Layer Embedding (PLE) de 8,5 GiB, que en esta cuantización se mantiene fuera de la RAM y se transfiere bajo demanda desde SSD en el motor Splash. De los 27,0 GB del repositorio, aproximadamente 16,5 GiB acaban cargados en memoria (de ellos 14,7 GiB corresponden a expertos ruteados 100 % residentes), lo que libera más de 10 GiB para caché KV en `int8` y permite sostener el contexto de 548K dentro de 32 GB.

La aportación de imprintlabs no es un reentrenamiento, sino una cuantización calibrada: la relación de pesos entre 3 y 4 bits se decide por sensibilidad de capa medida con una matriz de importancia (imatrix), unida a una cuantización de precisión mixta. El autor reporta que la cuantización estándar a 3 bits sin calibrar provoca una deriva de logits 12 veces mayor que la de este build. No se dispone de datos de entrenamiento del modelo base (tokens, composición del corpus, uso de RLHF o DPO) en la información proporcionada, más allá de que existe una variante aparte orientada a razonamiento conciso denominada Swift-Imprint, lo que sugiere una post-sintonización específica para ese comportamiento.

## Capacidades

- Generación de texto en modo conversacional, con modo de razonamiento activable por nivel (`high`), gestionado mediante etiquetas think.
- Entrada de imagen junto con texto (pipeline `image-text-to-text`), verificada en funcionamiento sobre Splash 1.8.0 según el autor.
- Llamada a herramientas y salida en JSON para tool calling, uno de los seis ámbitos de la batería de evaluación empleada.
- Generación de código y matemáticas, presentes en los seis prompts de referencia (codificación, prosa/matemáticas, tool calling en JSON y contexto de 4K).
- Contexto largo efectivo de hasta 548K tokens residentes en RAM (434K con visión) sobre un equipo de 32 GB.
- Caché persistente entre turnos con `--persistent-cache --cached-states exact`, con salidas declaradas idénticas bit a bit y aceleración de 19,5x en turnos repetidos de 20K (de 261 s a 13,4 s).
- Hasta 4 peticiones concurrentes según la receta recomendada (`--max-concurrent-requests 4`).
- Idiomas soportados: no disponible.

## Casos de uso

- Programación asistida en local sobre macOS: con contexto de 548K en RAM, el modelo puede cargar un repositorio mediano entero y responder sobre él sin salir del portátil; la caché persistente evita recalcular turnos previos en sesiones de codificación de 20K tokens.
- Revisión de código y análisis de documentación extensa: la ventana de contexto permiten pasar informes técnicos o especificaciones completas junto con el código a auditar, algo imposible en un GGUF de este tamaño limitado a 16K en el mismo equipo.
- Agentes y flujos multi-paso con tool calling: el modelo genera JSON para invocar herramientas, y la receta de 4 peticiones concurrentes admite orquestar subagentes; el autor recomienda en cambio la variante Swift-Imprint para tareas delegadas con especificación cerrada.
- Asistencia con imágenes en local: al retirar `--language-only` el modelo procesa capturas de pantalla o diagramas junto a texto, útil para explicar interfaces o extraer datos de figuras sin enviar material a servicios en la nube.
- Prototipado de asistentes conversacionales con privacidad estricta: inferencia totalmente local en Apple Silicon con licencia Apache 2.0, apta para entornos donde no se permite sacar datos del dispositivo.
- Investigación sobre cuantización MLX: el repositorio sirve como referencia reproducible de cuantización mixta calibrada con imatrix, con métricas de perplejidad y recetas comparadas frente a GGUF y a las variantes 4-bit y Swift del mismo autor.
- Evaluación de rendimiento en hardware Apple: el autor invita explícitamente a aportar mediciones en M3, M4 Pro/Max y M5/M6, por lo que el caso de uso de benchmarking comparado de motores es directo.

## Benchmarks y rendimiento

Los datos proceden del propio autor, medidos en un MacBook Air M4 de 32 GB sin ventilador, con batería conectada, cinco repeticiones en orden aleatorio de un mismo conjunto de 6 prompts (30 prompts por categoría, media geométrica de igual peso). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Configuracion | Velocidad estandar (N=5) | Velocidad con razonamiento (N=5, `high`) | Contexto en RAM | Perplejidad (PPL) |
|---|---|---|---|---|
| `llama.cpp` + `unsloth/UD-IQ4_XS` | 21,4 tok/s (n=1) | No disponible | 16K (slot de prueba) | 1,553 |
| `Splash` + `unsloth/UD-IQ4_XS` | 73,5 tok/s | 66,6 tok/s | 295K | 1,553 |
| `Splash` + Imprint-3bit (este repositorio) | 87,9 tok/s | 81,4 tok/s | 548K | 1,551 |
| `Splash` + Imprint-4bit | 79,6 tok/s | 78,6 tok/s | 245K-278K | 1,533 |
| `Splash` + Swift-Imprint | 86,7 tok/s | 78,5 tok/s | 548K | 1,541 |

La perplejidad se calcula con teacher forcing en fp64 sobre 257 posiciones mixtas. Las cifras de Splash usan el motor 1.9.2 sin modificaciones con `--activations bf16 --cached-states exact --state-format bf16 --max-cache-disk 8G --persistent-cache --max-context 512K --max-concurrent-requests 4` y el modelo borrador `incoai/Qwen4-35B-A3B-DFlash2`.

## Requisitos de hardware

- Memoria: el repositorio ocupa 27,0 GB en disco, pero en ejecución cargan en RAM unos 16,5 GiB de pesos (14,7 GiB de expertos ruteados residentes), con la tabla PLE de 8,5 GiB en streaming desde SSD; el resto de los 32 GB queda para caché KV en `int8`.
- Hardware verificado: MacBook Air M4 de 32 GB; el motor Splash requiere Apple Silicon M3 o posterior y macOS 26.4 o superior, por lo que M1 y M2 quedan fuera.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el formato es MLX y la receta es específica de Apple Silicon con Metal 4.
- Motores de despliegue: Splash 1.9.2 o superior (recomendado por el autor). `mlx-lm 0.31.3` no soporta aún `qwen4_moe` con grupos de tamaños mixtos por capa; oMLX no ha sido probado.
- Latencia y rendimiento: 87,9 tok/s en modo estándar y 81,4 tok/s con razonamiento `high` (medias de 5 repeticiones en M4 de 32 GB); `llama.cpp` con GGUF IQ4_XS en el mismo equipo rinde 21,4 tok/s en una única medida.
- Aceleración de sesiones multi-turno: con caché persistente y estados exactos, turnos repetidos de 20K pasan de 261 s a 13,4 s.
- Decodificación especulativa: requiere el borrador `incoai/Qwen4-35B-A3B-DFlash2`.
- Nota del autor: `--activations auto` en Splash 1.9.2 activa prefill INT8 en M5 y posteriores; no hay más detalle en la información disponible.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Contexto en RAM (32 GB) | Velocidad estandar | PPL | Licencia |
|---|---|---|---|---|---|---|
| Imprint-3bit (este) | MLX 3-bit mixto | 27,0 GB | 548K (434K con visión) | 87,9 tok/s | 1,551 | Apache 2.0 |
| Imprint-4bit | MLX 4-bit | No disponible | 245K-278K | 79,6 tok/s | 1,533 | Apache 2.0 |
| Swift-Imprint | MLX 3-bit mixto | No disponible | 548K | 86,7 tok/s | 1,541 | Apache 2.0 |
| `unsloth/UD-IQ4_XS` con Splash | GGUF IQ4_XS | 32,9 GB | 295K | 73,5 tok/s | 1,553 | No disponible |
| `unsloth/UD-IQ4_XS` con llama.cpp | GGUF IQ4_XS | 32,9 GB | 16K (slot de prueba) | 21,4 tok/s | 1,553 | No disponible |
| MLX 4-bit oficial | MLX 4-bit | 34,8-35,2 GB | No disponible | No disponible | No disponible | Apache 2.0 |

Según el autor, este build iguala a `UD-IQ4_XS` en perplejidad y precisión de tareas completadas, con 1,9 veces más contexto residente; la variante Imprint-4bit ofrece la menor perplejidad de la familia (1,533) a cambio de aproximadamente la mitad de contexto, y Swift-Imprint reduce un 68,5 % la longitud de las etiquetas think y elimina los bucles observados en contexto de 55K (0/8 bucles, 11/12 aciertos en `high`, medido sobre Splash 1.8.2).

## Limitaciones y advertencias

- Recuento de parámetros sin verificar: Hugging Face advierte de que el alcance del recuento no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- Idiomas soportados no disponibles: no se documenta cobertura multilingüe ni calidad por idioma, lo que impide garantizar un uso en castellano sin evaluación previa.
- Todos los datos de rendimiento proceden del autor y de un único equipo (MacBook Air M4 de 32 GB); no hay mediciones independientes ni en M3, M4 Pro/Max, M5 o M6.
- Dependencia fuerte del ecosistema: requiere Splash 1.9.2+, Apple Silicon M3 o posterior y macOS 26.4+; `mlx-lm` y otros motores MLX no soportan el formato, de modo que la portabilidad es nula fuera de esa combinación.
- El contexto anunciado presupone streaming de la tabla PLE desde SSD y un disco con capacidad y latencia suficientes (8 GB de caché en disco en la receta); un SSD lento o con poco espacio libre degradará el comportamiento.
- Con visión activada el contexto en RAM baja a 434K; si se necesita el máximo de ventana hay que ejecutar `--language-only` y renunciar a las entradas de imagen.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; el autor menciona bucles de razonamiento en contexto de 55K en builds anteriores, mitigados en la variante Swift, lo que sugiere vigilancia en cadenas de razonamiento muy largas.
- La variante Imprint-3bit preserva el comportamiento del modelo base sin ajuste específico de razonamiento: para planificación abierta y multi-paso el autor recomienda la variante 4-bit en lugar de esta.
- Licencia Apache 2.0 sin restricciones conocidas para uso comercial, aunque se debe verificar que las dependencias del motor (Splash) y el borrador especulativo (`incoai/Qwen4-35B-A3B-DFlash2`) presenten compatibilidad de licencia para el caso de uso previsto.
- No hay resultados publicados en benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que la comparación con modelos competidores de la misma categoría no puede hacerse con datos de la información disponible.

## Enlaces

- Repositorio del modelo: https://huggingface.co/imprintlabs/Qwen4-35B-A3B-MLX-Imprint
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 4-bit: https://huggingface.co/imprintlabs/Qwen4-35B-A3B-MLX-Imprint-4bit
- Variante Swift-Imprint: https://huggingface.co/imprintlabs/Swift-Qwen4-35B-A3B-MLX-Imprint
- Modelo borrador especulativo: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Motor Splash (Metal 4): https://github.com/incoai/splash
- Googlear alternativas GGUF citadas: `unsloth/UD-IQ4_XS` (no se proporciona URL directa en la información disponible)
