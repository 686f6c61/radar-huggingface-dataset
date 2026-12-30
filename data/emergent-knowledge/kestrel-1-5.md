# Emergent-Knowledge/kestrel-1.5

## Resumen

Kestrel 1.5 es un modelo de lenguaje base en inglés de 98,1 millones de parámetros, entrenado desde cero por Emergent Knowledge y publicado bajo licencia Apache 2.0. Se trata de un modelo de tipo híbrido recurrente-atención, diseñado para investigación y completado de texto, que introduce una arquitectura looped recurrent-attention: 24 capas físicas en las que los bloques centrales (capas 6 a 17) se ejecutan dos veces, alcanzando 36 capas efectivas de cómputo con un recuento de parámetros ligeramente inferior al de su predecesor, Kestrel 1.1.

La propuesta técnica combina capas recurrentes KDA+ (una variante de Gated DeltaNet-2) con capas de atención con query grouping (GQA), además de residuales de atención por bloques, tablas exactas de bigramas y trigramas y embeddings atados. Su contexto es de 4.096 tokens y el tokenizador es un ByteLevel BPE de 8.192 tokens.

Su relevancia actual estriba en que demuestra ganancias medibles de razonamiento y aritmética en un presupuesto de menos de 100 millones de parámetros: alcanza 30,46 en el índice de tres componentes del Open SLM Intelligence Index (frente a 28,45 de Kestrel 1.1) y sube 17,2 puntos en ArithMark-3. El repositorio ocupa 0,4 GB y los pesos FP32 rondan los 393 MB, lo que facilita su ejecución en CPU, CUDA o Apple Silicon sin extensiones personalizadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida recurrente-atención con ejecución en bucle; KDA+ y GQA con Attention Residuals por bloques |
| Parámetros totales | 98.099.890 (según model card); 98.214.578 según metadatos del Hub con embeddings atados |
| Parámetros activos | No aplica: no es un modelo MoE (no disponible) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantización | No disponible (los pesos publicados son safetensors en precisión completa; no se documentan cuantizaciones GGUF ni equivalentes) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (configuración de transformers, con código personalizado) |

Otros datos de arquitectura relevantes:

| Componente | Valor |
|---|---|
| Ancho oculto | 512 |
| Capas físicas / efectivas | 24 físicas, 36 ejecutadas (capas 6 a 17 repetidas una vez) |
| Capas recurrentes | 16 físicas (24 ejecutadas), KDA+ con 4 cabezas de ancho 128 |
| Capas de atención | 8 físicas (12 ejecutadas), 8 cabezas de query y 2 de key/value de ancho 64 |
| Capas feed-forward | SwiGLU con ancho intermedio de 1.536 |
| Residuales | Block Attention Residuals en grupos de 3 capas |
| Memoria explícita | Tablas exactas de bigramas (98.304) y trigramas (16.384) de ancho 32, con fallback composicional ante ausencias |
| Tokenizador | ByteLevel BPE de 8.192 tokens |
| Embeddings | Atados entre entrada y salida |

## Arquitectura y entrenamiento

El diseño es un híbrido recurrente-atención de 24 capas físicas en el que los bloques centrales se reejecutan, lo que eleva el cómputo efectivo a 36 capas con normas de revisita dedicadas y consultas de enrutamiento de profundidad en la segunda pasada. Cada grupo de tres capas físicas combina dos capas recurrentes KDA+ (vinculadas a Gated DeltaNet-2) con una capa de atención GQA. Los residuales usan Attention Residuals por bloques, y el modelo incorpora además tablas explícitas de búsqueda de bigramas y trigramas con anchos fijos.

La model card agradece la base investigadora abierta en Gated DeltaNet-2, Attention Residuals, Token-Superposition Training y MuonEq, que apuntan a los componentes de entrenamiento empleados. **No se publican** el número total de tokens de entrenamiento, la composición del dataset, la receta de mezclas ni si se aplicó RLHF o DPO; la card indica explícitamente que las fuentes, mezclas y detalles de receta se mantienen privados. El entrenamiento y la evaluación se realizaron con acceso a instancias de 8x RTX 5090 proporcionadas por una subvención de cómputo de Lium.

## Capacidades

