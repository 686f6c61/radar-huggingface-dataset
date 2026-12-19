# loom-draft/InternScience-Sage-A1.5-Q4_K_M-loom

## Resumen

InternScience-Sage-A1.5-Q4_K_M-loom es un paquete de despliegue para AMD Loom (formato `.loom`, compuesto por programas y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar InternScience/Sage-A1.5-Q4_K_M-GGUF. Lo publica el usuario loom-draft y se distribuye bajo licencia MIT. No es un modelo nuevo: es una reempaquetado del GGUF original cuantizado en Q4_K_M para ejecutarse sobre la pila de runtime Loom (ROCm/hrx-system), orientada a aceleradores AMD como Strix Halo.

El paquete resuelve un problema de infraestructura: permitir servir Sage-A1.5 en GPUs AMD mediante un runtime propio con API compatible con OpenAI (`/v1/chat/completions`), sin depender de llama.cpp. Su relevancia es acotada y experimental: la model card lo etiqueta explicitamente como "draft runtime", requiere compilar `loom-serve` desde un commit concreto de loom-port y no puede servirse con las versiones publicadas de hrx-loom 0.3.0 ni con Lemonade.

El pipeline declarado en el Hub es image-text-to-text y el modelo base es multimodal, pero el runtime Loom no soporta entrada de imagen, por lo que en la practica la capacidad utilizable aqui es solo texto. El repo ocupa aproximadamente 0,1 GB, coherente con una cuantizacion Q4_K_M de un modelo pequeno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del GGUF base InternScience/Sage-A1.5) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen empaquetado como programas `.loom` + `model.json` |
| Tamano del repo | ~0,1 GB |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

No hay informacion sobre la arquitectura interna del modelo Sage-A1.5 en la documentacion proporcionada: no se detalla si es un transformer denso, MoE o hibrido, ni el numero de parametros, capas o dimensiones. Tampoco se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF, DPO u otras fases de alineamiento.

Lo que si se describe es la capa de despliegue: el paquete se genera con `loom-port` (commit `c78994a957`), compilado contra ROCm/hrx-system (`4804a0259e`), a partir del GGUF sin modificar. Los programas Loom son kernels generados para el acelerador AMD objetivo (Strix Halo) y se sirven con `loom-serve`. El preset usa `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consumiendo CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed`, que reserva el pool de memoria por adelantado en lugar de crecer de forma elastica. No hay decodificacion especulativa: el GGUF no incluye cabeza MTP y no existe drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto en espanol e ingles (idiomas exactos no disponibles) a traves de la API compatible con OpenAI.
- Contexto de hasta 40.960 tokens por peticion, con salida limitada a 4.096 tokens por defecto.
- Tool calling: estado "not determined" en la model card; no se ha verificado.
- Razonamiento / thinking mode: estado "not determined"; las etiquetas think no se han confirmado en este runtime.
- Sampling: estado "not determined".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream es multimodal.
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable (sin drafter ni cabeza MTP).
- Concurrencia: una sola peticion simultanea.

## Casos de uso

- Inferencia local en GPUs AMD Strix Halo: el paquete esta pensado para ejecutarse en equipos con memoria unificada AMD usando `loom-serve` o Lemonade, ofreciendo un endpoint compatible con OpenAI para integrarse en clientes existentes.
- Evaluacion de la pila Loom frente a llama.cpp: la model card incluye un benchmark reproducible contra llama.cpp ROCm (`llamacpp-rocm/b1411`) en runners DevLab, util para equipos que quieran medir el rendimiento de Loom en su propio hardware.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto, el modelo puede resumir o responder preguntas sobre documentos extensos siempre que se acepte la concurrencia de una sola peticion.
- Prototipado de asistentes conversacionales en entornos AMD: al exponer `/v1/chat/completions`, se puede conectar a frameworks que hablen el protocolo OpenAI sin adaptadores adicionales.
- Pruebas de portabilidad de modelos GGUF a Loom: sirve como referencia para validar el flujo `loom-port` -> `loom-fetch` -> `loom-serve` con un modelo pequeno antes de portar otros checkpoints.
- Experimentacion academica con modelos multimodales en modo solo texto: aunque el upstream soporta imagen, este paquete permite estudiar el comportamiento textual de Sage-A1.5 en un runtime alternativo.

## Benchmarks y rendimiento

