# loom-draft/OpenferenceLabs-Qwen4-35B-A3B-loom

## Resumen

OpenferenceLabs-Qwen4-35B-A3B-loom es un paquete de ejecucion en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `OpenferenceLabs/Qwen4-35B-A3B-GGUF`, en concreto el fichero `Qwen4-35B-A3B-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y no es un modelo entrenado desde cero: es una portabilidad del modelo base Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura A3B) a la pila de ejecucion Loom sobre GPUs AMD.

El paquete lo genera la herramienta `loom-port` (commit `85a695125d`) sin intervencion de un LLM en el bucle, compilada contra `ROCm/hrx-system` (`cffb8e5e85`). Su interes practico es que permite servir el modelo en un APU AMD Strix Halo con un backend propio que, segun las mediciones del autor, supera a llama.cpp ROCm en velocidad de decodificacion (hasta +14 % en contexto de 32k) aunque queda muy por detras en prefill (-85 %).

Es relevante ahora porque demuestra una via alternativa de despliegue de modelos MoE cuantizados en hardware AMD de consumo, con API compatible con OpenAI, pero en estado de borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servir estos programas, y las puertas de correccion del autor no tienen evidencia registrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), inferida de la nomenclatura del modelo base; no detallada en la informacion disponible |
| Parametros totales | 35B (segun el nombre del modelo base) |
| Parametros activos | 3B (segun el nombre del modelo base) |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `model.json` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Modelo base | OpenferenceLabs/Qwen4-35B-A3B-GGUF |
| Generador | loom-port `85a695125d` sobre ROCm/hrx-system `cffb8e5e85` |

## Arquitectura y entrenamiento

El paquete no incluye entrenamiento ni ajuste fino: es una traduccion del grafo computacional del GGUF `Qwen4-35B-A3B-Q4_K_M.gguf` a programas Loom, generada automaticamente por `loom-port`. La arquitectura subyacente corresponde al modelo base Qwen4-35B-A3B, un transformer con mezcla de expertos de 35B parametros totales y 3B activos por token; la model card no aporta detalles sobre numero de capas, dimension de atencion, numero de expertos, tokens de entrenamiento ni si hubo RLHF o DPO.

La innovacion tecnica del paquete es el propio runtime: `loom-serve` expone una API `/v1/chat/completions` de estilo OpenAI sobre el dispositivo `amdgpu://` con dos opciones destacadas, `completion_spin_ns=4294967295` (espera activa de las finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo y es la configuracion usada en las mediciones) y `--pool_backing=fixed` (reserva por adelantado el pool de memoria del preset en lugar de crecimiento elastico). No hay decodificacion especulativa: el GGUF no incluye cabeza MTP y no existe drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con salida maxima de 4.096 tokens.
- Tool calling: estado no determinado en la model card.
- Razonamiento y modo thinking: estado no determinado en la model card.
- Esfuerzo de razonamiento (reasoning effort): estado no determinado.
- Muestreo (sampling): estado no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada y salida de audio: no aplicable.
- Multilingue: no disponible.
- Concurrencia limitada a una peticion simultanea.

## Casos de uso

- Asistente conversacional local en un APU AMD Strix Halo: el paquete esta optimizado para ese hardware y sirve un endpoint compatible con OpenAI, por lo que se puede conectar directamente a clientes que ya hablan el protocolo de chat completions sin adaptadores.
- Procesamiento de documentos largos de hasta 40k tokens: el modelo mantiene velocidad de decodificacion casi constante entre contexto corto (58,1 tok/s) y 32k (56,7 tok/s), lo que lo hace adecuado para resumen y preguntas sobre documentos extensos, siempre que se acepte el coste de prefill (unos 167 tok/s, es decir, del orden de dos minutos para 16k tokens).
- Prototipado de agentes y flujos multi-paso en local: con 3B parametros activos y una ventana de 40k, es viable experimentar con cadenas de razonamiento y llamadas a herramientas en una maquina de escritorio, aunque el soporte de tool calling no esta confirmado.
- Evaluacion comparativa de backends de inferencia: el paquete incluye metodologia reproducible (mismos prompts, mismo runner, mismo GGUF que llama.cpp ROCm) y sirve como banco de pruebas para medir el rendimiento de Loom frente a llama.cpp en GPUs AMD.
- Generacion de codigo asistida en entorno de desarrollo integrado local: la ventana de 40k permite incluir varios ficheros de contexto; la cuantizacion Q4_K_M reduce el espacio de pesos a aproximadamente 18-20 GB, asequible en memoria unificada de Strix Halo.
- Servicio de chat interno de baja concurrencia: al soportar una sola peticion concurrente, encaja en escenarios de un usuario o de una cola secuencial, no en servidores multiusuario.
- Investigacion sobre portabilidad de GGUF a nuevos runtimes: el paquete documenta el proceso completo (generador, commit, build de `loom-serve`) y las puertas de correccion pendientes, util para quien quiera replicar el pipeline con otros checkpoints.

