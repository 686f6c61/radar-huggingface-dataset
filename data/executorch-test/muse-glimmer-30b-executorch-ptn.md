# executorch-test/Muse-Glimmer-30B-ExecuTorch-PTN

## Resumen

Muse Glimmer 30B es un modelo multimodal (texto e imagen) de 30.000 millones de parámetros desarrollado por Meta, exportado aquí por el usuario `executorch-test` al formato PTN (package format de ExecuTorch Native). Este repositorio no contiene los pesos originales en safetensors, sino un paquete listo para ejecutarse con el backend Native de ExecuTorch sobre ggml, con soporte para CPU, NVIDIA CUDA y AMD ROCm.

El paquete incluye el modelo principal cuantizado en K-Quant a 16,8 GB con ventana de contexto de 128K tokens, un codificador de visión de 1,5 GB y dos borradores de decodificación especulativa (DFlash y DFlash 2) de 1,6 GB cada uno. La decodificación especulativa permite acelerar la generación en escenarios de baja concurrencia, aunque el propio autor advierte de que puede introducir diferencias numéricas menores frente a la decodificación estándar.

Su relevancia radica en que ofrece una vía de despliegue local y multiplataforma para un modelo de 30B multimodal con contexto de 128K, sin depender de servidores propietarios, bajo licencia Apache 2.0. Es una release experimental, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + imagen); detalles internos no disponibles |
| Parámetros totales | 30B (según el nombre del modelo) |
| Parámetros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K); configurable con `--max-context` |
| Tipos de cuantización | K-Quant (16,8 GB para el modelo de texto/imagen) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con `USAGE_POLICY.md` adicional del modelo fuente) |
| Formato de pesos | PTN (archivo zip con programa y pesos en safetensors); backend ggml |
| Tamaño del repositorio | 38,3 GB (descarga completa ~22 GB según la model card) |
| Librería | executorch |
| Modelo base | meta-models/Muse-Glimmer-30B |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base (número de capas, dimensiones, mecanismo de atención, datos de entrenamiento o si hubo RLHF/DPO). Lo que sí se documenta es el formato de exportación: un archivo `.ptn` es un zip que contiene el programa del modelo y sus pesos en safetensors, ejecutado por el backend Native de ExecuTorch sobre ggml. El paquete incluye un codificador de visión con proyección (1,5 GB) que se carga junto al modelo de texto.

La innovación técnica destacable es la decodificación especulativa mediante dos borradores DFlash (`dflash.ptn` por defecto y `dflash2.ptn` como alternativa). Los borradores no son modelos independientes: reutilizan el embedding de tokens y la cabeza de salida del modelo de texto, y solo cargan junto al `.ptn` principal en la misma carpeta. El bloque de borrador es de 16 tokens y se recomienda `--dflash-n-draft 7`. El autor advierte de que la decodificación especulativa solo ayuda con baja concurrencia y que la salida puede diferir ligeramente de la decodificación sin borrador, incluso a temperatura 0, por diferencias de coma flotante en la verificación por lotes.

## Capacidades

- Generación de texto conversacional en inglés (el ejemplo de la model card es en inglés).
- Entrada de imagen mediante el codificador de visión incluido (`vision.ptn`).
- Contexto largo de hasta 131.072 tokens.
- Decodificación especulativa opcional con DFlash y DFlash 2.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`), con nombre de modelo `muse_glimmer`.
- Ejecución en CPU, NVIDIA CUDA y AMD ROCm mediante el backend Native de ExecuTorch.
- Ajustes de muestreo recomendados: temperatura 1.0, top-p 0.95, top-k 64.
- Soporte de tool calling, agentes, razonamiento o matemáticas: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local de un asistente conversacional multimodal: el modelo acepta texto e imagen y mantiene conversaciones multi-turno con hasta 128K tokens de contexto, lo que permite adjuntar documentos largos o historiales extensos sin truncar.
- Análisis de documentos e imágenes en entornos sin conexión: el codificador de visión de 1,5 GB permite procesar capturas, diagramas o páginas escaneadas junto a preguntas en texto, todo ejecutándose en local sobre CPU o GPU.
- Servidor interno compatible con OpenAI: el script `serve_batching` expone una API `/v1/chat/completions` que permite sustituir llamadas a APIs propietarias por un endpoint local en `http://127.0.0.1:8000` sin reescribir el código cliente.
- Aceleración de inferencia en estaciones de trabajo con GPU única: con `--dflash` y `--dflash-n-draft 7`, la decodificación especulativa reduce la latencia por token en escenarios de baja concurrencia, adecuado para uso interactivo individual.
- Evaluación y benchmarking de ExecuTorch Native: al ser un repositorio de prueba (`executorch-test`), sirve para validar el backend Native con un modelo de 30B multimodal, incluyendo la ruta CUDA y ROCm documentada.
- Prototipado de aplicaciones con contexto largo: los 131.072 tokens permiten tareas de resumen de libros completos, análisis de repositorios de código o revisión de contratos extensos en una sola pasada.
- Despliegue en hardware AMD (MI300X): la model card documenta la compilación con `GGML_HIP` y `GPU_TARGETS=gfx942`, lo que habilita servir el modelo en aceleradores ROCm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo de texto cuantizado en K-Quant ocupa 16,8 GB; sumando el codificador de visión (1,5 GB) y un borrador DFlash (1,6 GB) se superan los 20 GB de pesos, más el espacio de trabajo de la ventana KV para hasta 131.072 tokens.
- GPU recomendadas: NVIDIA A100, H100 o AMD MI300X (la model card documenta `gfx942` para MI300X); también funciona en GPU consumer con suficiente VRAM, aunque no se especifican modelos concretos.
- Cabe en GPU consumer: no confirmado por la documentación; los 16,8 GB del modelo principal más el resto de componentes lo sitúan en el rango de GPUs de 24 GB o superiores.
- Opciones de despliegue: servidor OpenAI-compatible de ExecuTorch (`serve_batching`) con backend Native sobre ggml; requiere compilar el worker `muse_glimmer_batching_worker` y libzip. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card indica que la decodificación especulativa ayuda con baja concurrencia y que en CPU el borrador puede ser más lento que decodificar sin él.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento que permitan establecer una comparación.

## Limitaciones y advertencias

- Es una release experimental; el propio autor la etiqueta como tal y recomienda verificar `SHA256SUMS` tras cada descarga.
- Los borradores DFlash no son modelos independientes y fallan si se cargan solos; deben residir en la misma carpeta que el `.ptn` principal.
- La decodificación especulativa puede alterar ligeramente la salida frente a la decodificación estándar, incluso a temperatura 0, por diferencias de coma flotante en la verificación.
- En CPU, la decodificación especulativa puede ser más lenta que la decodificación sin borrador; requiere `--dflash-on-cpu` o servir sin `--dflash`.
- El servidor exige `transformers` 5 (probado con 5.18, 5.20, 5.24 y 5.26; falla con 4.57).
- La compilación con backend Native requiere libzip con su paquete CMake; el paso de configuración falla sin él.
- Idiomas soportados: no disponibles; el único ejemplo de la model card está en inglés.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada.
- Licencia Apache 2.0, pero el repositorio incluye un `USAGE_POLICY.md` del modelo fuente cuyas restricciones adicionales no se detallan; conviene revisarlo antes de uso comercial.
- El nombre de modelo expuesto por el servidor es `muse_glimmer`; las peticiones que nombren otro modelo reciben un 404.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/executorch-test/Muse-Glimmer-30B-ExecuTorch-PTN
- Repositorio ExecuTorch: https://github.com/pytorch/executorch
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
