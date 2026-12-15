# loom-draft/bartowski-LiquidAI_LFM2.5-1.2B-Instruct-loom

## Resumen

`loom-draft/bartowski-LiquidAI_LFM2.5-1.2B-Instruct-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `LiquidAI_LFM2.5-1.2B-Instruct-Q4_K_M.gguf`, publicado originalmente por bartowski a partir del modelo instruct de LiquidAI. El repositorio no entrena ni ajusta el modelo: genera artefactos ejecutables para el runtime Loom sobre GPUs AMD, concretamente orientados a Strix Halo (APU de AMD con memoria unificada).

El modelo subyacente pertenece a la familia LFM2.5 de LiquidAI, una serie compacta de 1.200 millones de parámetros pensada para inferencia en dispositivo y entornos con presupuesto de memoria reducido. La cuantización Q4_K_M reduce el peso en disco y en VRAM hasta el rango de ~0,7-0,8 GB, lo que permite ejecutarlo en hardware de consumo y en APUs con memoria compartida.

Su relevancia ahora es doble: por un lado, demuestra el empaquetado de modelos GGUF para runtimes alternativos a llama.cpp en GPUs AMD (ROCm), con mediciones de rendimiento frente a llama.cpp ROCm; por otro, el propio autor lo marca explícitamente como *draft runtime*, es decir, un artefacto experimental que requiere compilar `loom-serve` desde un commit concreto y que todavía no puede servirse con las versiones publicadas de `hrx-loom` 0.3.0 ni con Lemonade.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base LFM2.5 de LiquidAI; detalles de arquitectura no incluidos en la model card) |
| Parametros totales | 1,2 mil millones (1.2B, segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (preajuste de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base); empaquetado como programas `.loom` + `model.json` |
| Tokens maximos de salida | 4.096 (preajuste `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura interna del modelo base ni su proceso de entrenamiento: no se indican número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Lo único que se puede afirmar con certeza es que se trata de un modelo de 1.200 millones de parámetros de la familia LFM2.5 de LiquidAI en su variante Instruct, distribuido en GGUF con cuantización Q4_K_M y reempaquetado sin modificar por `loom-port`.

