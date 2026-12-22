# ahrazzle/SiliSphere-2.0

## Resumen

SiliSphere-2.0 (identificador `ahrazzle/SiliSphere-2.0`, nombre interno Holosphere-v6-Quaternion-Cayley-SECDED-mlabs) es un modelo de lenguaje a nivel de byte, entrenado desde cero por el autor ahrazzle dentro de la línea HoloSphere de Moissanite Labs. Con 1.630.750 parámetros según los metadatos del Hub (la model card declara 15M con `D=512, H=16, L=6, d_ff=800`, cifra que no coincide con los metadatos), su objetivo no es la generación de texto práctica, sino demostrar que un transformer recurrente puede funcionar sin caché de clave/valor y sin tablas de embedding en memoria de GPU.

El modelo aplica geometría esférica de dos lados `SO(4)` (rotaciones `p_L` por mapa de Cayley y `p_R` por construcción Clifford-Hopf), cuantización consciente del entrenamiento desde el paso 0 con retículos `A_16` y rotación Hadamard, un límite de estabilidad MesaNet para la actualización de estado, enrutamiento entre capas `2-DCA k=2` y protección ECC SECDED. Se entrenó sobre 39,32M de tokens de un corpus documentalmente disjunto y alcanza 2,5345 bits por byte (perplejidad 5,794) en datos reservados.

