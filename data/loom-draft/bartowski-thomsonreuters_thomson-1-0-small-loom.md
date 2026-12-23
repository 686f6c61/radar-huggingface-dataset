# loom-draft/bartowski-thomsonreuters_Thomson-1.0-Small-loom

## Resumen

`loom-draft/bartowski-thomsonreuters_Thomson-1.0-Small-loom` es un paquete de despliegue en formato Loom (programas `.loom` y tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF `bartowski/thomsonreuters_Thomson-1.0-Small-GGUF` en cuantizacion Q4_K_M. No es un modelo entrenado desde cero: es un artefacto de portabilidad que empaqueta los pesos originales de Thomson-1.0-Small de Thomson Reuters para ejecutarse sobre el runtime `hrx-loom` en GPUs AMD (especificamente Strix Halo).

El interes practico del paquete es que permite servir el modelo con una API compatible con OpenAI (`/v1/chat/completions`) sobre ROCm sin depender de llama.cpp, con un preset de contexto de 40.960 tokens por peticion y un maximo de 4.096 tokens de salida. El autor publica mediciones comparativas frente a llama.cpp ROCm en runners AMD Strix Halo a 85 W.

Se trata de una publicacion en estado de borrador ("draft runtime"): el propio autor advierte de que la version publicada de hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas y que es necesario compilar `loom-serve` desde un commit concreto de `loom-port`. El modelo subyacente tiene capacidad de entrada de imagen (pipeline `image-text-to-text`), pero Loom no la soporta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de base) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programa Loom (`.loom` + `model.json`); tamano del repo 0,1 GB |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo Thomson-1.0-Small original (no se indica si es transformer denso, MoE, hibrido ni el numero de capas, cabezas o dimensiones). Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El paquete Loom no modifica los pesos: el autor indica explicitamente que se genero a partir del checkpoint GGUF "unmodified" de bartowski, mediante `loom-port` en modo generador sin LLM en el bucle.

La innovacion tecnica del artefacto es de runtime, no de modelo: `loom-port` traduce el grafo del GGUF a programas `.loom` ejecutables sobre `hrx-system` (ROCm). El paquete incluye un preset con `completion_spin_ns=4294967295` (espera activa de completaciones GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). No hay cabeza MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa queda marcada como no aplicable.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Entrada de imagen: el pipeline declarado es `image-text-to-text` y el modelo upstream la soporta, pero Loom no la implementa (marcado como no soportado en la tabla de features del autor).
- Tool calling: estado "no determinado" en la informacion disponible.
- Razonamiento / modo thinking: estado "no determinado"; el parametro de esfuerzo de razonamiento figura como no aplicable.
- Muestreo: estado "no determinado" en la tabla de features.
- Concurrencia: 1 peticion concurrente.
- Salida maxima: 4.096 tokens (valor del preset `max_tokens`).
- Idiomas: no disponible.

## Casos de uso

- Servicio de chat local sobre GPU AMD: el paquete expone `/v1/chat/completions` con `loom-serve`, de modo que cualquier cliente compatible con OpenAI puede apuntar a `http://127.0.0.1:8080` sin adaptar codigo. Es adecuado en entornos ROCm donde no se quiere montar llama.cpp.
- Procesamiento de documentos largos de hasta 40.960 tokens: el preset configura ese contexto por peticion, util para resumir o extraer informacion de contratos y expedientes en una sola pasada. Los benchmarks del autor muestran prefill de 1.423 tok/s con 16k y 1.178,9 tok/s con 32k en Strix Halo.
- Evaluacion de la cadena de herramientas Loom: el artefacto sirve como caso de prueba reproducible con benchmarks publicados (run 50541319584 de GitHub Actions) para validar kernels y comparar frente a llama.cpp ROCm.
- Prototipado en hardware de consumo AMD: con 0,1 GB de repo en Q4_K_M, el modelo cabe holgadamente en memoria unificada de un Strix Halo y permite iterar en local sin GPU dedicada.
- Generacion de texto en un unico flujo con baja concurrencia: el preset limita a 1 peticion concurrente, adecuado para asistentes personales o herramientas CLI donde no se requiere paralelismo.
- Integracion via Lemonade: el flujo `lemonade pull loom-draft/bartowski-thomsonreuters_Thomson-1.0-Small-loom` esta previsto para cuando hrx-loom publique la revision compatible, lo que facilita el despliegue gestionado en equipos de desarrollo.

