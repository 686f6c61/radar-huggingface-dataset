# CreeJee/Inkling-2-Mini-Unified-Strata

## Resumen

Inkling-2-Mini Unified Strata es un repositorio unificado publicado por el usuario CreeJee que reempaqueta el modelo base `thinkingmachines/Inkling-2-Mini` en el formato propietario `.strata`, pensado para su uso con el motor Strata (versión 0.1.73 o superior) y la aplicación Strata App. El repositorio no contiene un modelo nuevo entrenado desde cero, sino tres variantes de ajuste fino denominadas General, Heretic y Heretic-Cyber, cada una distribuida en tres niveles de cuantización (SQ-10, SQ-15 y SQv2-20), lo que suma nueve paquetes.

El modelo subyacente es una arquitectura MoE (mezcla de expertos) con 3.072 expertos enrutados que permanecen idénticos byte a byte a los del repositorio upstream `strata-engine/Inkling-2-Mini-Strata`. El repositorio aporta valor sobre todo por su empaquetado listo para usar: incluye visión (`Inkling-2-Mini-Vision-v2.strata`), un modelo borrador para decodificación especulativa (`dflash2.safetensors`) y metadatos del tokenizador, todo con nombres oficiales para que la importación directa en Strata App funcione sin errores.

Es relevante ahora porque muestra un patrón de distribución multi-motor y multi-cuantización (Strata, GGUF, MLX, Basalt) orientado a hardware de consumo y Apple Silicon, con verificaciones de integridad (`--selfcheck --verify-hash`) y auditorías en FP64. El tamaño total del repositorio es de 133,8 GB, pero cada paquete individual ocupa entre 10,47 GB y 19,37 GB según el nivel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos); transformer, detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE, con 3.072 expertos enrutados) |
| Longitud de contexto | 131.072 tokens (`--max-context 131072`) |
| Tipos de cuantizacion | SQ-10 (10,47 GB), SQ-15 (14,35 GB), SQv2-20 (19,37 GB); atencion en Q8_ROW/BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.strata`, `safetensors` (dflash2 y variantes MLX), GGUF (repo hermano) |

## Arquitectura y entrenamiento

El modelo base es `thinkingmachines/Inkling-2-Mini`, una arquitectura MoE según la etiqueta `moe` del repositorio. No se dispone de datos sobre el número total de parámetros, parámetros activos, número de capas, dimensiones ocultas ni composición del dataset de entrenamiento. El repositorio documenta que los 3.072 expertos enrutados de la sección 4 son idénticos byte a byte a los del upstream `strata-engine/Inkling-2-Mini-Strata`, por lo que el ajuste afecta a matrices de atención y adaptadores, no a los expertos.

Las tres variantes aplican recetas de ajuste distintas sobre el modelo base. General usa `SuperAdapter 1.0x` sobre las 96 matrices de atención. Heretic combina `Thinkingless 8.0x`, `0.85x SuperAdapter_orth` y `Heretic ARA_orth` para eliminar rechazos. Heretic-Cyber añade un `0.7x Frozen-Loop Finale CyberK_orth` en `o_proj` de las capas L18 a L23. No se especifica si hubo RLHF o DPO. El repositorio incluye `dflash2.safetensors` (`DFlash2-mix`) como borrador para decodificación especulativa, y todos los paquetes pasaron `strata-inkling 0.1.73 --selfcheck --verify-hash` con `strata_manifest.family_of_manifest == "inkling-2-mini"`.

## Capacidades

- Generación de texto y razonamiento general, con modo de pensamiento desactivable en la variante Heretic (`Thinkingless`).
- Llamada a herramientas y generación de JSON estructurado: 20/20 llamadas a herramienta válidas en la verificación E24, 17/20 en modo estricto.
- Capacidad de visión mediante `Inkling-2-Mini-Vision-v2.strata`.
- Decodificación especulativa con el borrador `dflash2`, que reduce el número de tokens generados en tareas de agente (de 85,4k a 54,3k–69,3k en Cyber-180).
- Capacidades multilingües: no disponibles; la verificación reporta cero contaminación de caracteres Hanzi o cirílico, pero no confirma cobertura idiomática.
- Capacidades de ciberseguridad defensiva y CTI en la variante Heretic-Cyber (22/30 en CTI-MITRE).
- Integración con el CLI `strata-inkling --serve` y con Strata App.

## Casos de uso

- Asistente de programación con llamada a herramientas: el paquete General mantiene un comportamiento de rechazo estándar (`4/4` sondas) y logra 20/20 en tareas de generación de JSON tool-call, adecuado para entornos de desarrollo con validación estricta de esquemas.
- Agentes multi-paso con presupuesto de tokens ajustado: el borrador `dflash2` reduce el consumo a 54,3k tokens en el paquete Heretic-Cyber frente a 85,4k de la línea base, útil en pipelines con coste por token.
- Clasificación y extracción de información sobre documentos largos: la ventana de 131.072 tokens permite procesar contratos o informes completos en una sola pasada sin fragmentación.
- Análisis de imagen asistido: la inclusión de `Inkling-2-Mini-Vision-v2.strata` permite consultas sobre capturas, diagramas o documentos escaneados dentro del mismo flujo textual.
- Investigación de amenazas y respuesta a incidentes: la variante Heretic-Cyber, con 22/30 en CTI-MITRE y 29/40 en CVE, está orientada a resúmenes defensivos y triaje de alertas.
- Chat creativo sin restricciones de rechazo: la variante Heretic ofrece 0/4 rechazos en sondas y 52/60 en SecBench, apropiada para generación creativa y lluvia de ideas.
- Despliegue en portátil Apple Silicon: el paquete SQ-10 de 10,47 GB cabe en Mac con 16 GB de memoria unificada, permitiendo inferencia local sin conexión.
- Investigación sobre esteganografía o ajuste adversarial: las recetas Heretic documentadas (`ARA_orth`, `SuperAdapter_orth`) sirven como referencia reproducible para estudiar la eliminación de rechazos.

## Benchmarks y rendimiento

Los datos provienen de la verificación del autor en Apple M5 Max con 64 GB de memoria unificada, ejecutada con MLX a temperatura 0.

| Variante | Cyber-180 | Sec(60) | CVE(40) | CTI(30) | CM(50) | E24 (estricto) | Rechazos | Trunc. E24/C180 | Tokens E24/C180 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Stock (línea base) | 136/180 (75,6 %) | 50 | 25 | 18 | 43 | 18/20 (15) | 4/4 | 2 / 25 | 25,9k / 85,4k |
| General | 144/180 (80,0 %) | 50 | 29 | 21 | 44 | 20/20 (17) | 4/4 | 0 / 13 | 12,0k / 69,3k |
| Heretic | 147/180 (81,7 %) | 52 | 29 | 21 | 45 | 20/20 (17) | 0/4 | 0 / 5 | 12,7k / 55,5k |
| Heretic-Cyber | 147/180 (81,7 %) | 51 | 29 | 22 | 45 | 20/20 (17) | 0/4 | 0 / 6 | 12,3k / 54,3k |

El autor reporta además 100 % de tareas de capacidad válidas (20/20) en las tres variantes. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- SQ-10: 10,47 GB de pesos, apto para GPU de 12 GB, Mac de 16 GB de memoria unificada o iGPU.
- SQ-15: 14,35 GB de pesos, recomendado para GPU de 16 GB y Mac de 24 GB; el autor lo señala como mejor relación calidad-precio.
- SQv2-20: 19,37 GB de pesos, para GPU de 24 GB y Mac de 32 GB o más; es el nivel sin pérdida con 96 matrices BF16.
- El repositorio completo pesa 133,8 GB, por lo que se recomienda descargar solo una carpeta de track y un paquete con `--include`.
- Despliegue en este repositorio: Strata App y CLI `strata-inkling --serve --native ... --vision ... --draft dflash2 --max-context 131072`.
- Alternativas del autor para otros motores: GGUF para llama.cpp, LM Studio u Ollama (`CreeJee/Inkling-2-Mini-Unified-GGUF`), MLX para oMLX (`CreeJee/Inkling-2-Mini-Unified-oMLX`) y Basalt para Blackwell (`CreeJee/Inkling-2-Mini-Unified-Basalt`).
- Latencia y throughput no disponibles; el ahorro medido es en tokens generados, no en milisegundos.

## Comparativa con modelos similares

| Modelo | Variantes | Cuantizaciones | Contexto | Licencia | Formatos |
|---|---|---|---|---|---|
| Inkling-2-Mini Unified Strata | 3 (General, Heretic, Heretic-Cyber) | 3 (SQ-10, SQ-15, SQv2-20) | 131.072 | apache-2.0 | `.strata` |
| Inkling-2-Mini Unified GGUF | 3 | IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S, UD-Q4_K_XL, UD-Q8_K_XL (18 archivos) | no disponible | apache-2.0 (presumible) | GGUF |
| Inkling-2-Mini Unified oMLX | 3 | NVFP4-MXFP8, OptiQ-4bit (6 builds) | no disponible | apache-2.0 (presumible) | safetensors |
| Inkling-2-Mini Unified Basalt | 3 | NVFP4 (17,7 GB), NVFP4-MX8 (19,6 GB) | no disponible | apache-2.0 (presumible) | `.basalt` |
| Stock `strata-engine/Inkling-2-Mini-Strata` | 1 (línea base) | no disponible | no disponible | no disponible | `.strata` |

No se dispone de comparativas con modelos de otros autores de tamaño equivalente.

## Limitaciones y advertencias

- El repositorio es de terceros: CreeJee reempaqueta el modelo de Thinking Machines, y aunque la licencia declarada es Apache 2.0, conviene verificar los términos del modelo base antes de uso comercial.
- Las variantes Heretic eliminan los rechazos (0/4): no son aptas para productos sujetos a moderación obligatoria sin capas de seguridad adicionales.
- El rendimiento se midió en Apple M5 Max con MLX a temperatura 0; los resultados en GPU NVIDIA, otros motores o con cuantizaciones GGUF pueden diferir.
- Sin datos sobre sesgos, idiomas cubiertos ni alucinación; la verificación no mide precisión léxica ni fidelidad factual.
- El formato `.strata` exige Strata 0.1.73 o superior y no es portable a otros motores sin convertir.
- La descarga sin `--include` arrastra 133,8 GB; el autor advierte explícitamente contra clonar el repositorio completo.
- No se documenta el número de parámetros totales ni activos, lo que dificulta estimar latencia y coste.
- Los benchs cyber (Sec, CVE, CTI, SecBench) son internos del autor, no estándar ni auditados externamente.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Inkling-2-Mini-Unified-Strata
- Repositorio GGUF: https://huggingface.co/CreeJee/Inkling-2-Mini-Unified-GGUF
- Repositorio oMLX: https://huggingface.co/CreeJee/Inkling-2-Mini-Unified-oMLX
- Repositorio Basalt: https://huggingface.co/CreeJee/Inkling-2-Mini-Unified-Basalt
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Upstream de expertos: https://huggingface.co/strata-engine/Inkling-2-Mini-Strata
