# lorenzotumini/iris-lite-quality

## Resumen

Iris Lite Quality es una conversión comunitaria cuantizada a INT8 de FLUX.2 Klein 4B, un modelo de difusión texto-a-imagen desarrollado originalmente por Black Forest Labs. La publica el usuario lorenzotumini como parte del proyecto Iris Lite, un runtime ligero en C con soporte para BLAS y offload híbrido a CUDA, orientado a ejecutar generación y edición de imágenes en hardware modesto. El modelo base es un transformer de difusión destilado de 3.876 millones de parámetros que integra un codificador de texto Qwen3, tokenizer y VAE en un único paquete de 6,87 GiB.

La relevancia de esta ficha radica en que permite inferencia local de un modelo de la familia FLUX en GPUs de consumo muy limitadas: el autor reporta un pico de 4,50 GiB de RSS en una GeForce MX330 bajo WSL para una generación de 512×512 en cuatro pasos. La cuantización afecta a 189 proyecciones del codificador y 100 del transformer, empaquetadas en INT8 simétrico con una escala FP32 por fila, mientras el resto de pesos conserva la precisión original.

Es importante señalar que no es un modelo autónomo estándar: requiere el cargador compacto de Safetensors de Iris Lite, y ni Diffusers ni los cargadores GGUF convencionales entienden las proyecciones empaquetadas. Se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (FLUX.2 Klein 4B) con codificador de texto Qwen3, tokenizer y VAE |
| Parametros totales | 3.876.496.897 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 simetrico con una escala FP32 por fila (189 proyecciones del codificador y 100 del transformer); pesos restantes en precision original |
| Idiomas soportados | no disponible (prompts en lenguaje natural; el codificador es Qwen3) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado propietario para Iris Lite) |

## Arquitectura y entrenamiento

El modelo deriva de FLUX.2 Klein 4B, revision e7b7dc2, un modelo de difusión destilado de Black Forest Labs orientado a generación de imágenes en pocos pasos. Iris Lite Quality no entrena pesos nuevos: repaqueta los 27 primeros niveles de Qwen3 usados por el modelo de imagen, actualiza la configuración del codificador y cuantiza a INT8 simétrico (escala FP32 por fila) el token table, 189 proyecciones del codificador y 100 proyecciones del transformer. El tokenizer y el VAE permanecen sin cambios respecto al original.

La innovación técnica principal es el formato de carga compacto: las proyecciones empaquetadas permiten reducir el paquete completo a 6,87 GiB manteniendo todos los pesos necesarios para inferencia. El backend híbrido CUDA usa activaciones FP32 para Qwen3 y aritmética INT8 en las proyecciones del transformer. El proceso de destilación del modelo base permite generar imágenes terminadas en cuatro pasos (o previsualizaciones en dos pasos) sin necesidad de un scheduler de muchas iteraciones.

## Capacidades

- Generación de imágenes texto-a-imagen con prompts en lenguaje natural.
- Edición de imágenes (image-to-image) mediante `-i input.png` y descripción del cambio deseado en el prompt.
- Generación en pocos pasos: cuatro pasos recomendados para imágenes terminadas, dos pasos para previsualizar composición.
- Resoluciones configurables por línea de comandos (`-W`, `-H`), con ejemplo validado a 512×512.
- Control de semilla (`--seed`) para reproducibilidad, aunque la cuantización puede alterar composición y detalles finos con la misma semilla.
- Decodificación acelerada opcional mediante TAEF2, con selección explícita del VAE original (`--decoder original`).
- No dispone de tool calling, modo agente ni capacidades multimodales de audio o vídeo.

## Casos de uso