## Benchmarks y rendimiento

El autor publica mediciones propias de rendimiento del runtime Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) sobre el mismo GGUF, en runners AMD DevLab Dispatch Strix Halo a 85 W. No se publican benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros).

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 65,2 | -2 % |
| Decode tok/s, contexto 2k | 63,3 | -3 % |
| Decode tok/s, contexto 32k | no medido | no medido |
| Prefill tok/s, documento 1k | 1.460,8 | +15 % |
| Prefill tok/s, documento 2k | 1.597,3 | +20 % |
| Prefill tok/s, documento 8k | 1.631,9 | +20 % |
| Prefill tok/s, documento 16k | 1.423,1 | +13 % |
| Prefill tok/s, documento 32k | 1.178,9 | +7 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Metodologia declarada: mediana de 3 sesiones (cada sesion, mediana de sus muestras; 3 muestras para decode_2k y una para el resto), sin barrido de ajuste en ninguno de los dos motores, llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Un margen dentro de +-3 % se considera empate. Medicion del 2026-12-19 en runner X2-LA05-S01-D08. El techo roofline no se calculo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 0,1 GB en Q4_K_M, por lo que el peso de los pesos es del orden de decenas de MB y el consumo dominante sera el de la cache KV para 40.960 tokens de contexto.
- GPU objetivo: AMD Strix Halo (memoria unificada), segun los runners DevLab utilizados para las mediciones.
- Compatibilidad con GPU consumer: el paquete esta orientado a `amdgpu://` via ROCm; no se documenta soporte para NVIDIA ni para GPUs AMD discretas distintas de Strix Halo.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `85a695125d` de `loom-port`) y Lemonade como gestor. No se menciona soporte de vLLM, TGI, Ollama ni llama.cpp para este paquete concreto.
- Latencia y throughput: 65,2 tok/s de decode en prompt corto y 63,3 tok/s con 2k de contexto; prefill entre 1.178,9 y 1.631,9 tok/s segun longitud del documento, en Strix Halo a 85 W.
- Concurrencia: 1 peticion simultanea en el preset.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bartowski/thomsonreuters_Thomson-1.0-Small-GGUF (Q4_K_M) | no disponible | no disponible | referencia de comparacion en los benchmarks del autor | MIT (heredada) | Hugging Face, GGUF |
| Este paquete Loom | no disponible | 40.960 tokens | -2/-3 % en decode, +7/+20 % en prefill frente a llama.cpp ROCm | MIT | Hugging Face, formato `.loom` |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron con `loom-port` en el commit `85a695125d` y requieren un `loom-serve` compilado desde ese mismo commit; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos todavia.
- Correctitud no verificada: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card, es decir, no hay evidencia publicada de que la salida coincida con la referencia de llama.cpp.
- Capacidades sin determinar: tool calling, razonamiento/thinking y muestreo aparecen como "not determined"; no deben asumirse en produccion.
- Sin soporte de imagen: aunque el modelo upstream es multimodal, Loom no soporta entrada de imagen.
- Concurrencia limitada a una peticion, lo que descarta escenarios de servidor con carga paralela.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado, por lo que no se puede acelerar el decode por esa via.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingue.
- Sesgos y tasa de alucinacion: no documentados en la informacion disponible.
- Licencia MIT heredada del modelo base, sin restricciones comerciales adicionales declaradas en la model card, aunque conviene verificar la licencia del checkpoint original de Thomson Reuters.
- Mediciones de rendimiento realizadas en un unico tipo de dispositivo (Strix Halo) y con runners que varian entre sesiones; no son extrapolables a otras GPUs.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/bartowski-thomsonreuters_Thomson-1.0-Small-loom
- Modelo base GGUF: https://huggingface.co/bartowski/thomsonreuters_Thomson-1.0-Small-GGUF
- Repositorio hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmarks (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50541319584
