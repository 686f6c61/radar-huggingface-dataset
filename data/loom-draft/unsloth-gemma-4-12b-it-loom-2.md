# loom-draft/unsloth-gemma-4-12b-it-loom

## Resumen

`loom-draft/unsloth-gemma-4-12b-it-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF cuantizado `gemma-4-12b-it-UD-Q4_K_XL.gguf` publicado por unsloth, que a su vez deriva de Gemma 4 12B Instruct de Google. No es un modelo nuevo ni un ajuste fino: los pesos son los del GGUF original sin modificar, y lo que aporta el repositorio es una compilación de kernels y un runtime específicos para GPUs AMD, en particular el APU Strix Halo.

El objetivo del proyecto es ofrecer una alternativa a llama.cpp ROCm sobre hardware AMD, con mejor rendimiento en prefill (hasta un 44 % más rápido en documentos de 1k tokens según las mediciones del autor) a costa de perder algo de velocidad de decodificación en contextos muy largos (un 19 % por debajo en 32k). El paquete está marcado explícitamente como runtime en borrador: requiere compilar `loom-serve` desde un commit concreto de loom-port, y ni hrx-loom 0.3.0 ni Lemonade pueden servirlo todavía.

Por su naturaleza, la ficha debe leerse como la de un artefacto de inferencia y no como la de un modelo fundacional: las capacidades reales (razonamiento, tool calling, visión) dependen del Gemma 4 12B subyacente, pero el runtime Loom solo expone una parte de ellas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Gemma 4 12B; el paquete solo contiene kernels Loom y metadatos) |
| Parametros totales | 12B (según el nombre del checkpoint base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom) |
| Tipos de cuantizacion | Q4_K_XL (UD-Q4_K_XL, cuantización dinámica de unsloth) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |
| Tamano del repo | 0,1 GB |
| Modelo base | unsloth/gemma-4-12b-it-GGUF |
| Concurrencia | 1 petición simultánea |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |

## Arquitectura y entrenamiento

El repositorio no entrena ni modifica el modelo. La arquitectura es la de Gemma 4 12B Instruct en su variante cuantizada Q4_K_XL de unsloth; el paquete Loom añade kernels generados por `loom-port` (commit `85a695125d`) contra ROCm/hrx-system (`cffb8e5e85`) y una tarjeta de modelo con el preset de servicio. La generación se hizo con la herramienta `loom-port` sola, sin LLM en el bucle, según la model card.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO: esos datos corresponden al modelo base de Google y no se reproducen en este repositorio. La innovación técnica relevante aquí es de runtime, no de modelo: decodificación con espera activa de completions en GPU (`completion_spin_ns=4294967295`) y pool de memoria de respaldo fijo (`--pool_backing=fixed`), que son los ajustes usados en las mediciones de rendimiento.

## Capacidades

- Generación de texto conversacional a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, suficiente para documentos largos y conversaciones multi-turno extensas.
- Tool calling: estado no determinado en la model card.
- Razonamiento / modo thinking: estado no determinado en la model card.
- Razonamiento multi-paso y uso como agente: no determinado; el runtime limita a una petición concurrente y 4.096 tokens de salida.
- Visión: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Audio de entrada y salida: no soportado por Loom, aunque el modelo upstream sí lo tiene.
- Decodificación especulativa: no aplicable (el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto).
- Multilingüismo: no disponible en la información del repositorio (depende del modelo base).

## Casos de uso

- Servicio de chat local en un APU AMD Strix Halo: el paquete está pensado para ejecutarse con `loom-serve` sobre `amdgpu://` en equipos con memoria unificada, ofreciendo una API compatible con OpenAI en `127.0.0.1:8080` sin depender de CUDA.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill de 953,9 tok/s en documentos de 1k y 549,3 tok/s en 32k, es adecuado para resumir o extraer información de contratos, informes o expedientes que no deben salir de la máquina.
- Evaluación comparativa de runtimes AMD: el repositorio incluye metodología y resultados frente a llama.cpp ROCm, por lo que sirve para reproducir benchmarks de decode y prefill en runners DevLab Dispatch.
- Prototipado de asistentes conversacionales en entornos de desarrollo: la API OpenAI-style permite conectar clientes existentes (SDKs de Python, Node, etc.) cambiando solo la URL base.
- Investigación sobre kernels generados automáticamente: los programas `.loom` son artefactos inspeccionables que permiten estudiar cómo `loom-port` traduce un GGUF a kernels nativos para ROCm.
- Despliegue en estaciones de trabajo con GPU AMD Radeon bajo Linux: alternativa cuando no hay GPU NVIDIA disponible y se quiere evitar la pila CUDA.
- No es adecuado para cargas con múltiples usuarios concurrentes: el preset fija 1 petición simultánea.

