# aidevgen/Lime-Qwen4-35B-A3B-GGUF

## Resumen

Lime-Qwen4-35B-A3B-GGUF es una cuantización GGUF experimental del modelo base Qwen/Qwen4-35B-A3B, publicada por aidevgen como sonda de investigación intermedia. El modelo emplea una arquitectura Mixture of Experts (MoE) con 56.376.690.560 parámetros totales en los metadatos del Hub y una ventana de contexto no especificada en la información disponible. Su propósito no es el despliegue en producción, sino documentar de forma transparente hasta dónde puede comprimirse la receta densa de Mango (tensores densos a Q4_K, grupo hyper-connection a Q5_K) si además se rebajan los expertos enrutados a Q3_K en todas las capas MoE.

La relevancia de esta ficha radica en que el propio autor la marca explícitamente como **failed-quality-gate**: la variante no supera el control de calidad interno de aidevgen y no se recomienda para uso productivo. Los resultados de validación (KLD medio de 0,1516 ± 0,0064 frente al fichero original, same-top-token del 84,98 % ± 0,71 %) incumplen el umbral estricto (KL ≤ 0,024, same-top ≥ 93 %) por un factor aproximado de 6, y también superan en torno al 50 % el presupuesto laxo de ~0,10 aprobado para variantes con pérdida. La publicación sirve como evidencia empírica de por qué las variantes distribuidas por aidevgen se detienen un nivel k-quant por debajo en los expertos (Cherry) en lugar de llegar a Q3_K.

