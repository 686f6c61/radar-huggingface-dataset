# gizai/Qwen3.8-Flash-Next-gizstack

## Resumen

Qwen3.8-Flash-Next-gizstack es un empaquetado del modelo Qwen3.8-Flash-Next (125 000 millones de parámetros totales, 6 000 millones activos por token) en el formato de pesos propietario de Vok, publicado por el usuario gizai a partir de los checkpoints `nvidia/Qwen3.8-Flash-Next-NVFP4` y `Qwen/Qwen3.8-Flash-Next`. Se trata de un modelo de lenguaje y visión de arquitectura MoE con 512 expertos por capa, una tabla de embeddings de n-gramas con hash de 51 000 millones de parámetros y un drafter MTP nativo de 4000 millones de parámetros para decodificación especulativa.

El empaquetado está pensado para ejecutarse con `vok serve`, un motor de inferencia sin dependencias de Python que mantiene los pesos residentes en VRAM en una única GPU de 96 GB (RTX PRO 6000) o, mediante particionado automático de expertos entre VRAM y RAM del host, en una RTX 5090 de 32 GB. No es un checkpoint estándar NVFP4, FP8 ni GGUF: vLLM, Transformers y llama.cpp no pueden cargarlo.

Su relevancia radica en que demuestra inferencia local de un modelo MoE de 125B con decodificación especulativa nativa a velocidades de 255 tok/s en solitario y más de 1200 tok/s agregados con 32 peticiones concurrentes, sin necesidad de un clúster de 8× B200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos), 512 expertos por capa, con tabla de embeddings de n-gramas con hash y drafter MTP nativo |
| Parametros totales | 125 000 millones (más 51 000 millones en la tabla de n-gramas y 4000 millones en el drafter MTP) |
| Parametros activos | 6000 millones por token |
| Longitud de contexto | Hasta 65 536 tokens (configurado con `--context 65536`; también validado con 32 768) |
| Tipos de cuantizacion | FP4 (formato Vok derivado de NVFP4); KV cache en Q8 o Q4; tabla de n-gramas en Q4_0 |
| Idiomas soportados | Inglés, chino, coreano, japonés y multilingüe |
| Licencia | NVIDIA Open Model License y Qwen Community License 1.0 (la herramienta `vok` y el motor `@vok/llm` son Apache-2.0) |
| Formato de pesos | Formato Vok (paquete con ramas por formato, rama `fp4` en `main`); no compatible con safetensors estándar, GGUF, NVFP4 ni FP8 |
| Tamano del repositorio | 103,3 GB (96,2 GiB) de descarga |
| Modalidad | Image-text-to-text (visión y lenguaje) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) con 512 expertos por capa y 6000 millones de parámetros activos sobre un total de 125 000 millones. Incorpora dos componentes adicionales: una tabla de embeddings de n-gramas con hash de 51 000 millones de parámetros (mapeada a GPU en cuantización Q4_0, ocupando 28,8 GB) y un drafter MTP (multi-token prediction) nativo de 4000 millones de parámetros que habilita decodificación especulativa sin modelo auxiliar externo.

El empaquetado se deriva de `nvidia/Qwen3.8-Flash-Next-NVFP4`, a su vez basado en `Qwen/Qwen3.8-Flash-Next`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo soporta decodificación especulativa mediante el drafter MTP integrado, lo que multiplica el throughput en comparación con decodificación autorregresiva estándar.

## Capacidades

- Generación de texto, razonamiento, código, matemáticas y JSON estructurado (validado con puertas de corrección dinámica: aritmética exacta, esquema JSON estricto y needle-in-a-haystack de 15 000 tokens).
- Comprensión de imágenes y texto (pipeline image-text-to-text), aunque las configuraciones verificadas del README usan `--no-vision`.
- Soporte de tool calling y function calling, con compatibilidad declarada con APIs de OpenAI y Anthropic.
- Soporte de agentes y razonamiento multi-paso (etiquetas think mencionadas en los tags del modelo).
- Integración con MCP (Model Context Protocol).
- Capacidades multilingües en inglés, chino, coreano, japonés y otros idiomas.
- Decodificación especulativa nativa mediante drafter MTP.
- Modo de servicio con múltiples slots concurrentes (hasta 32 en RTX PRO 6000, 16 en RTX 5090).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 65 536 tokens de contexto y 32 slots concurrentes, manteniendo un TTFT de 64-208 ms en RTX PRO 6000, adecuado para chats de soporte con historial largo.
- Generación de código en producción: soporta tool calling y APIs compatibles con OpenAI y Anthropic, lo que permite integrarlo en pipelines de CI/CD y asistentes de código con 255 tok/s en solitario.
- Agentes autónomos multi-paso: la combinación de MCP, function calling y razonamiento multi-paso permite construir agentes que ejecutan tareas encadenadas; el benchmark de 32× Agents alcanza 356 tok/s agregados en RTX PRO 6000.
- Análisis de documentos largos: la validación de needle-in-a-haystack con 15 000 tokens y el prefill de 8317 tok/s en prompts de 16K lo hacen apto para resumen y extracción de información sobre documentos extensos.
- Generación de JSON estructurado: la puerta de corrección de esquema JSON estricto y los 247,6 tok/s en carga JSON lo hacen adecuado para extracción de datos y salidas estructuradas en backends.
- Despliegue local en estación de trabajo: con una RTX 5090 de 32 GB y 128 GB de RAM se obtienen 44-67 tok/s en solitario mediante particionado de expertos, suficiente para asistentes personales o prototipos sin infraestructura de servidor.
- Procesamiento multimodal: aunque las configuraciones verificadas desactivan la visión, el modelo base es image-text-to-text y puede emplearse para descripción de imágenes y preguntas visuales si se habilita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son mediciones de throughput del motor Vok:

| Plataforma | Carga | Concurrencia | Solo tok/s | Agregado tok/s | Pico tok/s | TTFT p50 |
|---|---|---:|---:|---:|---:|---:|
| RTX PRO 6000 (96 GB) | Código | 1 | 255,2 | 255,2 | 255,2 | 74 ms |
| RTX PRO 6000 (96 GB) | JSON | 1 | 247,6 | 247,6 | 247,6 | 70 ms |
| RTX PRO 6000 (96 GB) | Prosa | 1 | 237,4 | 237,4 | 237,4 | 138 ms |
| RTX PRO 6000 (96 GB) | Chat | 1 | 229,6 | 229,6 | 229,6 | 64 ms |
| RTX PRO 6000 (96 GB) | Parallel | 32 | 39,2 | 1253 | 2608 | 208 ms |
| RTX PRO 6000 (96 GB) | Agents | 32 | 11,1 | 356,0 | 1852 | 434 ms |
| RTX 5090 (32 GB, tiered) | Prosa | 1 | 66,9 | 66,9 | 66,9 | 390 ms |
| RTX 5090 (32 GB, tiered) | Código | 1 | 54,4 | 54,4 | 54,4 | 385 ms |
| RTX 5090 (32 GB, tiered) | Parallel | 16 | 5,2 | 83,5 | 115 | 747 ms |

Prefill en RTX PRO 6000: 6753 tok/s con prompts de 2K y 8317 tok/s con prompts de 16K. Prefill en RTX 5090 (tiered): 804 tok/s en prompts de 2,7K y 792 tok/s en prompts de 22,4K. Todas las ejecuciones superaron las tres puertas de corrección dinámica (aritmética exacta, esquema JSON estricto y needle-in-a-haystack de 15K tokens).

## Requisitos de hardware

- VRAM: 96 GB para ejecución 100 % residente en VRAM (RTX PRO 6000). Con 32 GB (RTX 5090) el modelo funciona mediante particionado automático de expertos entre VRAM y RAM del host fijada.
- RAM del sistema: mínimo 96 GB, recomendado 128 GB (la RTX 5090 verificada usó 108 GB de RAM).
- Almacenamiento: 103,3 GB de descarga.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB, verificada) y NVIDIA GeForce RTX 5090 (32 GB, verificada en modo tiered). No hay datos para A100, H100 ni otras GPU.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB con 128 GB de RAM del sistema, a costa de menor throughput (44-67 tok/s en solitario frente a 230-255 tok/s en RTX PRO 6000).
- Opciones de despliegue: exclusivamente `vok serve` (Linux x86-64, macOS y Windows x64). No es compatible con vLLM, Transformers ni llama.cpp.
- Latencia y throughput: TTFT de 64-138 ms en solitario en RTX PRO 6000 y de 385-531 ms en RTX 5090; pico de 2608 tok/s en 32× Parallel en RTX PRO 6000.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La comparativa se limita a los dos checkpoints de los que deriva:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-gizstack (Vok FP4) | 125B totales / 6B activos | 65 536 | NVIDIA Open Model License + Qwen Community License 1.0 | Hugging Face, solo con `vok serve` |
| nvidia/Qwen3.8-Flash-Next-NVFP4 | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (formato NVFP4) |
| Qwen/Qwen3.8-Flash-Next | No disponible | No disponible | Qwen Community License 1.0 | Hugging Face |

No se dispone de información sobre alternativas de otros fabricantes con las que comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Formato propietario: el checkpoint no es un NVFP4, FP8 ni GGUF estándar; vLLM, Transformers y llama.cpp no pueden cargarlo, lo que limita la portabilidad y obliga a usar el motor Vok.
- Requisitos de memoria elevados: 96 GB de VRAM o, en su defecto, 32 GB de VRAM más al menos 96 GB de RAM del sistema (128 GB recomendados).
- Licencia: el uso está sujeto a la NVIDIA Open Model License y a la Qwen Community License 1.0, con restricciones que deben revisarse antes de un despliegue comercial.
- Visión desactivada en las configuraciones verificadas: los benchmarks publicados usan `--no-vision`, por lo que el rendimiento multimodal no está verificado.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad factual ni de sesgos; como todo modelo generativo, puede producir contenido incorrecto.
- Cobertura de idiomas: no se menciona el español entre los idiomas soportados (inglés, chino, coreano, japonés y multilingüe), por lo que el rendimiento en castellano no está garantizado.
- Datos de entrenamiento no disponibles: se desconoce el número de tokens, la composición del dataset y si hubo RLHF o DPO.
- Reputación del repositorio: 68 descargas y 0 likes en el momento de la consulta; es un empaquetado de terceros (gizai) sobre checkpoints de NVIDIA y Qwen, no una publicación oficial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gizai/Qwen3.8-Flash-Next-gizstack
- Modelo base NVFP4: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Documentación del formato Vok: https://vok.sh/docs/platform/llm-formats#the-vok-weights-format
- Repositorio de Vok: https://github.com/vok-sh/vok
- Benchmarks VokBench: https://bench.vok.sh/models/qwen3.8-flash-next
- Instalador de Vok: https://vok.sh/install
