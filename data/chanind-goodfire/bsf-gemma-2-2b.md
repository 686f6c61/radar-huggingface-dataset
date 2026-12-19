# chanind-goodfire/bsf-gemma-2-2b

## Resumen

`chanind-goodfire/bsf-gemma-2-2b` es un conjunto de block-sparse featurizers (BSF) entrenados sobre el flujo residual (residual stream) de `google/gemma-2-2b`, un modelo de lenguaje de 2.000 millones de parametros. No es un modelo generativo en si mismo: es una herramienta de interpretabilidad mecanicista que descompone las activaciones internas del modelo base en caracteristicas dispersas y agrupadas en bloques, siguiendo la estela de los sparse autoencoders (SAE) pero con una variante de agrupacion por bloques.

El autor es `chanind-goodfire` y el repositorio se distribuye a traves de la libreria `saelens` (SAELens), con un peso total de 2,4 GB. La propuesta tecnica es un JumpReLU block-sparse featurizer (`tf_bndiag`) en el que los latentes se agrupan en bloques de 4, y un bloque se considera activo cuando la norma L2 de sus pre-activaciones supera un umbral. El L0 se cuenta en bloques, no en latentes individuales.

Su relevancia actual es metodologica: ofrece una alternativa a los SAE clasicos para analizar representaciones internas de Gemma 2 2B, con metricas detalladas de reconstruccion (FVU, dCE) y de mortalidad de bloques. La carga requiere una version de SAELens con soporte de BSF, disponible de momento solo mediante una pull request abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JumpReLU block-sparse featurizer (`tf_bndiag`) sobre el residual stream de `google/gemma-2-2b` |
| Parametros totales | no disponible (el repo pesa 2,4 GB; no se indica el numero de parametros del featurizer) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | 1024 tokens (contexto de entrenamiento del featurizer) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el featurizer opera sobre activaciones, no sobre texto) |
| Licencia | no disponible |
| Formato de pesos | pesos cargables con SAELens (`SAE.load_from_disk`); formato de fichero no especificado |
| Libreria | saelens |
| Punto de enganche | `blocks.1.hook_resid_post` (capa 1) |
| Bloques | 16.384 |
| Tamano de bloque | 4 |
| Latentes | 65.536 |
| L0 objetivo | 8 / 32 bloques-latentes y 32 / 128 bloques-latentes segun variante |

## Arquitectura y entrenamiento

Cada BSF agrupa sus latentes en bloques de `block_size` (4 en este caso). Un bloque se activa en un token cuando la norma L2 de sus pre-activaciones supera el umbral del bloque, y los latentes del bloque activo conservan sus pre-activaciones con signo. El L0 se mide en bloques, de modo que un L0 de 8 bloques equivale a 32 latentes activos. Los pesos actuan sobre las activaciones crudas del residual stream: el escalado de entrada usado en entrenamiento se pliega exactamente en los pesos. Cada bloque del decodificador se reescala para que su norma RMS por fila sea 1 (convencion de decodificador unit-norm de SAELens aplicada por bloque), y el factor `c_g` del bloque se traslada a las columnas del codificador, al sesgo y al umbral, de forma que los mismos bloques se activan y las reconstrucciones no cambian. Solo es exacto un factor por bloque porque el umbral se aplica a la norma de todo el bloque; las filas dentro de un bloque pueden tener normas distintas, y cada `stats.json` lista `c_g` y la dispersion de normas por fila.

El entrenamiento usa `pile_fuzzysubstr`, una muestra de documentos de `monology/pile-uncopyrighted` deduplicada con FuzzySubstr (split de train en orden de corpus, evaluacion sobre el split retenido disjunto), con contexto de 1024 tokens y sin usar BOS como fila de entrenamiento. La receta: optimizador Adam con lr 0,0002, betas (0,9, 0,95), warm-up lineal sobre el 1% inicial de pasos y decaimiento coseno; batch de 4.096 tokens; sin perdida auxiliar de bloques muertos. El L0 objetivo se anela geometricamente de 64 al L0 objetivo durante los primeros 200M tokens y despues se mantiene con un controlador de ascenso dual. La inicializacion parte de un SAE de warm-up (131k latentes, L0 128) mas agrupacion por co-activacion (Jaccard >= 0,2, tope 32, relleno de parejas), con umbrales JumpReLU sembrados a partir de las normas de pre-activacion crudas de los bloques (`rawnorm`).

## Capacidades

- Interpretabilidad mecanicista: descompone activaciones del residual stream de Gemma 2 2B en caracteristicas dispersas agrupadas en bloques.
- Codificacion y decodificacion de activaciones: `sae.encode(x)` y `sae.decode(z)` operan sobre activaciones crudas.
- Analisis de mortalidad y tasa de activacion: metricas `dead`, `inert`, `rare` y bandas de tasa por bloque.
- Evaluacion cuantitativa de reconstruccion: FVU (varianza residual / varianza total) y dCE (incremento de entropia cruzada de siguiente token en nats/token).
- No es un modelo generativo: no produce texto, no hace tool calling, no soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues propias ni de vision o audio.

## Casos de uso

