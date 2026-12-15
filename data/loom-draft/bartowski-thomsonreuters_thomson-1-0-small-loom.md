# loom-draft/bartowski-thomsonreuters_Thomson-1.0-Small-loom

## Resumen

Thomson-1.0-Small es un modelo multimodal de tipo image-text-to-text desarrollado originalmente por Thomson Reuters y redistribuido en formato GGUF cuantizado (Q4_K_M) por el usuario bartowski. Esta ficha concreta, publicada por loom-draft, no contiene los pesos originales en formato estándar, sino un paquete Loom (`.loom` y `model.json`) generado automáticamente con la herramienta loom-port a partir del checkpoint GGUF de bartowski, orientado a su ejecución en GPUs AMD Strix Halo mediante el runtime hrx-loom.

El modelo resuelve tareas de comprensión y generación de texto con entrada de imagen (pipeline image-text-to-text), con una ventana de contexto de 40.960 tokens por petición y un límite de salida de 4.096 tokens según el preset incluido. Su relevancia actual es acotada: se trata de un paquete draft (runtime en desarrollo) con 1 descarga y 0 likes, cuya utilidad principal es servir como banco de pruebas para el ecosistema Loom en hardware AMD, no como un modelo listo para producción.

La información disponible es escasa: el repositorio ocupa 0,0 GB, no se declaran idiomas y la model card no documenta arquitectura, número de parámetros ni datos de entrenamiento del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo image-text-to-text; arquitectura interna no documentada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom es un preset derivado de ese checkpoint |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Loom (`.loom` + `model.json`), generado desde GGUF Q4_K_M |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-compatible `/v1/chat/completions` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo original Thomson-1.0-Small: la model card del paquete Loom no detalla si emplea un transformer denso, un esquema MoE o una combinacion multimodal con encoder de vision, ni el numero de capas, dimensiones o cabezas de atencion. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o instruction tuning.

Lo unico verificable es el proceso de empaquetado: el paquete se genero con loom-port (commit `40c6eb6cf9`) contra ROCm/hrx-system (`4804a0259e`), sin intervencion de un LLM en el bucle, a partir del GGUF `thomsonreuters_Thomson-1.0-Small-Q4_K_M.gguf` de bartowski. El runtime Loom emplea un pool de memoria fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`), ajustes que afectan al rendimiento medido. No se indica decodificacion especulativa (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto).

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Entrada de imagen en el modelo original (pipeline image-text-to-text), aunque la model card indica explicitamente que Loom no soporta entrada de imagen en este paquete.
- Ventana de contexto de 40.960 tokens por peticion, con salida limitada a 4.096 tokens.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / thinking mode: estado "no determinado".
- Razonamiento multi-paso y uso como agente: no documentado.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada/salida de audio: no aplicable.

## Casos de uso

- Evaluacion de rendimiento del runtime Loom en AMD Strix Halo: el paquete incluye benchmarks comparativos frente a llama.cpp ROCm, por lo que sirve para validar el estado del backend hrx-loom en hardware AMD antes de desplegar modelos mayores.
- Pruebas de integracion con la API OpenAI-compatible: permite verificar clientes, SDK y pipelines existentes contra un endpoint local `/v1/chat/completions` con un modelo pequeno cuantizado en Q4_K_M.
- Prototipado de asistentes conversacionales de contexto largo: con 40.960 tokens de ventana se pueden probar flujos de resumen de documentos extensos o conversaciones multi-turno largas en un entorno de desarrollo local.
- Banco de pruebas para el ecosistema Lemonade: el paquete se distribuye mediante `lemonade pull`, de modo que sirve para validar la integracion de Lemonade con paquetes Loom draft.
- Experimentacion con cuantizacion Q4_K_M en GPUs integradas: util para medir el impacto de la cuantizacion en calidad y velocidad en un dispositivo de consumo como Strix Halo a 85 W.
- Generacion de texto de proposito general en entornos sin GPU NVIDIA: al ejecutarse sobre ROCm/AMD, cubre escenarios donde no hay acceso a CUDA y se necesita un endpoint local de chat.
- Reproduccion de benchmarks: la model card incluye metodologia detallada (medianas de 3 sesiones, argumentos de llama.cpp, commits exactos), lo que permite reproducir las mediciones de decode y prefill.

## Benchmarks y rendimiento

Los unicos datos publicados son de rendimiento del runtime (no de calidad del modelo), medidos el 2026-12-15 en runners AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1408` con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 49,6 | -23 % |
| Decode tok/s, contexto 2k | 48,3 | -25 % |
| Decode tok/s, contexto 32k | 38,4 | -28 % |
| Prefill tok/s, documento 1k | 1265,5 | +5 % |
| Prefill tok/s, documento 2k | 1485,7 | +15 % |
| Prefill tok/s, documento 8k | 1511,6 | +14 % |
| Prefill tok/s, documento 16k | 1316,6 | +8 % |
| Prefill tok/s, documento 32k | 1080,4 | +0 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint de origen es Q4_K_M, por lo que el peso en memoria es reducido, pero no se declara el numero de parametros para calcularlo.
- GPU objetivo: AMD Strix Halo (runners AMD DevLab Dispatch, limite de potencia de 85 W); el runtime es ROCm/hrx-system, no CUDA.
- Compatibilidad con GPU de consumo: si, sobre APUs AMD Strix Halo; no se documenta soporte en RTX 4090, A100 ni H100.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `40c6eb6cf9` de loom-port) y Lemonade (`lemonade pull`). No se menciona vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: decode de 38,4 a 49,6 tok/s segun contexto; prefill de 1080,4 a 1511,6 tok/s segun tamano del documento; concurrencia limitada a 1 peticion.
- Nota de despliegue: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; es necesario compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thomson-1.0-Small (paquete Loom) | no disponible | 40.960 tokens | decode 38,4-49,6 tok/s; prefill 1080-1512 tok/s en Strix Halo | MIT | Paquete Loom draft; GGUF Q4_K_M en bartowski |
| Thomson-1.0-Small GGUF (bartowski) | no disponible | no disponible en esta ficha | Referencia de comparacion en los benchmarks (llama.cpp ROCm) | MIT (heredada) | GGUF Q4_K_M en Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con modelos alternativos de la misma categoria (image-text-to-text de tamano pequeno) en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Paquete draft: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo; requiere compilar `loom-serve` desde un commit concreto de loom-port.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia", por lo que no hay garantia de que las salidas coincidan con la referencia de llama.cpp.
- Entrada de imagen no soportada por Loom, aunque el modelo original si la admite: se pierde la capacidad multimodal principal.
- Concurrencia limitada a 1 peticion concurrente y salida maxima de 4.096 tokens, lo que restringe escenarios de produccion con carga paralela.
- Tool calling, razonamiento y muestreo figuran como "no determinado": no se puede asumir su funcionamiento.
- Rendimiento inferior a llama.cpp en decode (-23 % a -28 %), aunque superior en prefill (+0 % a +15 %).
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue.
- Sesgos y riesgo de alucinacion: no documentados en la informacion disponible; al ser un modelo de lenguaje, el riesgo de alucinacion existe y debe mitigarse en produccion.
- Licencia MIT: permite uso comercial, pero el modelo base y el GGUF de origen deben verificarse por separado.
- Repositorio de 0,0 GB y 1 descarga: no hay evidencia de uso comunitario ni mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/bartowski-thomsonreuters_Thomson-1.0-Small-loom
- Modelo base GGUF: https://huggingface.co/bartowski/thomsonreuters_Thomson-1.0-Small-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmarks (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/49490720094
