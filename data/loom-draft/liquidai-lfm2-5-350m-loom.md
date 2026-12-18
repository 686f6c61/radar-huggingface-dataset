# loom-draft/LiquidAI-LFM2.5-350M-loom

## Resumen

LFM2.5-350M-loom es un paquete de despliegue para el motor AMD Loom del checkpoint GGUF LiquidAI/LFM2.5-350M-GGUF, publicado por el usuario loom-draft. No se trata de un modelo entrenado desde cero, sino de una conversión generada con la herramienta loom-port (sin LLM en el bucle) que produce programas `.loom` y una tarjeta `model.json` para servir el GGUF sin modificar en hardware AMD Strix Halo a través de ROCm/hrx-system.

El interés actual reside en que Loom es un runtime alternativo a llama.cpp para GPUs AMD, y este paquete sirve como banco de pruebas para medir su rendimiento frente a llama.cpp ROCm en un modelo pequeño (350M parámetros, cuantización Q4_K_M). Los datos publicados muestran paridad en decodificación (505,6 tok/s en prompt corto, 482,0 tok/s a 2k de contexto) pero una desventaja notable en prefill a contextos largos (hasta un -94 % frente a llama.cpp a 32k).

Es un artefacto experimental: la propia model card advierte de que se trata de un "draft runtime" que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servir, y que la compilación de `loom-serve` desde el commit de loom-port es obligatoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del checkpoint base LiquidAI/LFM2.5-350M-GGUF; no se detalla en la informacion proporcionada) |
| Parametros totales | 350M (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la tabla de features del paquete) |
| Tipos de cuantizacion | Q4_K_M (unico GGUF referenciado: `LFM2.5-350M-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

La informacion proporcionada no describe la arquitectura interna del modelo base (tipo de transformer, atencion, datos de entrenamiento, tokens vistos, RLHF/DPO). Lo unico documentado es el empaquetado: loom-port genera los programas `.loom` y la tarjeta `model.json` a partir del GGUF `LFM2.5-350M-Q4_K_M.gguf` de LiquidAI, sin modificar el checkpoint y sin intervencion de un LLM en el proceso de generacion.

El paquete se construyo contra ROCm/hrx-system en el commit `4804a0259e` con backports de runtime de loom-port `c78994a957`. La model card indica que no hay cabezal MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no aplica. Tampoco se documentan innovaciones de arquitectura propias del paquete: es un artefacto de portabilidad y rendimiento, no un modelo nuevo.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion.
- Concurrencia de 1 peticion simultanea.
- Limite de salida de 4.096 tokens (valor `max_tokens` del preset).
- Tool calling / function calling: no determinado ("not determined" en la tabla de features).
- Razonamiento / modo thinking: no aplicable.
- Decodificacion especulativa: no aplicable (sin cabezal MTP ni drafter).
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Muestreo: no determinado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion comparativa de runtimes AMD: el paquete esta disenado para medir Loom frente a llama.cpp ROCm con el mismo GGUF, el mismo runner Strix Halo y los mismos prompts, tal como documenta la metodologia del benchmark.
- Pruebas de integracion de hrx-loom: util para validar builds de `loom-serve` contra un modelo pequeno antes de desplegar modelos mayores en el mismo runtime.
- Prototipado de servicios de chat locales: expone `/v1/chat/completions` en `127.0.0.1:8080`, lo que permite conectar clientes compatibles con OpenAI sin adaptadores.
- Banco de pruebas de prefill en contextos largos: los datos publicados de 1k a 32k permiten caracterizar el cuello de botella de prefill de Loom en Strix Halo (de 15.264,5 tok/s a 1k hasta 739,2 tok/s a 32k).
- Validacion de cuantizacion Q4_K_M en hardware AMD: el paquete sirve el GGUF sin modificar, por lo que es adecuado para comparar calidad y velocidad de esa cuantizacion en GPU AMD.
- Entorno de desarrollo para Lemonade: aunque Lemonade no puede servir todavia estos programas, el paquete sirve para preparar la integracion futura con `lemonade pull`.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos el 2026-12-17 en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S03-D02), limite de 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1411`:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 505,6 | -2 % |
| Decode tok/s, contexto 2k | 482,0 | +2 % |
| Decode tok/s, contexto 32k | 235,7 | -3 % |
| Prefill tok/s, documento 1k | 15.264,5 | -34 % |
| Prefill tok/s, documento 2k | 10.659,0 | -54 % |
| Prefill tok/s, documento 8k | 3.562,5 | -84 % |
| Prefill tok/s, documento 16k | 1.685,0 | -91 % |
| Prefill tok/s, documento 32k | 739,2 | -94 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Metodologia: mediana de 6 sesiones (3 muestras para decode_32k y prefill_8k, 4 para decode_2k, una muestra en el resto). Loom con espera activa (`completion_spin_ns=4294967295`) y `--pool_backing=fixed`; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. Un margen dentro de ±3 % se considera empate. Roofline no calculado.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware de referencia: AMD Strix Halo (APU con memoria unificada), medido en runners AMD DevLab Dispatch a 85 W.
- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 350M ocupa del orden de cientos de MB, pero la model card no publica cifras de memoria.
- GPUs recomendadas: AMD Strix Halo con ROCm; no se documenta soporte en A100, H100 ni RTX 4090.
- Consumer GPU: no disponible; el paquete esta orientado a `amdgpu://` y no se mencionan otras plataformas.
- Despliegue: `loom-serve` (hrx-loom) o Lemonade (`lemonade pull loom-draft/LiquidAI-LFM2.5-350M-loom`), con la salvedad de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir todavia estos programas y hay que compilar `loom-serve` desde el commit `c78994a957` de loom-port.
- Opciones de servidor: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: ver tabla de benchmarks (505,6 tok/s de decode en prompt corto; 15.264,5 tok/s de prefill a 1k).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-350M-loom (este paquete) | 350M | 40.960 tokens | Loom (AMD) | MIT | Hugging Face, 28 descargas |
| LiquidAI/LFM2.5-350M-GGUF | 350M | no disponible | llama.cpp, Loom | no disponible en la informacion | Hugging Face (modelo base) |
| llama.cpp ROCm `b1411` con el mismo GGUF | 350M | 65.536 configurado (`-c 65536`) | llama.cpp | no aplica | Referencia del benchmark |

La comparativa relevante no es entre modelos sino entre motores: Loom empata en decode (±3 %) y pierde de forma creciente en prefill a medida que crece el contexto. No se dispone de datos de otros modelos de 350M para comparar calidad.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con loom-port `c78994a957` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card.
- Prefill muy inferior a llama.cpp en contextos largos: hasta un -94 % a 32k tokens, lo que desaconseja su uso en cargas con documentos extensos.
- Concurrencia limitada a 1 peticion simultanea; no hay datos de 4 streams.
- Sin decodificacion especulativa: no hay cabezal MTP en el GGUF ni drafter publicado.
- Tool calling y muestreo sin determinar.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue.
- Sin datos de sesgos ni de riesgo de alucinacion en la informacion proporcionada.
- Licencia MIT: permite uso comercial, pero el modelo base y los componentes de runtime pueden tener condiciones propias no detalladas aqui.
- Los resultados de rendimiento provienen de un unico tipo de hardware (Strix Halo a 85 W) y runners que varian entre sesiones; no son extrapolables a otras GPUs.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/LiquidAI-LFM2.5-350M-loom
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion del benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50130932966