- Analisis de caracteristicas en Gemma 2 2B: cargar el featurizer en SAELens y codificar activaciones de la capa 1 para identificar bloques de caracteristicas activos en un corpus concreto, usando la variante L0 8 o L0 32 segun el nivel de dispersion deseado.
- Investigacion de interpretabilidad comparada: comparar el comportamiento de bloques agrupados (BSF) frente a SAE clasicos sobre el mismo residual stream, midiendo FVU y dCE en tokens retenidos.
- Deteccion de caracteristicas raras: usar las bandas de tasa de activacion (`rare < 1e-6`) para localizar bloques que se activan muy esporadicamente y estudiarlos como posibles caracteristicas especializadas.
- Auditoria de reconstruccion: emplear el dCE de 0,033 nats (L0 8) y 0,019 nats (L0 32) para decidir que variante introduce menor distorsion en la prediccion de siguiente token antes de integrarla en un pipeline de analisis.
- Estudio de mortalidad de bloques: monitorizar los bloques `dead` (8 en L0 8, 7 en L0 32) e `inert` (21 y 20) para ajustar umbrales o diagnosticar problemas de entrenamiento en futuras replicas.
- Formacion y docencia: usar el featurizer como ejemplo reproducible de agrupacion por co-activacion y anelamiento de L0 con controlador de ascenso dual en cursos de interpretabilidad.

## Benchmarks y rendimiento

Metricas publicadas en la model card sobre tokens retenidos (FVU = varianza residual / varianza total sobre todos los tokens no-BOS; dCE = incremento de entropia cruzada de siguiente token en nats/token con la reconstruccion insertada en cada posicion no-BOS).

| Folder | Capa | Bloques | Tamano bloque | Latentes | L0 objetivo (bloques/latentes) | L0 bloques | L0 latentes | FVU | dCE (nats) | dead | inert | dead (train, ventana) | rare (<1e-6) | Bandas de tasa % (<1e-6 / 1e-6..1e-5 / 1e-5..1e-4 / >=1e-4) | Tokens | Ctx |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `layer_1/blocks_16k_size_4/l0_8` | 1 | 16.384 | 4 | 65.536 | 8 / 32 | 8,03 | 32,1 | 0,112 | 0,033 | 8 | 21 | 8 | 0,05% | 0,0 / 0,1 / 8,7 / 91,2 | 2e+09 | 1024 |
| `layer_1/blocks_16k_size_4/l0_32` | 1 | 16.384 | 4 | 65.536 | 32 / 128 | 32,08 | 128,3 | 0,085 | 0,019 | 7 | 20 | 7 | 0,04% | 0,0 / 0,1 / 5,6 / 94,3 | 2e+09 | 1024 |

No se han publicado resultados de benchmarks comparativos con otros featurizers o SAE en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 2,4 GB, por lo que cargar ambos featurizers completos requiere del orden de varios GB de memoria, y ademas hay que cargar `google/gemma-2-2b` para obtener las activaciones.
- GPU recomendadas: no disponibles en la informacion proporcionada; el modelo base Gemma 2 2B cabe en GPUs consumer de gama media-alta, pero no se especifican requisitos del featurizer.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo base y del repo, aunque no se confirma en la documentacion.
- Opciones de despliegue: carga mediante SAELens (`SAE.load_from_disk`) con la rama de la pull request `feat/block-sparse-featurizers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un featurizer.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `chanind-goodfire/bsf-gemma-2-2b` | BSF sobre Gemma 2 2B | no disponible (repo 2,4 GB) | 1024 tokens (entrenamiento) | FVU 0,085-0,112; dCE 0,019-0,033 nats | no disponible | Hugging Face, requiere SAELens con PR 844 |
| SAE de warm-up (131k latentes, L0 128) | SAE clasico | no disponible | 1024 tokens | no disponible | no disponible | usado como inicializacion, no distribuido en este repo |
| Otros SAE/BSF para Gemma 2 2B | SAE/BSF | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos con alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a prompts; es un featurizer para analisis de activaciones.
- La carga requiere SAELens con soporte de BSF, disponible solo en la pull request `decoderesearch/SAELens#844`; un `pip install sae-lens` estandar no puede cargar estos ficheros todavia.
- Entrenado solo sobre el residual stream de la capa 1 (`blocks.1.hook_resid_post`) de Gemma 2 2B; no cubre otras capas ni otros modelos.
- Contexto de entrenamiento limitado a 1024 tokens, lo que restringe el analisis a ventanas cortas.
- Dataset de entrenamiento basado en `monology/pile-uncopyrighted` deduplicado; los sesgos del corpus pueden reflejarse en las caracteristicas aprendidas.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Hay bloques muertos (8 y 7) e inertes (21 y 20) en las dos variantes, lo que indica capacidad no utilizada.
- Solo es exacto un factor de reescalado por bloque; las filas dentro de un bloque pueden tener normas distintas, lo que introduce aproximaciones en la interpretacion fina de latentes individuales.
- Riesgo de alucinacion no aplica directamente al featurizer, pero las interpretaciones de caracteristicas derivadas de el deben validarse con evidencia adicional.

## Enlaces

- Hugging Face: https://huggingface.co/chanind-goodfire/bsf-gemma-2-2b
- Pull request de SAELens con soporte BSF: https://github.com/decoderesearch/SAELens/pull/844
- Rama de instalacion: `pip install "sae-lens @ git+https://github.com/decoderesearch/SAELens.git@feat/block-sparse-featurizers"`
- Modelo base: `google/gemma-2-2b` (no se proporciona URL en la informacion disponible)
- Dataset de entrenamiento: `monology/pile-uncopyrighted` (no se proporciona URL en la informacion disponible)
