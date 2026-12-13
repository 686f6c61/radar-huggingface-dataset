# Jugan1996/Wan2.2-T2V-A14B-WarpBit-T2.5

## Resumen

Wan2.2-T2V-A14B-WarpBit-T2.5 es una versión cuantizada a 2,5 bits del modelo de generación de vídeo texto-a-vídeo Wan2.2-T2V-A14B de Alibaba (Wan-AI), publicada por el usuario Jugan1996 sobre el runtime WarpBit de Lishu-Technologies. El modelo original es un transformer de difusión (DiT) con arquitectura MoE de doble experto de 14B parámetros cada uno (53,23 GiB en FP16), y esta versión lo comprime 5,1 veces hasta 10,40 GiB totales (5,20 GiB por experto) mediante la técnica de cuantización WarpBit v0.2 T2.5-1024S-X10.

La relevancia de esta ficha radica en que permite ejecutar un modelo de vídeo de gama alta en GPUs de consumo de 8 GB de VRAM sin offload a CPU, algo impensable con los pesos originales en FP16. El autor reporta una eficiencia de codificación Trellis de 14,80 dB, el 98,3 % del límite de Shannon para 2,5 bits, con un RMSE de reconstrucción ponderado del 17,27 %. El repositorio ocupa 21,3 GB y se distribuye bajo licencia Apache-2.0 para los pesos, aunque el runtime WarpBit tiene licencia AGPL-3.0 con opción comercial.

Se trata de un artefacto muy específico: no es un modelo nuevo, sino un checkpoint cuantizado con un runtime propietario. Su utilidad depende de instalar las herramientas de WarpBit y de aceptar las condiciones de licencia del runtime, que no son las mismas que las de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con MoE de doble experto (high/low) |
| Parametros totales | 2 × 14B (28B en total, segun el modelo base) |
| Parametros activos | no disponible (MoE de doble experto, no se especifica el enrutamiento) |
| Longitud de contexto | no disponible (modelo de vídeo, no de texto) |
| Tipos de cuantizacion | 2,5 bits (WarpBit v0.2 T2.5-1024S-X10, Trellis NLFSR de 1024 estados) |
| Idiomas soportados | en, zh (segun tags de la model card) |
| Licencia | Apache-2.0 (pesos); runtime WarpBit AGPL-3.0 + licencia comercial |
| Formato de pesos | safetensors (6 shards, 5,20 GiB por experto) |

## Arquitectura y entrenamiento

El modelo base Wan2.2-T2V-A14B es un transformer de difusión para generación de vídeo a partir de texto, con una arquitectura MoE que separa el trabajo en dos expertos de 14B parámetros (denominados high y low en el repositorio). Esta versión no reentrena el modelo: aplica una cuantización post-entrenamiento de 2,5 bits mediante WarpBit v0.2, que emplea un codificador Trellis NLFSR de 1024 estados con LUT cero (Zero-LUT) y anclas H4 en las 40 capas de cross-attention de texto.

La innovación técnica principal es la eficiencia del codificador: el autor afirma alcanzar el 98,3 % del límite de Shannon para 2,5 bits (14,80 dB) sin usar LUT de 32 KB en memoria compartida, lo que reduce el coste de decodificación en GPU. El resultado son 6 shards que suman 10,40 GiB, con un pico de VRAM de aproximadamente 7,6 GiB por experto (8,82 GiB con caché de 1,2 GB). No se dispone de información sobre el dataset de entrenamiento original ni sobre el proceso de cuantización más allá de lo indicado.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con el pipeline de Wan2.2.
- Ejecución en GPUs de consumo de 8 GB de VRAM sin offload de bloques a CPU.
- Compatibilidad con Diffusers mediante el runtime WarpBit.
- Integración con ComfyUI en Windows sin compilación (zero-compile).
- Soporte de prompts en inglés y chino.
- Gestión de dos expertos (high/low) con checkpoints separados.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking, al ser un modelo generativo de vídeo.

## Casos de uso

