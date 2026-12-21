# NEAR-AI/Kimi-K3.1-Pro-Mixed3b2b-NVFP4

## Resumen

`NEAR-AI/Kimi-K3.1-Pro-Mixed3b2b-NVFP4` es un checkpoint cuantizado en precisión mixta 3 bits / 2 bits con formato NVFP4 del modelo base `moonshotai/Kimi-K3.1-Pro`, publicado por NEAR-AI. Conserva los 2,78 billones de parámetros totales del original (896 expertos enrutados en 92 capas MoE) y la ventana de contexto completa de 327.680 tokens, pero reduce el tamaño en disco de 1,56 TB a 1,06 TB, lo que permite el despliegue en un único nodo de 8 GPU NVIDIA B200.

La relevancia de esta ficha radica en que demuestra una estrategia de cuantización agresiva (mezcla de 3 y 2 bits en los expertos enrutados, con escalas microscópicas E4M3 y transformada de Walsh-Hadamard de bloque 16) aplicada a un modelo de razonamiento de escala de billones de parámetros, manteniendo una paridad de comportamiento muy cercana al original: divergencia KL directa de 0,1943, acuerdo Top-1 del 87,11% y acuerdo Top-1 en tool calling del 96,94%.

El modelo es multimodal (pipeline `image-text-to-text`), está orientado a conversación, razonamiento y uso de herramientas, y se distribuye en formato safetensors pre-empaquetado para inferencia con vLLM. La licencia es la propia `kimi-k3.1-pro`, de tipo "other", con las restricciones que el titular original imponga.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (92 capas MoE, 896 expertos enrutados), con atención KDA/DSA y torre de visión |
| Parámetros totales | 2,78 T (2.780.000.000.000 aprox.); el contador del Hub muestra 57.369.533.184 porque solo indexa los 8 shards no enrutados en BF16/F32 |
| Parámetros activos | 104 B |
| Longitud de contexto | 327.680 tokens |
| Tipos de cuantización | NVFP4 con precisión mixta 3 bits / 2 bits en expertos enrutados (escalas E4M3, FWHT-16); pesos no enrutados en BF16/F32 sin modificar |
| Idiomas soportados | No disponible |
| Licencia | `kimi-k3.1-pro` (etiqueta `other`, enlazada en el repositorio) |
| Formato de pesos | safetensors (8 shards no enrutados BF16/F32 + 64 shards pre-empaquetados en `dep8_prequant/`) |
| Tokenizador | `kimi_k3` |
| Tamaño en disco | 1.061,28 GB (988,39 GiB), un 32% menor que el MXFP4 original (1,56 TB) |
| Librería de inferencia | vLLM |

## Arquitectura y entrenamiento

El modelo base `moonshotai/Kimi-K3.1-Pro` es una arquitectura MoE de 2,78 T de parámetros totales con 104 B activos por token y 896 expertos enrutados distribuidos en 92 capas MoE. Incluye atención de tipo KDA/DSA, una torre de visión (el pipeline es image-text-to-text), expertos compartidos, una capa densa en la posición 0 y una cabeza `lm_head` separada. El contexto nativo es de 327.680 tokens.

La intervención de NEAR-AI se limita a los expertos enrutados (2,72 T de parámetros, originalmente en MXFP4): aplica una transformada de Walsh-Hadamard de bloque 16 (`FWHT_16`) seguida de cuantización NVFP4 con precisión mixta 3 bits / 2 bits y escalas microscópicas E4M3. La asignación de bits por capa es sensible a la profundidad: las 4 capas de borde (L1, L2, L91, L92) mantienen el 100% de expertos en 3 bits; 28 capas de alta sensibilidad usan 36 expertos en 3 bits y 76 en 2 bits por rango; y las 60 capas restantes usan 24 en 3 bits y 88 en 2 bits por rango, con una media de 31,48 expertos en 3 bits por rango y sin capas completamente en 2 bits. Los pesos no enrutados (57,37 B: embeddings, visión, atención KDA/DSA, expertos compartidos, capa densa 0 y `lm_head`) se copian bit a bit sin modificar en BF16/F32. El checkpoint resultante está pre-empaquetado para paralelismo de expertos de 8 vías (`dep8_prequant/`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; esos datos corresponden a la model card del modelo original y no se incluyen en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text).
- Razonamiento de varios pasos con control de esfuerzo (`reasoning_effort=max` aparece en las evaluaciones del autor).
- Tool calling / function calling, con formato KVV verificado en las pruebas del autor.
- Uso en modo agente con cadenas de llamadas a herramientas.
- Capacidades multilingües: no disponible.
- Ventana de contexto muy larga (327.680 tokens) apta para documentos extensos y repositorios completos.
- No se documenta soporte de audio en la información disponible.

## Casos de uso

