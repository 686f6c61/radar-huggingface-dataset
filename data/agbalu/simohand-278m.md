# agbalu/SiMohand-278M

## Resumen

SiMohand-278M es un modelo de embeddings de frases (sentence embeddings) de 278 millones de parámetros especializado en cabilio (taqbaylit, código `kab_Latn`), una lengua bereber de bajos recursos. Lo desarrolla el usuario agbalu y parte del backbone multilingüe `intfloat/multilingual-e5-base`, sobre el que se ha afinado con 511.549 pares de frases paralelas descontaminadas mediante Matryoshka Representation Learning (MRL). Su propósito es generar representaciones densas para recuperación semántica mono y cross-lingüe entre cabilio, inglés y francés.

El problema que resuelve es concreto: el tokenizador original de XLM-RoBERTa del backbone mapea caracteres clave del cabilio (`Ɛ`, `Ɣ`, `Ǧ`, `Ẓ`, `ẓ`) a `<unk>`, lo que provoca un colapso de representación (coseno medio de 0,8040 en pares no alineados). SiMohand corrige esto mediante una expansión dirigida del vocabulario (de 250.002 a 250.007 tokens) y ajuste contrastivo, restaurando la isotropía (coseno medio de 0,0042).

La relevancia actual radica en que ofrece recuperación cross-lingüe de alta precisión para una lengua de bajos recursos sin pasos intermedios de traducción, y con la posibilidad de truncar los embeddings a 64 dimensiones manteniendo el 97,0 % de Recall@1, lo que reduce 12 veces el almacenamiento del índice vectorial. El contexto máximo es de 128 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa), fine-tune de `intfloat/multilingual-e5-base` |
| Parametros totales | 278.043.648 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Cabilio (`kab`, `kab_Latn`), ingles (`en`), frances (`fr`) |
| Licencia | AƔBALU Community Model License 1.0 (`agbalu-community-model-1.0`) |
| Formato de pesos | safetensors |

Datos adicionales de arquitectura: 12 capas, dimensión oculta de 768, 12 cabezas de atención, vocabulario de 250.007 tokens, pooling por media seguido de normalización L2.

## Arquitectura y entrenamiento

SiMohand-278M es un encoder transformer basado en XLM-RoBERTa con 12 capas, dimensión oculta 768 y 12 cabezas de atención. Se construye sobre `intfloat/multilingual-e5-base` mediante fine-tuning con 511.549 pares de frases paralelas descontaminadas, empleando Matryoshka Representation Learning (MRL) con pérdidas de prefijo anidadas en cinco dimensiones de vector (768, 512, 256, 128 y 64). El pooling es por media seguido de normalización L2.

La innovación técnica destacable es doble. Por un lado, la expansión del vocabulario (250.002 a 250.007 tokens) para incorporar caracteres del cabilio que el tokenizador base mapeaba a `<unk>`, lo que resolvía el colapso de representación del backbone. Por otro, el entrenamiento MRL permite truncar los embeddings a dimensiones menores sin perder precisión de recuperación: la rebanada de 64 dimensiones conserva el 97,0 % de Recall@1 y reduce 12 veces el almacenamiento del índice vectorial. No se especifica en la información disponible el uso de RLHF o DPO.

## Capacidades

- Generación de embeddings densos de frases para similitud semántica y extracción de características.
- Recuperación cross-lingüe entre cabilio, inglés y francés sin traducción intermedia.
- Recuperación mono-lingüe en cabilio.
- Búsqueda semántica y ranking de pasajes para pipelines RAG.
- Agrupamiento no supervisado y deduplicación de corpus en cabilio.
- Matryoshka: truncado de embeddings a 512, 256, 128 y 64 dimensiones con pérdida mínima de precisión.
- Soporte de `text-embeddings-inference` y compatibilidad con endpoints.
- No es un modelo generativo: no realiza generación autorregresiva de texto ni tool calling.

## Casos de uso

- Busqueda semantica y RAG en cabilio: indexar documentos en cabilio y recuperar pasajes relevantes con consultas en el mismo idioma, aprovechando el Recall@1 del 97,0 % en el benchmark de 500 vías.
- Recuperacion cross-lingue cabilio-ingles-frances: alinear texto en cabilio con traducciones en inglés o francés sin pasar por un traductor intermedio, útil para corpus paralelos y alineación de documentos bilingües.
- Deduplicacion y agrupamiento de corpus en cabilio: usar los embeddings para clustering no supervisado y detección de duplicados en grandes colecciones de texto cabilio de baja calidad.
- Indexacion a gran escala con Matryoshka: truncar los vectores a 64 dimensiones para reducir 12 veces la memoria del índice vectorial manteniendo el 97,0 % de Recall@1, adecuado para despliegues con presupuesto de almacenamiento limitado.
- Sistemas de preguntas y respuestas con recuperacion de pasajes: combinar el modelo como retriever en un pipeline que recupera pasajes en cabilio o inglés antes de un componente generativo.
- Analisis de similitud semantica en investigacion linguistica: medir cercania entre frases cabilio para estudios de paráfrasis, variación dialectal o validación de traducciones.
- Motor de busqueda para contenidos comunitarios: búsqueda semántica sobre archivos, artículos o transcripciones en cabilio con consultas en cabilio, inglés o francés.

