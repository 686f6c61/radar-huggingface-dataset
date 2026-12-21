# loom-draft/lmstudio-community-gemma-4-26B-A4B-it-QAT-loom

## Resumen

`loom-draft/lmstudio-community-gemma-4-26B-A4B-it-QAT-loom` es un paquete de despliegue en formato Loom (archivos `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF cuantizado `gemma-4-26B-A4B-it-QAT-Q4_0.gguf` publicado por `lmstudio-community`. No es un modelo entrenado desde cero, sino una conversión y empaquetado del modelo base Gemma 4 26B-A4B en su variante instruct con cuantización consciente del entrenamiento (QAT) en Q4_0, orientada a ejecutarse sobre GPUs AMD Strix Halo mediante el runtime `hrx-loom`.

El modelo subyacente emplea una arquitectura Mixture-of-Experts (MoE) con 26B de parámetros totales y 4B activos por token, lo que permite un rendimiento de decodificación de decenas de tokens por segundo en un chip integrado como Strix Halo. La relevancia de este paquete concreto es que demuestra la portabilidad de checkpoints GGUF existentes a un runtime alternativo a llama.cpp en hardware AMD, con resultados de rendimiento medidos y publicados.

Es importante señalar que se trata de un paquete en estado de borrador (`draft runtime`): las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavía, y requiere compilar `loom-serve` desde un commit específico de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, segun el modelo base Gemma 4 26B-A4B |
| Parametros totales | 26B |
| Parametros activos | 4B (A4B) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_0 (QAT) del checkpoint GGUF; el paquete Loom sirve el preset cuantizado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado en formato Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no incluye entrenamiento propio: es una conversión generada con `loom-port` (commit `85a695125d`) a partir del GGUF `gemma-4-26B-A4B-it-QAT-Q4_0.gguf` de `lmstudio-community`, que a su vez deriva del modelo Gemma 4 26B-A4B instruct con cuantización consciente del entrenamiento (QAT). La arquitectura subyacente es Mixture-of-Experts con 26B de parámetros totales y 4B activos por token, lo que reduce el coste computacional por token frente a un modelo denso de tamaño equivalente.

La generación del paquete se realizó con `loom-port` sin LLM en el bucle ("the generator alone, no LLM in the loop"), produciendo programas `.loom` y una tarjeta `model.json`. El runtime objetivo es `hrx-loom` sobre ROCm, con soporte para `amdgpu://` y opciones de servicio como `completion_spin_ns=4294967295` (espera activa de completions GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición según el preset de Loom.
- Máximo de 4.096 tokens de salida por petición (preset `max_tokens`).
- Concurrencia: 1 petición simultánea.
- Tool calling: no determinado ("not determined") en la model card.
- Razonamiento / thinking mode: no determinado en la model card.
- Razón de esfuerzo (reasoning effort): no aplicable.
- Decodificación especulativa: no aplicable (sin cabeza MTP en el GGUF ni drafter publicado para este modelo exacto).
- Entrada de imagen: no soportada por Loom (el modelo upstream sí la tiene).
- Entrada/salida de audio: no soportada por Loom (el modelo upstream sí la tiene).
- Muestreo: no determinado.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Servicio de chat local en hardware AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone un endpoint compatible con OpenAI, adecuado para prototipos de asistentes conversacionales en un chip integrado con 40.960 tokens de contexto.
- Procesamiento de documentos largos en local: el contexto de 40.960 tokens permite resumir o analizar documentos extensos (hasta ~32k tokens de entrada) con una única petición, con prefill medido de ~235-270 tok/s en Strix Halo.
- Evaluación de runtimes alternativos a llama.cpp en AMD: el paquete incluye benchmarks comparativos frente a llama.cpp ROCm, útil para equipos que quieran medir el rendimiento de `hrx-loom` en su propio hardware.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su integración en productos comerciales, siempre que se respeten las condiciones del modelo base.
- Experimentación con cuantización QAT Q4_0: permite evaluar la calidad de un checkpoint cuantizado conscientemente en el entrenamiento frente a cuantizaciones post-hoc en tareas de generación de texto.
- Integración en pipelines de CI con Lemonade: el comando `lemonade pull loom-draft/lmstudio-community-gemma-4-26B-A4B-it-QAT-loom` permite automatizar la descarga y el servicio del modelo en flujos de prueba.
- Referencia para portar otros GGUF a Loom: el paquete sirve como ejemplo reproducible de cómo `loom-port` convierte un GGUF de `lmstudio-community` en un paquete Loom servible.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S01-D01, límite de 85 W, Linux, `hrx-loom` desde `loom-port 85a695125d`) frente a llama.cpp ROCm `llamacpp-rocm/b1412`, con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 60,7 | -5 % |
| Decode tok/s, contexto 2k | 56,5 | +3 % |
| Decode tok/s, contexto 32k | 43,5 | -6 % |
| Prefill tok/s, documento 1k | 269,2 | -82 % |
| Prefill tok/s, documento 2k | 270,1 | -82 % |
| Prefill tok/s, documento 8k | 263,5 | -83 % |
| Prefill tok/s, documento 16k | 252,1 | -81 % |
| Prefill tok/s, documento 32k | 235,8 | -77 % |
| 4 streams, decode agregado tok/s | no medido | no medido |
| Decodificación especulativa, tokens aceptados | n/a | n/a |

