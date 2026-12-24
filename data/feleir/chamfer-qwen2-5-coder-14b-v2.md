# Feleir/chamfer-qwen2.5-coder-14b-v2

## Resumen

Chamfer-Qwen2.5-Coder-14B-v2 es una adaptación de Qwen2.5-Coder-14B publicada por Feleir, empaquetada en formato MLX y cuantizada con un esquema sensible `mixed_3_4` que ocupa 6,41 GiB. El punto de partida es el checkpoint `Feleir/chamfer-qwen2.5-coder-14b-mixed34`, sobre el que se aplicó un ajuste QLoRA con ORPO de 120 pasos, pensado para ejecutarse íntegramente en un Apple M2 de 16 GB.

El objetivo del autor es ofrecer un modelo de programación de 14B parámetros ajustado a partir de trayectorias de codigo abiertas y estrictamente descontaminadas (commits de Rust, Python, TypeScript y C, más instrucciones de Magicoder-OSS-Instruct), con foco explícito en Rust seguro y Python, y con soporte de decodificación especulativa en Mac. Su relevancia es práctica: demuestra que es posible el ajuste fino de un 14B en hardware Apple de 16 GB manteniendo la huella de memoria original de la cuantización binaria mezclada.

El repo pesa 6,9 GB y solo contiene el checkpoint MLX fusionado (adapter LoRA ya integrado en los pesos). No hay información publicada sobre ventana de contexto, idiomas o benchmarks generales más allá de las verificaciones recogidas en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (modelo base Qwen2.5-Coder-14B), ajustado con LoRA rango 8 y ORPO |
| Parametros totales | 14B (heredados del modelo base Qwen2.5-Coder-14B; recuento sin verificar en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del Qwen2.5-Coder-14B base, no declarada en la ficha) |
| Tipos de cuantizacion | mixed_3_4 (sensibilidad 3/4 bits, 6,41 GiB); top 6 capas `q/v/o/down` en 4 bits en el ajuste LoRA |
| Idiomas soportados | no disponible (entrenado sobre Rust, Python, TypeScript y C) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería `mlx`), checkpoint fusionado con el adapter LoRA |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer denso Qwen2 de la familia Qwen2.5-Coder-14B. Sobre el checkpoint cuantizado `mixed_3_4` del propio autor se entrenó un adapter LoRA de rango 8 aplicado a las top 6 capas límite de 4 bits (`q`, `v`, `o` y `down`), con un objetivo ORPO (Odds Ratio Preference Optimization) que combina ajuste supervisado y preferencia en un solo objetivo. El entrenamiento se realizó en dispositivo (on-device, 16 GB Apple M2) durante 120 pasos, con un pico de 9,21 GB de RAM Metal, pérdida de 0,3494 a 0,2527, regresión de forward-KL respecto al anclaje de 0,00000 nats y norma de Frobenius máxima de 0,00479. El adapter fue fusionado preservando exactamente la huella `mixed_3_4` de 6,413 GiB.

El corpus de entrenamiento son 490 trayectorias de programación públicas, estrictamente descontaminadas: commits de `bigcode/commitpackft` en Rust, Python, TypeScript y C, e instrucciones de `ise-uiuc/Magicoder-OSS-Instruct-75K`. El autor declara "zero-overfit" pero no se detalla la composición exacta por lenguaje ni el número de tokens procesados. El modelo se usa en el runtime Chamfer con un modelo especulativo drafter gemelo `Qwen2.5-Coder-0.5B-Instruct-4bit`, lo que permite alcanzar 20,32 tok/s agregados (23,43 tk/s de pico) con 7,24 GB de RAM Metal total.

## Capacidades