## Benchmarks y rendimiento

Mediciones del autor en runners AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom con llama.cpp ROCm `llamacpp-rocm/b1412` sobre el mismo GGUF:

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 58,1 | +6 % |
| Decode, contexto 2k | 56,9 | +7 % |
| Decode, contexto 32k | 56,7 | +14 % |
| Prefill, documento 1k | 168,6 | -84 % |
| Prefill, documento 2k | 167,6 | -85 % |
| Prefill, documento 8k | 169,0 | -85 % |
| Prefill, documento 16k | 167,8 | -85 % |
| Prefill, documento 32k | 166,8 | -85 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia: mediana de 3 sesiones (4 muestras para decode_2k, una muestra para el resto), sin barrido de ajuste en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; margen calculado como (Loom / max(ROCm, Vulkan) - 1) × 100 %. Medicion del 20 de diciembre de 2026 en el runner X2-LA03-S03-D04. El techo roofline no se calculo. No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con cuantizacion Q4_K_M de un modelo de 35B parametros totales, el peso de los pesos ronda los 18-20 GB, mas la cache KV para 40.960 tokens.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada) es el objetivo declarado y el hardware de las mediciones; no hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en APUs AMD Strix Halo con memoria unificada suficiente; no hay informacion sobre GPUs NVIDIA de consumo.
- Opciones de despliegue: `loom-serve` de `hrx-loom` (requiere build desde el commit `85a695125d` de loom-port hasta que se publique una version que incluya esa revision) o Lemonade con `lemonade pull loom-draft/OpenferenceLabs-Qwen4-35B-A3B-loom` (no funcional con la version publicada actual).
- Latencia y throughput: decode de 56,7-58,1 tok/s y prefill de 166,8-169,0 tok/s segun las mediciones anteriores; con 16k tokens de prompt el prefill supone del orden de 95-100 segundos antes de empezar a generar.
- Concurrencia: una sola peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OpenferenceLabs-Qwen4-35B-A3B-loom | 35B totales / 3B activos | 40.960 tokens | MIT | Paquete Loom en HF (47 descargas) | Backend Loom para AMD; prefill muy lento |
| OpenferenceLabs/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | MIT (segun el paquete derivado) | GGUF en HF | Modelo base; ejecutable con llama.cpp, que rinde entre 84 % y 85 % mejor en prefill |
| Qwen4-35B-A3B (modelo upstream original) | 35B totales / 3B activos | no disponible | no disponible | no disponible en la busqueda | Soporta entrada de imagen, capacidad que Loom no ofrece |

No se dispone de datos de benchmarks de calidad ni de otros modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron con loom-port `85a695125d` y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos; hay que compilar `loom-serve` desde ese commit.
- Puertas de correccion sin evidencia: `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card, de modo que no hay garantia publicada de que la salida coincida con la de llama.cpp o con la matematica exacta del modelo.
- Prefill muy lento: entre 84 % y 85 % por debajo de llama.cpp, lo que penaliza cargas con prompts largos aunque la decodificacion sea mas rapida.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo.
- Concurrencia de una sola peticion: no apto para servidores multiusuario sin escalado externo.
- Sin soporte de imagen en Loom, pese a que el modelo upstream si la tiene.
- Tool calling, razonamiento, esfuerzo de razonamiento y muestreo sin determinar; no se deben asumir en produccion sin verificacion previa.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento multilingue.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; al ser un modelo de 3B parametros activos, la fiabilidad en tareas factuales debe validarse.
- Licencia MIT: permite uso comercial, pero al ser un derivado conviene revisar tambien las condiciones del modelo base.
- Los resultados de busqueda web encontrados corresponden a productos no relacionados (Loom de grabacion de video y la marca textil Loom), por lo que no aportan informacion tecnica sobre este modelo.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/OpenferenceLabs-Qwen4-35B-A3B-loom
- Modelo base GGUF: https://huggingface.co/OpenferenceLabs/Qwen4-35B-A3B-GGUF
- Repositorio loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50621463404