- Atención al cliente automatizada: con 327.680 tokens de contexto, el modelo puede mantener conversaciones multi-turno con historial largo y documentación de producto embebida, además de invocar herramientas internas (consultas de pedidos, estado de tickets) mediante tool calling.
- Agente de código en pipelines de CI/CD: el acuerdo Top-1 del 96,94% en tool calling permite integrar el modelo como planificador de acciones que lee ficheros, ejecuta tests y propone parches dentro de un bucle de agente.
- Análisis de documentos largos con imágenes: informes financieros, contratos o expedientes con gráficos y tablas pueden procesarse en una sola pasada gracias a la ventana de 327.680 tokens y a la torre de visión.
- Asistente de razonamiento matemático y científico: el modo de esfuerzo de razonamiento (`reasoning_effort`) permite ajustar la profundidad de la cadena de pensamiento según el coste de latencia aceptable.
- Revisión de código en repositorios grandes: el contexto extendido permite cargar múltiples ficheros y el historial de commits para revisiones cruzadas con llamadas a herramientas de búsqueda.
- Despliegue on-premise de alta capacidad: al caber en un nodo de 8× B200 con 1,06 TB, encaja en entornos con requisitos de soberanía de datos donde no se puede usar un servicio en la nube.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de NVFP4 mixto frente a MXFP4 en tareas de razonamiento y tool calling.

## Benchmarks y rendimiento

Los datos disponibles corresponden a métricas de paridad de cuantización frente al checkpoint original `moonshotai/Kimi-K3.1-Pro` (30.748 posiciones para métricas de logits; verificación de tool calling KVV en 5 épocas con `reasoning_effort=max`):

| Métrica | Kimi-K3.1-Pro (original) | Mixed 3b/2b NVFP4 |
|---|---:|---:|
| Expertos enrutados | 896 / 896 | 896 / 896 |
| Divergencia KL directa (menor es mejor) | 0,0000 (ref.) | 0,1943 |
| Acuerdo Top-1 de logits | 100% (ref.) | 87,11% |
| Top-3 (`Base1 ∈ Top3` / `Top3 ∩ Top3`) | 100% (ref.) | 96,77% / 80,20% |
| Top-5 (`Base1 ∈ Top5` / `Top5 ∩ Top5`) | 100% (ref.) | 98,19% / 79,50% |
| Top-10 (`Base1 ∈ Top10` / `Top10 ∩ Top10`) | 100% (ref.) | 98,95% / 78,87% |
| Acuerdo Top-1 en tool calling | 100% (ref.) | 96,94% |
| Precisión KVV bruta (350 muestras) | 80,00% | 79,14% |
| Tokens de salida KVV (345 muestras emparejadas, 0 bucles) | 66.745 (0 bucles) | 65.697 (-1,6%, 0 bucles) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 1.061,28 GB en disco; en memoria de GPU se necesita espacio para los pesos cuantizados más las cachés KV de 327.680 tokens, que pueden ser considerables según el batch y la longitud efectiva.
- GPU recomendadas: el autor indica despliegue en un único nodo de 8× NVIDIA B200, que es el escenario objetivo del pre-empaquetado `dep8_prequant/`.
- GPU de consumo: no cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de gama alta de escritorio; el modelo requiere hardware de centro de datos.
- Opciones de despliegue: vLLM (librería declarada en el repositorio); no se documentan otros motores compatibles con NVFP4 en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `NEAR-AI/Kimi-K3.1-Pro-Mixed3b2b-NVFP4` (este) | 2,78 T / 104 B | 327.680 | NVFP4 mixto 3b/2b, safetensors, vLLM | `kimi-k3.1-pro` (other) | Hugging Face, 82 descargas |
| `moonshotai/Kimi-K3.1-Pro` (original) | 2,78 T / 104 B | 327.680 | MXFP4, 1,56 TB | `kimi-k3.1-pro` | Hugging Face |
| Otras alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks estándar ni de otros modelos comparables en la información proporcionada, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- La cuantización introduce una divergencia medible: acuerdo Top-1 del 87,11% y divergencia KL de 0,1943 frente al original; en tareas sensibles a la precisión de logits puede haber degradación.
- El contador de parámetros del Hub muestra 57.369.533.184, no 2,78 T, porque solo indexa los shards no enrutados; herramientas que dependan de ese contador pueden calcular mal los requisitos de memoria.
- La licencia `kimi-k3.1-pro` es de tipo "other"; es necesario revisar el fichero LICENSE del repositorio antes de cualquier uso comercial.
- El modelo es multimodal y MoE de gran escala; el despliegue exige hardware de centro de datos (8× B200) y no es viable en GPU de consumo.
- Los idiomas soportados no están documentados en la información disponible; no se puede asumir cobertura multilingüe sin verificación.
- Riesgo de alucinación no cuantificado en la información disponible; como en cualquier modelo de razonamiento, conviene validar salidas en producción.
- El checkpoint está pre-empaquetado para paralelismo de expertos de 8 vías; otros planes de paralelismo pueden requerir reempaquetado.
- El repositorio ocupa más de 1 TB, lo que implica costes de descarga y almacenamiento elevados.

## Enlaces

- Hugging Face: https://huggingface.co/NEAR-AI/Kimi-K3.1-Pro-Mixed3b2b-NVFP4
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Licencia: https://huggingface.co/NEAR-AI/Kimi-K3.1-Pro-Mixed3b2b-NVFP4/blob/main/LICENSE
- Directorio de pesos pre-empaquetados: https://huggingface.co/NEAR-AI/Kimi-K3.1-Pro-Mixed3b2b-NVFP4/tree/main/dep8_prequant
- Perfil del autor: https://huggingface.co/NEAR-AI