- Generación de código en Rust, Python, TypeScript y C (los cuatro lenguajes del corpus de ajuste), con énfasis en Rust seguro (`0 unsafe` declarado en los tests de verificación).
- Razonamiento de edición sobre repositorios (Aider Polyglot) y traducción C a Rust (CRUST-Bench).
- Generación de instrucciones de código siguiendo trayectorias de instrucción tipo Magicoder-OSS-Instruct.
- Ejecución local en Apple Silicon (MLX) con cuantización 3/4 bits mixta y memoria contenida.
- Decodificación especulativa con drafter 0.5B (según la model card, con 0,27 GiB adicionales).
- Tool calling y function calling: no disponible (no se declara en la model card; el base Qwen2.5-Coder sí los soporta, pero no está verificado en este ajuste).
- Modo de razonamiento extendido: no disponible.
- Multilingüe: no disponible (no se declaran idiomas explícitos).
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Asistente de código en un portátil Mac: el modelo cabe en 6,41 GiB de RAM Metal y corre con MLX en un M2 de 16 GB, lo que permite autocompletado, refactorización y generación de tests sin conexión externa.
- Migración de C a Rust seguro: el ajuste se verificó en CRUST-Bench con 0/4 → 1/4 de `cargo check` y 0/4 → 2/4 en pasos de módulo (`tableau.rs`, `decrypt.rs`), útil para generar borradores de traducción que un desarrollador revisa y compila.
- Edición asistida con Aider: verificado en Aider Polyglot (`python::affine-cipher`, Pass@1 1/6, 94,0/100) con reducción de tiempo de pared del 34,2 %, adecuado para tareas de edición de archivos completos en un pipeline local.
- Ajuste fino personalizado on-device: el procedimiento QLoRA (rango 8, top 6 capas, 9,21 GB de pico, 120 pasos) sirve como receta reproducible para adaptar un 14B a datos propios en Apple Silicon sin GPU dedicada.
- Evaluación de cuantización sensible: la combinación `mixed_3_4` y la verificación de forward-KL (0,00000 nats) permiten usar este repo como referencia para calibrar cuantización 3/4 bits en modelos de 14B con mínima deriva.
- Generación de código en pipelines de datos: el checkpoint fusionado se puede usar en scripts de MLX/Swift para sintetizar commits o instrucciones de Rust/Python/TS/C sobre grandes lotes, a 20–23 tok/s con speculative decoding.
- Investigación en ORPO: la ficha documenta una combinación LoRA+ORPO reproducible sobre un modelo cuantizado, útil para experimentos de preferencia con bajo presupuesto de memoria.

## Benchmarks y rendimiento

Resultados declarados en la model card (evaluaciones held-out contra el `14b-mixed34` sin ajustar):

| Benchmark | Metrica | Sin ajustar | v2 | Observaciones |
|---|---|---|---|---|
| Aider Polyglot (N=6) | Pass@1 | no disponible | 1/6 (16,7%) | `python::affine-cipher`, 94,0/100; tiempo de pared −34,2% (1.173 s → 771 s) |
| CRUST-Bench (N=4, C → Rust seguro) | `cargo check` | 0/4 | 1/4 | caso `leftpad`, 0 `unsafe` |
| CRUST-Bench (N=4, C → Rust seguro) | pasos de módulo | 0/4 | 2/4 | `tableau.rs` y `decrypt.rs` (`libbeaufort`) |
| Speculative decoding | Throughput | no disponible | 20,32 tok/s (23,43 de pico) | drafter 0.5B 4-bit, 7,24 GB RAM Metal total |