## Benchmarks y rendimiento

El autor declara los siguientes resultados en el model-index (no verificados). Evaluación de recuperación bitext de 500 vías sobre 500 pares retenidos de 18 fuentes frente a 499 distractores del dominio:

| Modelo | Recall@1 | Recall@5 | MRR | Coseno medio positivo | Coseno medio negativo | Margen coseno | Isotropia media |
|---|---|---|---|---|---|---|---|
| SiMohand-278M | 97,0 % | 99,8 % | 0,9833 | 0,7913 | 0,0013 | +0,790 | 0,0042 |
| `multilingual-e5-base` (backbone) | 63,8 % | 77,6 % | 0,7063 | 0,8547 | 0,7680 | +0,087 | 0,8040 |
| `LaBSE` (Google, baseline) | 22,2 % | 30,8 % | 0,2787 | 0,2730 | 0,0529 | +0,220 | 0,1754 |

Barrido de dimensiones Matryoshka (evaluado por el autor):

| Dimensiones | Recall@1 | Recall@5 | MRR | Margen coseno |
|---|---|---|---|---|
| 768 (vector completo) | 97,0 % | 99,8 % | 0,9833 | +0,790 |
| 512 | 97,0 % | 99,8 % | 0,9830 | +0,794 |
| 256 | 97,2 % | 99,8 % | 0,9838 | +0,802 |
| 128 | 97,2 % | 99,8 % | 0,9836 | +0,814 |
| 64 (12x comprimido) | 97,0 % | 99,6 % | 0,9819 | +0,826 |

Los distractores son frases en cabilio del dominio y sus traducciones paralelas, lo que prueba la discriminación semántica dentro del dominio objetivo.

## Requisitos de hardware

- Modelo de 278 millones de parámetros: la inferencia en precisión FP32 ocupa en torno a 1,1 GB de pesos (tamaño del repositorio reportado); no se publican cifras exactas de VRAM por cuantización.
- Cabe holgadamente en GPU de consumo: RTX 4090, RTX 3090 y GPUs con 8-16 GB de VRAM.
- GPU recomendadas para producción: A100, H100 o L4 para alto throughput; consumer GPU para cargas moderadas.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` (el modelo es compatible con endpoints), y bibliotecas de inferencia estándar de la familia Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- El truncado Matryoshka a 64 dimensiones reduce la memoria del índice vectorial 12 veces, no los requisitos de la GPU para inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recall@1 (bitext 500 vias) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiMohand-278M | 278M | 128 tokens | 97,0 % | AƔBALU Community Model 1.0 (uso no comercial gratuito; comercial con acuerdo) | Hugging Face |
| `intfloat/multilingual-e5-base` | ~278M | 512 tokens (backbone E5) | 63,8 % | MIT | Hugging Face |
| `LaBSE` (Google) | ~471M | 256 tokens | 22,2 % | Apache 2.0 | Hugging Face |

Nota: los Recall@1 corresponden a la evaluación del propio autor sobre el mismo benchmark de 500 vías en dominio cabilio; el contexto de 512 del backbone E5 no se traslada a SiMohand, que está configurado a 128 tokens. La licencia MIT de `multilingual-e5-base` no se hereda automáticamente en las salidas del fine-tune, que además tiene términos upstream aplicables.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para generación autorregresiva de texto, tool calling ni tareas de razonamiento.
- Clasificación de idiomas fuera de la distribución de entrenamiento (cabilio, inglés, francés): fuera del alcance declarado.
- Contexto máximo de 128 tokens: adecuado para frases y pasajes cortos, no para documentos largos sin troceado.
- Riesgo de alucinación: no aplica directamente al ser un modelo de embeddings; el riesgo se traslada al componente generativo que consuma los embeddings.
- Sesgos: no se documentan datos sobre sesgos en la información disponible; los pares paralelos provienen de 18 fuentes, lo que puede introducir sesgos de dominio.
- Licencia: uso gratuito solo para desarrollo personal no comercial, educación, investigación y uso comunitario. El uso por empresas, servicios pagados, trabajo para clientes y resultados monetizados requiere acuerdo comercial aparte. Aplican además términos upstream.
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (`verified: false`) en el model-index.
- El truncado Matryoshka debe hacerse antes de la normalización L2 para obtener vectores unitarios válidos.
- Al ser un fine-tune, la licencia del backbone (`multilingual-e5-base`, MIT) no concede permisos comerciales sobre el modelo resultante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agbalu/SiMohand-278M
- Licencia del modelo: https://huggingface.co/agbalu/SiMohand-278M/blob/main/LICENSE-MODEL
- Modelo base `intfloat/multilingual-e5-base`: https://huggingface.co/intfloat/multilingual-e5-base
- Contacto para acuerdos comerciales: abderahmane.ainouche.ai@gmail.com