La model card publica mediciones de rendimiento del runtime Loom frente a llama.cpp ROCm en runners AMD DevLab Dispatch Strix Halo a 85 W de limite de potencia. No son benchmarks de calidad del modelo (no hay MMLU, HumanEval ni GSM8K), sino de throughput.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 71,7 | +0 % |
| Decode tok/s, contexto 2k | 69,2 | -1 % |
| Decode tok/s, contexto 32k | 50,8 | -12 % |
| Prefill tok/s, documento 1k | 1.396,1 | +6 % |
| Prefill tok/s, documento 2k | 1.664,4 | +20 % |
| Prefill tok/s, documento 8k | 1.700,2 | +18 % |
| Prefill tok/s, documento 16k | 1.454,3 | +10 % |
| Prefill tok/s, documento 32k | 1.174,8 | +2 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Metodologia resumida: comparacion contra llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF, mismo runner y mismos prompts; Loom servido con espera activa; medianas de 3 sesiones; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Medido el 2026-12-17 en AMD Strix Halo (runner X2-LA03-S03-D02), Linux, hrx-loom desde loom-port `c78994a957`. Los margenes dentro de +-3 % se consideran empate.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repo ocupa ~0,1 GB en cuantizacion Q4_K_M, por lo que el peso del modelo es pequeno, pero el pool de memoria se reserva de forma fija (`--pool_backing=fixed`) y debe dimensionarse segun el preset.
- GPU objetivo: AMD Strix Halo (memoria unificada), unico dispositivo con mediciones publicadas.
- GPU consumer: no hay datos para NVIDIA ni para GPUs AMD discretas; el runtime Loom esta orientado a ROCm y al backend `amdgpu://`.
- Despliegue: `loom-serve` (compilado desde el commit de loom-port indicado) o Lemonade (`lemonade pull loom-draft/InternScience-Sage-A1.5-Q4_K_M-loom`), con la advertencia de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia.
- Instalacion: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch huggingface:loom-draft/InternScience-Sage-A1.5-Q4_K_M-loom:chat --output=Sage-A1.5`, y arranque con `loom-serve --model=Sage-A1.5 '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`.
- Throughput medido: 71,7 tok/s de decode en prompt corto y hasta 1.700,2 tok/s de prefill en documentos de 8k en Strix Halo a 85 W.
- Latencia: no disponible.
- Concurrencia: una sola peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InternScience-Sage-A1.5-Q4_K_M-loom | no disponible | 40.960 | 71,7 tok/s decode (Strix Halo); sin benchmarks de calidad | MIT | Hub (paquete Loom) |
| InternScience/Sage-A1.5-Q4_K_M-GGUF | no disponible | no disponible | no disponible | no disponible | Hub (GGUF) |
| llama.cpp ROCm `b1411` sirviendo el mismo GGUF | no disponible | 65.536 (configurado) | referencia del benchmark; hasta +12 % en decode a 32k | no aplica (runtime) | GitHub |

No se dispone de datos suficientes para comparar con modelos de la misma categoria por parametros o tarea, ya que no se documentan el tamano ni los resultados de calidad de Sage-A1.5.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de un commit concreto de loom-port y no funcionan con las versiones publicadas de hrx-loom 0.3.0 ni con Lemonade; hay que compilar `loom-serve` manualmente desde ese commit.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" en la model card; no hay verificacion publicada de que la salida coincida con la referencia de llama.cpp.
- Entrada de imagen no soportada por Loom, pese a que el modelo upstream es multimodal y el pipeline del Hub es image-text-to-text.
- Concurrencia limitada a una peticion; no apto para cargas con multiples usuarios simultaneos sin escalado externo.
- Tool calling, razonamiento y sampling sin determinar; no se recomienda asumir su funcionamiento en produccion.
- Sin datos de sesgos, alucinacion, idiomas soportados ni composicion de entrenamiento del modelo base.
- Licencia MIT del paquete, pero la licencia y condiciones del modelo base GGUF no se detallan en la informacion disponible; conviene verificar la del checkpoint upstream antes de uso comercial.
- Rendimiento medido unicamente en AMD Strix Halo a 85 W; no hay datos para otras GPUs.
- El paquete depende de ROCm y de un backend `amdgpu://`; no es portable a CUDA sin cambios en el runtime.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/InternScience-Sage-A1.5-Q4_K_M-loom
- Modelo base GGUF: https://huggingface.co/InternScience/Sage-A1.5-Q4_K_M-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit concreto de loom-port: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50115826831