No hay resultados publicados de MMLU, HumanEval, GSM8K u otros benchmarks estandar en la información disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: 6,41 GiB para los pesos `mixed_3_4` en MLX; pico de 9,21 GB de RAM Metal medido durante el entrenamiento QLoRA y 7,24 GB totales con speculative decoding activo.
- Hardware probado: Apple M2 de 16 GB (memoria unificada). Es el único hardware que consta en la ficha.
- GPUs CUDA (A100, H100, RTX 4090): no disponible; el repo está en formato MLX, orientado a Apple Silicon, y no hay indicios de versiones GGUF/GPU publicadas.
- En consumer GPU: no consta. Cabría en principio en una GPU con ≥8 GB por el tamaño del repo (6,9 GB), pero no hay checkpoint GGUF ni declaración al respecto.
- Despliegue: runtime Chamfer (`chamfer --model vllm/chamfer-qwen2.5-coder-14b-v2`, con flag `--speculative`) y ecosistema MLX (`mlx_lm`). No se publica versión vLLM, llama.cpp, Ollama ni TGI.
- Latencia/throughput: 20,32 tok/s agregados y 23,43 tok/s de pico con speculative decoding en M2 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Feleir/chamfer-qwen2.5-coder-14b-v2 | 14B (3/4-bit mixed) | no disponible | Aider Polyglot 1/6, CRUST-Bench 1/4 | Apache 2.0 | MLX, repo 6,9 GB |
| Feleir/chamfer-qwen2.5-coder-14b-mixed34 | 14B | no disponible | Referencia sin ajustar (CRUST 0/4) | Apache 2.0 | MLX |
| Qwen2.5-Coder-14B (base oficial) | 14B | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 (según el repo derivado) | safetensors, GGUF, múltiples runtimes |
| Qwen2.5-Coder-0.5B-Instruct-4bit | 0,5B | no disponible | no disponible | Apache 2.0 (según el repo derivado) | MLX, usado como drafter especulativo |

Los datos de contexto y benchmarks del base oficial no se han extraído en esta búsqueda y se marcan como no disponibles para no inventar cifras.

## Limitaciones y advertencias

- Corpus de ajuste muy reducido (490 trayectorias) y con sesgo hacia Rust/Python/TypeScript/C; no se declaran idiomas naturales soportados ni se ha verificado capacidad multilingüe.
- Riesgo alto de sobreajuste/aprendizaje de formato de las trayectorias de ajuste; el autor afirma "zero-overfit" pero no publica validación exhaustiva más allá de las pruebas de Aider y CRUST-Bench con N muy pequeño (N=6 y N=4).
- Pass@1 en Aider Polyglot es 1/6: el rendimiento medido en tareas reales de edición es bajo y con muestra estadística insuficiente.
- Riesgo de alucinación de API, compilación o firmas de funciones en código generado, habitual en modelos de código cuantizados a 3 bits.
- Cuantización mixta 3/4 bits: degrada la fidelidad numérica en comparación con pesos fp16/bf16 y puede afectar a tareas sensibles a tokens exactos.
- Restricciones de despliegue: solo hay checkpoint MLX, sin GGUF; en entornos CUDA/vLLM/TGI no está verificado ni soportado de forma declarada (la command de la ficha referencia un repo `vllm/chamfer-...` que no aparece enlazado aquí).
- Licencia Apache 2.0 en el repo derivado, pero conviene verificar los términos del checkpoint base Qwen2.5-Coder-14B oficial antes de uso comercial.
- Repo con 0 descargas y 0 likes en el momento de consulta: sin validación de la comunidad ni issues abiertos que ayuden a estimar fiabilidad.
- La ruta de la command de uso (`vllm/chamfer-qwen2.5-coder-14b-v2`) no coincide con el ID del repo Hugging Face (`Feleir/chamfer-qwen2.5-coder-14b-v2`); verificar el namespace en el runtime Chamfer.

## Enlaces

- Hugging Face: https://huggingface.co/Feleir/chamfer-qwen2.5-coder-14b-v2
- Modelo base de partida: https://huggingface.co/Feleir/chamfer-qwen2.5-coder-14b-mixed34
- Dataset de commits: https://huggingface.co/datasets/bigcode/commitpackft
- Dataset de instrucciones: https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K
- Benchmark Aider Polyglot: https://aider.chat/docs/leaderboards/
- Benchmark CRUST-Bench: https://github.com/anirudhkhatry/crust-bench (referencia del benchmark citado; no enlazado en la model card)
- Runtime Chamfer: no disponible (no se aporta URL en la ficha)
- Paper o blog adicionales: no disponible
