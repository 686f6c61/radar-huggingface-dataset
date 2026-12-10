# Chaman1234/Sparse-AST-BWM

## Resumen

Sparse-AST-BWM es un modelo de lenguaje de tipo transformer serial con arquitectura personalizada, desarrollado por el usuario Chaman1234 bajo licencia Apache 2.0. Está especializado en la generación de código Python para Blender mediante completado a nivel de byte, y se distribuye como un checkpoint concreto (paso 93.213) de una familia de modelos denominada Sparse-AST, orientada a la finalización de scripts de automatización en el entorno Blender.

El modelo cuenta con aproximadamente 201,38 millones de parámetros almacenados en FP32, una anchura de 704, anchura de feed-forward de 1.408 y ocho cabezas de atención, distribuidos en 18 etapas seriales. Cada etapa mantiene un par de ramas legacy/new que se mezclan localmente, con las ramas legacy congeladas durante el entrenamiento. Emplea un vocabulario de salida de 512 entradas y opera sobre bytes UTF-8, con una capacidad de embedding posicional de 512 posiciones, aunque el entrenamiento se realizó con contextos de 128 bytes.

Su relevancia es acotada y muy específica: no es un modelo de propósito general, sino una pieza de investigación recuperada de un archivo de resultados de entrenamiento y publicada con verificación de conversión a SafeTensors. Resulta útil para quienes investigan arquitecturas seriales con mezcla de ramas, para completado de código Blender a nivel de byte y como ejemplo de publicación reproducible de checkpoints con estado de entrenamiento resumible sin pickle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer serial de 18 etapas con pares de ramas legacy/new mezcladas localmente (arquitectura personalizada Sparse-AST) |
| Parametros totales | 201.380.162 (aprox. 201,38 M) |
| Parametros activos | no disponible (no es MoE con router top-k) |
| Longitud de contexto | 128 bytes de entrenamiento; tabla posicional de 512 posiciones sin rendimiento verificado a esa longitud |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32) |
| Idiomas soportados | en (inglés; operación real a nivel de byte UTF-8) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, training_state.safetensors) |

## Arquitectura y entrenamiento

La arquitectura es un transformer serial de 18 etapas, cada una con un par de ramas legacy/new que se mezclan de forma local en cada etapa. No se trata de un router top-k sobre etapas intercambiables: las ramas legacy permanecen congeladas durante el entrenamiento y las ramas nuevas se entrenan. La anchura del modelo es de 704, la anchura de feed-forward de 1.408 y emplea ocho cabezas de atención. La entrada y la proyección de salida se almacenan como matrices separadas y el loader no las reata ni las modifica. El vocabulario de salida tiene 512 entradas y tanto la entrada como el texto generado operan sobre bytes UTF-8.

El checkpoint publicado corresponde al paso 93.213, continuación del paso 90.213 mediante 3.000 actualizaciones exitosas, sin saltos por valores no finitos. El entrenamiento se realizó con contextos de 128 bytes, no con una ventana verificada de 512 tokens ni de 4K. Los datos de entrenamiento son pares compactos de tarea/código de Blender, con comprobaciones de calidad de fuente limitadas a sintaxis JSON/AST e importaciones de `bpy`, sin validación de ejecución ni de corrección visual. La auditoría de datos reporta particiones train/validation/test disjuntas por familia dentro del conjunto muestreado, aunque no se establece la ausencia de solapamiento histórico con corpus anteriores. No se documenta uso de RLHF ni DPO.

## Capacidades

- Completado de código Python para Blender a nivel de byte, con decodificación greedy sobre valores de byte 0–255.
- Generación de texto condicionada por prefijo de código, orientada a scripts de automatización de Blender.
- Completado de fragmentos que incluyen llamadas a la API `bpy` (por ejemplo, `bpy.ops.mesh.`).
- Operación sobre bytes UTF-8, lo que permite representar cualquier secuencia de entrada sin tokenizador BPE.
- Estado de entrenamiento resumible: el repositorio incluye optimizer, scaler y estados RNG para reanudar el entrenamiento en el paso 93.213.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües: no documentadas; el modelo está etiquetado únicamente para inglés y su entrenamiento se centra en código Blender.

## Casos de uso

