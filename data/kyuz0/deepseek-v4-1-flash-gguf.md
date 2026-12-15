# kyuz0/deepseek-v4.1-flash-gguf

## Resumen

kyuz0/deepseek-v4.1-flash-gguf es un repositorio de cuantizaciones GGUF del modelo DeepSeek-V4.1-Flash, publicado por el usuario kyuz0. No se trata de un modelo entrenado desde cero, sino de una conversión a formato GGUF de los checkpoints oficiales de DeepSeek (referencias 1017 y 1214) orientada al runtime DwarfStar/ds4, con soporte explícito para Metal y ROCm. El repositorio incluye el modelo de lenguaje cuantizado en Q2, un codificador de visión en BF16 y modelos borrador (draft) DSpark en MXFP4 para decodificación especulativa.

La relevancia de esta ficha radica en que permite ejecutar un modelo de la familia DeepSeek V4.1 Flash en hardware de consumo y estaciones de trabajo con GPU AMD o Apple Silicon, algo que los pesos originales en BF16 no permiten. El repositorio ocupa 1268,7 GB en total, pero los artefactos individuales son mucho más pequeños: el Q2 del modelo 1017 pesa 365.713.686.528 bytes (unos 340 GiB) y el borrador DSpark unos 7,42 GiB.

La información disponible no especifica el número de parámetros del modelo base ni la longitud de contexto oficial, aunque los ejemplos de ejecución usan `--ctx 262144`. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base DeepSeek-V4.1-Flash; el repositorio solo documenta el formato GGUF y el runtime DwarfStar) |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible oficialmente; los ejemplos de ejecución usan 262144 tokens |
| Tipos de cuantizacion | Q2 (modelo 1017), IQ2_XXS/Q2_K (modelo 1214 de antirez), BF16 (codificador de visión 1017), MXFP4 (borradores DSpark) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (formato DwarfStar) |

## Arquitectura y entrenamiento

La información proporcionada no describe la arquitectura interna del modelo base DeepSeek-V4.1-Flash. Lo que sí documenta el repositorio es el formato de cuantización y el ecosistema de ejecución: los pesos se distribuyen en GGUF con tensores cuantizados a Q2 o IQ2_XXS/Q2_K, un codificador de visión en BF16 (266 tensores, 970.555.552 bytes) y borradores DSpark en MXFP4 (81 tensores, 7.966.294.016 bytes) que preservan los valores nativos de los expertos MXFP4 y usan Q8/F16/F32 para el resto.

El mecanismo de decodificación especulativa DSpark extrae tres etapas oficiales del checkpoint 1214 y las usa como modelo borrador junto al modelo principal. En la prueba documentada, el borrador propuso 1.321 tokens durante la sesión de benchmark, de los cuales DwarfStar aceptó 765 (57,9 %), y el planificador adaptativo omitió el borrado en 3.350 de 4.101 ciclos. También se menciona una estrategia de "bounded replay" del decodificador SWA y el uso de Engram en disco para mantener los expertos en memoria. No hay datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento: el ejemplo de la model card incluye un prompt de cálculo aritmético con explicación, y los benchmarks de velocidad usan prompts de parcheo en Python con razonamiento incluido.
- Capacidades multimodales: el repositorio incluye un codificador de visión BF16 para el checkpoint 1017, con una API multimodal pública ejercitada en 32 casos y 40 ocurrencias de imagen.
- Decodificación especulativa: soporte de modelos borrador DSpark con control de confianza (`--dspark-confidence 0.7`).
- Control de modo de pensamiento: el runtime acepta `--nothink` para desactivar el razonamiento extendido, y los benchmarks mencionan "high thinking".
- Contexto largo: los ejemplos usan ventanas de hasta 262.144 tokens.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Programación asistida en local: el benchmark de la model card mide exactamente este escenario, con prompts de parcheo en Python de 2.048 tokens y generación de 256 tokens sobre historiales de conversación cacheados de hasta 64K. El modelo es adecuado porque mantiene velocidades de generación estables (14,5-15,8 tokens/s) a lo largo de todo el rango de contexto.
- Despliegue en estaciones de trabajo con GPU AMD: el repositorio está probado en un AMD Ryzen AI Halo de 192 GB con ROCm 10.0 y el runtime ds4, lo que lo hace adecuado para entornos sin NVIDIA.
- Inferencia con contexto muy largo: la configuración de ejemplo usa 262.144 tokens de contexto, útil para análisis de repositorios completos o documentos extensos, siempre que la memoria disponible lo permita.
- Procesamiento de imágenes: el codificador de visión BF16 del checkpoint 1017 permite tareas multimodales (descripción de imágenes, preguntas visuales) emparejado con el modelo de lenguaje 1017.
- Aceleración de generación con decodificación especulativa: el borrador DSpark de 7,42 GiB mejora ligeramente la velocidad de generación (por ejemplo, de 14,9 a 15,5 tokens/s en el caso de historial 0K) con una tasa de aceptación del 57,9 %, útil cuando se prioriza latencia en hardware limitado.
- Evaluación e investigación de cuantizaciones: el repositorio sirve como referencia para comparar Q2 frente a IQ2_XXS/Q2_K y medir el impacto de la cuantización en calidad y velocidad dentro del ecosistema DwarfStar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye mediciones de velocidad de inferencia para el checkpoint 1214 con el runtime DwarfStar en un AMD Ryzen AI Halo de 192 GB con ROCm 10.0:

| Historial cacheado | Prompt sin DSpark (tok/s) | Prompt con DSpark (tok/s) | Generación sin DSpark (tok/s) | Generación con DSpark (tok/s) |
| ---: | ---: | ---: | ---: | ---: |
| 0K | 419,5 | 409,2 | 14,9 | 15,5 |
| 8K | 387,7 | 384,4 | 15,0 | 15,8 |
| 16K | 388,8 | 383,5 | 14,9 | 15,2 |
| 24K | 379,7 | 365,3 | 14,7 | 15,1 |
| 32K | 387,2 | 373,9 | 14,7 | 15,5 |
| 40K | 375,2 | 370,1 | 14,7 | 15,4 |
| 48K | 366,6 | 361,7 | 14,6 | 14,8 |
| 56K | 356,2 | 353,5 | 14,6 | 15,4 |
| 64K | 337,7 | 333,7 | 14,5 | 14,5 |

Las tasas son estimaciones del cliente en tokens por segundo, con temperatura 0 y dos ejecuciones por profundidad de historial. El procesamiento de prompt incluye el tiempo hasta la primera salida y excluye la carga inicial del historial.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia, el archivo Q2 del modelo 1017 ocupa 365.713.686.528 bytes (unos 340 GiB) y el codificador de visión BF16 970.555.552 bytes. El borrador DSpark pesa 7,42 GiB. La model card advierte explícitamente de no inferir tamaño de pesos ni VRAM a partir del recuento de parámetros sin verificar.
- GPU recomendadas: el único hardware documentado es un AMD Ryzen AI Halo de 192 GB con ROCm 10.0 (gfx1151). No hay datos para NVIDIA ni Apple Silicon, aunque las etiquetas del repositorio mencionan Metal y ROCm.
- GPU de consumo: no disponible; el tamaño de los artefactos (unos 340 GiB en Q2) sugiere que no cabe en GPU de consumo convencionales, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: runtime DwarfStar/ds4 (con builds para ROCm y Metal), con servidor `ds4-server` y CLI `ds4`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: según la tabla anterior, 14,5-15,8 tokens/s de generación y 333-419 tokens/s de procesamiento de prompt en el hardware probado.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría.

## Limitaciones y advertencias

- El repositorio es una cuantización de terceros (kyuz0), no la publicación oficial de DeepSeek; la calidad y fidelidad dependen del proceso de conversión a GGUF.
- Los pesos Q2 y IQ2_XXS/Q2_K son cuantizaciones muy agresivas, con pérdida de calidad esperable frente a BF16; no hay benchmarks de calidad publicados que la cuantifiquen.
- El recuento de parámetros del repositorio no está verificado y la model card advierte de no inferir tamaño de pesos ni VRAM a partir de él.
- La model card está truncada en la información disponible (se corta en la sección de soporte DSpark del checkpoint 1017), por lo que pueden faltar instrucciones o caveats.
- El emparejamiento entre artefactos es estricto: el codificador de visión 1017 debe usarse con el modelo de lenguaje 1017, y el borrador DSpark 1214 con el modelo principal 1214.
- El despliegue requiere el runtime DwarfStar/ds4 con parches específicos (bounded decoder replay, raw completion prompts, loaded-model modalities y, para visión 1017, un parche de compatibilidad del checkpoint); no es un GGUF estándar de llama.cpp.
- La licencia MIT se declara en el repositorio, pero no se detallan restricciones adicionales del modelo base DeepSeek-V4.1-Flash; conviene verificar la licencia del modelo original antes de uso comercial.
- No hay información sobre sesgos, riesgo de alucinación ni idiomas soportados.
- El benchmark de velocidad usa temperatura 0 y un único hardware; no es representativo de otros entornos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kyuz0/deepseek-v4.1-flash-gguf
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Checkpoint 1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Checkpoint 1214: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GGUF de antirez (modelo principal 1214 IQ2_XXS/Q2_K): https://huggingface.co/antirez/deepseek-v4.1-flash-gguf
- Runtime ds4 (fork de kyuz0): https://github.com/kyuz0/ds4
- Runtime ds4 (original de antirez): https://github.com/antirez/ds4