## Benchmarks y rendimiento

Mediciones del autor en AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1413` con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 27,7 | +3 % |
| Decode tok/s, contexto 2k | 26,2 | +8 % |
| Decode tok/s, contexto 32k | 18,0 | -19 % |
| Prefill tok/s, documento 1k | 953,9 | +44 % |
| Prefill tok/s, documento 2k | 976,7 | +37 % |
| Prefill tok/s, documento 8k | 871,3 | +24 % |
| Prefill tok/s, documento 16k | 729,8 | +13 % |
| Prefill tok/s, documento 32k | 549,3 | +2 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

Metodología declarada: mediana de 3 sesiones, cada una con mediana de sus muestras (4 muestras para decode_2k, 1 muestra para el resto); sin barrido de ajustes en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; un margen dentro de ±3 % se considera empate. Medido el 2026-12-20 en un runner X2-LA03-S01-D04 con Linux. El techo roofline no se calculó.

No hay benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información proporcionada; las tablas de correctitud del repositorio (`kernel_tests`, `golden`, `compare`, `kl`) aparecen sin evidencia o sin resultados publicados.

## Requisitos de hardware

- VRAM/memoria: no se indica cifra explícita; el checkpoint es de 12B en Q4_K_XL y el repo pesa 0,1 GB (solo programas y metadatos), por lo que el peso real lo aporta el GGUF base.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), bajo Linux y con ROCm. Las mediciones se hicieron en runners DevLab Dispatch con límite de 85 W.
- GPU NVIDIA: no soportada por este paquete, que genera kernels para `amdgpu://`.
- GPU de consumo: no hay datos de compatibilidad con Radeon discretas; el paquete está etiquetado como `strix-halo`.
- Despliegue: `loom-serve` (instalable con `pipx install "hrx-loom[hf]==0.3.0"`), o Lemonade mediante `lemonade pull`, aunque la model card advierte de que la versión publicada de hrx-loom 0.3.0 y Lemonade todavía no pueden servir estos programas y hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- Latencia y throughput: ver tabla de benchmarks (27,7 tok/s de decode en prompt corto y 953,9 tok/s de prefill en 1k sobre Strix Halo a 85 W).

## Comparativa con modelos similares

| Modelo / runtime | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/unsloth-gemma-4-12b-it-loom | 12B (Q4_K_XL) | 40.960 tokens | Decode 27,7 tok/s y prefill 953,9 tok/s en Strix Halo (autor) | MIT | HF, runtime en borrador |
| unsloth/gemma-4-12b-it-GGUF | 12B (Q4_K_XL) | según runtime | Referencia de pesos; mismo GGUF | MIT (según este repo) | HF, público |
| llama.cpp ROCm (`llamacpp-rocm/b1413`) sirviendo el mismo GGUF | 12B (Q4_K_XL) | configurable (`-c 65536`) | Hasta un 19 % más rápido en decode a 32k; entre un 2 % y un 44 % más lento en prefill según el autor | MIT | Público, estable |
| Gemma 4 12B Instruct (modelo base de Google) | 12B | no disponible en la información | no disponible | no disponible en la información | no disponible en la información |

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron contra un commit concreto de hrx-system y no funcionan con hrx-loom 0.3.0 ni con Lemonade publicados; hay que compilar `loom-serve` desde loom-port `85a695125d`.
- Solo AMD: el paquete está orientado a `amdgpu://` y etiquetado para Strix Halo; no hay soporte para CUDA ni para otras GPUs.
- Sin evidencia de correctitud publicada: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" o sin resultado, por lo que no hay garantía documentada de que la salida coincida con la de llama.cpp.
- Capacidades recortadas respecto al modelo base: visión y audio están deshabilitados en Loom aunque el modelo upstream los soporte.
- Concurrencia limitada a 1 petición simultánea y 4.096 tokens de salida por preset; no apto para servidores multiusuario sin cambios en el preset.
- Tool calling y modo thinking sin determinar: no se puede asumir su funcionamiento en producción.
- Rendimiento inferior a llama.cpp en decodificación con contextos de 32k (-19 %), aunque superior en prefill.
- Licencia MIT declarada en el repositorio, pero los términos del modelo base de Google no se detallan aquí; conviene verificar la licencia de Gemma 4 antes de uso comercial.
- Sesgos y riesgo de alucinación: no hay información específica en el repositorio; son los heredados del modelo base.
- Idiomas soportados no documentados en este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-gemma-4-12b-it-loom
- Checkpoint base GGUF: https://huggingface.co/unsloth/gemma-4-12b-it-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch run 50661470796): https://github.com/loom-fun/loom-port/actions/runs/50661470796
