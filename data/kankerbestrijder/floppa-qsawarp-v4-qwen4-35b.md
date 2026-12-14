# kankerbestrijder/floppa-qsawarp-v4-qwen4-35b

## Resumen

Floppa QSAWarp v4 es un cartucho de memoria neural (neural-memory cartridge) diseñado para el runtime Floppa, no un modelo de lenguaje completo. Lo desarrolla Caner Kocak (usuario de Hugging Face kankerbestrijder) y se publica como complemento del modelo base Qwen4-35B-A3B en cuantización de 4 bits para Apple Silicon (mlx-community/Qwen4-35B-A3B-4bit-text). Su función es codificar ficheros fuente de un repositorio en una tabla de páginas neural (Neural Page Table) sin codificación posicional, de modo que Floppa pueda hacer demand-paging selectivo y prefetch de funciones y dependencias cruzadas relevantes hacia el contexto activo.

El componente es un encoder causal de memoria con 8 bloques causales y EMA multiescala, entrenado para predecir claves sin posición (No-PE) sobre las capas QSA 7, 11, 15, 19, 23 y 27 de Qwen4. Se distribuye en tres formatos: un manifiesto JSON, un cartucho nativo Metal para Apple Silicon en cuantización afín Q8_64 (387,4 MiB, con coseno mínimo de 0,999947) y pesos completos en BF16 para CUDA y benchmarks (728,4 MiB). El repositorio ocupa 1,2 GB.

