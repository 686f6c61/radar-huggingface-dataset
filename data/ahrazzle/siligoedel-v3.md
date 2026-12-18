# ahrazzle/SiliGoedel-V3

## Resumen

SiliGoedel-V3 es una versión cuantizada en red de Goedel-Prover-V3, un demostrador automático de teoremas para Lean 4 desarrollado originalmente por Princeton PLI y adaptado por Moissanite Labs / Foundation-0. El modelo original, de aproximadamente 27B parámetros en BF16 (50,96 GiB), se comprime mediante cuantización en retícula (lattice quantization) hasta 7,92 GiB más una capa de corrección de 97 MiB, con una media de 2,53 bits por peso y una reducción de 6,4x respecto al original.

El objetivo es ejecutar un demostrador de teoremas Lean 4 de calidad cercana al modelo original en una única GPU de 8 GiB de VRAM (probado en una RTX 3080 Laptop), algo imposible con los pesos BF16. La arquitectura subyacente es la del modelo base Goedel-Prover-V3 (transformer denso con encoder de visión que se elimina en esta versión), con vocabulario de 248.320 tokens y licencia Apache 2.0 heredada.

Es relevante porque demuestra que la cuantización extrema basada en retículas D4/E8, junto con rotaciones Hadamard, balanceo exacto de pares de capas y un adaptador corrector de rango 16, permite conservar la funcionalidad de un prover de 27B en hardware de consumo, con una pérdida medida de 2,4% en perplejidad sobre pruebas Lean retenidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: Goedel-Prover-V3; encoder de visión eliminado en esta versión) |
| Parametros totales | ~27B (heredados del modelo base; no se indica recuento exacto tras eliminar el encoder de visión) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantización en retícula D4 y E8 con rotación Hadamard; mezcla de precisión: capas pequeñas (norms, convoluciones) exactas, embeddings y proyecciones K/V de atención a 8 o 4 bits, matrices densas grandes a ~2 bits; media de 2,53 bits por peso |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (heredada de Goedel-Prover-V3) |
| Formato de pesos | Contenedor propietario `.slqw` (SiliQwen); 7,92 GiB de pesos + 97 MiB de capa de corrección |

## Arquitectura y entrenamiento

SiliGoedel-V3 parte de Goedel-Prover-V3 (Princeton PLI), un transformer denso de ~27B parámetros especializado en demostración de teoremas en Lean 4. La adaptación de Moissanite Labs elimina en primer lugar el encoder de visión del modelo original, innecesario para demostración textual. Sobre el modelo restante se aplica un pipeline de cuantización en varias etapas: balanceo exacto de pares de capas (proyecciones up/down de bloques feed-forward y otras tres familias de pares) para reducir el rango dinámico sin alterar la función; rotación Hadamard para distribuir la energía de cada vector antes del redondeo; y redondeo al punto más cercano de retículas D4 (matrices grandes) o E8 (donde la precisión importa más), con asignación de bits variable según la sensibilidad de cada tensor.

La compresión se complementa con un adaptador de corrección de rango 16 (97 MiB en total) entrenado sobre 49.152 tokens de demostraciones completas para acercar las salidas al modelo original. Además, la tabla de embeddings de 248.320 tokens se mantiene en RAM del sistema y se lee zero-copy mediante TokenPage, liberando VRAM. El stack incluye kernels CUDA propios (SiliKernels) para Ampere y AVX2 que desempaquetan y multiplican los formatos de retícula sin spills de registros.

No se especifican en la información disponible el número de tokens de preentrenamiento del modelo base, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de demostraciones formales en Lean 4 a partir de un enunciado de teorema.
- Razonamiento matemático y simbólico orientado a demostración automática.
- Generación de texto conversacional (pipeline `text-generation`), aunque el uso previsto es la demostración.
- Verificación de pruebas contra un compilador Lean 4 real (Lean 4.36.0 en las pruebas reportadas).
- Ejecución local en una única GPU de 8 GiB de VRAM con carga en frío de 2,8 s.
- Reproducibilidad bit-exacta en ejecuciones greedy (3 ejecuciones verificadas en frío, en caliente y tras calentamiento térmico).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking en la información disponible.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Demostración automática de teoremas en Lean 4 en estación de trabajo local: el modelo recibe un enunciado y genera la táctica o prueba completa, verificable con el compilador Lean 4 en la misma máquina, sin depender de servidores multi-GPU.
- Investigación en verificación formal con presupuesto de hardware reducido: permite iterar sobre pipelines de demostración (prompting, búsqueda, corrección) en una RTX 3080 Laptop de 8 GiB en lugar de requerir un servidor con varias A100/H100.
- Reproducción de experimentos de cuantización extrema: el contenedor `.slqw` y las retículas D4/E8 permiten estudiar el impacto de cada componente (rotación, balanceo, adaptador corrector) con error de reconstrucción 0,0 y ejecuciones bit-exactas.
- Evaluación comparativa de calidad de prueba: con perplejidad retenida de 2,8848 frente a 2,8174 del original (+2,4%) y 3/6 teoremas demostrados frente a 4/6, sirve para estudios de degradación por cuantización en tareas de razonamiento formal.
- Educación y formación en Lean 4: generación de borradores de prueba para que estudiantes los revisen y completen, ejecutándose en portátiles con GPU de 8 GiB.
- Integración en pipelines de CI de proyectos Lean pequeños: el modelo puede generar candidatos de prueba que luego se validan automáticamente con `lake build` o el compilador Lean, siempre que el throughput de ~5 tokens/s sea aceptable para el volumen de teoremas.
- Auditoría y verificación de artefactos de cuantización: el stack incluye comprobaciones CRC-32, SHA-256, IRIS y paridad de `SHA256SUMS`, útil para validar integridad de pesos en entornos de investigación.