Su relevancia actual es de investigación: explora arquitecturas recurrentes con memoria constante, kernels CUDA propios para `sm_86` y verificación formal de integridad. El checkpoint se publica como "partial-gate": el recibo de verificación marca `status=FAIL` porque dos objetivos preregistrados (throughput a lote 1 y VRAM pico de entrenamiento) no se cumplieron.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente a nivel de byte con geometria esferica `SO(4)` de dos lados, enrutamiento `2-DCA k=2` y limite de estabilidad MesaNet |
| Parametros totales | 1.630.750 segun metadatos del Hub; la model card declara 15M (`D=512, H=16, L=6, d_ff=800`) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible; los benchmarks se evaluan con `T=8192` y `tail=1024` |
| Tipos de cuantizacion | Cuantizacion consciente del entrenamiento con reticulos `A_16` `[16, 11, 4]` y rotacion `Had.16.3 * D * H_16` en 54 capas |
| Idiomas soportados | No disponible (modelo a nivel de byte, sin lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con codigo personalizado (`custom_code`) para transformers |

## Arquitectura y entrenamiento

El modelo es un transformer recurrente a nivel de byte. Cada capa aplica una rotacion izquierda `p_L` alrededor de la consulta `q` mediante un mapa de Cayley exacto `SU(2)` y una rotacion derecha `p_R` mediante una construccion Clifford-Hopf (`Monarch-2 -> T^2 -> S^3`). La entrada de bytes son 260 vectores ortogonales analiticos sobre la esfera (`H_2 x (H_256 x bent4)`), de modo que no existe matriz de embedding aprendida en HBM; la cabeza de salida usa un `Monarch-3` en memoria compartida de CTA. La actualizacion rapida de estado se acota con la formula `gamma <= 0.9975(1 - 0.0025 eta^2)` de MesaNet, y las senales residuales se enrutan entre capas en pares con un suelo que impide que el router evite el calculo.

El entrenamiento se realizo desde cero sobre 39,32M de tokens de un corpus open source estrictamente disjunto a nivel de documento (`doc_overlap = 0`). La cuantizacion `A_16` con rotacion Hadamard se activa desde el primer paso (Step-0 QAT), de forma que el modelo aprende con el error de redondeo presente. Se anaden 54 capas `A_16` `[16, 11, 4]` de Hamming extendido con 0 errores de sindrome en 936.960 bloques, protegidas por SECDED `Hamming(72,64)` de 64 bits con rollback DED para multi-bit impar (`syn7 > 71`) y verificacion IRIS en dispositivo con `Murmur3-fmix32`. Los kernels CUDA son propios para `sm_86` y la decodificacion especulativa no se menciona.

## Capacidades

- Generacion de texto a nivel de byte: produce secuencias cortas de bytes; la propia model card indica que no es apta para generacion de texto practica.
- Modelo de lenguaje autorregresivo con estado recurrente y 0 B de cache KV.
- Inferencia sin tablas de embedding ni unembedding en memoria de GPU (0 B en HBM).
- Ejecucion en GPU NVIDIA `sm_86` mediante kernels CUDA personalizados y arena estatica de inferencia de 28,98 MiB.
- Ruta alternativa en Python incluida en el repositorio.
- Verificacion de integridad en dispositivo (SECDED e IRIS) y modo de verificacion con fallo cerrado.
- No se documentan soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Investigacion en arquitecturas recurrentes sin cache KV: el modelo sirve como banco de pruebas reproducible para medir si un estado recurrente acotado por MesaNet mantiene calidad frente a un transformer con atencion completa, gracias a su recibo de verificacion y a las metricas de BPB publicadas.
- Reproduccion de kernels CUDA para `sm_86`: los 54 kernels `A_16` con rotacion Hadamard y la cabeza `Monarch-3` permiten validar tecnicas de cuantizacion QAT y de memoria compartida en GPUs consumer de arquitectura Ampere.
- Estudio de geometria `SO(4)` en redes neuronales: las rotaciones `p_L` (Cayley) y `p_R` (Clifford-Hopf) ofrecen un caso concreto para comparar parametrizaciones de pesos sobre variedades.
- Validacion de esquemas ECC en pesos de red: la combinacion de Hamming extendido `[16, 11, 4]` con SECDED `Hamming(72,64)` y verificacion IRIS es un ejemplo practico para evaluar tolerancia a errores en inferencia.
- Docencia y divulgacion sobre modelos a nivel de byte: con 260 tokens de vocabulario y sin matriz de embedding, el modelo ilustra de forma compacta el flujo completo de un LM desde la tokenizacion hasta la generacion.
- Pruebas de infraestructura de despliegue con `transformers` y `custom_code`: el checkpoint permite verificar la carga de codigo remoto, la paridad CPU/GPU y los flujos de verificacion con `--allow-partial-gates`.

## Benchmarks y rendimiento

| Metrica | SiliSphere-2.0 (V6) | Holosphere-v5-A16-BlockH4-SECDED-mlabs |
|---|---|---|
| Bits por byte (held-out, `T=8192`, `tail=1024`) | 2,5345 | 2,7350 |
| Perplejidad | 5,794 | No disponible |
| Mejora frente a V5 | -0,2006 BPB (bootstrap pareado `p = 0.0000`) | Referencia |
| Throughput `B=1, wb=1` | 2634,02 tok/s (objetivo 3500,0) | No disponible |
| Throughput `B=16` | 20235,54 tok/s (objetivo >= 16500) | No disponible |
| VRAM pico de entrenamiento (`B=4, T=8192`) | 4,080 GiB (objetivo 3,50 GiB) | No disponible |
| VRAM de inferencia | 28,98 MiB (objetivo <= 512 MiB) | No disponible |
| Errores de sindrome ECC | 0 en 936.960 bloques | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El recibo de verificacion registra `status=FAIL` y `overall_pass=false`: cuatro de los cinco grupos preregistrados pasan y falla el grupo de throughput y VRAM pico de entrenamiento.

## Requisitos de hardware

- GPU NVIDIA de arquitectura `sm_86` (Ampere); las mediciones se hicieron en una RTX 3080 Laptop.
- VRAM de inferencia: 28,98 MiB de arena estatica, con 0 B de cache KV y 0 B de tablas de embedding.
- VRAM pico de entrenamiento medida: 4,080 GiB con `B=4, T=8192`.
- Cabe en GPUs consumer Ampere (RTX 3060, 3070, 3080, 3090) y, en principio, en cualquier `sm_86`; no se documenta compatibilidad con otras arquitecturas.
- Despliegue mediante la libreria `transformers` con `custom_code` y la ruta Python incluida; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 2634,02 tok/s a `B=1` y 20235,54 tok/s a `B=16`; la latencia no se reporta.
- La verificacion `*_inference.py --verify` falla por defecto y exige `--allow-partial-gates` para aceptar el estado parcial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliSphere-2.0 | 1.630.750 (metadatos Hub); 15M declarados | No disponible (evaluado a `T=8192`) | 2,5345 BPB / PPL 5,794 | Apache 2.0 | Hugging Face, 301 descargas |
| Holosphere-v5-A16-BlockH4-SECDED-mlabs | No disponible | No disponible | 2,7350 BPB | No disponible | Misma linea HoloSphere |
| Modelos de lenguaje a nivel de byte de ~15M | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de otras familias; la unica referencia cuantitativa es la generacion anterior de la propia linea HoloSphere.

## Limitaciones y advertencias

- Tamano reducido: con 1,63M-15M de parametros y 39,32M de tokens de entrenamiento, la generacion de texto practica es muy limitada; la model card lo desaconseja explicitamente para ese uso.
- Discrepancia de parametros: los metadatos del Hub indican 1.630.750 parametros y la model card declara 15M; conviene verificar los pesos antes de usarlos.
- Checkpoint de verificacion parcial: el recibo marca `status=FAIL` porque el throughput a lote 1 (2634,02 frente a 3500,0 tok/s) y la VRAM pico de entrenamiento (4,080 frente a 3,50 GiB) no alcanzaron los objetivos.
- Dependencia de hardware: requiere GPU `sm_86`; no se documenta funcionamiento en otras arquitecturas.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de robustez; con tan pocos datos de entrenamiento y salida a nivel de byte, la coherencia semantica es baja.
- Idiomas: no se declara soporte multilingue; el modelo opera sobre 260 tokens de byte y simbolos especiales.
- Licencia Apache 2.0 con enlace a la licencia del repositorio Moissanite-Labs/holosphere; el uso comercial esta permitido por la licencia, pero el estado de investigacion parcial limita su idoneidad en produccion.
- El contenido de la model card procede del autor y no ha sido verificado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/SiliSphere-2.0
- Repositorio de arquitectura y kernels: https://github.com/Moissanite-Labs/holosphere
- Licencia: https://github.com/Moissanite-Labs/holosphere/blob/main/LICENSE
