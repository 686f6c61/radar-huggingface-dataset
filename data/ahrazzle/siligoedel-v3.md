# ahrazzle/SiliGoedel-V3

## Resumen

SiliGoedel-V3 es una versión cuantizada del demostrador de teoremas Goedel-Prover-V3 de PrincetonPLI, publicada por Moissanite Labs (Foundation-0) bajo el identificador ahrazzle/SiliGoedel-V3. El modelo original, de 27.000 millones de parámetros en BF16 (50,96 GiB), se comprime hasta 7,92 GiB de pesos más una capa de corrección de 97 MiB, con una media de 2,53 bits por peso, de modo que puede ejecutarse en una única GPU NVIDIA de 8 GiB de VRAM. Su tarea es la demostración automática de teoremas en Lean 4: recibe un enunciado y genera la prueba correspondiente.

La relevancia de esta ficha reside en que traslada un prover de gran tamaño a hardware de consumo (probado en una RTX 3080 Laptop) mediante cuantización por retículos D4 y E8, rotaciones de Hadamard, reescalado exacto de capas emparejadas y un adaptador de corrección de rango 16. El modelo base es Qwen3.5 (etiqueta qwen3_5) y el repositorio ocupa 8,6 GB. La licencia es Apache 2.0, heredada del proyecto upstream, y el único idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5, según etiqueta qwen3_5); capas emparejadas reescaladas; sin codificador de visión |
| Parametros totales | 27.000 millones (modelo base Goedel-Prover-V3) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Retículos D4 y E8 con rotación de Hadamard; mezcla de precisión (normas y convoluciones exactas, embeddings y proyecciones K/V a 8 o 4 bits, matrices densas grandes a ~2 bits); media de 2,53 bits por peso; adaptador de corrección de rango 16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 (heredada de PrincetonPLI/Goedel-Prover-V3) |
| Formato de pesos | safetensors (librería custom-cuda; contenedor propio con archivos *.slqw, CRC-32 / SHA-256 / IRIS) |

## Arquitectura y entrenamiento

El modelo parte de Goedel-Prover-V3 (PrincetonPLI), un transformer de 27.000 millones de parámetros orientado a la demostración de teoremas en Lean 4, con vocabulario de 248.320 tokens. La versión SiliGoedel-V3 no reentrena el modelo: aplica un pipeline de compresión en varias etapas. Primero elimina el codificador de visión del modelo original, innecesario para pruebas de texto. Después reescala de forma exacta cuatro familias de capas emparejadas (por ejemplo, proyecciones up y down de bloques feed-forward) para reducir la varianza antes de cuantizar. A continuación aplica una rotación de Hadamard por vector para repartir el error de redondeo y cuantiza grupos pequeños de pesos al punto más cercano de los retículos D4 (matrices grandes) y E8 (donde la precisión importa más).

Sobre el modelo comprimido se entrena un adaptador de corrección de rango 16 (97 MiB) con 49.152 tokens de demostraciones completas, en una sola pasada de corrección y no como fine-tune. La tabla de embeddings se mantiene fuera de la VRAM mediante TokenPage (lectura zero-copy desde RAM del sistema) y se proporcionan kernels CUDA propios para Ampere y AVX2 (Moissanite Kernels) que desempaquetan y multiplican los formatos de retículo. El error de ida y vuelta de la reconstrucción es 0,0: cada peso decodifica exactamente a su punto de retículo almacenado.

## Capacidades

- Generación de demostraciones formales en Lean 4 a partir de un enunciado de teorema.
- Razonamiento matemático simbólico orientado a pruebas verificables por el compilador Lean (versión 4.36.0 en las pruebas publicadas).
- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Ejecución local en GPU de consumo con 8 GiB de VRAM, incluida la carga en frío (2,8 s).
- Inferencia determinista: tres ejecuciones greedy son bit-exactas en frío, en caliente y tras calentamiento térmico.
- No dispone de visión (el codificador de imagen del modelo base fue eliminado), ni de soporte multilingüe más allá del inglés, ni se documenta tool calling ni modo de razonamiento explícito.

## Casos de uso

- Verificación local de pruebas Lean 4: un investigador puede generar candidatos de demostración para lemas de su proyecto y validarlos con el compilador Lean en su propia máquina, sin depender de un servidor multi-GPU.
- Reproducción de experimentos de demostración automática: el stack completo (cuantización, kernels, TokenPage y adaptador) se puede reconstruir offline con Python estándar para auditar resultados, gracias a los archivos de integridad SHA-256/CRC-32 incluidos.
- Docencia y formación en métodos formales: estudiantes con un portátil gaming pueden experimentar con un prover de 27B cuantizado a 2,53 bits por peso y comparar sus salidas frente al modelo original.
- Investigación en cuantización de precisión ultrabaja: el modelo sirve como caso de estudio reproducible de retículos D4/E8, rotaciones de Hadamard y adaptadores de corrección, con métricas publicadas de perplejidad y tasa de demostración.
- Integración en pipelines de CI para proyectos Lean pequeños: dado su consumo de 7,23 GiB de pico en GPU y 1,22 GiB de RAM del sistema para pesos, puede ejecutarse en un runner con una sola GPU de 8 GiB para proponer pruebas de lemas auxiliares.
- Evaluación comparativa de hardware: con 5,1 a 5,5 tokens/s de decodificación en una RTX 3080 Laptop, es útil para medir el impacto de kernels AVX2/Ampere y del mapeo de embeddings en CPU sobre el rendimiento real.
- Prototipado de asistentes de prueba en entornos sin conexión: al no requerir servicios externos ni conexión para la carga, encaja en laboratorios con requisitos de confidencialidad o redes aisladas.