El repositorio ocupa 27,8 GB y se distribuye en dos partes (16,27 GB + 11,52 GB), con 4.742 descargas y 1 like en el momento de la consulta. Está etiquetado para inglés, con licencia aidevgen-community-license-1.0 y librería gguf.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts); arquitectura GGUF `qwen4exp` |
| Parámetros totales | 56.376.690.560 (metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parámetros activos | no disponible (el sufijo A3B sugiere ~3B activos, sin confirmación en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF k-quant: tensores densos a Q4_K, grupo hyper-connection a Q5_K, expertos enrutados a Q3_K; cuantización de caché de chat a 4 bits por defecto en perfiles distintos de `exact` |
| Idiomas soportados | inglés (en) |
| Licencia | aidevgen-community-license-1.0 (license: other) |
| Formato de pesos | GGUF (dos ficheros: 16,27 GB + 11,52 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, una arquitectura MoE identificada en los ficheros GGUF como `qwen4exp`. Lime no es un modelo entrenado desde cero, sino una cuantización de ese base: combina la receta de tensores densos de Mango (413 tensores siempre leídos a Q4_K, con el grupo hyper-connection mantenido a Q5_K) con una reducción adicional de los expertos enrutados a Q3_K en todas las capas MoE. El nombre interno de build en las notas de investigación del autor es `mixB_e3`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. La cuantización sí incorpora técnicas específicas: uso de matrices de importancia (etiqueta `imatrix`), y en el motor de ejecución se mencionan decodificación especulativa MTP, pila de optimizaciones `AIDEV_*` para CPU y gestión de memoria de chat a 4 bits (ampliable a 16 bits con `--chat-bits 16` o `-ctk f16 -ctv f16` en `llama-server`).

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y respuesta multi-turno, condicionado a la ventana de contexto del modelo base (no especificada).
- Ejecución local en CPU y GPU mediante llama.cpp (b12969 o superior), ik_llama.cpp y el motor aidevgen.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Decodificación especulativa MTP en el motor aidevgen.
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Investigación sobre cuantización MoE: el caso principal es estudiar el impacto de bajar los expertos enrutados a Q3_K sobre la fidelidad respecto al modelo original, usando la métrica KLD y same-top-token como criterios objetivos.
- Reproducción de experimentos de control de calidad: permite a otros equipos replicar el protocolo de quality gate de aidevgen (KLD ≤ 0,024, same-top ≥ 93 %) y contrastar sus resultados con los publicados (KLD 0,1516, same-top 84,98 %).
- Evaluación comparativa de recetas de cuantización: sirve como punto de referencia frente a Mango (densos Q4_K) y Cherry (expertos un nivel por debajo), para medir el coste marginal de cada nivel k-quant adicional.
- Pruebas de motores de inferencia: al ser un GGUF estándar de arquitectura `qwen4exp`, puede usarse para validar compatibilidad de llama.cpp b12969+, ik_llama.cpp y aidevgen engine v1.2.4+ con modelos MoE cuantizados agresivamente.
- Experimentos académicos de sensibilidad de métricas: el autor señala que la métrica de 300 preguntas (96,33 % frente a 95,33 % de Mango) no detecta el daño que sí captura el gate de KL, lo que convierte a Lime en un caso de estudio sobre métricas de evaluación insuficientes.
- Despliegue en entornos con restricciones extremas de memoria donde se acepte pérdida de calidad: solo como último recurso y nunca en producción, dado el fallo explícito del quality gate.

## Benchmarks y rendimiento

| Métrica | Lime (Q3_K) | Umbral estricto | Umbral laxo | Resultado |
|---|---|---|---|---|
| KLD medio vs. original | 0,1516 ± 0,0064 | ≤ 0,024 | ~0,10 | Falla (≈6x sobre estricto, ≈50 % sobre laxo) |
| Same-top-token | 84,98 % ± 0,71 % | ≥ 93 % | no disponible | Falla |
| Ratio de perplejidad | 1,0147 ± 0,0149 | no disponible | no disponible | no disponible |
| Precisión en 300 preguntas | 96,33 % (vs. 95,33 % de Mango) | no disponible | no disponible | No significativo; el autor no lo considera autoritativo |

No se realizó medición de velocidad para este fichero; se evaluó principalmente como sonda de quality gate.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 27,8 GB en disco (16,27 GB + 11,52 GB), por lo que la inferencia completa requiere al menos esa huella más overhead de contexto y caché KV.
- GPU recomendadas: no disponible en la información; el autor indica que el perfil `exact_fast` y las optimizaciones `AIDEV_*` están orientadas a CPU y a tarjetas NVIDIA (con soporte Vulkan para otras tarjetas desde v1.2.6).
- Cabe en GPU de consumo: no disponible; con ~28 GB de pesos, no cabe en tarjetas de 24 GB sin offloading parcial a CPU o RAM del sistema.
- Opciones de despliegue: llama.cpp b12969 o superior, ik_llama.cpp, aidevgen engine v1.2.4+ (perfil `exact_fast`), `llama-server`.
- Latencia y throughput: no disponibles; no se midió velocidad para este fichero.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (gate) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lime (esta ficha) | 56,38B totales (MoE) | no disponible | Falla (KLD 0,1516) | aidevgen-community-license-1.0 | GGUF, 2 partes, 27,8 GB |
| Mango-Qwen4-35B-A3B-GGUF | mismo base | no disponible | Aprobado (receta densa Q4_K) | aidevgen-community-license-1.0 | GGUF, orientado a CPU |
| Cherry-Qwen4-35B-A3B-GPU-GGUF | mismo base | no disponible | Aprobado (expertos un nivel por debajo) | aidevgen-community-license-1.0 | GGUF, orientado a GPU |
| Kiwi-Qwen4-35B-A3B-1bit-GGUF | mismo base | no disponible | no disponible | aidevgen-community-license-1.0 | GGUF 1-bit |
| Ternberry-Qwen4-35B-A3B-Ternary-GGUF | mismo base | no disponible | no disponible | aidevgen-community-license-1.0 | GGUF ternario |

Todas las alternativas comparten el modelo base Qwen/Qwen4-35B-A3B y la misma licencia; la diferencia principal es el nivel de cuantización y el estado del quality gate.

## Limitaciones y advertencias

- **Fallo explícito del quality gate**: el autor declara que esta variante no se recomienda para producción; el KLD (0,1516) supera el umbral estricto por ~6x y el laxo por ~50 %.
- **Métrica engañosa**: la comparación de 300 preguntas (96,33 % vs. 95,33 %) no es estadísticamente significativa y el propio autor advierte que no debe tratarse como autoritativa frente al resultado de KLD.
- **Sesgos conocidos**: no disponibles en la información.
- **Riesgo de alucinación**: no cuantificado; al ser una cuantización con pérdida agresiva, la fidelidad respecto al base está degradada según las métricas de KL.
- **Idioma**: solo inglés; no se documenta soporte multilingüe.
- **Contexto**: longitud no especificada; además, el perfil `exact_fast` usa caché de chat a 4 bits por defecto, lo que puede alterar la redacción de las respuestas respecto a `exact`.
- **Licencia**: aidevgen-community-license-1.0 (license: other); deben revisarse los términos del fichero LICENSE antes de cualquier uso comercial.
- **Compatibilidad**: requiere llama.cpp b12969 o superior, ik_llama.cpp o aidevgen engine v1.2.4+; los comandos con `--dld-profile exact_fast` no funcionan en versiones anteriores.
- **Descarga en dos partes**: es necesario descargar ambos ficheros (16,27 GB + 11,52 GB) en la misma carpeta.
- **Sin medición de velocidad**: no hay datos de latencia ni throughput para este fichero.

## Enlaces

- Hugging Face: https://huggingface.co/aidevgen/Lime-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Mango (CPU): https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Cherry (GPU): https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Durian (uncensored): https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Kiwi (1-bit): https://huggingface.co/aidevgen/Kiwi-Qwen4-35B-A3B-1bit-GGUF
- Ternberry (ternary): https://huggingface.co/aidevgen/Ternberry-Qwen4-35B-A3B-Ternary-GGUF
- Motor aidevgen (releases): https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Sitio del autor: https://aidevgen.org
