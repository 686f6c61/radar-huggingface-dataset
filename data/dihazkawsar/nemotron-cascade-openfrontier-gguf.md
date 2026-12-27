# dihazkawsar/Nemotron-Cascade-OpenFrontier-GGUF

## Resumen

Nemotron-Cascade-OpenFrontier-GGUF es el repositorio de cuantizaciones GGUF de un modelo derivado de la familia Nemotron Labs Cascade 3 de NVIDIA (concretamente de la variante 30B-A3B, según los enlaces de la model card), publicado por el usuario dihazkawsar. El paquete incluye dos cuantizaciones del modelo objetivo (Q4_K_M de 4 bits y IQ1_M de 1,75 bits) más dos cuantizaciones de un drafter DFlash2 para decodificación especulativa en `llama.cpp`, todo calibrado con una importance matrix generada sobre el dataset OpenFrontier-10K.

El modelo combina una arquitectura híbrida Mixture-of-Experts con capas Mamba2, lo que lo hace especialmente adecuado para despliegues en `llama.cpp` con aceleración por GPU y decodificación especulativa. La relevancia práctica radica en que permite ejecutar un modelo de gran escala con ~16,6 GiB (IQ1_M) o ~22,8 GiB (Q4_K_M) de pesos, alcanzando cientos de tokens por segundo en H200 según las pruebas declaradas por el autor.

La model card está en inglés, el repositorio se actualizó el 26 de diciembre de 2026 y la licencia declarada es OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mixture-of-Experts con Mamba2 (familia Nemotron H / Nemotron Labs Cascade 3); drafter DFlash2 para decodificación especulativa |
| Parametros totales | No disponible (el repo remite a la variante 30B-A3B del modelo base de NVIDIA; el dato exacto no se explicita para este derivado) |
| Parametros activos | No disponible (según nomenclatura del base, A3B sugiere 3B activos, pero no se confirma en la model card) |
| Longitud de contexto | No disponible (los ejemplos de uso lanzan `llama-cli` con `-c 8192`) |
| Tipos de cuantizacion | GGUF 4-bit K-quant (`Q4_K_M`), 1,75-bit haven IQ (`IQ1_M`), 1,69-bit ternario (`TQ1_0` para el drafter), 4-bit (`Q4_K_M` para el drafter); calibración con imatrix |
| Idiomas soportados | Inglés (`en`) |
| Licencia | OpenMDW-1.1 (`other`, nombre declarado `openmdw-1.1`) |
| Formato de pesos | GGUF para `llama.cpp` |

Detalle de ficheros del repositorio:

| Fichero | Rol | Precisión | Tamaño | imatrix |
|---|---|---|---|---|
| `Nemotron-Cascade-OpenFrontier-Q4_K_M.gguf` | Modelo objetivo | 4-bit | 22,83 GiB | Sí |
| `Nemotron-Cascade-OpenFrontier-IQ1_M.gguf` | Modelo objetivo | 1,75-bit (1-bit IQ) | 16,64 GiB | Sí |
| `Nemotron-Cascade-OpenFrontier-DFlash2-Q4_K_M.gguf` | Drafter DFlash2 | 4-bit | 338,1 MiB | No |
| `Nemotron-Cascade-OpenFrontier-DFlash2-TQ1_0.gguf` | Drafter DFlash2 | 1,69-bit (ternario) | 218,0 MiB | No |
| `imatrix.gguf` | Matriz de importancia | Datos de calibración | 105,5 MiB | No |

## Arquitectura y entrenamiento

La model card describe el modelo como perteneciente a la familia Nemotron Labs Cascade 3, con arquitectura Mixture-of-Experts y capas Mamba2 (según los tags `mixture-of-experts`, `mamba2` y `nemotron_h`). Sobre ese modelo base, este repositorio publica cuantizaciones GGUF listas para `llama.cpp` y un drafter DFlash2 que se usa como modelo auxiliar en decodificación especulativa con el parámetro `--spec-type draft-dflash2`.

La calibración de las cuantizaciones del modelo objetivo se ha realizado mediante una importante matrix (`imatrix.gguf`) generada sobre el dataset `aimar00/OpenFrontier-10K` (licencia MIT). La model card declara verificación con GPU en vivo para cada par objetivo-drafter usando `llama-cli --spec-type draft-dflash2` sobre una NVIDIA H200. No se proporcionan detalles sobre volumen de tokens de entrenamiento, composición del dataset de preentrenamiento ni si el modelo derivado se afinó con RLHF o DPO; la ficha no lo especifica.

## Capacidades