- Generación local de ilustraciones y conceptos en portátiles sin GPU dedicada potente: el pico de 4,50 GiB de RSS en una GeForce MX330 permite crear imágenes 512×512 en equipos de gama baja, útil para prototipado creativo sin depender de servicios en la nube.
- Edición rápida de imágenes en flujos de trabajo personales: la modalidad image-to-image con un prompt descriptivo del cambio permite retoques iterativos (cambiar fondo, añadir objetos) sin herramientas de edición complejas.
- Previsualización de composiciones en pipelines de diseño: con `--steps 2` se obtienen borradores rápidos para validar encuadre y composición antes de generar la versión final a cuatro pasos.
- Integración en aplicaciones de escritorio o scripts automatizados: al ser un binario C con dependencias mínimas (Git, Make, compilador C, OpenBLAS), se puede invocar desde scripts de generación por lotes o herramientas internas.
- Experimentación en investigación sobre cuantización de modelos de difusión: el paquete documenta checksums, receta de construcción y comparativa de precisión, lo que lo convierte en un caso de estudio reproducible para evaluar el impacto de INT8 en calidad de imagen.
- Despliegue en entornos con restricciones de memoria: la inclusión de todos los pesos en 6,87 GiB y el soporte de memory mapping permiten ejecutar el modelo en máquinas con RAM limitada o GPUs con poca VRAM mediante el camino híbrido CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado por el autor es un pico de 4,50 GiB de RSS en proceso durante una generación de 512×512 en cuatro pasos con una GeForce MX330 bajo WSL, excluyendo el sistema operativo y otras aplicaciones. La velocidad y el consumo de memoria dependen del backend, la resolución, el prompt y la caché de ficheros disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el paquete completo ocupa 6,87 GiB en disco; el autor reporta 4,50 GiB de RSS en proceso con memory mapping activado en una generación 512×512 a cuatro pasos.
- GPU recomendadas: no hay recomendaciones oficiales; el caso validado es una GeForce MX330 (GPU de portátil de gama baja) con toolkit CUDA compatible y el camino `make cuda-offload`.
- Cabe en GPU de consumo: sí, el ejemplo validado corresponde a una GPU de portátil de gama muy baja; también puede ejecutarse solo con CPU vía `make blas` y OpenBLAS.
- Opciones de despliegue: exclusivamente el runtime Iris Lite (`./iris -d iris-lite-quality ...`); Diffusers y los cargadores GGUF estándar no son compatibles con las proyecciones empaquetadas.
- Latencia y throughput: no disponibles; el autor indica que dependen del backend, resolución, prompt y caché de ficheros.
- Requisitos de entorno: Linux o WSL con Git, Make, compilador C, ficheros de desarrollo de OpenBLAS, curl y sha256sum.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Iris Lite Quality (esta ficha) | 3.876 M | no disponible | 4,50 GiB RSS en MX330 (512×512, 4 pasos) | Apache 2.0 | Hugging Face + runtime Iris Lite |
| FLUX.2 Klein 4B (original) | 4B (aprox.) | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face (black-forest-labs) |
| Iris Lite Fast | no disponible | no disponible | no disponible | no disponible | Hugging Face (lorenzotumini) |

La comparativa se limita a los modelos mencionados en la información disponible; no se dispone de datos de benchmarks ni de especificaciones detalladas de las alternativas para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La cuantización INT8 puede alterar la composición y los detalles finos de la imagen incluso usando la misma semilla; conviene revisar texto, rostros y geometría de objetos antes de usar una imagen.
- Es obligatorio regenerar los embeddings en caché al cambiar de codificador.
- El formato de pesos es propietario: no funciona con Diffusers ni con cargadores GGUF estándar, lo que limita la portabilidad y el ecosistema de herramientas disponibles.
- El modelo está pensado para ejecutarse con memory mapping activado; desactivarlo puede incrementar el consumo de memoria.
- No se han publicado datos sobre sesgos, idiomas soportados ni comportamiento multilingüe del codificador; el autor remite a la model card del modelo original para usos previstos y limitaciones.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base procede de Black Forest Labs y se recomienda revisar las condiciones del original antes de producción.
- El proyecto tiene un uso muy bajo (15 descargas, 0 likes) y una madurez limitada; no hay evidencia de validación en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lorenzotumini/iris-lite-quality
- Modelo base FLUX.2 Klein 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Revision del modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B/tree/e7b7dc27f91deacad38e78976d1f2b499d76a294
- Repositorio Iris Lite: https://github.com/lorenzotumini/iris-lite
- Documentacion de offload CUDA: https://github.com/lorenzotumini/iris-lite#cuda-hybrid-offload
- Seleccion de decodificador FLUX2: https://github.com/lorenzotumini/iris-lite#flux2-decoder-selection
- Receta del modelo Quality: https://github.com/lorenzotumini/iris-lite/blob/main/docs/models.md
- Modelo Iris Lite Fast: https://huggingface.co/lorenzotumini/iris-lite-fast
