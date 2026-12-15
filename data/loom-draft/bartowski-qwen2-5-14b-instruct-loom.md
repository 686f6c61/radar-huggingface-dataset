# loom-draft/bartowski-Qwen2.5-14B-Instruct-loom

## Resumen

`loom-draft/bartowski-Qwen2.5-14B-Instruct-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `bartowski/Qwen2.5-14B-Instruct-GGUF`, en concreto la cuantizacion `Qwen2.5-14B-Instruct-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y esta pensado para el runtime Loom sobre GPUs AMD, con foco explicito en Strix Halo. No es un modelo nuevo: no hay reentrenamiento ni ajuste fino, sino una portabilidad del mismo GGUF a un runtime alternativo a llama.cpp.

La relevancia es de infraestructura, no de capacidades del modelo: el paquete permite servir Qwen2.5-14B-Instruct con una API compatible con OpenAI (`/v1/chat/completions`) sobre el stack ROCm/hrx-system, y publica mediciones comparativas frente a llama.cpp ROCm en runners AMD DevLab Dispatch Strix Halo a 85 W. La generacion se hizo con `loom-port` (solo el generador, sin LLM en el bucle).

El estado es de borrador: los programas provienen de un commit concreto de `loom-port` y requieren compilar `loom-serve` desde ese mismo commit, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlos. La licencia declarada es MIT y el modelo base es Qwen2.5-14B-Instruct de Alibaba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-14B-Instruct; no se detalla en la model card) |
| Parametros totales | 14B (denominacion del modelo base; no se da cifra exacta en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens por peticion (segun la tabla de features del paquete) |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre la arquitectura interna ni sobre el entrenamiento del modelo base: la model card se limita a describir el empaquetado y el rendimiento del runtime. Por herencia del checkpoint `Qwen2.5-14B-Instruct-GGUF`, se trata de un transformer decoder-only de la familia Qwen2.5 en su variante Instruct, cuantizado a Q4_K_M por bartowski. No hay datos en la informacion proporcionada sobre numero de tokens de entrenamiento, composicion del dataset, ni sobre si hubo RLHF, DPO u otras etapas de alineamiento.

La innovacion tecnica relevante esta en el runtime, no en el modelo: Loom ejecuta el GGUF mediante kernels generados por `loom-port` y expone una API estilo OpenAI. El paquete fija dos opciones de servido relevantes para el rendimiento medido: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva por adelantado el pool de memoria del preset en lugar de usar backing elastico). No hay decodificacion especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 32.768 tokens por peticion.
- Salida maxima de 4.096 tokens (valor `max_tokens` del preset).
- Concurrencia de 1 peticion simultanea.
- Tool calling / function calling: no determinado en la ficha del paquete.
- Muestreo (sampling): no determinado.
- Razonamiento o modo thinking: no aplicable segun la tabla de features.
- Vision: no aplicable. Audio: no aplicable.
- Decodificacion especulativa: no aplicable.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio local de chat sobre GPU AMD: el paquete permite levantar un endpoint `/v1/chat/completions` en una maquina con Strix Halo usando `loom-serve`, util para prototipos y demos en hardware AMD sin depender de llama.cpp.
- Evaluacion comparativa de runtimes: al publicar mediciones frente a llama.cpp ROCm con el mismo GGUF, el mismo runner y los mismos prompts, sirve para decidir que motor usar en cargas con contexto largo, donde Loom reporta ventaja en decode a 32k.
- Procesamiento de documentos largos en local: con 32.768 tokens de contexto y un prefill medido de 198,7 tok/s a 32k, es viable resumir o extraer informacion de documentos extensos en un equipo de escritorio con GPU AMD.
- Integracion con Lemonade: el flujo `lemonade pull loom-draft/bartowski-Qwen2.5-14B-Instruct-loom` esta previsto para gestores de modelos locales, aunque en el estado actual requiere el `loom-serve` compilado desde el commit indicado.
- Banco de pruebas de kernels generados: el paquete incluye gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) pensados para validar los kernels generados frente a implementaciones de referencia y frente a llama.cpp.
- Entornos de investigacion en ROCm: util para equipos que quieran medir el comportamiento de un runtime nuevo sobre un modelo conocido de 14B sin cambiar el checkpoint ni el prompt.