Es relevante para quienes trabajan con Floppa sobre macOS y necesitan indexar espacios de trabajo de código grandes sin cargar todo el repositorio en la ventana de contexto del modelo base. No debe confundirse con un modelo conversacional: su utilidad depende por completo de la integración con el runtime Floppa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder causal de memoria neural (8 bloques causales + EMA multiescala), sin codificacion posicional (No-PE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base Qwen4-35B-A3B es MoE, pero el cartucho no declara parametros) |
| Longitud de contexto | no disponible (opera sobre ventanas de tokens indexadas; coste declarado de 2,15 GB por millon de tokens) |
| Tipos de cuantizacion | Q8_64 afina (Metal, safetensors) y BF16 (PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0-only |
| Formato de pesos | safetensors (Q8_64), PyTorch .pt (BF16), JSON (manifiesto) |

## Arquitectura y entrenamiento

El cartucho QSAWarp v4 es un encoder causal de memoria neural compuesto por 8 bloques causales con un mecanismo de media móvil exponencial (EMA) multiescala. Se entrena para predecir claves sin codificación posicional (No-PE) sobre las capas QSA 7, 11, 15, 19, 23 y 27 de Qwen4, lo que le permite construir representaciones de memoria independientes de la posición del token en el fichero. La salida se materializa en una Neural Page Table en INT8/FP8 que indexa ficheros fuente de un repositorio y permite al runtime hacer paginación bajo demanda.

El checkpoint publicado corresponde al paso 800 de entrenamiento (qsa_warp_v4_step800_bf16.pt). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica principal es el indexado position-free con verificación de similitud coseno mínima de 0,999947 en el cartucho Metal, que garantiza fidelidad de reconstrucción de claves frente a los pesos BF16 de referencia.

## Capacidades

- Codificación de ficheros fuente de un repositorio en una tabla de páginas neural compacta (2,15 GB por millón de tokens).
- Predicción de claves sin posición sobre capas QSA concretas de Qwen4, habilitando recuperación de funciones y dependencias cruzadas.
- Demand-paging selectivo y prefetch de fragmentos relevantes hacia el contexto activo del modelo base.
- Indexación incremental: refresca únicamente los ficheros modificados del espacio de trabajo.
- Persistencia del índice en `<workspace>/.floppa/neural_vm_v1.bin`.
- Integración nativa con los modos `floppa --chat`, `floppa --daemon` y `floppa --prompt`.
- Ejecución acelerada en Metal (Apple Silicon) mediante el cartucho Q8_64; los pesos BF16 permiten ejecución en CUDA.
- No es un modelo generativo: no produce texto, código ni razonamiento por sí mismo.

## Casos de uso

- Indexación de repositorios grandes en macOS: el cartucho codifica los ficheros fuente en la Neural Page Table y Floppa pagina solo las funciones relevantes, evitando cargar el repositorio completo en el contexto de Qwen4.
- Asistencia de código en un espacio de trabajo activo: con `floppa --chat`, el índice persistido permite recuperar definiciones y dependencias cruzadas mientras se edita, refrescando de forma incremental los ficheros cambiados.
- Prefetch de dependencias en pipelines de revisión: al analizar un cambio, el encoder predice qué funciones y ficheros relacionados deben precargarse, reduciendo el número de tokens necesarios para el análisis.
- Servicio persistente de indexación: con `floppa --daemon` el índice se mantiene actualizado en segundo plano y sirve consultas de paginación bajo demanda a múltiples sesiones.
- Automatización por línea de comandos: `floppa --prompt` permite lanzar consultas puntuales sobre el repositorio indexado sin abrir sesión interactiva.
- Despliegue en CUDA para benchmarks o entornos Linux: los pesos BF16 (`qsa_warp_v4_step800_bf16.pt`) permiten reproducir la indexación fuera de Apple Silicon, aunque el cartucho Metal es el formato optimizado.
- Evaluación de la técnica Superfold: útil para investigadores que quieran reproducir los resultados del Paper 02 sobre inferencia selectiva en Qwen4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara una métrica de fidelidad del cartucho: similitud coseno mínima de 0,999947 frente a los pesos BF16 de referencia.

## Requisitos de hardware

- VRAM/RAM estimada: el cartucho Metal ocupa 387,4 MiB en disco; los pesos BF16 ocupan 728,4 MiB. El coste de la tabla de páginas es de 2,15 GB por millón de tokens indexados.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra) para el cartucho Metal nativo; GPU NVIDIA con soporte CUDA para los pesos BF16.
- Cabe en GPU de consumo: sí, el cartucho en sí es pequeño; el consumo real lo determina el modelo base Qwen4-35B-A3B en 4 bits y el tamaño del índice.
- Opciones de despliegue: exclusivamente el runtime Floppa (`floppa --chat`, `floppa --daemon`, `floppa --prompt`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye alternativas comparables de cartuchos de memoria neural para runtimes de código, ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: carece de capacidades generativas, de razonamiento o de tool calling por sí mismo; depende enteramente del runtime Floppa y del modelo base Qwen4-35B-A3B.
- Acoplamiento fuerte al modelo base: está entrenado para las capas QSA 7, 11, 15, 19, 23 y 27 de Qwen4; no es reutilizable con otras arquitecturas.
- Licencia AGPL-3.0-only: el uso en servicios de red obliga a liberar el código fuente derivado; para uso comercial propietario es necesario contactar con el titular de los derechos.
- Repositorio sin descargas ni likes y creado en diciembre de 2026: no hay evidencia de validación por parte de la comunidad.
- Idiomas soportados no declarados; el encoder opera sobre código fuente, no sobre texto natural multilingüe.
- Riesgo de indexación incompleta o desactualizada si el refresco incremental falla o si el espacio de trabajo contiene ficheros no soportados.
- El coste de almacenamiento del índice (2,15 GB por millón de tokens) puede ser elevado en repositorios muy grandes.
- No se documentan sesgos, tasas de alucinación ni límites de contexto del encoder.

## Enlaces

- Hugging Face: https://huggingface.co/kankerbestrijder/floppa-qsawarp-v4-qwen4-35b
- Repositorio Floppa: https://github.com/CanerKocak/floppa
- Paper 01 — Four-Stream Latent Reasoning: https://floppa.ai/floppa.pdf
- Paper 02 — Superfold and Selective Inference in Qwen4: https://floppa.ai/paper-02.pdf
- Modelo base: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text
