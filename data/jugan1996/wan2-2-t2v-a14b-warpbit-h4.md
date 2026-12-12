# Jugan1996/Wan2.2-T2V-A14B-WarpBit-H4

## Resumen

Wan2.2-T2V-A14B-WarpBit-H4 es una versión cuantizada del modelo de generación de vídeo texto-a-vídeo Wan2.2-T2V-A14B desarrollado originalmente por Wan-AI (Alibaba). La cuantización la ha llevado a cabo el usuario Jugan1996 mediante el runtime WarpBit de Lishu-Technologies, comprimiendo los pesos BF16 originales (53,23 GiB) hasta 14,38 GiB totales (7,26 GiB por experto) con un esquema de 4,125 bits denominado WarpBit-H4.

El modelo base es un DiT (Diffusion Transformer) con arquitectura MoE de doble experto de 14B parámetros cada uno, orientado a la síntesis de vídeo de alta calidad a partir de descripciones textuales. La innovación principal de esta ficha es la reducción de requisitos de hardware: permite ejecutar un modelo que en BF16 necesita 48 GB o más de VRAM en una única GPU de consumo de 12 GB (verificado en una RTX 3060) con un pico de 9,55 GiB durante la fase de denoising y sin offload de bloques a CPU.

Su relevancia radica en que acerca la generación de vídeo de gama cinematográfica a hardware asequible, manteniendo una similitud coseno de pesos de 0,99990 frente al modelo BF16 original. Está pensado para integrarse en flujos de trabajo con Diffusers y ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con MoE de doble experto (high/low) |
| Parametros totales | 14B por experto (doble experto, ~28B agregados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | WarpBit-H4 (4,125 bits); tier alternativo WarpBit v0.2 T2.5-X10 (8 GB) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (pesos); runtime WarpBit bajo AGPL-3.0 o licencia comercial |
| Formato de pesos | safetensors (checkpoint Diffusers, directorios `transformer` y `transformer_2`) |
| Tamano del repo | 15,4 GB |
| Tamano en BF16 original | 53,23 GiB |
| Tamano cuantizado | 14,38 GiB (7,26 GiB por experto) |
| Pico de VRAM en denoising | 9,55 GiB (RTX 3060 12 GB) |

## Arquitectura y entrenamiento

El modelo base Wan2.2-T2V-A14B emplea una arquitectura de Diffusion Transformer con mezcla de expertos de doble rama: un experto de alto ruido (`transformer`) y otro de bajo ruido (`transformer_2`), cada uno con 14B parámetros. Esta separación permite especializar cada submodelo en distintas fases del proceso de difusión. La cuantización WarpBit-H4 aplica protección automática de trayectoria sobre los módulos `AdaLN` y `time_embedder`, preservando con precisión los componentes sensibles a la modulación temporal.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo original empleó RLHF o DPO. La model card tampoco detalla innovaciones de decodificación especulativa ni mecanismos de atención lineal. La aportación técnica documentada se limita al esquema de cuantización de 4,125 bits con similitud coseno de pesos de 0,99990 frente a BF16 y un pico de VRAM de 9,55 GiB sin offload de bloques.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con calidad descrita como cinematográfica.
- Generación de vídeo en dos etapas mediante los expertos de alto y bajo ruido.
- Soporte de cuantización de 4,125 bits con protección de módulos de modulación temporal.
- Ejecución en GPU de consumo de 12 GB sin offload de bloques a CPU.
- Integración con Diffusers mediante el runtime WarpBit.
- Compatibilidad con ComfyUI en Windows sin compilación adicional.
- Soporte de idiomas inglés y chino para los prompts.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de audio o visión: no disponible.

## Casos de uso

- Generación de vídeo en estaciones de trabajo con GPU de consumo: un estudio pequeño puede producir clips texto-a-vídeo en una RTX 3060 de 12 GB sin necesidad de infraestructura de 48 GB, usando los checkpoints `transformer` y `transformer_2` con el script de ejemplo.
- Prototipado rápido de conceptos audiovisuales: guionistas y diseñadores pueden iterar prompts en inglés o chino para validar ideas de escenas antes de invertir en renderizado de mayor calidad.
- Creación de contenido para redes sociales: generación de clips cortos a partir de descripciones textuales en un equipo de sobremesa, con la ventaja de que el modelo cabe en VRAM consumer.
- Integración en pipelines de ComfyUI: artistas técnicos pueden encadenar el modelo con nodos de postprocesado, interpolación o upscaling dentro de ComfyUI en Windows sin compilar kernels.
- Investigación en cuantización de modelos de difusión: el checkpoint sirve como referencia reproducible para comparar WarpBit-H4 frente a BF16 (similitud coseno 0,99990) y frente al tier T2.5-X10 de 8 GB.
- Docencia y demostraciones: permite mostrar generación de vídeo con MoE de doble experto en aulas con hardware limitado, evitando el coste de GPU de datacenter.
- Evaluación de despliegue en producción con licencia comercial: empresas que necesiten servicio API propietario pueden adquirir la licencia comercial de WarpBit para evitar las obligaciones de AGPL-3.0.

## Benchmarks y rendimiento

| Metrica | BF16 original | WarpBit-H4 (esta repo, 12 GB) | WarpBit v0.2 T2.5-X10 (8 GB) |
|---|---|---|---|
| Tamano total dual-14B | 53,23 GiB | 14,38 GiB (7,26 GiB/experto) | 10,40 GiB (5,20 GiB/experto) |
| Pico VRAM denoising (RTX 3060) | OOM (requiere 48 GB+) | 9,55 GiB (sin offload) | ~7,6 GiB (listo para 8 GB) |
| Similitud coseno de pesos | 1,00000 | 0,99990 | 14,80 dB (98,3 % Shannon) |

No se han publicado resultados de benchmarks de calidad de vídeo (FVD, CLIP score, VBench u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,55 GiB de pico en fase de denoising con WarpBit-H4; el tier T2.5-X10 requiere ~7,6 GiB.
- GPU verificada: RTX 3060 de 12 GB, con pico de 9,55 GiB y sin offload de bloques a CPU.
- GPU recomendadas: RTX 3060 12 GB (mínimo verificado), RTX 4070 Ti, RTX 4080, RTX 4090, A100, H100 para mayor margen y velocidad.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 12 GB de VRAM para el tier H4; el tier T2.5-X10 apunta a 8 GB.
- Opciones de despliegue: Diffusers con runtime WarpBit (script `examples/run_wan22_a14b_12gb.py`) y ComfyUI en Windows sin compilación.
- vLLM, llama.cpp, Ollama y TGI: no disponible (no aplicables a un modelo de difusión de vídeo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-T2V-A14B (BF16) | 14B por experto (doble) | no disponible | 53,23 GiB | Apache-2.0 | Hugging Face (Wan-AI) |
| Wan2.2-T2V-A14B-WarpBit-H4 (este) | 14B por experto (doble) | no disponible | 14,38 GiB | Apache-2.0 (pesos) + AGPL/comercial (runtime) | Hugging Face, ModelScope |
| Wan2.2-T2V-A14B WarpBit v0.2 T2.5-X10 | 14B por experto (doble) | no disponible | 10,40 GiB | Apache-2.0 (pesos) + AGPL/comercial (runtime) | Hugging Face |

No se dispone de datos de benchmarks de calidad de vídeo para comparar el rendimiento generativo frente a otras alternativas.

## Limitaciones y advertencias

- No se han publicado métricas de calidad de vídeo (FVD, CLIP, VBench) que permitan cuantificar la pérdida perceptual frente a BF16 más allá de la similitud coseno de pesos.
- La similitud coseno de pesos de 0,99990 no garantiza equivalencia perceptual en la salida de vídeo.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Riesgo de alucinación visual y de artefactos propios de la cuantización agresiva a 4,125 bits, no evaluado en la model card.
- Sesgos del dataset de entrenamiento original no documentados.
- El runtime WarpBit está bajo AGPL-3.0 para uso gratuito; el uso comercial propietario o como servicio API requiere licencia comercial de pago.
- La licencia Apache-2.0 cubre únicamente los pesos; los kernels CUDA del runtime tienen licencia distinta.
- Requiere instalar el paquete WarpBit desde GitHub; no es un checkpoint estándar de Diffusers ejecutable sin ese runtime.
- El repositorio tiene pocas descargas (108) y ningún "like", por lo que la validación comunitaria es escasa.
- Fecha de creación y actualización indicadas como diciembre de 2026, lo que conviene verificar en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Wan2.2-T2V-A14B-WarpBit-H4
- ModelScope: https://modelscope.cn/models/jugan96/Wan2.2-T2V-A14B-WarpBit-H4
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B-Diffusers
- Contacto comercial WarpBit: founder@lishudijun.com