## Benchmarks y rendimiento

Mediciones publicadas en la model card, en AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1408` con el mismo GGUF, runner y prompts (mediana de 3 sesiones; margen dentro de +-3 % se considera empate):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 24,2 | -1 % |
| Decode tok/s, contexto 2k | 22,6 | +3 % |
| Decode tok/s, contexto 32k | 12,7 | +90 % |
| Prefill tok/s, documento 1k | 313,5 | -57 % |
| Prefill tok/s, documento 2k | 215,9 | -70 % |
| Prefill tok/s, documento 8k | 269,8 | -56 % |
| Prefill tok/s, documento 16k | 233,9 | -53 % |
| Prefill tok/s, documento 32k | 198,7 | -46 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Notas de metodologia: llama.cpp se ejecuto con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom con el preset del paquete y espera activa. No hubo barrido de ajuste en ninguno de los dos motores. El techo roofline no se calculo. Medicion realizada el 2026-12-15 en el runner X2-LA03-S04-D04, Linux, con `loom-serve` de `loom-port 40c6eb6cf9` (hrx-system `4804a02`).

Los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia, un GGUF Q4_K_M de 14B ocupa del orden de 9-10 GB de pesos, pero la ficha no da cifra oficial.
- GPU objetivo declarada: AMD Strix Halo (APU con memoria unificada), en runners DevLab Dispatch a 85 W.
- Otras GPU: no disponible. El paquete esta orientado a `amdgpu://` mediante ROCm/hrx-system.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el foco es Strix Halo, no tarjetas discretas.
- Despliegue: `loom-serve` (compilado desde `loom-port` commit `40c6eb6cf9`), `loom-fetch` para descarga, y Lemonade como gestor (con la salvedad de que las versiones publicadas aun no sirven estos programas).
- Throughput medido: decode 24,2 tok/s en prompt corto, 22,6 tok/s a 2k y 12,7 tok/s a 32k; prefill entre 198,7 y 313,5 tok/s segun longitud del documento.
- Concurrencia: 1 peticion simultanea; no hay medicion de 4 streams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/bartowski-Qwen2.5-14B-Instruct-loom | 14B | 32.768 | Loom (ROCm) | MIT | Publicado en HF, runtime en borrador |
| bartowski/Qwen2.5-14B-Instruct-GGUF | 14B | 32.768 (segun Qwen2.5) | llama.cpp, Ollama, etc. | MIT | Ampliamente disponible |
| Qwen2.5-14B-Instruct (original) | 14B | 32.768 | Transformers, vLLM, TGI | Qwen license (no confirmada aqui) | Disponible en HF |

La comparativa de rendimiento frente a llama.cpp ROCm esta en la seccion de benchmarks; no hay datos frente a vLLM ni a otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de borrador: los programas requieren un `loom-serve` compilado desde `loom-port` commit `40c6eb6cf9`; hrx-loom 0.3.0 y Lemonade publicados no pueden servirlos todavia.
- Correctitud sin evidencia: los gates `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no hay validacion publicada de que la salida coincida token a token con llama.cpp ni con la matematica exacta del modelo.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens por preset.
- Sin decodificacion especulativa (no hay cabeza MTP en el GGUF ni drafter publicado), lo que limita el throughput en generacion larga.
- Prefill mas lento que llama.cpp en todos los tamanos medidos (entre -46 % y -70 %), lo que penaliza cargas con documentos largos y poca generacion.
- Rendimiento medido en un unico tipo de hardware (Strix Halo a 85 W) y con la espera activa activada, que consume CPU; los runners varian entre sesiones.
- Tool calling y muestreo no determinados en la ficha del paquete.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue a partir de esta ficha.
- Sesgos y riesgo de alucinacion del modelo base: no documentados en la informacion proporcionada.
- Licencia MIT declarada en el paquete; la licencia del modelo base Qwen2.5-14B-Instruct no se detalla aqui y conviene verificarla antes de uso comercial.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen2.5-14B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Qwen2.5-14B-Instruct-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit concreto de loom-port: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/49469363634
- `info.json` con throughput y fuentes de medicion: https://huggingface.co/loom-draft/bartowski-Qwen2.5-14B-Instruct-loom/blob/main/info.json