- Generación de texto y completado de documentos en inglés, en modo base (sin instrucciones).
- Modelado autoregresivo con contexto de 4.096 tokens.
- Memoria explícita de n-gramas integrada en el modelo (bigramas y trigramas) que favorece la continuidad léxica y la recuperación de secuencias frecuentes.
- Razonamiento de sentido común y aritmético moderado verificable por benchmarks públicos (ARC, HellaSwag, PIQA, ArithMark).
- Ejecución en PyTorch estándar en CPU, CUDA y Apple Silicon sin extensiones nativas adicionales.
- No dispone de tool calling, function calling, modo de razonamiento explícito, visión ni audio: no están documentados.
- Capacidad multilingüe: limitada al inglés según los metadatos del repositorio.
- No está ajustado por instrucciones ni alineado para chat; no se documenta ningún proceso de RLHF.

## Casos de uso

- **Completado de texto asistido en editores**: dado su carácter de modelo base con contexto de 4.096 tokens, encaja en autocompletado de párrafos y sugerencias de continuación en inglés; el bajo footprint (unos 393 MB en FP32) permite ejecutarlo localmente en un portátil.
- **Investigación en arquitecturas híbridas**: es un caso de estudio reproducible para medir el efecto de reejecutar bloques, usar KDA+ frente a atención clásica y aplicar Attention Residuals por bloques, gracias a la licencia Apache 2.0 y al código disponible.
- **Evaluación y reproducción de benchmarks de SLM**: permite validar metodologías de puntuación por log-likelihood normalizada (ARC-Easy, ARC-Challenge, HellaSwag, PIQA) y prompts normalizados (ArithMark-3) con un modelo de menos de 100 M de parámetros.
- **Generación de texto sintético y datasets**: la ratio calidad-tamaño aritmética (62,50 % en ArithMark-3) lo hace útil para generar corpus de aritmética o de razonamiento de sentido común en inglés en cantidades grandes y a bajo coste.
- **Aplicaciones de borde (edge)**: al ejecutarse en CPU o Apple Silicon sin kernels personalizados, puede integrarse en prototipos de generación de texto en dispositivos sin GPU dedicada.
- **Destilación de datos y entrenamiento de clasificadores**: la combinación de 98 M de parámetros, tablas de n-gramas y embeddings atados lo convierte en candidato como generador incremental en pipelines de aumento de datos, o como base para ajuste fino sobre dominios concretos en inglés.
- **Banco de pruebas para cuantización e inferencia de bajo consumo**: los pesos FP32 (0,4 GB de repositorio) sirven para experimentar con precisión reducida y medir degradación de exactitud en modelos recurrentes-atención.

## Benchmarks y rendimiento

Evaluaciones zero-shot del propio autor en FP32 con los splits completos y las reglas de puntuación de la familia Kestrel. ARC-Easy, ARC-Challenge, HellaSwag y PIQA se puntúan por log-likelihood normalizada por longitud de caracteres; ArithMark-3 con prompts oficiales normalizados por número de tokens de continuación.

| Benchmark | Kestrel | Kestrel 1.1 | Kestrel 1.5 |
|---|---:|---:|---:|
| ARC-Easy | 56,86 % | 57,79 % | 61,91 % |
| ARC-Challenge | 28,67 % | 28,75 % | 32,25 % |
| HellaSwag | 41,93 % | 43,40 % | 44,35 % |
| PIQA | 66,54 % | 68,23 % | 68,06 % |
| ArithMark-3 | 42,00 % | 45,30 % | 62,50 % |
| ArithMark-4 | 36,08 % | 37,54 % | 44,66 % |
| Intelligence Index (3-bench) | 26,45 | 28,45 | 30,46 |
| Intelligence Index (leaderboard) | 24,11 | 26,10 | 29,61 |

Notas de lectura: el índice de tres componentes promedia puntuaciones corregidas por azar de HellaSwag, PIQA y ARC (ARC-Easy y ARC-Challenge con igual peso). ArithMark-4 está reservado por el equipo del leaderboard, por lo que la puntuación oficial puede diferir de la reportada aquí. No se han publicado comparativas cruzadas con modelos de terceros en la información disponible.

## Requisitos de hardware