Notas de metodología: valores medianos de 3 sesiones; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; sin tuning en ninguno de los dos motores; sin drafting en ninguna de las filas de 1 stream; medición del 2026-12-20. El rendimiento de prefill de Loom es sustancialmente inferior al de llama.cpp (entre un 77 % y un 83 % por debajo), mientras que la decodificación es comparable (dentro de ±6 %).

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el checkpoint es Q4_0 de un modelo MoE de 26B totales / 4B activos, por lo que el peso en memoria ronda el tamaño del archivo GGUF cuantizado, pero no se especifica.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), validado en runners AMD DevLab Dispatch con límite de 85 W.
- Compatibilidad con GPU consumer: no se documenta soporte para NVIDIA ni para GPUs AMD discretas en la model card; el runtime es `hrx-loom` sobre ROCm con dispositivo `amdgpu://`.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de `loom-port` mediante Bazel) y Lemonade (`lemonade pull ...`). Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavía.
- Latencia y throughput: decode de 60,7 tok/s con prompt corto, 56,5 tok/s a 2k de contexto y 43,5 tok/s a 32k; prefill de 235,8-270,1 tok/s según longitud del documento (medido en Strix Halo a 85 W).
- Concurrencia: 1 petición simultánea según el preset.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `loom-draft/lmstudio-community-gemma-4-26B-A4B-it-QAT-loom` | 26B totales / 4B activos (MoE) | 40.960 tokens (preset Loom) | MIT | Paquete Loom en HF; requiere `loom-serve` desde commit específico | Runtime borrador; sin soporte de visión ni audio en Loom |
| `lmstudio-community/gemma-4-26B-A4B-it-QAT-GGUF` | 26B totales / 4B activos (MoE) | no disponible | MIT (heredada del paquete) | GGUF en HF, servible con llama.cpp | Modelo base del paquete Loom; incluye visión y audio en el upstream |
| llama.cpp ROCm `llamacpp-rocm/b1412` sobre el mismo GGUF | 26B totales / 4B activos (MoE) | configurable (`-c 65536` en el benchmark) | MIT | Disponible como runtime | Prefill entre un 77 % y un 83 % más rápido que Loom en Strix Halo; decode comparable |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Estado de borrador: el paquete se generó con `loom-port 85a695125d` y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: las puertas `kernel_tests`, `golden` y `compare` figuran como "no evidence", por lo que no hay verificación publicada de que las salidas coincidan con la referencia de llama.cpp.
- Prefill muy inferior a llama.cpp: entre un 77 % y un 83 % por debajo en documentos de 1k a 32k tokens, lo que penaliza cargas con prompts largos.
- Sin soporte de visión ni audio en Loom, aunque el modelo upstream sí los tiene.
- Tool calling y razonamiento/thinking no determinados; no se recomienda asumir su funcionamiento en producción sin verificación previa.
- Concurrencia limitada a 1 petición simultánea en el preset.
- Sin decodificación especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; aplican las advertencias habituales de modelos generativos.
- Restricciones de licencia: el paquete declara MIT, pero conviene verificar las condiciones del modelo base Gemma 4 y del checkpoint de `lmstudio-community` antes de uso comercial.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe sin datos.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-gemma-4-26B-A4B-it-QAT-loom
- Checkpoint GGUF base: https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-QAT-GGUF
- Repositorio `loom-port` (commit de generación): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime `hrx-system` (ROCm): https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch run 50580377986): https://github.com/loom-fun/loom-port/actions/runs/50580377986
