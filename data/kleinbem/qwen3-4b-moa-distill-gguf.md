# kleinbem/Qwen3-4B-MoA-Distill-GGUF

## Resumen
`kleinbem/Qwen3-4B-MoA-Distill-GGUF` es un ajuste fino del modelo base `Qwen/Qwen3-4B` publicado por el usuario kleinbem, orientado a tareas de razonamiento sobre SQLite verificado por ejecucion y a flujos para LLM en el borde: se distribuye como GGUF (Q4_K_M) y se serve con llama.cpp y con el servidor mesh-llm en losetas Jetson Orin Nano y sobre ese perfil de memoria reducido.En cuanto a la metodologia, el modelo se ha obtenido mediante destilacion de un Mixture-of-Agents (`MoA`) local acotado al nodo, combinando un ajuste fino QLoRA de SFT (146 filas, sin frases perdidas por longitud) y una etapa posterior de DPO con pares de preferencia (118 pares derivados de capturas del comite #3298). El resultado se fusiona en BF16 SafeTensors, se convierte con `convert_hf_to_gguf.py` y se cuantiza con `llama-quantize Q4_K_M`. Esta en el centro del interes actual por dos razones: es un artefacto pequeno (repo de 2.8 GB) y en tres ejecuciones (A10G y Orin Nano) se ha evaluado de extremo a extremo sin modificar `mesh-llm serve`, con ganancias declaradas de hasta +34 puntos porcentuales en la tasa de exito estricto frente al modelo base en el split de evaluacion de 50 muestras. El modelo mantiene la ventana de contexto y las capacidades de Qwen3-4B (no se aportan datos nuevos de arquitectura o contexto en la informacion disponible) y hereda la licencia Apache-2.0 del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-4B) con adaptacion QLoRA/DPO y destilacion Mixture-of-Agents; no disponible la configuracion detallada |
| Parametros totales | no disponible (no se ha verificado el recuento de parametros; el repo ocupa 2.8 GB y el GGUF principal 2.53 GiB) |
| Parametros activos | no disponible (no es una arquitectura MoE) |
| Longitud de contexto | no disponible (se usa `max_seq_len=2048` en el entrenamiento) |
| Tipos de cuantizacion | Q4_K_M (artefacto GGUF incluido); `Q6_K` fue usado para `output.weight` durante la conversion; no se listan otras cuantizaciones del repo |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M) y SafeTensors (fusibles BF16, ademas de `adapter/` PEFT LoRA en SafeTensors) |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen3-4B`, un transformer de la familia Qwen3, y se ajusta sobre captures verificadas por ejecucion de comite (#3298) y pares DPO de preferencias worker-draft. La etapa 1 (QLoRA SFT) se ejecuto en NVIDIA L4 con 146 filas sin descartes a `max_seq_len=2048`, rango `r=16`, alpha `32`, 76 pasos en 559.53 s, pico de VRAM de 3718.2 MiB y loss final 0.3837. La etapa 2 fue DPO con 118 pares sin descartes, `beta=0.25`, `lr=5e-6`, una epoca, 15 pasos en 316.45 s, pico de VRAM 4584.3 MiB y loss final 0.5370. Los pesos LoRA se fusionan en BF16 SafeTensors con `lm_head.weight` empatado materializado (paridad de 399 tensores), se convierten con el script de llama.cpp y se cuantizan a Q4_K_M. La reproducibilidad se comprobo con `mesh-distill 0.8.0` y `mesh-llm 0.81.0` en A10G (24 GiB) y en Jetson Orin Nano (8 GB de RAM unificada), con entorno `torch 2.6.0+cu124`, `transformers 4.57.6`, `peft 0.22.0`, `trl 0.29.1` y `bitsandbytes 0.51.0`. El proceso de destilacion mixta de agentes busca comprimir el comportamiento de un profesor MoA en un modelo 4B ejecutable en el borde, sin pasar por un modelo de referencia remoto en tiempo de inferencia.

## Capacidades
- Generacion de texto conversacional en ingles, con plantilla de chat incluida en `adapter/chat_template.jinja`.
- Razonamiento sobre tareas de SQLite y operaciones de flota/CLI, verificadas por ejecucion en el conjunto de prueba de la mo de card.
- Formato de salida y estilo valorados con una metrica especifica (Style / format, 0-40), con 40.0/40 en control y eval.
- Adherencia a tierra (grounding violations 0.0% en control y eval).
- Capaz de ejecutarse a traves de `mesh-llm serve` sin modificaciones, con compatibilidad con endpoints y pipeline `text-generation`.
- Capacidad multilingue: la model card solo declara ingles; no se documentan otras lenguas.
- Capacidades de tool calling, function calling, agentes o multi-step reasoning: no disponibles en la informacion proporcionada (la model card no las detalla, aunque las tareas de razonamiento sobre CLI y SQLite implican uso de herramientas).
- Etiquetas think: no se documentan en la model card.

## Casos de uso
- Razonamiento sobre SQLite con verificacion de ejecucion en despliegues de borde: el modelo se sirve con `mesh-llm serve` en un Jetson Orin Nano (8 GB) y permite ejecutar consultas SQL validas contra una base local sin conexion a la nube, gracias a la mejora de +34 p.p. en tasa de exito estricto respecto al base Qwen3-4B.
- Asistencia en operaciones de flota y CLI: los datos de control y eval miden razonamiento/CLI (0-60) y tasa de escalada local (28% en el tuning frente a 70% en el base), por lo que es adecuado para tareas de gestion de sistemas con escalado selectivo a modelos mayores.
- Destilacion reproducible como referencia: con el pipeline `mesh-distill 0.8.0` y los scripts publicados en `Mesh-LLM/distill-plugin`, el artefacto sirve de ejemplo para crear ajustes QLoRA+DPO de 4B sobre datos de comite y desplegarlos en GPU de consumo o en losetas.
- Anclaje de salidas en entornos sensibles a alucinacion: el modelo mantiene 0.0% de violaciones de grounding en los splits control y eval, reforzado con DPO frente al base, aplicable a entornos donde las respuestas deben ceñirse a contexto y no inventar.
- Extraccion y validacion de datos estructurados en pipelines internos (ETL con SQL): tareas de transformacion y consultas sobre tablas locales, con estilo/format 40/40 que simplifica el parseo posterior.
- Ejecucion embebida en dispositivos restringidos: su tamano de 2.53 GiB y cuantizacion Q4_K_M encajan en 8 GB unificados, permitiendo inferencia local a p50 de ~14.8 s en Orin Nano en el split eval, sin GPU dedicada.
- Personalizacion de un modelo base en dominios acotados: el par `adapter/` PEFT LoRA y los scripts publicados permiten reproducir el entrenamiento sobre nuevos datos de comite con `mesh-distill 0.8.0`.

## Benchmarks y rendimiento
Datos declarados por el autor (no verificados) para `Execution-Verified SQLite Reasoning (Held-Out Fleet Ops)` sobre el split `test` de `kleinbem/mesh-moa-distill-v0`:

| Conjunto | Metrica | Base | Tuned | Delta | Profesor MoA |
|---|---|---:|---:|---:|---:|
| Eval (n=50) | Tasa de exito estricta (%) | 2.0 | 36.0 | +34.0 pp | 58.0 |
| Eval (n=50) | Style / format (0-40) | 40.0 | 40.0 | +0.0 | 35.2 |
| Eval (n=50) | Reasoning / CLI (0-60) | 7.6 | 29.6 | +22.0 | 42.4 |
| Eval (n=50) | Grounding violations (%) | 0.0 | 0.0 | +0.0 pp | 0.0 |
| Eval (n=50) | Local escalation rate (%) | 70.0 | 28.0 | -42.0 pp | 20.0 |
| Eval (n=50) | Latencia p50 (ms) | 15311.5 | 14841.8 | -469.7 ms | 26281.0 |
| Eval (n=50) | Latencia p95 (ms) | 22922.5 | 23109.9 | +187.4 ms | 32950.8 |
| Control (n=10) | Tasa de exito estricta (%) | 100.0 | 100.0 | +0.0 pp | 100.0 |
| Control (n=10) | Reasoning / CLI (0-60) | 60.0 | 60.0 | +0.0 | 60.0 |

Parada `eval` (Tuned vs Base): 31 ganadas / 4 perdidas / 15 empates. Veredicto del autor: `GO` (razonamiento y paso estricto PASS, sin regresion en control ni grounding).

Reproducibilidad cruzada (`mesh-distill 0.8.0` y `mesh-llm 0.81.0`, artefacto Q4_K_M):

| Artefacto | A10G (24 GB): Strict / Reasoning / Esc. | Jetson Orin Nano (8 GB): Strict / Reasoning / Esc. | p50 en Orin |
|---|---|---|---|
| Base Qwen3-4B | 8.0% (4/50) / 10.0 / 66.0% | 2.0% (1/50) / 7.2 / 68.0% | 13.3 s |
| v4.1 DPO (publicado en `main`) | 36.0% (18/50) / 28.4 / 32.0% (`GO`, 5/5) | 36.0% (18/50) / 26.4 / 42.0% (`GO`, 5/5) | 14.8 s |
| v0.8 DPO (reprod. en A10G) | 40.0% (20/50) / 31.2 / 28.0% (`GO`, 5/5) | 26.0% (13/50) / 25.6 / 30.0% (`GO` vs Base, `NO-GO` vs v4.1) | 14.4 s |

Todas las ejecuciones: 100.0% de retencion en control, 0.0% de violaciones de grounding y 0 errores de peticion.

## Requisitos de hardware
- VRAM estimada para inferencia: el repo ocupa 2.8 GB y el GGUF principal `Qwen3-4B-v41-dpo-Q4_K_M.gguf` tiene 2.53 GiB (2716068352 bytes); es adecuado para 8 GB de RAM unificada o VRAM.
- GPU recomendadas: NVIDIA L4 (entrenamiento: 3718.2 MiB de pico en SFT y 4584.3 MiB en DPO), A10G (24 GiB) y Jetson Orin Nano (8 GB, evaluacion de inferencia); las pruebas de reproducibilidad cubren `sm_86` y `sm_87`.
- Consumo: 8 GB de RAM unificada en Orin Nano; validado en el borde sin GPU dedicada.
- Opciones de despliegue: `llama.cpp` (convertido con `convert_hf_to_gguf.py` y cuantizado con `llama-quantize`), `llama-cpp` para Python y `mesh-llm serve` (sin modificaciones), compatible con endpoints de `text-generation`.
- Latencia y throughput: en el split eval, p50 de 14841.8 ms y p95 de 23109.9 ms para el tuned; en control, p50 de 1088.3 ms y p95 de 3349.6 ms. En Orin Nano, p50 de ~14.8 s (14.4 s en la repro v0.8). El profesor MoA es mas lento (p50 26281.0 ms, p95 32950.8 ms), lo que evidencia el ahorro de latencia del distilado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kleinbem/Qwen3-4B-MoA-Distill-GGUF | no disponible (heredado de 4B) | no disponible | 36.0% estricto en eval SQLite; 0% grounding | apache-2.0 | GGUF + SafeTensors en HF; 617 descargas |
| Qwen/Qwen3-4B (base) | 4B (no verificado en la info) | no disponible | 2.0% estricto en eval SQLite; escalation 70% | apache-2.0 | HF hub |
| kleinbem/Qwen3-4B-Edge-GGUF | no disponible | no disponible | Suite de cuantizacion base (no detallada) | apache-2.0 | HF hub, citado como suite base |
| Profesor MoA (`mesh`) | no disponible (comite de agentes) | no disponible | 58.0% estricto en eval; p50 26281.0 ms | no disponible | interno (`mesh-llm serve`) |

## Limitaciones y advertencias
- Solo declara ingles (`language: en`); no se documentan capacidades multilingues ni otras lenguas.
- Contexto: no se publica la longitud de contexto efectiva; el entrenamiento ha usado `max_seq_len=2048`, lo que limita el rendimiento en entradas mas largas.
- Rendimiento modular: la tasa de exito estricto en eval (36.0%) esta por debajo del profesor MoA (58.0%) y por debajo de la repro v0.8 en A10G (40.0%); el trade-off de menor latencia tiene un coste de calidad.
- Riesgo de alucinacion presente: aunque las violaciones de grounding marcan 0.0% en el conjunto de prueba del autor, el uso fuera de ese dominio no esta garantizado.
- Metrica autoinformeada: los resultados son declarados por el autor, `verified: false` en el model-index, y corresponden a 50 muestras de eval y 10 de control.
- Licencia: apache-2.0 permite uso comercial, pero el modelo deriva de Qwen3-4B, cuyas condiciones de origen deben verificarse.
- Almacenamiento y descarga: el repo es de 2.8 GB y el GGUF principal de 2.53 GiB; no hay otros formatos de cuantizacion en el repo.
- Compatibilidad: las pruebas de servicio se han hecho con `mesh-llm serve` y llama.cpp; los pipelines estandar de transformers requieren cargar SafeTensors o adaptar el GGUF con llama-cpp.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kleinbem/Qwen3-4B-MoA-Distill-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de destilacion y telemetria: https://huggingface.co/datasets/kleinbem/mesh-moa-distill-v0
- Suite base de cuantizacion: https://huggingface.co/kleinbem/Qwen3-4B-Edge-GGUF
- Plugin de entrenador y verificador Rust: https://github.com/Mesh-LLM/distill-plugin
- Seguimiento upstream Mesh-LLM: https://github.com/Mesh-LLM/mesh-llm/issues/2575
- Seguimiento upstream Mesh-LLM: https://github.com/Mesh-LLM/mesh-llm/issues/1923
- Pull request relacionado: https://github.com/Mesh-LLM/mesh-llm/pull/3298
