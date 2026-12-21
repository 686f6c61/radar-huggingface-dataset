# loom-draft/unsloth-Muse-Glimmer-30B-loom

## Resumen

`loom-draft/unsloth-Muse-Glimmer-30B-loom` es un paquete de despliegue para el runtime AMD Loom, publicado por el usuario `loom-draft`, que empaqueta el checkpoint GGUF `Muse-Glimmer-30B-UD-Q4_K_XL.gguf` de `unsloth/Muse-Glimmer-30B-GGUF` en forma de programas `.loom` y una tarjeta `model.json`. No es un modelo entrenado desde cero ni un fine-tune: es una conversión de formato generada automáticamente con la herramienta `loom-port` (sin LLM en el bucle) para ejecutar el GGUF original sobre GPUs AMD mediante el stack `hrx-system`/`hrx-loom`.

El paquete está orientado a hardware AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151) y expone un servidor compatible con la API OpenAI (`/v1/chat/completions`). Su relevancia es de nicho: permite ejecutar un modelo de 30B cuantizado en Q4_K_XL sobre GPUs integradas AMD sin pasar por llama.cpp, aunque el propio autor lo marca como runtime en estado draft y con la mayoría de las puertas de verificación sin medir todavía.

El repositorio ocupa 0,1 GB, tiene 297 descargas y 0 likes, y se publicó el 15 de diciembre de 2026 (última actualización el 19 de diciembre de 2026). La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del GGUF base `unsloth/Muse-Glimmer-30B-GGUF`) |
| Parametros totales | 30B (según el nombre del checkpoint base; no se detalla en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (límite del preset de Loom) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF cuantizado dinámicamente; único formato empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` + `weights.loom`; incluye `tokenizer.json` y `llm_config.json` |
| Concurrencia | 1 petición concurrente |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |
| Runtime | hrx-loom / loom-serve (draft, commit `85a695125d` de loom-port) |
| Hardware objetivo | AMD Strix Halo (gfx1151), Ryzen AI Max+ 395 |

## Arquitectura y entrenamiento

La ficha no describe la arquitectura interna del modelo base: solo indica que se parte del GGUF `Muse-Glimmer-30B-UD-Q4_K_XL.gguf` de `unsloth/Muse-Glimmer-30B-GGUF` (revisión `faa5b02`) y que los programas `.loom` se generan con `loom-port` a partir de `llm_config.json`, sin modificar los pesos. No hay información sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento.

La innovación técnica del paquete no está en el modelo sino en el runtime: Loom compila kernels específicos para la GPU destino y los expone mediante `loom-serve`, con opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elástico). La tarjeta menciona que el modelo original soporta entrada de imagen, pero Loom no la implementa.

## Capacidades

- Generación de texto conversacional mediante API estilo OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición y hasta 4.096 tokens de salida.
- Tool calling / function calling: estado "no determinado" en la tabla de características del autor.
- Razonamiento / modo thinking: marcado como "no aplicable" en este paquete.
- Decodificación especulativa: marcada como "no aplicable".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada/salida de audio: no aplicable.
- Multilingüismo: no disponible (no se declaran idiomas).
- Concurrencia: limitada a 1 petición simultánea.

## Casos de uso

- Asistente conversacional local en un equipo con Ryzen AI Max+ 395: el paquete se instala con `lemonade pull` o `loom-fetch` y sirve un endpoint `/v1/chat/completions` en `127.0.0.1:8080`, adecuado para prototipos de chat privado sin GPU dedicada.
- Evaluación de la pila Loom frente a llama.cpp: el autor define puertas de verificación (`golden`, `compare`, `kl`, `sampling`, `logits`, `decision`) que permiten comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF.
- Procesamiento de documentos de hasta 40k tokens: el límite de contexto por petición permite resumir o extraer información de contratos, informes o transcripciones largas en una sola llamada, siempre que la salida quepa en 4.096 tokens.
- Integración en pipelines de desarrollo con API compatible OpenAI: al exponer el esquema estándar, se puede apuntar un cliente existente al servidor local sin reescribir el código de integración.
- Banco de pruebas de cuantización Q4_K_XL: útil para medir degradación de calidad de una cuantización dinámica de 30B en hardware AMD integrado antes de decidir un despliegue mayor.
- Experimentación con runtimes alternativos en ROCm: el paquete sirve como caso de estudio de compilación de kernels y de gestión de memoria (`--pool_backing=fixed`) en GPUs gfx1151.
- Desarrollo de agentes de un solo hilo: con concurrencia 1 y tool calling "no determinado", solo es viable para prototipos de agentes secuenciales, no para cargas multi-usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La sección de rendimiento frente a llama.cpp en Strix Halo indica explícitamente que "the results for this package are not yet re-measured", y todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible en la ficha; el checkpoint es un GGUF de 30B en Q4_K_XL y el repositorio empaquetado ocupa 0,1 GB (los pesos se descargan aparte desde `unsloth/Muse-Glimmer-30B-GGUF`).
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).
- GPU consumer: no se mencionan NVIDIA ni otras GPUs; el runtime es específico de AMD/ROCm.
- Despliegue: `lemonade pull loom-draft/unsloth-Muse-Glimmer-30B-loom`, o bien `pipx install "hrx-loom[hf]==0.3.0"` seguido de `loom-fetch` y `loom-serve`. La versión publicada de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavía; hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles (no re-medidos).
- Concurrencia máxima: 1 petición simultánea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Muse-Glimmer-30B-loom` | 30B | 40.960 tokens | `.loom` (desde GGUF Q4_K_XL) | MIT | Runtime draft para AMD Strix Halo; puertas de corrección sin medir |
| `unsloth/Muse-Glimmer-30B-GGUF` | 30B | no disponible en esta ficha | GGUF (incluye UD-Q4_K_XL) | no disponible en esta ficha | Checkpoint de origen; ejecutable con llama.cpp |
| llama.cpp sobre el mismo GGUF | 30B | según configuración | GGUF | MIT (llama.cpp) | Referencia usada por las puertas `golden` y `compare` de Loom |

No se dispone de datos de rendimiento comparado entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Runtime en estado draft: los programas provienen de loom-port `85a695125d` y no funcionan con hrx-loom 0.3.0 ni con Lemonade publicados; requieren compilar `loom-serve` desde ese commit.
- Todas las puertas de corrección están sin re-medir en Strix Halo; no hay evidencia registrada de que la salida coincida con la referencia de llama.cpp.
- Tool calling, sampling y otras capacidades figuran como "no determinado".
- Sin soporte de entrada de imagen en Loom, aunque el modelo upstream la tenga.
- Concurrencia limitada a 1 petición y salida máxima de 4.096 tokens, lo que restringe cargas de producción multi-usuario.
- No se declaran idiomas soportados; no se puede asumir cobertura multilingüe sin verificar el modelo base.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la ficha.
- La licencia MIT se declara en la ficha, pero conviene verificar la licencia del checkpoint base `unsloth/Muse-Glimmer-30B-GGUF` antes de uso comercial, ya que no se reproduce aquí.
- Dependencia de hardware AMD gfx1151; no hay soporte documentado para otras GPUs.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-Muse-Glimmer-30B-loom
- Checkpoint base: https://huggingface.co/unsloth/Muse-Glimmer-30B-GGUF
- Runtime hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
