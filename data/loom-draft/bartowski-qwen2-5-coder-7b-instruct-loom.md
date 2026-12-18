# loom-draft/bartowski-Qwen2.5-Coder-7B-Instruct-loom

## Resumen

`loom-draft/bartowski-Qwen2.5-Coder-7B-Instruct-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF sin modificar `bartowski/Qwen2.5-Coder-7B-Instruct-GGUF` en cuantizacion Q4_K_M. No es un modelo nuevo ni un fine-tune: es una reempaquetadura del Qwen2.5-Coder-7B-Instruct de Alibaba para ejecutarse sobre el runtime Loom de ROCm/hrx-system en GPUs AMD, en concreto Strix Halo.

El paquete lo publica el usuario `loom-draft` mediante la herramienta `loom-port` (generador automatico, sin LLM en el bucle) y esta pensado para validar el rendimiento del runtime Loom frente a llama.cpp ROCm sobre el mismo GGUF y el mismo hardware. Su relevancia es acotada: interesa a quien experimente con inferencia en GPUs AMD Strix Halo, no a quien busque un modelo distinto.

Se distribuye bajo licencia MIT, con 77 descargas y 0 likes en el momento de la consulta. El autor advierte explicitamente de que se trata de un runtime en borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servir estos programas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B-Instruct); el paquete Loom no cambia la arquitectura del GGUF base |
| Parametros totales | 7B (segun el checkpoint base Qwen2.5-Coder-7B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens por peticion (limite configurado en el preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible en la model card; el modelo base Qwen2.5-Coder esta orientado a codigo y texto en ingles y chino, pero el paquete no declara lista de idiomas |
| Licencia | MIT |
| Formato de pesos | Loom (`.loom` + `model.json`), generado desde GGUF Q4_K_M |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (amdgpu, ROCm/hrx-system) |
| Herramienta de generacion | loom-port commit `c78994a957`, contra ROCm/hrx-system `4804a0259e` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros desarrollado por Alibaba, especializado en generacion de codigo y con capacidad de instrucciones. El paquete Loom no introduce cambios en los pesos: toma el GGUF `Qwen2.5-Coder-7B-Instruct-Q4_K_M.gguf` de bartowski y lo traduce a programas `.loom` y una tarjeta `model.json` mediante `loom-port`, un generador que produce kernels y configuracion de ejecucion para el runtime Loom.

No hay informacion en la model card sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO: esos datos pertenecen al modelo base Qwen2.5-Coder y no se reproducen aqui. La innovacion tecnica del paquete es de runtime, no de modelo: kernels generados para amdgpu, espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`). El autor indica que no hay cabecera MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto y codigo en el modelo base Qwen2.5-Coder-7B-Instruct.
- Razonamiento y matematicas segun las capacidades del modelo base (no verificadas en esta ficha).
- Tool calling: la model card lo marca como "not determined"; no hay evidencia de que el runtime Loom lo soporte.
- Modo de razonamiento / thinking: no aplica en este paquete.
- Entrada de imagen: no aplica.
- Entrada o salida de audio: no aplica.
- Decodificacion especulativa: no aplica (sin MTP head ni drafter).
- Multilingue: no declarado en la model card del paquete.
- API compatible con OpenAI en `/v1/chat/completions`.
- Contexto de 32.768 tokens por peticion y hasta 4.096 tokens de salida.
- Una sola peticion concurrente.

## Casos de uso