## Benchmarks y rendimiento

| Metrica | SiliGoedel-V3 (cuantizado) | Goedel-Prover-V3 original | Sin capa de correccion |
|---|---|---|---|
| Perplejidad en pruebas Lean held-out | 2,8848 | 2,8174 | no disponible |
| Diferencia de perplejidad | +2,4% | referencia | no disponible |
| Teoremas demostrados (6 held-out, Lean 4.36.0) | 3 de 6 | 4 de 6 | 2 de 6 |
| Tamano de pesos | 7,92 GiB (+97 MiB adaptador) | 50,96 GiB (BF16) | no disponible |
| Bits por peso (media) | 2,53 | 16 (BF16) | no disponible |
| Compresión | 6,4x | referencia | no disponible |
| Velocidad de decodificacion | 5,1 a 5,5 tokens/s | no disponible | no disponible |
| Carga en frio | 2,8 s | no disponible | no disponible |
| VRAM en uso / pico | 6,70 GiB / 7,23 GiB | no disponible | no disponible |
| RAM del sistema para pesos | 1,22 GiB | no disponible | no disponible |
| Error de reconstruccion de retículo | 0,0 | no aplica | no aplica |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 6,70 GiB en uso y 7,23 GiB de pico durante la generación; el adaptador de corrección añade 97 MiB.
- RAM del sistema: aproximadamente 1,8 GiB en total, de los cuales 1,22 GiB corresponden a pesos (la tabla de embeddings de 248.320 tokens se mapea en RAM mediante TokenPage).
- GPU recomendadas: NVIDIA Ampere o superior con 8 GiB de VRAM; probado en RTX 3080 Laptop. Los kernels cubren Ampere y AVX2; no se documenta soporte para otras arquitecturas.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GiB como la RTX 3080 Laptop; no se especifican otras.
- Opciones de despliegue: stack propio con librería custom-cuda (Moissanite Kernels, Moissanite Qwen, TokenPage); no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5,1 a 5,5 tokens/s de decodificación y 2,8 s de carga en frío en la RTX 3080 Laptop.
- Dependencias: Python con torch, tokenizers y safetensors; la verificación offline de la descarga solo requiere la biblioteca estándar de Python.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en pruebas Lean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliGoedel-V3 | 27B (2,53 bits/peso, 7,92 GiB) | no disponible | 3 de 6 teoremas held-out; perplejidad 2,8848 | Apache 2.0 | Hugging Face (ahrazzle/SiliGoedel-V3) |
| Goedel-Prover-V3 (original) | 27B (BF16, 50,96 GiB) | no disponible | 4 de 6 teoremas held-out; perplejidad 2,8174 | Apache 2.0 | Hugging Face (PrincetonPLI/Goedel-Prover-V3) |
| SiliGoedel-V3 sin adaptador | 27B (2,53 bits/peso) | no disponible | 2 de 6 teoremas held-out | Apache 2.0 | variante interna del pipeline |

No se dispone de datos de otros demostradores de teoremas comparables en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de calidad medible: +2,4% de perplejidad y 3 de 6 teoremas demostrados frente a 4 de 6 del original; no es equivalente al modelo sin cuantizar.
- Solo inglés: el modelo no está entrenado ni evaluado para otros idiomas.
- Dominio restringido: está especializado en demostración de teoremas Lean 4; su uso como modelo conversacional general no está validado.
- Sin visión: el codificador de imagen del modelo base fue eliminado en la compresión.
- Dependencia de kernels propios: los formatos de retículo D4/E8 no son compatibles con bibliotecas CUDA estándar; el despliegue requiere Moissanite Kernels (Ampere/AVX2), lo que limita la portabilidad a otras GPU.
- Rendimiento bajo: 5,1 a 5,5 tokens/s en una RTX 3080 Laptop; no apto para servir a múltiples usuarios simultáneos, según el propio autor.
- Riesgo de alucinación en demostraciones: las pruebas generadas deben validarse siempre con el compilador Lean; el modelo puede producir pasos inválidos.
- Licencia Apache 2.0 heredada del proyecto upstream; conviene revisar el LICENSE de PrincetonPLI para condiciones adicionales del modelo base.
- Estado de auditoría: la model card indica "[BLINDED PASS]" con auditoría ciega multiarquitectura (0 P0 | 0 P1), pero no se detallan los protocolos completos en la información disponible.
- Fecha de creación del repositorio: 2026-12-05; 1.430 descargas y 1 like en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliGoedel-V3
- Variante D4-E8 8GB v3: https://huggingface.co/ahrazzle/Goedel-Prover-V3-D4-E8-8GB-v3-mlabs
- Colección Best in Class (Custom Stack): https://huggingface.co/collections/ahrazzle/best-in-class-custom-stack-6b09fd348ec8b911eb469008
- Moissanite Quant (cuantización por retículos): https://github.com/Moissanite-Labs/quant
- Moissanite Qwen (formato de contenedor y recuperación): https://github.com/Moissanite-Labs/qwen
- Moissanite Kernels (kernels GPU): https://github.com/Moissanite-Labs/kernels
- TokenPage (embeddings mapeados en CPU): https://github.com/Moissanite-Labs/tokenpage
- Aletheia (verificación): https://github.com/Foundation-0/aletheia
- Goedel-Prover-V3 upstream: https://github.com/princeton-pli/Goedel-Prover-V3
- Licencia Apache 2.0 upstream: https://github.com/princeton-pli/Goedel-Prover-V3/blob/main/LICENSE
