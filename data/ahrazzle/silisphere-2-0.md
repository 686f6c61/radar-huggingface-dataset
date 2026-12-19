# ahrazzle/SiliSphere-2.0

## Resumen

SiliSphere-2.0 (también denominado HoloSphere-V6 15M) es un modelo de lenguaje byte-level de 15 millones de parámetros desarrollado por el autor ahrazzle dentro de la línea HoloSphere, con código asociado en el repositorio Moissanite-Labs/holosphere. Se trata de un transformer recurrente entrenado desde cero sobre 39,32 millones de tokens de un corpus de código abierto estrictamente disjunto a nivel de documento, y su propuesta central es demostrar que un modelo recurrente puede operar sin caché KV y sin tablas de embedding en memoria HBM: la inyección de bytes se realiza con 260 vectores ortogonales analíticos sobre la esfera y la cabeza de salida usa un Monarch-3 en memoria compartida de bloque.

La arquitectura combina geometría SO(4) de dos lados (rotación izquierda por mapa de Cayley y rotor derecho de Clifford-Hopf), entrenamiento con cuantización consciente desde el paso 0 sobre retícula A_16 con rotación de Hadamard Sloane, un límite de estabilidad MesaNet para el estado recurrente y enrutamiento residual entre capas 2-DCA con k=2. El modelo se publica explícitamente como checkpoint de investigación con verificación parcial: cuatro de los cinco grupos de verificación preregistrados pasan, pero el recibo registra estado de fallo porque la velocidad en lote único (2634,02 tok/s frente a un objetivo de 3500 tok/s) y el pico de VRAM en entrenamiento (4,080 GiB frente a 3,50 GiB) no alcanzaron sus metas.

Es relevante ahora como artefacto reproducible de investigación sobre arquitecturas esféricas y recurrentes, y por incluir kernels CUDA propios para sm_86, corrección de errores SECDED y verificación en dispositivo. El propio autor advierte de que no está pensado para generación de texto práctica: a este tamaño produce secuencias cortas de bytes y su uso realista es la reproducción de experimentos y la evaluación de la arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente byte-level con geometría SO(4) de dos lados (Cayley + Clifford-Hopf), estado rápido MesaNet y enrutamiento residual 2-DCA k=2 |
| Parametros totales | 15M (D=512, H=16, L=6, d_ff=800); 1.630.750 según metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como límite declarado; evaluado con T=8192 y tail=1024 |
| Tipos de cuantizacion | QAT desde el paso 0 con retícula A_16 [16, 11, 4] y rotación Had.16.3 * D * H_16 en 54 capas; no se documentan formatos de cuantización de despliegue (GGUF, AWQ, etc.) |
| Idiomas soportados | No disponible (modelo byte-level, sin lista de idiomas declarada) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, con custom_code) |

## Arquitectura y entrenamiento

El modelo es un transformer recurrente de 6 capas con dimensión 512, 16 cabezas y dimensión de feed-forward 800, operando a nivel de byte. Cada capa aplica dos rotaciones SO(4) alrededor de la consulta q: una rotación izquierda p_L calculada mediante un mapa de Cayley exacto (Cayley-SU(2)) y una rotación derecha p_R construida con un rotor de Clifford-Hopf (Monarch-2 -> T^2 -> S^3). La actualización rápida del estado en FP32 está acotada por la fórmula de estabilidad MesaNet gamma <= 0,9975(1 - 0,0025 eta^2), que limita el crecimiento del estado sin restringir los pesos. El enrutamiento residual 2-DCA con k=2 pasa señales entre capas por pares e impone un suelo que impide al router saltarse el cómputo.

El entrenamiento cubre 39,32 millones de tokens de un corpus de código abierto con solapamiento documental nulo (doc_overlap = 0). La cuantización consciente se activa desde el primer paso: 54 capas A_16 [16, 11, 4] con rotación de Hadamard Sloane, protegiendo la retícula con Hamming(72,64) SECDED de 64 bits (con rollback DED para errores multibit impares) y verificación IRIS con Murmur3-fmix32 en dispositivo. La entrada de bytes usa 260 vectores ortogonales analíticos (H_2 x (H_256 x bent4)) en lugar de una matriz de embedding aprendida, y la cabeza de salida es un Monarch-3 en memoria compartida de bloque. No se documenta en la información disponible el uso de RLHF o DPO.

## Capacidades

- Generación de texto a nivel de byte: produce secuencias cortas de bytes; el autor indica explícitamente que no es apto para generación de texto práctica.
- Modelado de lenguaje y evaluación de perplejidad: alcanza 2,5345 bits por byte (perplejidad 5,794) en datos reservados con T=8192 y tail=1024.
- Inferencia recurrente sin caché KV (0 B) y sin tablas de embedding en HBM (0 B), con un arena estática de inferencia de 28,98 MiB.
- Ejecución con kernels CUDA propios para sm_86 y ruta alternativa en Python incluida en el paquete.
- Corrección de errores SECDED y verificación de integridad en dispositivo (IRIS, Murmur3-fmix32).
- Capacidades multilingües: no disponibles; no se declara lista de idiomas.
- Tool calling, function calling, modo de razonamiento o agentes multi-paso: no disponibles en la información proporcionada.
- Visión o audio: no disponibles.

## Casos de uso