- Generación de vídeo en estaciones de trabajo con GPU de 8 GB: el modelo permite crear clips a partir de texto en tarjetas como la RTX 3060, algo inviable con los 53,23 GiB del original.
- Prototipado rápido de ideas audiovisuales: un estudio puede iterar sobre guiones y prompts sin depender de clústeres con A100/H100.
- Creación de contenido para redes sociales: generación de clips cortos en local con control de privacidad, sin enviar prompts a servicios en la nube.
- Investigación en cuantización extrema: sirve como caso de estudio reproducible de cuantización a 2,5 bits en modelos de difusión de vídeo.
- Educación y demos: permite mostrar generación de vídeo en hardware asequible en talleres y cursos.
- Pruebas de integración en ComfyUI: flujos de trabajo en Windows sin compilar kernels, útil para artistas técnicos.
- Evaluación comparativa de calidad frente al FP16: el autor incluye una prueba con la misma semilla en RTX 3060 para medir la degradación.

## Benchmarks y rendimiento

Datos reportados por el autor en una única RTX 3060 de 12 GB:

| Metrica | FP16 original | T2.5 legacy (256 estados) | WarpBit v0.2 T2.5-1024S-X10 |
|---|---|---|---|
| Tamano total dual-14B | 53,23 GiB | 10,4 GiB | 10,40 GiB (5,20 GiB/experto) |
| Pico de VRAM por experto | OOM | ~7,6 GiB | ~7,6 GiB (8,82 GiB con caché 1,2G) |
| RMSE de reconstruccion ponderado | 0 % | 20,13 % | 17,27 % |
| Eficiencia Trellis | — | ~13,8 dB | 14,80 dB (98,3 % del limite Shannon 2,5 bits) |

No se han publicado resultados de benchmarks de calidad de vídeo (FVD, CLIP score, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~7,6 GiB por experto en inferencia; ~8,82 GiB con caché de 1,2 GB.
- GPU mínima recomendada: 8 GB de VRAM (el autor cita RTX 3060 de 12 GB como banco de pruebas).
- Cabe en GPUs de consumo: RTX 3060, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090.
- Despliegue: runtime WarpBit (pip install -e .) con Diffusers; ComfyUI en Windows sin compilación.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a modelos de difusión de vídeo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano pesos | VRAM minima | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-T2V-A14B (FP16) | 2 × 14B | 53,23 GiB | no disponible (requiere GPU de datacenter) | Apache-2.0 | Hugging Face |
| Wan2.2-T2V-A14B-WarpBit-T2.5 (este) | 2 × 14B (2,5 bits) | 10,40 GiB | ~8 GB | Apache-2.0 (pesos) + AGPL-3.0 (runtime) | Hugging Face / ModelScope |
| Wan2.2-T2V-A14B-WarpBit-T2.5 legacy (256 estados) | 2 × 14B (2,5 bits) | 10,4 GiB | ~7,6 GiB | Apache-2.0 (pesos) | Referenciado en la model card |

No se dispone de datos de otros modelos de vídeo comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,5 bits introduce un RMSE de reconstrucción del 17,27 %, con degradación de calidad frente al FP16 no cuantificada en la model card.
- El runtime WarpBit está bajo AGPL-3.0: su uso en productos propietarios o servicios API de empresa requiere licencia comercial de Lishu-Technologies.
- La licencia Apache-2.0 cubre solo los pesos, no el código de ejecución.
- Los benchmarks proceden de una única GPU (RTX 3060 12 GB) y de una prueba con la misma semilla; no hay validación independiente.
- El repositorio tiene 99 descargas y 0 likes, lo que indica escasa validación por parte de la comunidad.
- Riesgo de alucinación y sesgos del modelo base no documentados en esta ficha.
- Idiomas limitados a inglés y chino; no se garantiza calidad en castellano.
- Dependencia de un runtime propietario y de kernels CUDA específicos, lo que dificulta la portabilidad.
- El pico de VRAM de ~8,82 GiB con caché puede superar los 8 GB anunciados en GPUs con memoria efectiva menor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jugan1996/Wan2.2-T2V-A14B-WarpBit-T2.5
- Modelo en ModelScope: https://modelscope.cn/models/jugan96/Wan2.2-T2V-A14B-WarpBit-T2.5
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B-Diffusers
- Contacto comercial del runtime: founder@lishudijun.com
