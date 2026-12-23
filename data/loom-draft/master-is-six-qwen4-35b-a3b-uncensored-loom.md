# loom-draft/master-is-six-Qwen4-35B-A3B-Uncensored-loom

## Resumen

`loom-draft/master-is-six-Qwen4-35B-A3B-Uncensored-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF `Qwen4-35B-A3B-Uncensored-Q4_K_M.gguf`, publicado por el usuario `loom-draft`. No es un modelo entrenado desde cero: es una conversión/port del GGUF base `master-is-six/Qwen4-35B-A3B-Uncensored-GGUF` generada con la herramienta `loom-port` (sin LLM en el bucle), orientada a ejecutarse sobre el runtime `hrx-loom` en GPUs AMD (perfil Strix Halo).

El interés del paquete es de infraestructura más que de modelado: ofrece un servidor compatible con la API OpenAI (`/v1/chat/completions`) sobre hardware AMD, con mediciones de rendimiento frente a llama.cpp ROCm. El modelo subyacente es un Qwen4 de 35B totales con 3B activos (MoE), en cuantización Q4_K_M, con una ventana de contexto de 40.960 tokens por petición y capacidad de concurrencia de una única petición.

La relevancia es limitada y experimental: el propio autor advierte de que se trata de un runtime en borrador (`loom-port` commit `85a695125d`) que ni `hrx-loom 0.3.0` ni Lemonade pueden servir todavía sin compilar `loom-serve` desde ese commit. Además, las pruebas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran como sin evidencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada del Qwen4-35B-A3B base; detalles de capas y atención no disponibles) |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (según nomenclatura del modelo base) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json` para el runtime Loom) |

## Arquitectura y entrenamiento

El paquete no documenta arquitectura ni entrenamiento propios: hereda el checkpoint GGUF `Qwen4-35B-A3B-Uncensored-Q4_K_M.gguf` de `master-is-six/Qwen4-35B-A3B-Uncensored-GGUF`, que a su vez es un ajuste del modelo Qwen4-35B-A3B. La nomenclatura indica un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, cuantizado a Q4_K_M. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni detalles de la capa de atención.

La innovación técnica del paquete es el propio formato Loom: `loom-port` genera kernels y programas `.loom` a partir del GGUF sin intervención de un LLM, y `loom-serve` expone un endpoint OpenAI. El autor señala que no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificación especulativa no está disponible. El preset fija `max_tokens` en 4.096 y una concurrencia de 1 petición.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición.
- Concurrencia: 1 petición simultánea.
- Límite de salida: 4.096 tokens por defecto (preset `max_tokens`).
- Tool calling / function calling: no determinado.
- Razonamiento / modo thinking (etiquetas think): no determinado.
- Esfuerzo de razonamiento configurable: no determinado.
- Decodificación especulativa: no aplicable (sin MTP head ni drafter).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada/salida de audio: no aplicable.
- Multilingüismo: no disponible (idiomas no declarados en la ficha).
- Muestreo (sampling): no determinado.

## Casos de uso

- Servicio de chat local en GPU AMD Strix Halo: el paquete permite levantar un endpoint OpenAI con `loom-serve` y consumirlo desde clientes estándar, útil para prototipos en hardware AMD donde llama.cpp ROCm no alcanza el rendimiento deseado en decodificación.
- Evaluación de rendimiento de runtimes alternativos: las mediciones publicadas (60,0 tok/s en decodificación con prompt corto, 58,0 tok/s con contexto de 32k) sirven para comparar Loom frente a llama.cpp ROCm en el mismo runner y con el mismo GGUF.
- Procesamiento de documentos largos de hasta 40k tokens: el preset admite 40.960 tokens de contexto, aunque el prefill medido es muy lento (≈168-171 tok/s), por lo que es adecuado solo para cargas donde el coste de prefill se amortiza.
- Asistentes conversacionales de un solo usuario: con concurrencia de 1 petición y 4.096 tokens de salida, encaja en uso interactivo individual, no en atención al cliente multiusuario.
- Integración en Lemonade: el paquete se puede descargar con `lemonade pull`, lo que facilita su incorporación a flujos de trabajo que ya usan ese servidor (aunque el autor advierte de que la versión publicada aún no puede servirlo).
- Banco de pruebas para validar kernels generados: el paquete incluye puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) pensadas para verificar la fidelidad numérica frente a llama.cpp y a una ejecución f32 de referencia.

