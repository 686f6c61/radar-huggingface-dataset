# Anjielon/Thor-T-35B-A3B

## Resumen

Thor-T-35B-A3B es una cuantización ternaria en formato GGUF del modelo Ornith-1.5-35B-A3B (Ornith AI), un modelo híbrido de tipo mixture-of-experts con 35 B de parámetros totales y aproximadamente 3 B activos por token. El trabajo lo publica el usuario Anjielon y reduce casi todos los pesos a valores ternarios (-1, 0, +1) almacenados en uno a cuatro planos ternarios por tensor, un proceso realizado después del entrenamiento sobre un único APU doméstico (AMD Ryzen AI Max+ 395, 128 GB) con la herramienta abierta Fucina.

La distribución ofrece cuatro variantes con distintos equilibrios entre calidad y tamaño: M (12,19 GiB, 2,949 bits por parámetro, 99,34 % del MMLU del profesor Q8_0), S (8,82 GiB, 2,135 bpp), XS (8,04 GiB, 1,946 bpp) y un checkpoint raíz de investigación. Todos los ficheros incorporan una cabeza ternaria de predicción multi-token (MTP) que acelera la decodificación. La relevancia principal es que proporciona calidad cercana a una cuantización estándar de 4 bits con tan solo el 60 % de su tamaño en bytes, y además una inferencia notablemente más rápida.

Estos GGUF requieren el fork `Anjielon/llama.cpp` (etiqueta `thor-t-v1` o `ternary-v2`), con soporte Vulkan, CUDA y CPU; todavía no cargan en el llama.cpp oficial. La licencia CC BY 4.0 y las 12.157 descargas acumuladas indican un interés considerable para investigación y despliegues de bajo consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (secretos y atención) con mixture-of-experts; cuantización ternaria multinivel (1-4 planos por tensor) |
| Parametros totales | 54.763.428.992 (metadatos Hub; aproximadamente 35 B nominales según nombre y card) |
| Parametros activos | aproximadamente 3 B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ternaria multinivel (2,949 / 2,135 / 1,946 bpp) y PTQ1_0 (tipo 143 con rotación Hadamard, etiqueta de motor `ternary-v2`) |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF |
| Tamaño del repositorio | 57.9 GB |
| Modelo base | ornith-ai/Ornith-1.5-35B-A3B |
| Cabezas de predicción | cabeza ternaria MTP (multi-token prediction) incluida en cada fichero |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de mezcladores de expertos con alrededor de 35 B de parámetros y unos 3 B activos. Thor-T convierte sus pesos a un esquema ternario multinivel: cada tensor se descompone en uno a cuatro planos ternarios (-1, 0, +1) que se recomponen en la inferencia, logrando 1,946-2,949 bits por parámetro según la variante. Las variantes S y XS comparten un checkpoint raíz congelado en múltiples planos (root, 8,24 GiB) del que derivan sus pesos. El proceso es de cuantización post-entrenamiento, ejecutado sobre un único APU AMD Ryzen AI Max+ 395 con 128 GB y la herramienta Fucina; no hubo reentrenamiento del modelo base.

