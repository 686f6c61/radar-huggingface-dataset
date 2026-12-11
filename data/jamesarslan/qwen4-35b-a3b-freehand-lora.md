# jamesarslan/Qwen4-35B-A3B-FreeHand-LoRA

## Resumen

Qwen4-35B-A3B-FreeHand-LoRA es un adaptador LoRA de tipo PEFT publicado por el usuario jamesarslan sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de arquitectura MoE (mezcla de expertos) de la familia Qwen4. El adaptador está especializado en el arnés de agente de programación microsoft/FreeHand, un entorno mínimo basado únicamente en `bash` con gestión automática del contexto mediante `transcript.json`. El objetivo es convertir un modelo generalista en un agente de codificación eficiente en entornos de ejecución reales, reduciendo turnos, llamadas a herramientas y tokens de salida.

El adaptador se entrenó con una técnica que el autor denomina Dual-Anchor RLVR, combinando anclaje de razonamiento con Pi-Agent v3.0, anclaje de guardarraíles STEM/código al modelo base y DPOP (Direct Preference Optimization con restricciones) aplicado sobre trayectorias reales ejecutadas en FreeHand. Según la model card, esto produce mejoras verificadas en tasa de éxito interactiva, latencia extremo a extremo y uso de tokens, manteniendo el rendimiento del modelo base en tareas STEM y de código.