## Benchmarks y rendimiento

Mediciones del autor en runners AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts (mediana de 3 sesiones):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 60,0 | +11 % |
| Decode tok/s, contexto 2k | 59,1 | +11 % |
| Decode tok/s, contexto 32k | 58,0 | +16 % |
| Prefill tok/s, documento 1k | 171,3 | -83 % |
| Prefill tok/s, documento 2k | 170,3 | -84 % |
| Prefill tok/s, documento 8k | 169,0 | -85 % |
| Prefill tok/s, documento 16k | 168,3 | -85 % |
| Prefill tok/s, documento 32k | 167,9 | -85 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Notas de metodología: Loom se sirve con espera activa (`completion_spin_ns=4294967295`) y `pool_backing=fixed`; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Sin barrido de ajuste en ninguno de los dos motores. El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. El roofline no se calculó. Medido el 2026-12-20 en un runner X2-LA03-S03-D08.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint Q4_K_M de un modelo de 35B totales requiere del orden de 20-24 GB en disco/peso, pero el paquete no publica cifra de VRAM.
- GPU objetivo: AMD Strix Halo (runners DevLab Dispatch a 85 W). No se mencionan otras GPU.
- Compatibilidad con GPU consumer: no confirmada; el paquete está orientado a `amdgpu://` y al runtime `hrx-loom`.
- Despliegue: `loom-serve` (compilado desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) o `lemonade pull` (aunque la versión publicada aún no sirve estos programas).
- Descarga de pesos: `loom-fetch huggingface:loom-draft/master-is-six-Qwen4-35B-A3B-Uncensored-loom:chat --output=Qwen4-35B-A3B`.
- Latencia y throughput: decodificación ≈58-60 tok/s y prefill ≈168-171 tok/s según las mediciones del autor en Strix Halo a 85 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/master-is-six-Qwen4-35B-A3B-Uncensored-loom | 35B totales / 3B activos | 40.960 tokens (preset Loom) | 60,0 tok/s decode, 171,3 tok/s prefill (Strix Halo, 85 W) | MIT | GGUF empaquetado en Loom; runtime en borrador |
| master-is-six/Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / 3B activos | no disponible | no disponible | no disponible | GGUF estándar en Hugging Face |
| llama.cpp ROCm `llamacpp-rocm/b1412` (mismo GGUF) | 35B totales / 3B activos | 65.536 tokens configurados (`-c 65536`) | ≈54 tok/s decode, ≈1.000 tok/s prefill (inferido de los márgenes publicados) | MIT (llama.cpp) | Runtime estable y ampliamente usado |

No se dispone de datos de benchmarks de calidad para comparar frente a otros modelos de la misma categoría (Qwen4-35B-A3B sin censura, Mixtral, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con `loom-port` `85a695125d` y requieren compilar `loom-serve` desde ese commit; `hrx-loom 0.3.0` y Lemonade no pueden servirlos todavía.
- Sin evidencia de corrección: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no hay garantía de que la salida coincida con la de llama.cpp o con la matemática exacta del modelo.
- Prefill muy lento: entre un 83 % y un 85 % por debajo de llama.cpp, lo que penaliza cargas con prompts largos o documentos de 8k-32k tokens.
- Concurrencia limitada a 1 petición simultánea y salida máxima de 4.096 tokens por defecto.
- Sin soporte de imagen en Loom, aunque el modelo upstream sí la tiene.
- Tool calling, razonamiento y muestreo no determinados: no se puede asumir su funcionamiento en producción.
- Modelo "uncensored": el ajuste elimina o relaja filtros de seguridad del modelo base, con el consiguiente riesgo de generar contenido inapropiado o dañino; requiere controles adicionales en producción.
- Riesgo de alucinación no evaluado: no hay benchmarks de calidad publicados.
- Idiomas soportados no declarados.
- Licencia MIT declarada en la ficha, pero el modelo base y el ajuste intermedio no detallan su licencia en la información disponible; conviene verificar antes de uso comercial.
- Solo 103 descargas y 0 likes: ecosistema muy reducido, sin comunidad de soporte.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/master-is-six-Qwen4-35B-A3B-Uncensored-loom
- Modelo base GGUF: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50585580838
