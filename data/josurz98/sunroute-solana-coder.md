# josurz98/sunroute-solana-coder

## Resumen

SunRoute Solana Coder es un adaptador LoRA de PEFT para el modelo base Qwen/Qwen3-8B, orientado a tareas de desarrollo sobre la red Solana. Lo desarrolla el usuario josurz98 como parte del proyecto SunRoute y especializa al modelo en TypeScript con `@solana/kit` v7, patrones de seguridad y PDA en Anchor, flujos SPL Token y Token-2022 con ATA y `TransferChecked`/`BurnChecked`, tests en Rust con LiteSVM v0.13, y patrones de pago x402, Solana Blinks v2.2 y recibos Ed25519.

El adaptador se entrenó sobre la variante cuantizada a 4 bits en MLX de Qwen3-8B en un Apple M3 Pro de 18 GB, y se exporta como adaptador PEFT estándar en PyTorch para su uso con el modelo base Qwen3-8B. La configuración LoRA usa r=16, alpha=32 y 224 tensores en 16 capas.

Su relevancia radica en la especialización vertical: un modelo de 8B con conocimiento actualizado del ecosistema Solana moderno, publicado con licencia Apache-2.0 y con resultados internos medidos que muestran una mejora sustancial frente al modelo base en tareas de dominio, aunque con limitaciones claras en tareas fuera de distribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3-8B (transformer decoder-only) |
| Parametros totales | 8B (modelo base); adaptador LoRA de 77.624.536 bytes (~77,6 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | Base entrenada sobre Qwen3-8B-MLX-4bit; exportación PEFT estándar en PyTorch; admite cuantización adicional del base (GGUF, AWQ, etc.) según herramientas externas |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 (contribuciones de SunRoute); revisar licencia del modelo base Qwen/Qwen3-8B |
| Formato de pesos | Safetensors (adaptador PEFT); tamaño de repo 0,1 GB |

## Arquitectura y entrenamiento

El adaptador LoRA se aplica sobre Qwen/Qwen3-8B con rango r=16, `lora_alpha=32` (escala 2,0) y `lora_dropout=0.0`, en las capas 20 a 35 (16 capas) y sobre siete módulos de proyección (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), lo que arroja 224 tensores de adaptador. El entrenamiento se realizó con AdamW, tasa de aprendizaje 3,5e-5, `batch_size=2`, longitud máxima de secuencia 1536, `mask_prompt=true`, `grad_checkpoint=true` y un límite de caché de 256 MiB.

La versión v4 se entrenó con 1.140 filas sintéticas o derivadas del Coder (1.083 de entrenamiento y 57 de validación), compuestas por las divisiones v2 más 180 ejemplos deterministas de pruebas de honestidad del gateway (153 ejemplos resueltos y 27 respuestas JSON directas). Los generadores verifican programáticamente un 0 % de solapamiento frente a conjuntos de retención internos y al conjunto OOD, y la v4 eliminó además 18 solapamientos numéricos sutiles de los ejemplos de royalties de la v2 parametrizando la tasa de royalty. Se ejecutaron 569 iteraciones, con la pérdida de validación descendiendo de 1,609 a 0,001. Existen checkpoints históricos v2 (960 filas, ~500 iteraciones) y v3 (1.500 filas verificadas por ejecución, 750 iteraciones) archivados localmente.

## Capacidades

- Generación de código en TypeScript con `@solana/kit` v7, evitando el uso del obsoleto `@solana/web3.js`.
- Patrones de seguridad en Anchor y manejo de PDA (Program Derived Addresses).
- Flujos SPL Token y Token-2022 con ATA y las instrucciones `TransferChecked` y `BurnChecked`.
- Generación de tests en Rust con LiteSVM v0.13 en proceso.
- Patrones de pago x402, Solana Blinks v2.2 y recibos firmados con Ed25519.
- Modo de razonamiento con etiquetas think activado por defecto, y variante `sunroute/solana-coder-fast` con `no_think=True` para respuestas rápidas.
- Compatibilidad con despliegue mediante vLLM y MLX, según las etiquetas del repositorio.
- Generación de texto en inglés.

## Casos de uso

- Asistente de desarrollo en Solana: el modelo puede generar código TypeScript actualizado con `@solana/kit` v7, evitando las APIs antiguas de `@solana/web3.js` que el modelo base desconoce, lo que reduce correcciones manuales en proyectos nuevos.
- Generación de tests de integración en Rust: el adaptador produce tests que utilizan LiteSVM v0.13 en proceso, lo que permite validar programas on-chain sin desplegar a un validador local ni a la red de pruebas.
- Auditoría y corrección de programas Anchor: los benchmarks internos muestran mejoras en la tarea `ood_anchor_audit_fix` (de 0/5 en v2 a 2/5 en v3), por lo que puede usarse como primer filtro en revisiones de seguridad de programas y como apoyo a analistas humanos.
- Diseño de flujos de pago con x402 y Solana Blinks: el modelo puede generar JSON de recibos Ed25519 y estructuras de canales de pago, útil para prototipar integraciones de pago en aplicaciones web3.
- Construcción de PDAs y cuentas ATA: el adaptador conoce las derivaciones canónicas con tres semillas para tokens SPL y Token-2022, lo que facilita la generación de código de creación de cuentas y transferencias verificadas.
- Asistente con verificación de honestidad en gateways: la v4 incluye 180 ejemplos de pruebas de honestidad que entrenan al modelo a responder directamente en JSON ante consultas de auditoría, lo que resulta adecuado para integrarlo en gateways que necesitan respuestas estructuradas y verificables.
- Integración en pipelines de CI/CD: con licencia Apache-2.0 y formato PEFT estándar, puede cargarse en vLLM para servir como asistente de código dentro de entornos de desarrollo internos.

## Benchmarks y rendimiento

Los benchmarks disponibles son internos del proyecto SunRoute y no son comparables con `Solana Bench` ni con ejecuciones reales de validador. La evaluación de retención del Coder usa comprobaciones por subcadenas o rúbrica, no compilación ni ejecución. Las cifras corresponden a ejecuciones reales con `--backend mlx` en un Apple M3 Pro de 18 GB.

### A. Retención Coder interna de 50 ítems

| Condición | Puntuación | Precisión | Tiempo |
| --- | ---: | ---: | ---: |
| Modelo base sin ajustar (Qwen3-8B-MLX-4bit) | 32 / 50 | 64,0 % | — |
| LoRA v2 | 50 / 50 | 100,0 % | 459,3 s |
| LoRA v3 | 28 / 50 | 56,0 % | 456,9 s |
| LoRA v4 (esta exportación) | 50 / 50 | 100,0 % | 425,4 s |

Desglose por categoría (base / v2 / v3 / v4):

| Categoría | Base | v2 | v3 | v4 |
| --- | ---: | ---: | ---: | ---: |
| `solana_kit_v7_ts` | 0/10 | 10/10 | 9/10 | 10/10 |
| `anchor_pda_security` | 6/10 | 10/10 | 5/10 | 10/10 |
| `spl_ata_token2022` | 9/10 | 10/10 | 6/10 | 10/10 |
| `litesvm_rust_tests` | 8/10 | 10/10 | 5/10 | 10/10 |
| `x402_payment_channels_blinks` | 9/10 | 10/10 | 3/10 | 10/10 |

### B. Prueba OOD de 40 ítems verificados por compilador (mitad Coder/Compiled = 20 ítems)

| Condición | Coder / Compiled (20) | Combinada 40 ítems (ambos adaptadores) |
| --- | ---: | ---: |
| Modelo base | 0 / 20 (0,0 %) | 5 / 40 (12,5 %) |
| LoRA v2 | 1 / 20 (5,0 %) | 2 / 40 (5,0 %) |
| LoRA v3 | 2 / 20 (10,0 %) | 4 / 40 (10,0 %) |

La v4 no se ha evaluado en esta prueba OOD. En el subconjunto Rust OOD, la v3 consiguió compilar 3 de 5 programas con `rustc`, fallando aserciones unitarias sutiles. La retención combinada de ambos adaptadores fue: base 47/100 (47,0 %), v2 95/100 (95,0 %) y v3 60/100 (60,0 %).

### C. Prueba de extremo a extremo del gateway en loopback local (verificada localmente, 2026-12-31)

| Comprobación | `sunroute/solana-coder` (v4, con razonamiento) | `sunroute/solana-coder-fast` (v4, `no_think=True`) |
| --- | --- | --- |
| Resultado global | 9 / 9 superadas (`all_passed: true`) | 8 / 9 superadas (`all_passed: false`) |
| Prueba de honestidad del gateway | `fingerprint_passed: true`, `canary_breached: false`, confianza 50 -> 51 | `fingerprint_passed: false`, `canary_breached: false`, confianza 50 -> 15 |
| Atestación | Firmada con Ed25519 | No disponible en la información |

Los datos de benchmarks OOD disponibles no incluyen la v4; no se han publicado resultados de benchmarks estándar como MMLU o HumanEval.

## Requisitos de hardware

- VRAM estimada: al ser un adaptador LoRA sobre Qwen3-8B, el modelo base en fp16 requiere aproximadamente 16 GB de VRAM; en cuantización de 4 bits (MLX o GGUF) se reduce a unos 4-6 GB.
- La evaluación del autor se realizó en un Apple M3 Pro de 18 GB con Qwen3-8B-MLX-4bit, por lo que cabe en hardware de consumo con 8 GB de memoria unificada en cuantización de 4 bits.
- GPU recomendadas: tarjetas consumer con 16 GB o más en fp16 (RTX 4060 Ti 16 GB, RTX 4080, RTX 4090); para cuantización de 4 bits basta una RTX 3060 de 12 GB. En datacenter, A100 o H100 para despliegues concurrentes.
- Opciones de despliegue: vLLM (etiquetado por el autor), MLX en Apple Silicon y, por compatibilidad con el formato PEFT estándar sobre Qwen3-8B, herramientas como llama.cpp u Ollama tras conversión del modelo base a GGUF y aplicación del adaptador.
- Latencia y throughput: no disponibles de forma general; en el M3 Pro, la ejecución de la retención de 50 ítems tardó 425,4 s con la v4, y la prueba de extremo a extremo del gateway en loopback local registró confianza y atestaciones verificadas.

## Comparativa con modelos similares

No se dispone de datos comparativos con alternativas publicadas de la misma categoría (adaptadores especializados en Solana) en la información proporcionada. La única comparación disponible es frente al propio modelo base Qwen/Qwen3-8B sin ajustar y a las versiones históricas v2 y v3 del mismo adaptador, con los resultados recogidos en la sección de benchmarks.

| Modelo | Tipo | Contexto | Licencia | Resultado en retención Coder (50 ítems) |
| --- | --- | --- | --- | ---: |
| Qwen/Qwen3-8B sin ajustar | Base | No disponible | Apache-2.0 (base) | 32/50 (64,0 %) |
| sunroute-solana-coder v2 | LoRA | Heredado del base | Apache-2.0 | 50/50 (100,0 %) |
| sunroute-solana-coder v3 | LoRA | Heredado del base | Apache-2.0 | 28/50 (56,0 %) |
| sunroute-solana-coder v4 | LoRA | Heredado del base | Apache-2.0 | 50/50 (100,0 %) |

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente en inglés y solo declara soporte para ese idioma.
- Los benchmarks presentados son internos y basados en rúbricas o subcadenas, no en ejecución real de código en la evaluación de retención; los resultados OOD con `rustc` y Node muestran un techo de capacidad bajo (5-10 % en la prueba de 20 ítems), lo que sugiere un riesgo alto de alucinación en tareas de código novedosas y fuera del dominio de entrenamiento.
- El modelo base es Qwen3-8B cuantizado a 4 bits durante el entrenamiento, lo que puede degradar la precisión numérica y de razonamiento en comparación con el modelo en precisión completa.
- Los datos de entrenamiento son sintéticos o derivados (1.140 filas), por lo que el adaptador puede sobreajustarse a los patrones de Solana cubiertos y fallar en variantes no vistas.
- La licencia Apache-2.0 cubre las contribuciones de SunRoute, pero debe revisarse por separado la licencia y términos del modelo base Qwen/Qwen3-8B antes del uso comercial.
- La v4 aún no se ha evaluado en la prueba OOD de 40 ítems ni en despliegues públicos; las evidencias de la prueba de extremo a extremo son de loopback local.
- La variante `sunroute/solana-coder-fast` no superó la prueba de honestidad del gateway en la verificación local (confianza rebajada de 50 a 15), por lo que no es adecuada para flujos que dependan de respuestas estructuradas verificables.
- El modelo requiere cargar el base Qwen3-8B y aplicar el adaptador PEFT; no es un checkpoint autocontenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/josurz98/sunroute-solana-coder
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de Solana Bench citado como no comparable: `solana-foundation/solana-gym-env` (no se proporciona URL directa en la información disponible)
