# loom-draft/bartowski-Llama-3.2-1B-Instruct-loom

## Resumen

`loom-draft/bartowski-Llama-3.2-1B-Instruct-loom` es un paquete de ejecución para la plataforma Loom de AMD, no un modelo entrenado desde cero. Empaqueta el checkpoint GGUF `Llama-3.2-1B-Instruct-Q4_K_M.gguf` de bartowski (derivado del Llama-3.2-1B-Instruct de Meta) en forma de programas `.loom` y una tarjeta `model.json`, generados automáticamente con la herramienta `loom-port` sin intervención de un LLM en el bucle.

El interés del repositorio es de infraestructura: demuestra que un GGUF sin modificar puede servirse mediante el runtime `hrx-loom` sobre GPUs AMD (en concreto los runners Strix Halo de AMD DevLab), con una API compatible con OpenAI en `/v1/chat/completions`. La model card publica comparativas de rendimiento frente a llama.cpp ROCm en decodificación y prefill, con ventajas de entre el 9 % y el 36 % en prefill y una pérdida del 28 % en decodificación con contexto de 32k.

Se trata de una publicación en estado de borrador (el propio autor la etiqueta como "Draft runtime"): requiere compilar `loom-serve` desde un commit concreto de `loom-port` porque las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servir estos programas. El repositorio tiene un tamaño de 0,0 GB, 30 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, según el modelo base; no se detalla en la model card) |
| Parametros totales | 1B (heredado del modelo base Llama-3.2-1B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por petición según la tabla de features del paquete; el modelo base Llama 3.2 1B soporta 128k |
| Tipos de cuantizacion | Q4_K_M (GGUF empaquetado); el paquete no ofrece otras cuantizaciones |
| Idiomas soportados | No disponible en la model card (el modelo base Llama 3.2 es oficialmente multilingüe: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés) |
| Licencia | MIT (según metadatos del repo; el modelo base Llama 3.2 usa Llama 3.2 Community License) |
| Formato de pesos | Programas `.loom` generados a partir de GGUF Q4_K_M; se sirve con `loom-serve` / Lemonade |

Otros datos del paquete:

| Parametro | Valor |
|---|---|
| Concurrencia | 1 petición concurrente |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |
| API | `/v1/chat/completions` estilo OpenAI |
| Tool calling | No determinado |
| Sampling | No determinado |
| Decodificación especulativa | No aplicable (sin cabeza MTP en el GGUF ni drafter publicado) |
| Entrada de imagen / audio | No aplicable |

## Arquitectura y entrenamiento

El modelo subyacente es Llama-3.2-1B-Instruct de Meta, un transformer decoder-only denso de 1.000 millones de parámetros, afinado para instrucciones. El paquete Loom no reentrena ni modifica los pesos: toma el GGUF `Llama-3.2-1B-Instruct-Q4_K_M.gguf` de bartowski y lo traduce a programas `.loom` mediante `loom-port` (commit `85a695125d`), construido contra `ROCm/hrx-system` (`cffb8e5e85`) con backports del runtime.

La innovación técnica relevante no está en el modelo sino en el runtime: `loom-serve` expone una API compatible con OpenAI, soporta espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`) que reserva la memoria por adelantado en lugar de crecer de forma elástica. La model card no documenta detalles de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) porque el paquete no entrena nada; esa información correspondería a la documentación del modelo base de Meta.

## Capacidades

- Generación de texto conversacional en formato chat (rol user/assistant), servida vía `/v1/chat/completions`.
- Razonamiento básico y respuesta a instrucciones, heredados del ajuste instruct de Llama 3.2 1B.
- Generación de código y matemáticas elementales, limitada por el tamaño de 1B parámetros.
- Capacidades multilingües según el modelo base (inglés, alemán, francés, italiano, portugués, hindi, español, tailandés); la model card del paquete no las declara explícitamente.
- Tool calling / function calling: no determinado en la model card.
- Agentes y razonamiento multi-paso: no documentado; la concurrencia está limitada a 1 petición.
- Modo thinking: no aplicable (no hay etiquetas think en el modelo).
- Visión, audio y decodificación especulativa: no aplicables.
- Contexto de hasta 40.960 tokens por petición según el preset del paquete.

## Casos de uso

- Evaluación de rendimiento de runtimes AMD: el paquete sirve como banco de pruebas reproducible para comparar `hrx-loom` frente a llama.cpp ROCm sobre Strix Halo, con la misma cuantización Q4_K_M y los mismos prompts; útil para equipos que validan el stack ROCm antes de migrar cargas de inferencia.
- Asistente conversacional ligero en local: con 1B parámetros en Q4_K_M y API OpenAI, encaja en prototipos de chat de baja latencia sobre hardware AMD de escritorio o portátil, sin depender de la nube.
- Procesamiento de documentos largos en prefill: los 9.809 tok/s de prefill a 2k y 3.827 tok/s a 32k lo hacen adecuado para tareas de resumen o extracción sobre documentos extensos donde el cuello de botella es el procesamiento del prompt.
- Integración en pipelines de desarrollo con Lemonade: el comando `lemonade pull` permite incorporar el modelo a flujos existentes de Lemonade para pruebas de integración de la API compatible con OpenAI.
- Desarrollo y depuración de kernels Loom: los programas `.loom` generados sirven de referencia para validar `loom-port` y el runtime `hrx-loom` en nuevas revisiones, aunque las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia en la model card.
- Clasificación y etiquetado de texto a pequeña escala: tareas de extracción de entidades o categorización con contexto corto, donde el coste de un modelo de 1B cuantizado a Q4_K_M es mínimo.
- Base para fine-tuning posterior: al estar bajo licencia MIT según los metadatos, puede usarse como punto de partida en experimentos de ajuste, siempre que se respeten los términos del modelo base Llama 3.2.

## Benchmarks y rendimiento

La model card publica una comparativa del runtime Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` sobre runners AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF y los mismos prompts. Valores medianos de 6 sesiones:

| Métrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 206,4 | +1 % |
| Decode tok/s, contexto 2k | 190,3 | +0 % |
| Decode tok/s, contexto 32k | 75,8 | -28 % |
| Prefill tok/s, documento 1k | 9.545,6 | +23 % |
| Prefill tok/s, documento 2k | 9.809,3 | +36 % |
| Prefill tok/s, documento 8k | 7.903,6 | +29 % |
| Prefill tok/s, documento 16k | 5.597,9 | +18 % |
| Prefill tok/s, documento 32k | 3.827,8 | +9 % |
| 4 streams, decode agregado | No medido | No medido |
| Decodificación especulativa | No aplicable | No aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la información disponible. Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) aparecen como "no evidence" en la model card.