- Autocompletado de scripts Blender en editores: el modelo puede sugerir continuaciones de líneas de código Python que manipulan la API `bpy`, integrándose en un plugin de editor que envíe el prefijo de hasta 128 bytes y muestre la continuación greedy.
- Generación de fragmentos de automatización de mallas: dado un prefijo como `import bpy\nbpy.ops.mesh.`, el modelo completa operaciones de malla habituales, útil para prototipado rápido de scripts en el entorno Blender.
- Investigación sobre arquitecturas seriales con ramas congeladas: el par de ramas legacy/new por etapa y la mezcla local permiten estudiar estrategias de crecimiento modular y congelación selectiva de parámetros.
- Reproducción de experimentos de entrenamiento: el estado resumible (optimizer, scaler, RNG, orden y cursor) permite reanudar exactamente el entrenamiento desde el paso 93.213 en un entorno con PyTorch 2.4 o superior.
- Evaluación de completado a nivel de byte: sirve como referencia para comparar tokenizadores BPE frente a modelos byte-level en tareas de código estructurado.
- Docencia y demostración de publicación reproducible: el repositorio ilustra cómo publicar pesos y estado de entrenamiento en SafeTensors sin pickle, con verificación de paridad de conversión y hashes SHA-256.
- Generación de código de ejemplo para tutoriales de Blender: el modelo puede producir esqueletos de scripts que luego se revisan y ejecutan manualmente en Blender.

## Benchmarks y rendimiento

Los resultados archivados corresponden a completado de byte con teacher forcing sobre 256 ejemplos por partición. Son métricas del run de entrenamiento archivado, no un benchmark reproducido de forma independiente ni una tasa de éxito de scripts completos.

| Partición | Cross-entropy | Top-1 byte accuracy | Top-5 byte accuracy |
|---|---:|---:|---:|
| Validation | 0,015052 | 99,5342 % | 100,0000 % |
| Test | 0,029494 | 99,3290 % | 99,8614 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP32 de 201,38 M de parámetros ocupan aproximadamente 0,8 GB; con overhead de activaciones y contexto de 128 bytes, la inferencia cabe holgadamente en menos de 2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no se requiere A100 ni H100. Una RTX 4090 o RTX 3060 funcionan sin problema, aunque el modelo también se ejecuta en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante), e incluso en CPU para inferencia interactiva.
- Opciones de despliegue: el modelo es una arquitectura personalizada de PyTorch y requiere el loader incluido (`model.py`, `generate.py`); no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversión y adaptación del código de arquitectura.
- Latencia y throughput: no disponibles de forma medida; con 201 M de parámetros y contexto de 128 bytes, la latencia por generación de decenas de bytes debería ser de milisegundos en GPU y de decenas a cientos de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Sparse-AST-BWM | 201,38 M | 128 bytes (entrenamiento) | Apache 2.0 | Hugging Face, checkpoint único | Arquitectura serial personalizada, byte-level, dominio Blender |
| Modelos de código pequeños tipo CodeParrot/CodeGen (variantes ~200 M) | ~200 M | 512–2.048 tokens | Apache 2.0 / MIT según variante | Hugging Face | Tokenizador BPE, propósito general de código, no específicos de Blender |
| Modelos byte-level de investigación (p. ej. variantes ByteFormer) | variable | variable | variable | Repositorios académicos | Enfoque byte-level comparable, sin especialización en Blender |

No se dispone de comparaciones de rendimiento directas entre Sparse-AST-BWM y estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El contexto de entrenamiento es de 128 bytes; la tabla posicional de 512 posiciones no garantiza rendimiento fiable a longitudes mayores.
- Las métricas publicadas son de completado de byte con teacher forcing y no miden la ejecución real de scripts ni la corrección visual en Blender.
- Las comprobaciones de calidad de los datos cubren solo sintaxis JSON/AST e importaciones de `bpy`, no la corrección en tiempo de ejecución.
- No se establece la ausencia de solapamiento histórico entre las particiones de este run y corpus de entrenamiento anteriores.
- Riesgo de alucinación: el modelo puede generar llamadas a la API de Blender inexistentes o argumentos incorrectos; el código generado debe inspeccionarse y ejecutarse en un entorno Blender adecuado antes de su uso.
- Sesgos conocidos: no documentados; el entrenamiento se limita a pares de tarea/código de Blender en inglés, por lo que el sesgo de dominio es fuerte.
- Limitación de idioma: etiquetado únicamente para inglés y orientado a código; no se espera buen rendimiento en lenguaje natural general ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y con un checkpoint único sin evaluación independiente.
- El despliegue requiere código de arquitectura personalizado; no hay soporte nativo en runtimes de inferencia estándar, lo que añade fricción operativa en producción.
- El repositorio incluye estado de entrenamiento resumible que no debe confundirse con un segundo checkpoint; solo los pesos, la configuración y los archivos de arquitectura son necesarios para inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/Chaman1234/Sparse-AST-BWM
- Revisión legacy del código anterior: https://huggingface.co/Chaman1234/Sparse-AST-BWM/tree/7c1001debae58e03d2a3e7073819de4c50ca0cfe
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