- Evaluacion comparativa de runtimes en AMD: el paquete sirve para medir Loom frente a llama.cpp ROCm con el mismo GGUF y el mismo runner, tal como hace el autor en la tabla de rendimiento. Es su proposito principal.
- Asistencia de codigo en local sobre Strix Halo: un equipo con APU AMD Strix Halo puede servir el modelo via `loom-serve` para autocompletado y chat de codigo con 32k de contexto, sin GPU NVIDIA.
- Pruebas de integracion con Lemonade: el flujo `lemonade pull` esta documentado, aunque el autor advierte de que las versiones publicadas de Lemonade todavia no pueden servir estos programas; sirve para validar versiones futuras.
- Validacion de kernels generados: desarrolladores de runtime pueden usar el paquete como caso de prueba para los tests `kernel_tests`, `golden`, `compare` y `kl` descritos en la model card.
- Prototipado de APIs OpenAI-compatible en local: el endpoint `/v1/chat/completions` permite conectar clientes existentes sin cambios de codigo.
- Investigacion de rendimiento de prefill en documentos largos: con 1.736 tok/s de prefill a 1k y 1.088 tok/s a 32k, es adecuado para experimentos de procesamiento de prompts largos en hardware AMD.
- Analisis de codigo en repositorios medianos: el contexto de 32k permite pasar ficheros o modulos completos al modelo en una sola peticion.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento del runtime (no de calidad del modelo) en AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1410` con el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 47,8 | +2 % |
| Decode tok/s, contexto 2k | 45,7 | +4 % |
| Decode tok/s, contexto 32k | 28,2 | +29 % |
| Prefill tok/s, documento 1k | 1.736,4 | +24 % |
| Prefill tok/s, documento 2k | 1.741,8 | +25 % |
| Prefill tok/s, documento 8k | 1.543,3 | +21 % |
| Prefill tok/s, documento 16k | 1.364,8 | +20 % |
| Prefill tok/s, documento 32k | 1.087,7 | +18 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

Metodologia declarada: mediana de 3 sesiones (4 muestras para decode_2k, una muestra para el resto), mismo runner y mismos prompts, sin barrido de tuning en ninguno de los dos motores, llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. El margen se calcula como (Loom / max(ROCm, Vulkan) - 1) × 100 %. Medicion del 2026-12-17 en el runner X2-LA03-S01-D04. El roofline no se calculo.

No hay benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible. Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) aparecen como "no evidence" en la parte visible de la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con Q4_K_M de un modelo de 7B se situa tipicamente en torno a 4-5 GB de pesos mas cache KV para 32k de contexto, pero el paquete no publica cifra.
- GPU objetivo: AMD Strix Halo (amdgpu, ROCm/hrx-system). No se mencionan NVIDIA ni otras GPU.
- GPU consumer: el paquete esta orientado a APU Strix Halo; no hay datos de ejecucion en RTX 4090 u otras consumer NVIDIA.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`) o Lemonade (`lemonade pull`), con la salvedad de que las versiones publicadas de Lemonade y hrx-loom 0.3.0 no sirven estos programas y hay que compilar `loom-serve` desde el commit `c78994a957` de loom-port con Bazel.
- Latencia y throughput: 47,8 tok/s de decode en prompt corto, 28,2 tok/s a 32k de contexto, y entre 1.088 y 1.742 tok/s de prefill segun longitud, medidos en Strix Halo a 85 W.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no documentadas para este paquete; el GGUF base si es compatible con llama.cpp y Ollama, pero el paquete `.loom` no.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/bartowski-Qwen2.5-Coder-7B-Instruct-loom | 7B | 32.768 | 47,8 tok/s decode (Strix Halo, Q4_K_M) | MIT | Paquete Loom, runtime en borrador |
| bartowski/Qwen2.5-Coder-7B-Instruct-GGUF | 7B | 32.768 (segun modelo base) | Depende del runtime; referencia llama.cpp en la tabla del autor | MIT (heredada) | GGUF ampliamente soportado |
| Qwen2.5-Coder-7B-Instruct (original) | 7B | 32.768 | No medido aqui | MIT | Pesos safetensors en Hugging Face |

La comparativa relevante es de runtime, no de modelo: el paquete Loom y el GGUF de bartowski contienen los mismos pesos. Frente a llama.cpp ROCm, Loom reporta entre +2 % y +29 % segun la metrica, con la salvedad de que es un runtime en borrador y con pruebas de correccion sin evidencia publicada.

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde un commit concreto de loom-port.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la parte visible de la model card.
- Tool calling no determinado; no asumir soporte en produccion.
- Concurrencia limitada a 1 peticion; no apto para cargas con multiples usuarios simultaneos.
- Salida maxima de 4.096 tokens por peticion.
- Solo cuantizacion Q4_K_M incluida; no hay variantes de mayor o menor precision en el paquete.
- Hardware restringido a AMD Strix Halo con ROCm/hrx-system; no hay soporte documentado para NVIDIA.
- Sin decodificacion especulativa (no hay MTP head ni drafter).
- Sesgos y riesgo de alucinacion: no documentados en la model card; son los inherentes al modelo base Qwen2.5-Coder-7B-Instruct.
- Licencia MIT: permite uso comercial, pero el aviso de runtime en borrador y la falta de pruebas de correccion desaconsejan produccion sin validacion propia.
- El nombre "Loom" coincide con la herramienta de grabacion de pantalla de Atlassian; los resultados de busqueda web sobre "Loom" no son relevantes para este paquete.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen2.5-Coder-7B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Qwen2.5-Coder-7B-Instruct-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50007880178