## Requisitos de hardware

- VRAM estimada: el checkpoint Q4_K_M de un modelo de 1B ocupa aproximadamente entre 0,7 y 1 GB de pesos; con contexto de 32k y caché KV el consumo real es mayor, pero la model card no publica cifras exactas de VRAM.
- GPU objetivo: AMD Strix Halo (runners DevLab Dispatch X2-LA05-S01-D06). El runtime `hrx-loom` se invoca con `--device=amdgpu://`.
- Cabe en GPU de consumo: sí, por tamaño; sin embargo, la compatibilidad del runtime `hrx-loom` está orientada a GPUs AMD con ROCm, no a NVIDIA.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de `loom-port` con Bazel) o Lemonade mediante `lemonade pull loom-draft/bartowski-Llama-3.2-1B-Instruct-loom`. La model card advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavía.
- Latencia y throughput: decode de 206,4 tok/s con prompt corto y 75,8 tok/s a 32k de contexto; prefill de 9.809,3 tok/s a 2k y 3.827,8 tok/s a 32k, medidos a 85 W con espera activa (`completion_spin_ns=4294967295`) y pool de memoria fijo.
- Concurrencia: 1 petición simultánea; no hay medición de 4 streams en esta publicación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/bartowski-Llama-3.2-1B-Instruct-loom | 1B (Q4_K_M) | 40.960 tokens por petición | hrx-loom (AMD) | MIT (metadatos) | Borrador, requiere compilar loom-serve |
| bartowski/Llama-3.2-1B-Instruct-GGUF | 1B | Según runtime (hasta 128k en el base) | llama.cpp, Ollama, LM Studio | Llama 3.2 Community License | Público, estable |
| meta-llama/Llama-3.2-1B-Instruct | 1B | 128k | Transformers, vLLM, TGI | Llama 3.2 Community License | Público, oficial |
| Llama-3.2-3B-Instruct (GGUF) | 3B | 128k | llama.cpp, vLLM | Llama 3.2 Community License | Público |

La diferencia clave frente a las alternativas no es de calidad del modelo (es el mismo GGUF) sino de runtime: el paquete Loom solo aporta valor en entornos AMD con `hrx-loom`, donde ofrece hasta un 36 % más de prefill que llama.cpp ROCm a cambio de un 28 % menos de decode en contexto largo.

## Limitaciones y advertencias

- Estado de borrador: la model card indica explícitamente que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Sin evidencia de corrección: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no hay garantía publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Tamaño de 1B parámetros: alta propensión a alucinaciones en tareas de conocimiento factual, matemáticas complejas y razonamiento multi-paso.
- Contexto efectivo limitado a 40.960 tokens en el preset, frente a los 128k del modelo base, y degradación notable de decode a 32k (-28 % frente a llama.cpp).
- Concurrencia de 1 petición: no apto para servir múltiples usuarios simultáneos sin escalado horizontal.
- Tool calling y sampling no determinados en la model card: no se debe asumir soporte de function calling en producción.
- Licencia: los metadatos declaran MIT, pero el modelo base Llama 3.2 está sujeto a la Llama 3.2 Community License, con restricciones de uso comercial y de atribución que conviene verificar antes de desplegar.
- Idiomas no declarados en la model card del paquete; las capacidades multilingües dependen del modelo base.
- Hardware: el runtime está orientado a AMD ROCm (`amdgpu://`); no hay soporte documentado para NVIDIA ni CPU.
- Repositorio de 0,0 GB: el tamaño declarado no refleja los pesos reales, lo que puede indicar que los artefactos se descargan por otra vía o que la publicación está incompleta.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/bartowski-Llama-3.2-1B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Llama-3.2-1B-Instruct-GGUF
- Repositorio hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de DevLab Dispatch con los benchmarks: https://github.com/loom-fun/loom-port/actions/runs/50522980522