La innovación técnica relevante de este repositorio no está en el modelo sino en el pipeline de empaquetado: `loom-port` (commit `40c6eb6cf9`) genera programas `.loom` y una tarjeta `model.json` a partir del GGUF, construidos contra `ROCm/hrx-system` (`4804a0259e`) con backports del runtime. El paquete se sirve mediante `loom-serve` sobre `amdgpu://` con dos opciones destacadas: `completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elástico). No hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificación especulativa no está disponible.

## Capacidades

- Generación de texto conversacional en formato chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, adecuado para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta según el preajuste.
- Tool calling / function calling: estado "not determined" en la model card; no hay evidencia de soporte ni de ausencia.
- Razonamiento o modo thinking: no aplicable según la model card (el paquete no expone esa capacidad).
- Entrada de imagen: no aplicable. Entrada/salida de audio: no aplicable.
- Decodificación especulativa: no aplicable (sin cabeza MTP en el GGUF y sin drafter publicado).
- Concurrencia: 1 petición simultánea.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional local en APU AMD Strix Halo: el paquete está medido y optimizado para este hardware, con 228,5 tok/s de decodificación en prompt corto y 209,0 tok/s con 2k de contexto, lo que permite respuestas interactivas en tiempo real sin GPU dedicada.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y 8.078 tok/s de prefill en documentos de 1k (8.185 tok/s en 8k), el modelo puede resumir o extraer información de contratos, informes o expedientes sin salir del equipo.
- Prototipado de aplicaciones con API OpenAI-compatible: al exponer `/v1/chat/completions`, se puede integrar en clientes y frameworks existentes cambiando únicamente la URL base, lo que facilita validar flujos de chat antes de migrar a modelos mayores.
- Evaluación comparativa de runtimes en AMD: el repositorio incluye mediciones frente a llama.cpp ROCm `llamacpp-rocm/b1408` sobre los mismos prompts y runners, útil para decidir entre Loom y llama.cpp en despliegues ROCm.
- Generación de texto en entornos con restricciones de memoria: la cuantización Q4_K_M mantiene el peso en el rango de ~0,7-0,8 GB, permitiendo ejecutar el modelo junto a otras cargas en una APU con memoria unificada.
- Investigación sobre empaquetado de modelos: el pipeline `loom-port` (sin LLM en el bucle) sirve como referencia reproducible para convertir checkpoints GGUF en artefactos `.loom` y estudiar el formato `model.json`.
- Automatización de tareas de chat de un solo hilo: con concurrencia de 1 petición, encaja en asistentes personales o bots de uso individual donde no se requiere escalado horizontal.

## Benchmarks y rendimiento

Mediciones publicadas en la model card frente a llama.cpp ROCm `llamacpp-rocm/b1408`, sobre AMD DevLab Dispatch Strix Halo a 85 W de límite de potencia, con el mismo GGUF, los mismos prompts y sin barrido de ajuste en ninguno de los dos motores:

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 228,5 | -3 % | no calculado |
| Decode tok/s, contexto 2k | 209,0 | -5 % | no calculado |
| Decode tok/s, contexto 32k | 120,9 | -23 % | no calculado |
| Prefill tok/s, documento 1k | 8.078,0 | +4 % | no calculado |
| Prefill tok/s, documento 2k | 7.795,2 | -1 % | no calculado |
| Prefill tok/s, documento 8k | 8.185,2 | +15 % | no calculado |
| Prefill tok/s, documento 16k | 6.121,0 | +3 % | no calculado |
| Prefill tok/s, documento 32k | 2.982,3 | -39 % | no calculado |
| 4 streams, decode agregado | no medido | no medido | no disponible |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable | no disponible |

Notas metodológicas: los valores son la mediana de 6 sesiones (mediana de muestras por sesión: 3 muestras para `decode_32k` y `prefill_8k`, 4 para `decode_2k`, 1 para el resto). Loom se cronometra desde el cliente y llama.cpp desde su servidor. Argumentos de llama.cpp ROCm: `-ngl 99 -cram 0 -c 65536 -np 1`. Un margen dentro de ±3 % se considera empate. Medición del 2026-12-15 en el runner `X2-LA03-S04-D02`. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la model card; con cuantización Q4_K_M y 1,2B de parámetros, el peso del modelo se sitúa en el rango de ~0,7-0,8 GB, más la memoria del pool de ejecución (reservado de forma fija con `--pool_backing=fixed`).
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), medido en AMD DevLab Dispatch Strix Halo a 85 W.
- GPU recomendadas: no se indican otras; el paquete está construido contra `ROCm/hrx-system` y se sirve con `--device=amdgpu://`, por lo que requiere hardware AMD con ROCm.
- Cabe en GPU de consumo: sí, en términos de tamaño de pesos; la compatibilidad concreta depende del soporte de Loom sobre el dispositivo AMD, no de la VRAM.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descargar el paquete y Lemonade como cliente (aunque la model card advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servir estos programas).
- Latencia y throughput: 228,5 tok/s de decodificación en prompt corto, 209,0 tok/s a 2k y 120,9 tok/s a 32k; prefill entre 2.982 y 8.185 tok/s según longitud del documento, sobre Strix Halo a 85 W.
- Concurrencia: 1 petición simultánea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| `loom-draft/bartowski-LiquidAI_LFM2.5-1.2B-Instruct-loom` | 1,2B | 40.960 tokens (preajuste Loom) | MIT | `.loom` + `model.json`, `loom-serve` sobre ROCm | Paquete draft; requiere build concreta de `loom-serve` |
| `bartowski/LiquidAI_LFM2.5-1.2B-Instruct-GGUF` | 1,2B | no disponible | MIT (heredada) | GGUF (Q4_K_M y otras) | Checkpoint base sin modificar; se sirve con llama.cpp u otros motores GGUF |
| llama.cpp ROCm `llamacpp-rocm/b1408` (motor, no modelo) | n/a | 65.536 configurado en la comparativa | n/a | binario llama.cpp | Referencia de rendimiento en la comparativa; márgenes entre -39 % y +15 % frente a Loom |

No se dispone de datos en la información proporcionada para comparar con otros modelos de 1,2B de la misma categoría (por ejemplo, alternativas de LiquidAI u otros fabricantes) en parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de `loom-port` `40c6eb6cf9` y no pueden servirse con `hrx-loom` 0.3.0 publicado ni con Lemonade; es necesario compilar `loom-serve` desde ese commit.
- Correctitud sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card; no hay verificación publicada frente a la referencia de llama.cpp.
- Rendimiento inferior a llama.cpp en contextos largos: -23 % en decodificación a 32k y -39 % en prefill de 32k, lo que desaconseja su uso en cargas con documentos muy extensos.
- Concurrencia limitada a 1 petición: no apto para servicios con múltiples usuarios simultáneos.
- Tool calling no determinado: no hay evidencia de soporte de function calling, por lo que no debe asumirse en pipelines de agentes.
- Sin decodificación especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo.
- Sin capacidades multimodales: no admite imagen ni audio.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe.
- Sesgos y alucinación: no hay información publicada sobre sesgos del modelo base ni sobre tasas de alucinación; al ser un modelo de 1,2B, cabe esperar menor fiabilidad factual que en modelos mayores, aunque no hay datos que lo cuantifiquen.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base de LiquidAI y del checkpoint GGUF de bartowski antes de redistribuir.
- Hardware restringido: el paquete está orientado a AMD ROCm y medido en Strix Halo; no hay evidencia de funcionamiento en GPUs NVIDIA ni en CPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/bartowski-LiquidAI_LFM2.5-1.2B-Instruct-loom
- Checkpoint GGUF base: https://huggingface.co/bartowski/LiquidAI_LFM2.5-1.2B-Instruct-GGUF
- Generador `loom-port`: https://github.com/loom-fun/loom-port
- Commit concreto de `loom-port`: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Runtime `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/49466694778