- Reproducción de investigación en arquitecturas esféricas recurrentes: el modelo sirve para replicar el entrenamiento y la evaluación de la línea HoloSphere, comparando BPB frente a SiliSphere V5 con el mismo protocolo (T=8192, tail=1024) y bootstrap emparejado.
- Desarrollo y validación de kernels CUDA para sm_86: los kernels incluidos y el arena estática de 28,98 MiB permiten probar rutas de inferencia sin caché KV en GPUs Ampere consumer, verificando paridad CPU/GPU y ausencia de spill en SASS.
- Estudio de cuantización consciente desde el paso 0: las 54 capas A_16 con rotación Hadamard y el esquema SECDED permiten medir el impacto de la rotación y de la corrección de errores en la calidad final.
- Evaluación de mecanismos de estabilidad en estado recurrente: el límite MesaNet y el enrutamiento 2-DCA k=2 son candidatos a estudio comparativo frente a transformers estándar en tareas de modelado de bytes.
- Banco de pruebas de inyección analítica de tokens: los 260 vectores ortogonales sobre la esfera permiten experimentar con representaciones de entrada sin matriz de embedding aprendida.
- Validación de pipelines de verificación con fallo cerrado: el script run_silisphere2_inference.py --verify y el recibo verification_receipt.json sirven como ejemplo de control de calidad reproducible con gates preregistrados.
- Prototipado educativo de modelos byte-level pequeños: con 15M de parámetros y 28,98 MiB de memoria de inferencia, es viable ejecutarlo en portátiles con GPU sm_86 para demostraciones de arquitectura.

## Benchmarks y rendimiento

| Metrica | SiliSphere-2.0 | SiliSphere V5 | Objetivo preregistrado |
|---|---|---|---|
| BPB en datos reservados (T=8192, tail=1024) | 2,5345 | 2,7350 | Mejora de 0,2006 BPB (p = 0,0000) |
| Perplejidad | 5,794 | No disponible | No disponible |
| Throughput B=1, wb=1 | 2634,02 tok/s | No disponible | 3500,0 tok/s (no alcanzado) |
| Throughput B=16 | 20235,54 tok/s | No disponible | >= 16500 tok/s (alcanzado) |
| Aceleración B=16 | >= 4,50x | No disponible | >= 4,50x (alcanzado) |
| Pico de VRAM en entrenamiento (B=4, T=8192) | 4,080 GiB | No disponible | 3,50 GiB (no alcanzado) |
| VRAM de inferencia | 28,98 MiB | No disponible | <= 512 MiB (alcanzado) |
| Errores de síndrome ECC | 0 en 936.960 bloques | No disponible | 0 (alcanzado) |
| Error Woodbury | <= 2,50% | No disponible | <= 2,50% (alcanzado) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM de inferencia: 28,98 MiB de arena estática, sin caché KV ni tablas de embedding en HBM.
- GPU requerida: NVIDIA con capacidad de cómputo sm_86 para los kernels CUDA propios; el autor midió sobre una RTX 3080 Laptop. Existe una ruta en Python incluida en el paquete.
- VRAM de entrenamiento observada: 4,080 GiB de pico con B=4 y T=8192 sobre RTX 3080 Laptop.
- Cabe en GPU consumer: sí, en GPUs sm_86 como la RTX 3080 Laptop; no se documentan requisitos para otras arquitecturas.
- Opciones de despliegue: ruta Python incluida y kernels CUDA propios; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2634,02 tok/s con B=1 y 20235,54 tok/s con B=16 en RTX 3080 Laptop.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliSphere-2.0 | 15M | No disponible (evaluado a T=8192) | 2,5345 BPB / PPL 5,794 | Apache 2.0 | Hugging Face y GitHub |
| SiliSphere V5 | No disponible | No disponible | 2,7350 BPB | No disponible | Línea HoloSphere |
| Otros modelos byte-level de ~15M | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de la misma categoría más allá de la generación anterior de la propia línea.

## Limitaciones y advertencias

- Checkpoint de investigación con verificación parcial: el recibo registra status=FAIL y overall_pass=false; el script de verificación falla por defecto salvo que se pase --allow-partial-gates.
- Dos gates preregistrados no alcanzados: throughput B=1 de 2634,02 tok/s frente a 3500 tok/s y pico de VRAM de entrenamiento de 4,080 GiB frente a 3,50 GiB.
- Calidad limitada: el autor indica que a 15M de parámetros el modelo escribe secuencias cortas de bytes y no es adecuado para generación de texto práctica.
- Dependencia de hardware: los kernels propios requieren GPU NVIDIA sm_86; el rendimiento en otras arquitecturas no está documentado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información disponible; el entrenamiento con 39,32M de tokens es muy limitado.
- Idiomas: no se declara soporte multilingüe ni lista de idiomas.
- Licencia: Apache 2.0, con enlace a la licencia del repositorio Moissanite-Labs/holosphere; no se documentan restricciones adicionales para uso comercial.
- Tamaño del repositorio en el Hub: 0,0 GB según metadatos, lo que puede indicar pesos no empaquetados o un repositorio incompleto; conviene verificarlo antes de su descarga.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliSphere-2.0
- Repositorio de arquitectura y kernels: https://github.com/Moissanite-Labs/holosphere
- Licencia: https://github.com/Moissanite-Labs/holosphere/blob/main/LICENSE