Es relevante ahora porque los adaptadores especializados para agentes de codificación con tool calling están desplazando parte del interés desde modelos gigantes hacia variantes afinadas sobre modelos MoE eficientes, y porque el adaptador hereda las mejoras de velocidad de decodificación especulativa (MTP) introducidas en el modelo base. El adaptador tiene 54.190.080 parámetros en safetensors y un tamaño de repositorio de 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B; 310 tensores con r=32, alpha=64 |
| Parametros totales | 54.190.080 (adaptador); el modelo base Qwen4-35B-A3B no se detalla en la informacion disponible |
| Parametros activos | no disponible (corresponde al modelo base MoE, no al adaptador) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variante fused F16 de 108,42 MB) y PEFT de 169,4 MB; el autor evalua con UD-IQ4_XS del modelo base |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (fused F16 LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de 310 tensores con rango 32 y alpha 64, distribuido en dos formatos: un PEFT de 169,4 MB y un GGUF fused F16 de 108,42 MB compatible con llama.cpp. Se aplica sobre Qwen/Qwen4-35B-A3B, un modelo base de arquitectura MoE de la familia Qwen4; la model card no detalla el número de parámetros totales ni activos del base, ni la composición del dataset de preentrenamiento.

El entrenamiento combina varias técnicas descritas por el autor: Dual-Anchor RLVR, que ancla el razonamiento saludable (etiquetas think) a Pi-Agent v3.0 congelado y los guardarraíles STEM/código al modelo base original; y DPOP con Action-Only y Selective Bounded-Think aplicado estrictamente sobre trayectorias reales ejecutadas en FreeHand. El adaptador hereda las mejoras de decodificación especulativa MTP del modelo base (222,2 t/s en RTX 5090, +44,4 %) sin reentrenamiento. La evaluación se realizó con llama.cpp b13043, cuantización UD-IQ4_XS y `--spec-draft-n-max 3` con `--effort low`.

## Capacidades

- Generación de texto y razonamiento con etiquetas think, anclado al estilo de Pi-Agent v3.0.
- Agente de codificación en entorno `bash` sobre el arnés microsoft/FreeHand, con edición de contexto mediante `transcript.json`.
- Tool calling y function calling, con mejoras verificadas en las 7 particiones de BFCL v3 (paralelo, paralelo múltiple, irrelevancia, live simple, live parallel, live parallel multiple, live irrelevance).
- Razonamiento multi-paso y ejecución de tareas SWE en Python, Rust, Java, TypeScript, Git y AWS.
- Poda de contexto y gestión de logs ruidosos, concurrencia y tareas de daemon (conjunto stress8).
- Capacidades STEM y de código preservadas respecto al modelo base (762 guardarraíles oficiales, +0,13 %, p = 1,000).
- Capacidad multilingüe limitada: el adaptador declara únicamente inglés (`en`).
- No se declaran capacidades de visión ni audio.

## Casos de uso

- Agente de codificación autónomo en CI/CD: el adaptador está afinado para el arnés FreeHand basado en `bash`, por lo que puede integrarse en pipelines que ejecutan comandos, inspeccionan repositorios y aplican parches con un número reducido de turnos (5,86 de media frente a 10,33 del base).
- Automatización de tareas SWE multi-lenguaje: cubre Python, Rust, Java, TypeScript, Git y AWS, lo que permite usarlo en colas de resolución de issues o generación de parches en repositorios heterogéneos.
- Herramientas de línea de comandos con tool calling: las mejoras en BFCL v3 (87,69 % global frente a 74,56 % del base) lo hacen adecuado para asistentes que deben invocar funciones de forma fiable, incluida la detección de llamadas irrelevantes (90,00 % frente a 76,67 %).
- Depuración de logs y poda de contexto: el adaptador obtiene el mejor resultado en poda de contexto sobre el conjunto all40 (17 ediciones de contexto frente a 15 del base), útil en agentes que procesan logs extensos y ruidosos.
- Ejecución interactiva con latencia baja: con un 81,3 % de éxito en <=30 s y un 63,5 % en <=15 s, encaja en asistentes de terminal o IDE que requieren respuestas rápidas y pocos turnos.
- Evaluación de agentes y benchmarking interno: al incluir JSONs por ítem en `verification/`, sirve como referencia reproducible para comparar arneses de agentes sobre el mismo modelo base.
- Despliegue en hardware de consumo: al ser un adaptador LoRA sobre un base cuantizable a UD-IQ4_XS y ejecutable en llama.cpp, permite probar un agente de codificación en una RTX 5090 sin infraestructura de servidor.

## Benchmarks y rendimiento

Evaluación en vivo de microsoft/FreeHand 0.1.3, 3 semillas (42, 137, 2026), RTX 5090, llama.cpp b13043, UD-IQ4_XS con MTP, `--effort low`:

| Métrica (3 semillas) | Qwen4-35B-A3B base | Pi-Agent v3.0 | FreeHand-LoRA |
|---|---:|---:|---:|
| all32 Clean Pass (N=96) | 29,67 ± 2,08 | 30,00 ± 0,00 | 30,00 ± 0,00 |
| native12 (N=36) | 11,33 / 12 (94,4 %) | 12,00 / 12 (100 %) | 12,00 / 12 (100 %) |
| all32 pass <=15 s | 18,8 % | 61,5 % | 63,5 % |
| all32 pass <=30 s | 52,1 % | 75,0 % | 81,3 % |
| all32 pass <=60 s | 70,8 % | 83,3 % | 86,5 % |
| all32 wall time (32 tareas) | 1.633,7 s | 1.021,9 s | 757,6 s |
| all32 tokens de salida | 271.679 | 125.525 | 124.131 |
| all32 turnos / llamadas bash | 10,33 / 10,94 | 6,40 / 5,54 | 5,86 / 5,14 |
| all40 (N=120) <=30 s / wall / ctx_edits | 50,8 % / 2.156 s / 15 | 74,2 % / 1.268 s / 15 | 77,5 % / 1.079 s / 17 |

Certificación pública sobre 3.123 tareas retenidas, protocolo UD-IQ4_XS, McNemar pareado bilateral:

| Benchmark | N | Base | FreeHand-LoRA | Delta | p |
|---|---:|---:|---:|---:|---:|
| BFCL_v3_parallel | 200 | 64,50 % | 94,50 % | +30,00 % | 2,26e-16 |
| BFCL_v3_live_parallel | 16 | 50,00 % | 75,00 % | +25,00 % | 0,125 |
| BFCL_v3_live_simple | 258 | 71,32 % | 85,27 % | +13,95 % | 1,49e-09 |
| BFCL_v3_irrelevance | 240 | 76,67 % | 90,00 % | +13,33 % | 1,94e-08 |
| BFCL_v3_live_parallel_multiple | 24 | 58,33 % | 70,83 % | +12,50 % | 0,453 |
| BFCL_v3_parallel_multiple | 200 | 77,00 % | 88,00 % | +11,00 % | 1,05e-05 |
| BFCL_v3_live_irrelevance | 882 | 77,55 % | 86,85 % | +9,30 % | 4,48e-13 |
| BFCL v3 (7/7) | 1.820 | 74,56 % | 87,69 % | +13,13 % | <1e-40 |
| IFEval-541 | 541 | 77,82 % | 77,26 % | -0,55 % | 0,845 |
| BFCL + IFEval | 2.361 | 75,31 % | 85,30 % | +10,00 % | 1,74e-32 |
| HumanEval+ | 164 | 87,80 % | 87,80 % | 0,00 % | 1,0000 |
| MBPP+ | 200 | 77,50 % | 78,50 % | +1,00 % | 0,7744 |
| GPQA-Diamond | 198 | 68,69 % | 69,70 % | +1,01 % | no disponible (truncado) |

## Requisitos de hardware

- El adaptador en sí ocupa 0,3 GB (PEFT de 169,4 MB o GGUF fused F16 de 108,42 MB); los requisitos de VRAM dependen del modelo base Qwen4-35B-A3B, cuyos parámetros totales y activos no se detallan.
- GPU de referencia en la evaluación: RTX 5090 con llama.cpp b13043 y UD-IQ4_XS, alcanzando 222,2 t/s con MTP (+44,4 %).
- No se especifican requisitos para A100, H100 ni otras GPU de centro de datos en la información disponible.
- Despliegue: llama.cpp (soporte de MTP con `--spec-draft-n-max 3`) y PEFT. No se confirma soporte de vLLM, TGI u Ollama en la model card.
- Throughput medido en RTX 5090: 222,2 t/s con decodificación especulativa MTP; no se publican cifras de latencia por token para otras GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FreeHand-LoRA | LoRA sobre MoE Qwen4 | no disponible | BFCL v3 87,69 %; 2,16× más rápido que el base | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | MoE Qwen4 | no disponible | BFCL v3 74,56 %; 1.633,7 s en all32 | apache-2.0 (según adaptador) | Hugging Face |
| Pi-Agent v3.0 | Agente de referencia | no disponible | BFCL v3 no reportado; 75,0 % en <=30 s | no disponible | no disponible |

No se dispone de datos de otros adaptadores comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado y evaluado exclusivamente para el arnés microsoft/FreeHand con `bash`; su rendimiento fuera de ese entorno no está verificado.
- Idioma declarado únicamente inglés (`en`); no se garantiza calidad en castellano ni en otros idiomas.
- Los resultados proceden de una única GPU (RTX 5090) con una cuantización concreta (UD-IQ4_XS) y `--effort low`; pueden no transferirse a otros entornos.
- Algunas mejoras no alcanzan significación estadística: BFCL_v3_live_parallel (p = 0,125) y BFCL_v3_live_parallel_multiple (p = 0,453), con muestras pequeñas (N=16 y N=24).
- IFEval-541 muestra una ligera regresión (-0,55 %, p = 0,845) y HumanEval+ se mantiene sin cambios; no hay mejora general en código fuera del entorno de agente.
- El adaptador hereda los sesgos y el riesgo de alucinación del modelo base Qwen4-35B-A3B, no evaluados en la model card.
- La licencia apache-2.0 se declara para el adaptador; deben verificarse las condiciones del modelo base y del arnés FreeHand para uso comercial.
- El autor reporta validaciones internas de challengers (FreeHand-v5.5, SDPO+EGCA, SVD soups) que no superaron al adaptador publicado; estos resultados no son verificables de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-FreeHand-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Arnés FreeHand: https://github.com/microsoft/FreeHand (referenciado como microsoft/FreeHand)
- Resultados de verificación: carpeta `verification/` del repositorio de Hugging Face
- Gráficas de benchmarks: `charts/qwen4-freehand-hero.png` y `charts/qwen4-freehand-efficiency.png` en el repositorio