- **VRAM en FP32**: en torno a 393 MB de pesos, más el estado de inferencia y las cachés; cabe con holgura en cualquier GPU de 8 GB o más.
- **VRAM con cuantización**: no se publican pesos cuantizados ni tablas de tamaño por precisión (INT8/INT4); en la práctica, la cuantización reduce el footprint proporcionalmente a los 393 MB de partida.
- **GPU recomendadas**: por tamaño, cualquier GPU consumer sirve; el autor agradece cómputo en 8x RTX 5090 para entrenamiento y evaluación, pero no es requisito de inferencia. Alternativas sobradas: RTX 4090, RTX 3090, A100, H100.
- **GPU consumer**: sí, cabe en tarjetas con 4 GB o menos; el cuello de botella no es VRAM sino el contexto de 4.096 tokens.
- **CPU y Apple Silicon**: soportado en PyTorch estándar sin extensiones personalizadas.
- **Opciones de despliegue**: `transformers` con `trust_remote_code=True` (soporte confirmado). No hay evidencia de variantes GGUF, vLLM, Ollama ni TGI; serían compatibilidades no verificadas.
- **Throughput y latencia**: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Rendimiento relevante | Disponibilidad |
|---|---:|---:|---|---|---|---|
| Kestrel 1.5 | 98,1 M | 4.096 | Inglés | Apache 2.0 | 30,46 en Intelligence Index (3-bench); 62,50 % en ArithMark-3 | Hugging Face, safetensors, código personalizado |
| Kestrel 1.1 | ~98 M (ligeramente superior) | No disponible | Inglés | Apache 2.0 (por inferencia de la serie) | 28,45 en Intelligence Index (3-bench); 45,30 % en ArithMark-3 | Hugging Face |
| Kestrel (versión original) | No disponible | No disponible | Inglés | Apache 2.0 (por inferencia de la serie) | 26,45 en Intelligence Index (3-bench); 42,00 % en ArithMark-3 | Hugging Face |

No se dispone de comparativas con modelos de terceros del mismo rango de parámetros (por ejemplo, familias SLM abiertas de menos de 150 M de parámetros) en la información proporcionada: **no disponible**.

## Limitaciones y advertencias

- Es un modelo **base**: no está ajustado por instrucciones ni para chat; responderá completando texto, no cumpliendo órdenes.
- Lengua: solo inglés (`language: en`). El rendimiento en otros idiomas no está documentado y no debe asumirse.
- La card advierte de que el texto generado puede contener errores factuales; no hay datos de alucinación medidos.
- Contexto limitado a 4.096 tokens: inadecuado para tareas de documentos largos.
- Sesgos: no se publican evaluaciones de sesgo ni de toxicidad, ni detalles del corpus de entrenamiento, lo que impide auditar la composición del dataset.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, con obligaciones de atribución y aviso; sin embargo, el uso de código personalizado requiere revisar el modelo antes de activar `trust_remote_code`.
- Producción: el modelo usa código remoto (custom_code) y `trust_remote_code=True` en la carga; la verificación del código es indispensable en entornos productivos.
- Receta y datos privados: no es posible reproducir el entrenamiento, lo que limita la trazabilidad para usos regulados.
- Cifras y metadatos: hay una pequeña discrepancia entre los 98.099.890 parámetros de la card y los 98.214.578 de los metadatos del Hub (diferencia atribuible probablemente a los embeddings atados); conviene usar los valores del archivo de configuración si se requiere exactitud.
- Despliegue: no existen aún variantes cuantizadas publicadas (GGUF/INT8/INT4) ni soporte documentado en vLLM, Ollama o TGI, por lo que el despliegue en servidores de inferencia maduros puede requerir trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Emergent-Knowledge/kestrel-1.5
- Modelo predecesor (Kestrel 1.1): https://huggingface.co/Emergent-Knowledge/kestrel-1.1
- Leaderboard de referencia: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Paper Gated DeltaNet-2: https://arxiv.org/abs/2605.22791
- Paper Attention Residuals: https://arxiv.org/abs/2603.15031
- Paper Token-Superposition Training: https://arxiv.org/abs/2605.06546
- Paper MuonEq: https://arxiv.org/abs/2603.28254
- Patrocinador de cómputo (Lium): https://lium.io
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