## Benchmarks y rendimiento

| Metrica | SiliGoedel-V3 | Goedel-Prover-V3 (original) |
|---|---|---|
| Perplejidad en pruebas Lean retenidas | 2,8848 | 2,8174 (+2,4% para SiliGoedel) |
| Teoremas demostrados (Lean 4.36.0, 6 retenidos) | 3 de 6 | 4 de 6 |
| Teoremas demostrados sin capa de corrección | 2 de 6 | — |
| Error de reconstrucción de pesos | 0,0 (round-trip exacto) | — |
| Velocidad de decodificación | 5,1 a 5,5 tokens/s | No disponible |
| Carga en frío | 2,8 s | No disponible |
| Memoria GPU en uso | 6,70 GiB (pico 7,23 GiB durante generación) | No disponible |
| Memoria de sistema para pesos | 1,22 GiB | No disponible |
| Tamaño de pesos | 7,92 GiB + 97 MiB de corrección | 50,96 GiB (BF16) |
| Compresión | 6,4x; 2,53 bits/peso de media | — |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, MiniF2F, ProofNet) en la información disponible.

## Requisitos de hardware

- VRAM: 8 GiB en una única GPU NVIDIA; en uso 6,70 GiB para pesos y pico de 7,23 GiB durante la generación.
- RAM del sistema: ~1,8 GiB (1,22 GiB para pesos en RAM, más el resto del proceso); la tabla de embeddings de 248.320 tokens se mantiene en RAM mediante TokenPage.
- GPU probada: RTX 3080 Laptop (Ampere). Los kernels SiliKernels están escritos para Ampere y AVX2; no se documenta soporte para otras arquitecturas (Hopper, Ada, Blackwell) en la información disponible.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GiB o más de VRAM (RTX 3060 Ti, 3070, 3080, 4060 Ti 8 GiB, etc., sujeto a disponibilidad de kernels compatibles).
- Despliegue: librería propia `custom-cuda` con kernels SiliKernels; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Dependencias: Python con `torch`, `tokenizers` y `safetensors`; la verificación offline del download solo requiere la biblioteca estándar de Python.
- Latencia y throughput: 5,1 a 5,5 tokens/s de decodificación; 2,8 s de carga en frío.
- Reproducibilidad: 3 ejecuciones greedy bit-exactas en frío, en caliente y tras calentamiento térmico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SiliGoedel-V3 | ~27B (pesos cuantizados a 7,92 GiB, 2,53 bits/peso) | No disponible | Apache 2.0 | Hugging Face (`ahrazzle/SiliGoedel-V3`), 1.330 descargas | Lean 4, 8 GiB VRAM, 5,1-5,5 tok/s |
| Goedel-Prover-V3 (original) | ~27B BF16 (50,96 GiB) | No disponible | Apache 2.0 | Hugging Face (`PrincetonPLI/Goedel-Prover-V3`) | Lean 4, requiere hardware multi-GPU; 4/6 teoremas retenidos frente a 3/6 de SiliGoedel |
| DeepSeek-Prover-V2 | No disponible en la información | No disponible | No disponible | No disponible | Alternativa conocida en demostración formal; sin datos verificados aquí |

No se dispone de datos de benchmarks comparativos con otros demostradores cuantizados en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de calidad medible: +2,4% de perplejidad frente al original y 3/6 teoremas demostrados frente a 4/6; sin la capa de corrección cae a 2/6.
- Sesgos: no se documentan sesgos específicos; al ser un modelo derivado de un prover matemático en inglés, su dominio es estrecho y no está pensado para generación general.
- Riesgo de alucinación: las demostraciones generadas deben verificarse siempre con el compilador Lean 4; el modelo puede producir tácticas sintácticamente válidas pero incorrectas.
- Limitación de idioma: solo inglés.
- Longitud de contexto: no disponible en la información; no se recomienda asumir ventanas largas sin verificación.
- Restricciones de licencia: Apache 2.0 heredada, uso comercial permitido con las obligaciones estándar de atribución y aviso de licencia.
- Dependencia de kernels propios: el formato `.slqw` y SiliKernels no son estándar; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- Hardware restringido: kernels Ampere/AVX2; no se documenta funcionamiento en otras arquitecturas GPU.
- Uso previsto limitado: la model card indica explícitamente que es para investigación local y reproducción, no para servir a muchos usuarios simultáneamente (throughput de ~5 tokens/s).
- Estado del artefacto: marcado como `[BLINDED PASS]` con auditoría ciega multi-arquitectura (0 P0, 0 P1) y 49/49 autotests CPU fail-closed; aun así, la información sobre benchmarks públicos es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliGoedel-V3
- Colección Best in Class (Custom Stack): https://huggingface.co/collections/ahrazzle/best-in-class-custom-stack-6b09fd348ec8b911eb469008
- SiliQuant (cuantización en retícula): https://github.com/Moissanite-Labs/siliquant
- SiliQwen (formato de contenedor y pipeline de recuperación): https://github.com/Moissanite-Labs/siliqwen
- SiliKernels (kernels GPU): https://github.com/Moissanite-Labs/silikernels
- TokenPage (embeddings mapeados en CPU): https://github.com/Moissanite-Labs/tokenpage
- Aletheia (verificación): https://github.com/Foundation-0/aletheia
- Goedel-Prover-V3 (upstream): https://github.com/princeton-pli/Goedel-Prover-V3
- Licencia Apache 2.0 heredada: https://github.com/princeton-pli/Goedel-Prover-V3/blob/main/LICENSE