El detalle técnico más singular es la cabeza ternaria MTP que acompaña a todos los ficheros: permite decodificar varios tokens por paso con un borrador ternario. En las variantes se mezclan capas ternarias con algunas tensiones densas (las líneas SSM `ssm_alpha`, `ssm_beta` y la proyección `nextn.eh_proj` del bloque MTP se almacenan en F32), lo que se indica mediante los correspondientes metadatos. La variante XS-PTQ1_0 (13 de diciembre de 2026) reempaqueta exactamente los 298 tensores ternarios rotados en el tipo PTQ1_0 (PR #29672 de llama.cpp) con rotación Hadamard; su divergencia KL frente al profesor Q8_0 es 0,5592 ± 0,0036, prácticamente idéntica a la de XS (0,5588 ± 0,0036).

## Capacidades

- Generación de texto y conversación en inglés; pipeline `text-generation` y etiqueta `conversational`.
- Razonamiento de varios pasos y uso de modo thinking cuando la plantilla de chat del modelo base lo permite (etiquetas think).
- Soporte de predicción multi-token (MTP) para acelerar la decodificación.
- Razonamiento matemático y de código heredado del modelo base Ornith-1.5.
- Funcionamiento en端points compatibles (etiqueta `endpoints_compatible`).
- Inferencia en CUDA, Vulkan y CPU mediante el fork `thor-t-v1` de llama.cpp.
- Compatibilidad con llamadas a herramientas y agentes según las capacidades heredadas del modelo base; no documentadas específicamente en la model card de la cuantización.
- Idiomas: solo inglés de forma declarada.

## Casos de uso

- Servidores de bajo presupuesto con APU: el fichero S o XS ocupa 8-9 GiB y corre a 84-95 tokens/s en un Ryzen AI Max+ 395, lo que permite servir un modelo de 35 B en un equipo de escritorio sin GPU dedicada de gran VRAM.
- Portátiles con GPU de 8 GB: con `-ncmoe` (14 en XS, 18 en S, 22 en M) y CUDA en una RTX 4060 Laptop, XS alcanza 66,1 tokens/s y M 39,2 tokens/s, manteniendo la mayor parte de los expertos en RAM del sistema.
- Investigación sobre cuantización ternaria: el checkpoint root y los datos de Thor-T-bench permiten reproducir el método de Fucina y comparar planes multinivel frente a cuantizaciones escalares como IQ2_XXS.
- Evaluación comparativa de pérdida de calidad: usando la métrica de MMLU respecto al profesor Q8_0 (99,34 % en M, 96,59 % en S, 89,70 % en XS), se puede elegir variante en función de la tolerancia a la degradación de los benchmarks.
- Decodificación especulativa autónoma: la cabeza MTP integrada permite acelerar la generación sin descargar un modelo borrador externo, útil en aplicaciones interactivas de chat con requisitos de latencia baja.
- Pruebas de cumplimiento de licencia y redistribución: al ser CC BY 4.0 con cuantización reproducible, se puede empaquetar en productos que requieran atribución abierta, verificando previamente la licencia del modelo base.
- Experimentos de plataforma: el GGUF PTQ1_0 sirve como referencia práctica para validar las implementaciones upstream de llama.cpp (PR #29672 y #29600) cuando se incorporen.

## Benchmarks y rendimiento

| Modelo | MMLU completo (% del Q8_0) | tokens/s APU (MTP on) | tokens/s portátil 8 GB | Bytes (GiB) |
|---|---:|---:|---:|---:|
| Thor-T-35B-A3B-M | 99.34 | 77.53 | 39.2 | 12.19 |
| Thor-T-35B-A3B-S | 96.59 | 84.41 | 53.7 | 8.82 |
| Thor-T-35B-A3B-XS | 89.70 | 95.42 | 66.1 | 8.04 |
| Thor-T-35B-A3B-root | 92.47 | 87.78 | 61.3 | 8.24 |
| XS-PTQ1_0 | no disponible (72.80 en 2.000 preguntas; XS 73.05, McNemar p = 0.53) | 75.8 (motor `ternary-v2`, `--spec-draft-n-max 2`) | no disponible | 8.09 |

Notas de la card: M está a la par de Q4_K_M con el 60 % de sus bytes; S supera a IQ2_XXS en MMLU zero-shot con 0,7 GiB menos, pero queda 3,14 puntos por detrás en MMLU-Pro 5-shot; XS queda por detrás de IQ2_XXS en MMLU-Pro 5-shot y GSM8K. Las mediciones APU se hicieron con un borrador, 5 prompts de 256 tokens en modo greedy; las del portátil con RTX 4060 Laptop a 8 GB y expertos parcialmente en RAM (`-ncmoe`). No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el tamaño del fichero es el mínimo necesario; M 12,19 GiB, S 8,82 GiB, XS 8,04 GiB, root 8,24 GiB, XS-PTQ1_0 8,09 GiB. Añadir margen para caché KV y tensores densos en F32.
- GPU recomendadas: RTX 4090, A100, H100 o también GPUs de 12-16 GB; con 8 GB (RTX 4060 Laptop) funciona la inferencia descargando parte de los expertos a RAM del sistema mediante `-ncmoe` (XS 14, S 18, M 22).
- EN的 consumer GPU: sí, en RTX 4060 Laptop 8 GB; la variante XS es la más ligera y de mayor rendimiento Electrónico. En APUs como AMD Ryzen AI Max+ 395, los ficheros caben en la memoria unificada.
- EN的 deployment: llama.cpp con el fork `Anjielon/llama.cpp`, etiqueta `thor-t-v1` (Vulkan, CUDA, CPU) o `ternary-v2` (Vulkan y CPU; CUDA con advertencias). No funciona en llama.cpp upstream ni, por tanto, en Ollama o vLLM sin adaptación.
- Latencia y rendimiento eléctricos Electrodomésticos 1: APU, 5 prompts × 256 tokens greedy, 77,53 / 84,41 / 95,42 / 87,78 / 75,8 tokens/s (M / S / XS / root / XS-PTQ1_0). Portátil RTX 4060 Laptop 8 GB: 39,2 / 53,7 / 66,1 / 61,3 tokens/s (M / S / XS / root). Footprint del chat no disponible.
5. Conclusiones principales: la velocidad de decodificación varía de forma importante entre modelos; otra ventaja es la compatibilidad con el motor `ternary-v2` para PTQ1_0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thor-T-35B-A3B (M/S/XS) | ~35 B totales, ~3 B activos | no disponible | MMLU 96,59-99,34 % vs Q8_0; 39-66 tokens/s en 8 GB | CC BY 4.0 | GGUF, fork de llama.cpp |
| Cuantizaciones IQ2_XXS de los mismos ficheros | mismo modelo base | no disponible | XS queda por detrás en MMLU-Pro 5-shot y GSM8K | según licencia base | GGUF en llama.cpp | 
| Q4_K_M (referencia estándar) | mismo modelo base | no disponible | calidad par con Thor-T-M, pero M ocupa un 40 % menos | según licencia base | ampliamente compatible |
| PTQ1_0 de PrismML (tipo 143) | mismo modelo base | no disponible | divergencia KL casi idéntica entre Thor-T-XS y XS-PTQ1_0 | CC BY 4.0 (este repo) | PR #29672 pendiente |

No se dispone de comparaciones publicadas de rendimiento dentro del repositorio.

## Limitaciones y advertencias

- Los ficheros necesitan el fork específico de llama.cpp (`Anjielon/llama.cpp`, etiquetas `thor-t-v1` o `ternary-v2`); el soporte en llama.cpp upstream está pendiente (PRs #29672 y #29600) y no se garantiza compatibilidad con Ollama, TGI ni vLLM.
- En CUDA se advierte de posibles limitaciones con el motor `ternary-v2`; la ruta Vulkan/CPU es la más probada.
- La cuantización ternaria degradada: XS pierde calidad en MMLU-Pro 5-shot y GSM8K; M es la variante recomendada cuando se necesita máxima fidelidad al profesor Q8_0.
- Solo inglés; no hay soporte multilingüe declarado.
- Licencia CC BY 4.0: permite uso comercial y derivados, pero exige atribución; verificar además la licencia y los términos del modelo base Ornith-1.5-35B-A3B.
- Riesgo de alucinación inherente a modelos generativos; no se han publicado evaluaciones de sesgo o robustez en la información disponible.
- Los pesos densos en F32 (61 tensores rotados, `ssm_alpha`, `ssm_beta`, `nextn.eh_proj`) no son ternarios, por lo que el tamaño efectivo no escala completamente con los bits por parámetro declarados.
- La documentación no precisa la longitud de contexto ni las capacidades de herramientas del modelo base al ejecutarse cuantizado.

## Enlaces

- Hugging Face: https://huggingface.co/Anjielon/Thor-T-35B-A3B
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Paper (PDF): https://huggingface.co/Anjielon/Thor-T-35B-A3B/blob/main/Thor-T-35B-A3B-paper.pdf
- Fucina (herramienta de cuantización): https://github.com/Anjielon/fucina
- Fork de llama.cpp: https://github.com/Anjielon/llama.cpp/tree/thor-t-v1
- PR de llama.cpp para PTQ1_0: https://github.com/ggml-org/llama.cpp/pull/29672
- PR de llama.cpp para rotación Hadamard: https://github.com/ggml-org/llama.cpp/pull/29600
- Datos de benchmarks y logs: https://huggingface.co/datasets/Anjielon/Thor-T-bench
- Descarga directa: `hf download Anjielon/Thor-T-35B-A3B --include "Thor-T-35B-A3B-M.gguf" --local-dir .`