- Generación de texto en inglés como tarea principal (`text-generation`).
- Rama conversacional declarada en los metadatos del repositorio.
- Ejecución en `llama.cpp` con soporte de plantilla Jinja (`--jinja` en los ejemplos).
- Decodificación especulativa mediante el drafter DFlash2 acoplado al modelo objetivo, con umbral `--draft-p-min 0.60` recomendado.
- Cuantizaciones extremas (1-bit IQ y 1,69-bit ternario para el drafter) para despliegues con memoria muy limitada, frente a la cuantización estándar de 4 bits.
- Soporte de offload completo a GPU (`-ngl 99 -ngld 99`) en los comandos de ejemplo.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Inferencia en local con `llama.cpp`: el paquete está pensado para cargar los GGUF directamente desde disco y ejecutar con `llama-cli` usando offload completo a GPU; es el escenario principal para el que existen los ficheros.
- Despliegue en nodos con GPU de memoria limitada: la cuantización IQ1_M (16,64 GiB) permite cargar el modelo donde Q4_K_M (22,83 GiB) no cabría, manteniendo un drafter ternario de 218 MiB para acelerar la generación.
- Generación de texto con baja latencia por tok/s: con la decodificación especulativa DFlash2 el autor reporta entre 239,8 y 318,3 tok/s en H200 con Q4_K_M, lo que encaja con escenarios interactivos o de serving de baja latencia.
- Evaluación comparativa de arquitecturas híbridas MoE+Mamba2 frente a transformers puros: el repositorio permite reproducir pruebas con `llama.cpp` y benchmarking de tok/s con y sin drafter.
- Calibración y ajuste de cuantizaciones: la importancia matrix y el dataset OpenFrontier-10K permiten regenerar cuantizaciones propias o reproducir las publicadas.
- Integración con flujos de inferencia en servidor: los ficheros GGUF son consumibles por el runtime `llama.cpp` y, según los tags, con endpoints compatibles (`endpoints_compatible`).
- Uso conversacional en inglés: el repo se etiqueta como `conversational` y está marcado solo para `en`, adecuado para asistentes o generación en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento reportado es de velocidad de generación con decodificación especulativa sobre H200:

| Configuración | Tok/s reportados |
|---|---|
| Q4_K_M + DFlash2 Q4_K_M | 239,8 – 318,3 tok/s |
| IQ1_M + DFlash2 TQ1_0 | 228,6 tok/s |

## Requisitos de hardware

- VRAM mínima aproximada para los pesos del modelo objetivo: ~16,64 GiB para IQ1_M y ~22,83 GiB para Q4_K_M, más overhead de KV cache y tensores en runtime.
- Drafter adicional: 218 MiB (TQ1_0) o 338,1 MiB (Q4_K_M).
- GPU recomendadas: H200 es la placa donde el autor ha validado y medido rendimiento; no se detallan otras GPU probadas.
- ¿Cabe en GPU de consumo? Con Q4_K_M (~22,83 GiB) no cabría en tarjetas de 24 GiB en un despliegue holgado con contexto; IQ1_M (~16,64 GiB) podría intentarse en GPUs de 24 GiB, aunque la ficha no aporta pruebas. No disponible confirmación oficial en RTX 4090 u otras.
- Opciones de despliegue: `llama.cpp` (`llama-cli --spec-type draft-dflash2 --draft-p-min 0.60 -ngl 99 -ngld 99 -c 8192 --jinja`). Con el tag `endpoints_compatible`, el runtime puede integrarse en servidores tipo endpoint.
- Throughput calculado: 239,8 a 318,3 tok/s en Q4_K_M y 228,6 tok/s en IQ1_M con el drafter ternario en H200.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizaciones | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Cascade-OpenFrontier-GGUF | Derivado GGUF de Nemotron Labs Cascade 3 (MoE + Mamba2) | GGUF Q4_K_M e IQ1_M + drafter DFlash2 | OpenMDW-1.1 | Hugging Face (este repo) |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | Modelo base MoE/Mamba2 de NVIDIA | no detalladas aquí | OpenMDW-1.1 | Hugging Face |
| dihazkawsar/Nemotron-Cascade-OpenFrontier | Modelo padre BF16 | BF16 | OpenMDW-1.1 | Hugging Face |
| leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2 | Drafter DFlash2 | no detalladas aquí | OpenMDW-1.1 | Hugging Face |

No se han facilitado comparaciones cuantitativas de rendimiento frente a modelos alternativos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Solo inglés: el modelo está marcado con `language: en`, por lo que su uso en castellano no está soportado oficialmente.
- Sesgos: no hay información sobre sesgos en la model card; al derivar de un modelo base de NVIDIA conviene revisar los sesgos del upstream antes de uso en producción.
- Riesgo de alucinación: no se reportan evaluaciones; como modelo generativo sin datos de verificación factual, el riesgo habitual de alucinación permanece.
- Licencia OpenMDW-1.1: aunque permite uso amplio, conviene revisar sus términos (enlace en la model card) antes de uso comercial y cumplir con las obligaciones de atribución para el modelo base, el drafter y el dataset de calibración.
- Cuantizaciones extremas (1-bit IQ y ternaria): la calidad puede degradarse de forma notable respecto a 4-bit; el autor no aporta métricas de calidad, solo de velocidad.
- Verificación declarada solo en H200: no hay garantía de que el rendimiento de decodificación especulativa con `--spec-type draft-dflash2` se comporte igual en otras GPU o en CPU.
- Valores de contexto: solo se aporta un `-c 8192` de ejemplo; no se confirma la longitud máxima real de contexto.
- El numero exacto de usuarios/descargas es 0 al momento de los datos, lo que indica que el repositorio acaba de publicarse y no tiene validación comunitaria todavía.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/dihazkawsar/Nemotron-Cascade-OpenFrontier-GGUF
- Modelo padre BF16: https://huggingface.co/dihazkawsar/Nemotron-Cascade-OpenFrontier
- Modelo base upstream: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Drafter upstream: https://huggingface.co/leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2
- Dataset de calibración: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Blog DFlash2 (Inco AI): https://inco.ai/blog/dflash2/
- Paper Z-Lab DFlash: https://arxiv.org/abs/2602.06036
