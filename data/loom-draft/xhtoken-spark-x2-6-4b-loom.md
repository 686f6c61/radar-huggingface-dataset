# loom-draft/XHToken-Spark-X2.6-4B-loom

## Resumen

XHToken-Spark-X2.6-4B-loom es un paquete de despliegue en formato Loom para el checkpoint GGUF `Spark-X2.6-4B-Q4_K_M.gguf`, publicado por el usuario `loom-draft` y derivado del modelo base `XHToken/Spark-X2.6-4B-GGUF`. No se trata de un modelo entrenado desde cero, sino de una conversión del GGUF original a programas `.loom` y una tarjeta `model.json` generados con la herramienta `loom-port` (sin intervención de un LLM en el proceso), orientada a su ejecución en GPUs AMD mediante el runtime `hrx-loom` y el ecosistema Loom.

El paquete declara 40.960 tokens de contexto por petición, un máximo de 4.096 tokens de salida y una concurrencia de una sola petición simultánea. La licencia es MIT y el modelo base tiene 4B parámetros según su nomenclatura. Es relevante ahora porque documenta un flujo de portado de GGUF a un runtime alternativo para hardware AMD (en concreto Strix Halo, gfx1151), aunque el propio autor advierte de que se trata de un runtime en estado draft y de que las mediciones de rendimiento y las puertas de corrección todavía no se han vuelto a medir.

La información disponible sobre arquitectura interna, datos de entrenamiento y capacidades del modelo base es muy escasa: la model card se centra en el empaquetado y la ejecución, no en las características del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4B (según nomenclatura del modelo base; no confirmado en la card) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (checkpoint GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y programas `.loom` / `weights.loom` generados |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Runtime | hrx-loom / loom-serve (versión draft, commit `40c6eb6cf9`) |
| Hardware objetivo | AMD gfx1151 (Strix Halo) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base `XHToken/Spark-X2.6-4B-GGUF`: la model card no describe si es un transformer denso, MoE o híbrido, ni detalla datos de entrenamiento, número de tokens, composición del dataset o si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se indica ninguna innovación técnica del modelo subyacente.

Lo que sí documenta la card es el proceso de portado: el GGUF original (commit `d9c78aa`) se transforma mediante `loom-port` en programas `.loom` y un fichero `weights.loom`, junto con `tokenizer.json`, `llm_config.json`, `info.json`, `REPORT.md` y un `model.json` con ficheros fuente fijados por sha256. El paquete se generó contra ROCm/hrx-system en el commit `4804a0259e` con backports del runtime de loom-port, y requiere compilar `loom-serve` desde ese mismo commit porque las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servir estos programas. El autor marca explícitamente el runtime como draft.

## Capacidades

- Generación de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición y hasta 4.096 tokens de salida.
- Tool calling: estado "no determinado" en la tabla de características.
- Razonamiento / thinking: estado "no determinado" (la card menciona reasoning y reasoning effort sin confirmar).
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed): estado "no determinado".
- Capacidades multilingües: no disponible.
- Concurrencia: una única petición simultánea.

## Casos de uso

- Inferencia local en GPUs AMD Strix Halo (gfx1151): el paquete está diseñado específicamente para ejecutarse en Ryzen AI Max+ 395 mediante `loom-serve` o Lemonade, lo que permite desplegar un modelo de 4B en cuantización Q4_K_M en hardware de consumo AMD sin depender de CUDA.
- Sustitución de llama.cpp en entornos ROCm: el paquete incluye puertas de corrección (`golden`, `compare`, `kl`, `sampling`, `logits`) pensadas para verificar que la salida de Loom coincide token a token con la referencia de llama.cpp sobre el mismo GGUF; es adecuado para equipos que quieran validar un runtime alternativo antes de migrar.
- Documentos largos de hasta 32k tokens: las puertas `golden` y `kl` se definen sobre documentos de 1k a 32k tokens, por lo que el modelo está pensado para tareas de resumen o preguntas sobre documentos extensos dentro de su ventana de 40.960 tokens.
- Integración vía API OpenAI: el endpoint `/v1/chat/completions` permite conectar el modelo a clientes y frameworks que ya hablan el protocolo OpenAI, sin adaptadores propios.
- Experimentación con el ecosistema Loom: el paquete sirve como referencia reproducible (ficheros fijados por sha256, `REPORT.md` con comandos y valores) para desarrolladores que quieran portar otros GGUF a Loom con `loom-port`.
- Evaluación de corrección de kernels: las puertas `kernel_tests` comparan los kernels generados contra implementaciones de referencia, lo que resulta útil para validar la generación automática de código de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La card indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo "no se han vuelto a medir" y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Una puerta sin ejecución registrada no aporta evidencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint es Q4_K_M de un modelo de 4B, pero la card no publica cifras de memoria.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), único hardware mencionado.
- GPU de consumo: el hardware objetivo es un APU de consumo AMD; no se indica compatibilidad con NVIDIA ni con otras GPUs AMD.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `40c6eb6cf9` de loom-port) y Lemonade (`lemonade pull loom-draft/XHToken-Spark-X2.6-4B-loom`). Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavía.
- Latencia y throughput: no disponibles; las mediciones no se han vuelto a medir.
- Ajustes relevantes: `completion_spin_ns=4294967295` activa espera activa para completiones de GPU (consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` reserva el pool de memoria por adelantado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| XHToken-Spark-X2.6-4B-loom | 4B (según nomenclatura) | 40.960 tokens | MIT | GGUF + `.loom` | Runtime Loom draft, solo AMD gfx1151 |
| XHToken/Spark-X2.6-4B-GGUF | 4B (según nomenclatura) | no disponible | no disponible | GGUF | Modelo base del que deriva este paquete |
| llama.cpp (referencia) | no aplica | no disponible | MIT | GGUF | Runtime de referencia usado en las puertas de corrección |

No se dispone de datos de rendimiento comparativos entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron contra un commit concreto de ROCm/hrx-system y no funcionan con hrx-loom 0.3.0 ni con Lemonade publicados; es necesario compilar `loom-serve` desde el commit indicado.
- Sin evidencia de corrección: todas las puertas de corrección y las mediciones de rendimiento figuran como no re-medidas, por lo que no hay garantía publicada de paridad con llama.cpp.
- Capacidades sin determinar: tool calling, razonamiento, effort de razonamiento y muestreo aparecen como "not determined".
- Concurrencia limitada a una petición simultánea, lo que restringe su uso en servicios con carga concurrente.
- Contexto máximo de 40.960 tokens por petición y salida máxima de 4.096 tokens.
- Sin soporte de imagen ni audio.
- Idiomas soportados no disponibles.
- Sesgos y riesgo de alucinación: no documentados en la información disponible.
- Licencia MIT en el paquete; las condiciones del modelo base no se detallan en la card.
- Hardware restringido: solo se menciona AMD gfx1151 (Strix Halo); no hay información sobre otros aceleradores.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/XHToken-Spark-X2.6-4B-loom
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Herramienta loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
