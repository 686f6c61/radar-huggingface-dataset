# kataguru/Muse-Glimmer-1.5-30B-QuantWise-v3-MLX-17GB

## Resumen

Muse-Glimmer-1.5-30B-QuantWise-v3-MLX-17GB es una cuantización de 6 bits en formato MLX del modelo multimodal Muse-Glimmer-1.5-30B de Meta Models, publicada por el usuario kataguru (Jari Katajisto). El modelo base es un transformer denso de 52 capas con arquitectura SwiGLU y torre de visión, y esta versión elimina el entrenamiento de cuantización mediante un método propio denominado QuantWise v3, que aplica GPTQ con descomposición de Cholesky en bloque sobre la matriz W_dn de SwiGLU, junto con una técnica de desactivación selectiva denominada SOMA. El resultado ocupa 16,92 GiB, aproximadamente 3,4 GiB menos que la cuantización estándar de 4 bits de `mlx-community`, y cabe en Macs con 24 GB de memoria unificada o más.

Según la model card, el modelo está pensado para su uso en Apple Silicon mediante bibliotecas como `mlx-lm`, `mlx-vlm`, LM Studio y oMLX. La torre de visión se mantiene sin cambios en BF16, con 809 tensores de visión, y la ficha destaca que este formato es compatible con claves idénticas a las del modelo base. El autor publica también un modelo drafter auxiliar para decodificación especulativa en finlandés. La cuantización está orientada a desarrolladores que necesitan razonamiento multimodal y generación de texto aproximadamente al 80 % de precisión del modelo BF16, en equipos de sobremesa Apple sin GPUs dedicadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas, SwiGLU, con torre de visión multimodal (ViT) |
| Parámetros totales | No disponible (la model card no declara el conteo; el nombre del modelo indica 30B, sin verificar) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | MLX affine de 6 bits en atención, embeddings y cabeza de salida; MLP en capas periféricas (L00–05 y L48–51) a 3 bits en gate/up y 4 bits en down; MLP en capas centrales (L06–47) a 2 bits en gate/up y 4 bits en down; visión en BF16; grupo 64 |
| Idiomas soportados | Inglés, finlandés y multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors para MLX (repositorio de 18,2 GB; peso total 16,92 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 52 capas densas con módulos SwiGLU, atención multi-cabeza y una torre de visión ViT más adaptadores y proyección de visión, con un total de 2.272 claves de peso en el formato estándar de `mlx-lm`. El pipeline declarado es `image-text-to-text`, lo que indica entrada de imágenes junto con texto y salida de texto.

El proceso de cuantización destacable de esta versión es QuantWise v3, descrito en la model card como un algoritmo que combina GPTQ con descomposición de Cholesky en bloque sobre 104 bloques y 312 bloques, y el cálculo exacto en forma cerrada de W_dn mediante Ridge con SwiGLU, usando 32.768 tokens de calibración multilingües. Según los datos de la model card, esta técnica reduce la divergencia KL de validación en un 57,4 % frente a la cuantización estándar `mlx_lm.convert` (RTN) al mismo tamaño de bytes. Además, se aplica SOMA, una técnica de proyección ortogonal de Gram-Schmidt que suprime ejes asociados a propaganda y rechazos excesivos sobre las capas 18 a 46, manteniendo los límites de seguridad para contenido dañino severo. La torre de visión se mantiene íntegra en BF16. No se especifican datos de entrenamiento humano ni proceso de RLHF más allá de los usados en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés y finlandés, con soporte multilingüe adicional.
- Razonamiento de texto y código, con evaluación incluida de perplejidad y KL en corpus de código.
- Comprensión de imágenes (pipeline image-text-to-text) con torre de visión completa en BF16.
- Función de continuación de texto con formato conversational.
- Compatibilidad con el formato de pesos y utilidades estándar de `mlx-lm` y `mlx-vlm`.
- Compatibilidad con LM Studio y oMLX en Apple Silicon.
- Decodificación especulativa disponible mediante el modelo complementario DFlash2-FI del mismo autor (no incluido en este repositorio).
- No se declara soporte de tool calling ni function calling en la model card.

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo puede ejecutarse directamente con `mlx-lm` y LM Studio en equipos Apple Silicon de 24 GB o más, ofreciendo un asistente privado con soporte multimodal sin depender de la nube.
- Análisis de imágenes con descripción en finlandés: la torre de visión en BF16 y su soporte de finlandés permiten transcribir textos de capturas y fotografías en este idioma.
- Generación de código y documentación técnica en local: la cuantización mantiene una baja perplejidad en código (3,56 frente a 5,00 del RTN estándar), adecuada para autocompletado y elaboración de documentación en Macs personales.
- Investigación sobre cuantización: el repositorio es un caso de estudio reproducible con la preimpresión de QuantWise v3 y las tablas de PPL, KL y Top-1, útil para replicar experimentos de GPTQ en modelos SwiGLU.
- Evaluación de técnicas de desactivación selectiva: SOMA se describe con detalle y permite comparar su efecto sobre rechazos excesivos y propaganda frente al modelo base.
- Traducción y redacción multilingüe: el uso en finlandés e inglés como idiomas principales permite tareas de redacción y traducción sin conexión en portátiles Apple.
- Prototipos de agentes con visión en dispositivos personales: aunque no se documenta tool calling, la combinación de texto e imagen facilita prototipos como transcripción de documentos escaneados y resúmenes a partir de ellos.

## Benchmarks y rendimiento

Datos declarados por el autor a tamaño idéntico de 16,92 GiB, medidos con MLX 0.32.5:

| Método | PPL FI | KLD FI | Top-1 FI | PPL EN | KLD EN | Top-1 EN | PPL Código | KLD Código | Top-1 Código | KLD medio 3 idiomas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 oficial | 3,3390 | 0,0000 | 100,00 % | 2,7209 | 0,0000 | 100,00 % | 2,7836 | 0,0000 | 100,00 % | 0,0000 |
| RTN estándar `mlx-lm` (mismo tamaño) | 6,3379 | 0,6800 | 70,30 % | 4,7717 | 0,5845 | 72,02 % | 4,9991 | 0,5964 | 71,55 % | 0,6203 |
| QuantWise v3 MLX + SOMA | 4,1668 | 0,2329 | 82,49 % | 3,8017 | 0,3128 | 81,12 % | 3,5588 | 0,2479 | 83,37 % | 0,2645 |

El autor indica también una reducción del error cuadrático medio de 0,1118 a 0,0419 (−62,5 %) en las matrices W_dn de SwiGLU a lo largo de las 52 capas. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 16,92 GiB para los pesos; con caché KV se recomienda como mínimo 24 GB de memoria unificada.
- GPU recomendadas: Apple Silicon de la familia M (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max con 24 GB o más). No es compatible con GPUs NVIDIA o AMD en este formato; para ellas sería necesario convertir a safetensors estándar o GGUF, no incluidos en este repositorio.
- Cabe en consumer: sí, en portátiles y sobremesas Apple con 24 GB o más. No cabe en equipos de 16 GB o menos.
- Opciones de despliegue: `mlx-lm`, `mlx-vlm`, LM Studio (motor MLX) y oMLX.
- Latencia y throughput estimados: no disponibles; la model card no aporta cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Compatibilidad Apple Silicon | Licencia | Rendimiento (KLD medio 3 idiomas) |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-QuantWise-v3-MLX (este) | 16,92 GiB | No disponible | Sí (MLX) | Apache-2.0 | 0,2645 |
| Muse-Glimmer-1.5-30B-MLX-4bit (mlx-community) | ~20,3 GiB | No disponible | Sí (MLX) | Apache-2.0 | No disponible en la model card, referencia RTN a bytes equivalentes: 0,6203 |
| Muse-Glimmer-1.5-30B BF16 | No disponible | No disponible | Parcial (superior a 24 GB) | Apache-2.0 | 0,0000 (referencia) |
| Muse-Glimmer-1.5-30B-DFlash2-FI | No disponible | No disponible | Sí (MLX) | No disponible | No disponible (es un drafter) |

## Limitaciones y advertencias

- La cuantización introduce pérdida de calidad: el modelo cuantizado obtiene un 81–83 % de coincidencia Top-1 frente al BF16, por lo que no es equivalente al modelo original.
- El nombre del modelo indica 30B de parámetros, pero el repositorio no declara el recuento de parámetros verificado.
- No se dispone de longitud de contexto documentada, lo que impide planificar despliegues con ventanas largas.
- La model card no documenta soporte de tool calling ni function calling; su uso como agente requiriere validación previa.
- SOMA modifica el comportamiento de rechazo y censura en las capas 18–46; aunque el autor afirma que mantiene los límites para contenido dañino severo, no hay auditoría externa publicada y el término "uncensoring" debe evaluarse antes de usos sensibles.
- El formato MLX solo funciona en Apple Silicon; para otros entornos hay que reconvertir el modelo, y no se garantiza que esa reconversión reproduzca los resultados.
- El repositorio tiene 0 descargas y 0 me gusta en el momento de la ficha, por lo que carece de validación comunitaria.
- El idioma principal declarado es finlandés e inglés; el rendimiento en castellano no está evaluado en la model card.
- El riesgo de alucinación, sesgos y datos de entrenamiento no están documentados en esta ficha; hay que remitirse a la model card del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/Muse-Glimmer-1.5-30B-QuantWise-v3-MLX-17GB
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter auxiliar DFlash2-FI: https://huggingface.co/kataguru/Muse-Glimmer-1.5-30B-DFlash2-FI
- Preimpresión QuantWise v3: https://doi.org/10.5281/zenodo.25645040
- Preimpresión QuantWise v1.0.0: https://doi.org/10.5281/zenodo.25586970
