# lyraaaa/qwen4-rs-lenses

## Resumen

`lyraaaa/qwen4-rs-lenses` es un conjunto de lentes jacobianas (R-lens, S-lens y residual scale) calculadas sobre el modelo base `Qwen/Qwen4-35B-A3B`, orientadas a interpretabilidad mecanicista. No es un modelo generativo: es un artefacto de analisis que permite proyectar vectores de escritura y lectura de neuronas, expertos y cabezas de atencion hacia el espacio de `lm_head` y hacia `embed_tokens`, siguiendo las convenciones de la familia `stdlogits/neuron-lens` v3.0.

El paquete cubre todas las capas del modelo base (4 ramas de hyper-connections `GatedResidual`, Gated DeltaNet con puertas sigmoideas, Qwen Sparse Attention, embeddings PLE de n-gramas en la capa 2 con convolucion causal dilatada y MoE de 256 expertos mas experto compartido), con mapas de dimension `2048 x 2048` por capa, almacenados en fp32. La R-lens termina en la capa penultima (`L39`, capas `0..38`) para evitar el ruido del ultimo bloque, mientras que la S-lens cubre `0..39`.

Su relevancia radica en que proporciona, por primera vez para esta arquitectura, mapas jacobianos verificados frente a `torch.autograd.functional.jacobian` con tolerancia `< 1e-4`, junto con fiabilidad split-half por capa y procedencia exacta del corpus de ajuste (321 documentos de 512 tokens, 211 categorias). El repositorio ocupa 4.7 GB y se publica bajo licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lentes jacobianas sobre Qwen4-35B-A3B (hyper-connections de 4 ramas, Gated DeltaNet, Qwen Sparse Attention, MoE de 256 expertos + experto compartido, PLE en capa 2) |
| Parametros totales | No disponible para el artefacto; el modelo base es Qwen4-35B-A3B (35B totales segun nomenclatura) |
| Parametros activos | No disponible (modelo base MoE, nomenclatura A3B sugiere ~3B activos) |
| Longitud de contexto | No disponible para el artefacto; corpus de ajuste con documentos de 512 tokens |
| Tipos de cuantizacion | No disponible (mapas almacenados en fp32) |
| Idiomas soportados | No disponibles (corpus de ajuste incluye 34 idiomas no ingleses) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.pt` (PyTorch, fp32) y JSON de procedencia |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado de extremo a extremo, sino un conjunto de mapas jacobianos calculados sobre el modelo base. La R-lens (`r-lens/lens.pt` y `r-lens/mid.pt`) contiene `J[0..38]` de forma `[2048, 2048]`: la primera define `∂hc_mixer(H_39)/∂z_L` (escritura MLP/MoE hacia el estado mezclado penultimo antes de `lm_head`) y la segunda `∂hc_mixer(H_39)/∂a_L` (escritura DeltaNet/QSA hacia el mismo estado). La S-lens (`s-lens/in.pt`, `mid.pt`, `out.pt`) contiene `K[0..39]` de forma `[2048, 2048]`, mapeando embeddings de token a entradas de mixer, entradas de MLP/MoE y el dual inyectado por rama de la escritura MLP. El archivo `scale.pt` guarda la desviacion tipica por coordenada de `x / rms(x)` en entradas de mixer (`[41, 2048]`) y de MLP (`[40, 2048]`).

El ajuste se realizo sobre 321 documentos completos de 512 tokens (158.895 posiciones validas en `[16, 511)`), estratificados en mitades par (161 docs) e impar (160 docs) para medir fiabilidad split-half. El corpus cubre 211 categorias unicas: FineFineWeb (67 docs, uno por categoria), agent_tool (45), code (40, uno por lenguaje de `the-stack-smol-xl`), multilingual (34, uno por idioma de FineWeb-2), agent_swe (30 repos de SWE-smith-trajectories), reasoning_cot (25), chat (20), instruction (12), qa_stackexchange (10), science_arxiv (10), books_gutenberg (8), science_pubmed (8), legal_caselaw (7) y gov_usgpo (5). La tokenizacion usa el `tiktoken` nativo de Qwen4 con protocolo de chat y herramientas.

Las reglas RelP aplicadas incluyen: regla LN (normas con `rsqrt` constante), regla de identidad (SiLU linealizada como `σ(g) · dg`), regla de mitad (`β = 0.5` para puertas vectoriales como SwiGLU, DeltaNet, QSA y GatedResidual) y derivada verdadera para softmax, normalizaciones QSA, matriz de mezcla DeltaNet, router MoE, puerta sigmoidea del experto compartido, pesos de inyeccion por rama y puerta escalar de PLE. La fiabilidad split-half (`‖even − odd‖ / ‖mean‖`) es de mediana 0.034 para `r-lens/lens.pt`, 0.038 para `r-lens/mid.pt`, 0.062 para `s-lens/in.pt`, 0.080 para `s-lens/mid.pt` y 0.101 para `s-lens/out.pt` (≤0.12 hasta L35).

## Capacidades

- Proyeccion de vectores de escritura de neuronas, expertos y cabezas de atencion al espacio de `lm_head` mediante R-lens.
- Proyeccion inversa de direcciones de lectura y entradas de cabeza al espacio de `embed_tokens` mediante S-lens.
- Analisis de componentes individuales en arquitecturas con hyper-connections de 4 ramas y residual stream de 8192 dimensiones, manteniendo el espacio de trabajo en `d = 2048`.
- Escalado por coordenada de activaciones normalizadas (`scale.pt`) para interpretar magnitudes en entradas de mixer y MLP.
- Verificacion de fidelidad causal frente a jacobianos calculados por fuerza bruta con `torch.autograd.functional.jacobian` (tolerancia `< 1e-4`).
- Evaluacion de fiabilidad estadistica por capa mediante split-half sobre el corpus de ajuste.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento: es un artefacto de analisis, no un modelo de inferencia.

## Casos de uso

- Analisis de atribucion de logits: proyectar el vector `W_down[:, n]` de una neurona o experto concreto en la capa 15 mediante `R_out[15]` y multiplicar por la matriz de `lm_head` para obtener la contribucion directa de esa neurona a los logits de cada token del vocabulario.
- Auditoria de mecanismos en modelos MoE: usar `R_mid` para comparar la escritura de expertos ruteados frente al experto compartido en cada capa y detectar que expertos dominan la prediccion en dominios especificos (codigo, legal, agentes).
- Interpretabilidad de atencion: emplear `S_in` para mapear la entrada de una cabeza de atencion concreta al espacio de embeddings y caracterizar que patrones de token la activan, util en tareas de seguridad y alineamiento.
- Estudio de representaciones multilingues: con el corpus estratificado en 34 idiomas, comparar direcciones de lectura (`S_mid`) entre idiomas para identificar neuronas compartidas y especificas.
- Analisis de trazas de agentes: aplicar las lentes sobre slices de trayectorias de SWE-smith y Nemotron-Agentic para localizar donde se codifica la decision de invocar una herramienta o cambiar de estrategia.
- Validacion de tecnicas de steering: comprobar la fidelidad causal de intervenciones sobre el residual stream antes de desplegar tecnicas de edicion de activaciones en produccion.
- Investigacion reproducible: el repositorio incluye procedencia exacta (IDs de documento, 211 categorias) y fiabilidad split-half por capa, lo que permite replicar o auditar el ajuste de las lentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio reporta unicamente metricas de fidelidad y fiabilidad de las lentes:

| Metrica | Rango | Mediana |
|---|---|---|
| Split-half `r-lens/lens.pt` | 0.015–0.073 | 0.034 |
| Split-half `r-lens/mid.pt` | 0.012–0.116 | 0.038 |
| Split-half `s-lens/in.pt` | 0.011–0.092 | 0.062 |
| Split-half `s-lens/mid.pt` | 0.038–0.107 | 0.080 |
| Split-half `s-lens/out.pt` | 0.026–0.492 | 0.101 (≤0.12 hasta L35) |
| Split-half `scale.pt` (in) | 0.011–0.033 | 0.016 |
| Split-half `scale.pt` (mid) | 0.014–0.030 | 0.021 |
| Error frente a jacobiano fuerza bruta | < 1e-4 | No disponible |

## Requisitos de hardware

- VRAM para uso de las lentes: los mapas ocupan 4.7 GB en fp32; cargar `R_out` y `S_mid` completos requiere aproximadamente 2 x 39 x 2048 x 2048 x 4 bytes ≈ 1.3 GB, mas el modelo base si se ejecuta simultaneamente.
- Para aplicar las lentes sobre activaciones del modelo base es necesario cargar `Qwen/Qwen4-35B-A3B` (35B parametros totales, MoE con ~3B activos segun nomenclatura), lo que en fp16 requiere del orden de 70 GB de VRAM.
- GPU recomendadas para el modelo base: A100 80GB, H100 80GB o configuraciones multi-GPU; en consumer GPU solo es viable con cuantizacion agresiva del modelo base, no disponible en la informacion proporcionada.
- Las lentes en si pueden cargarse y aplicarse en CPU o en cualquier GPU consumer con >4 GB de VRAM, ya que son matrices de 2048 x 2048.
- Opciones de despliegue: no aplica inferencia generativa del artefacto; el modelo base se sirve con vLLM, TGI o llama.cpp segun cuantizacion, no disponible en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension del espacio | Capas cubiertas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lyraaaa/qwen4-rs-lenses` | R-lens + S-lens + scale sobre Qwen4-35B-A3B | 2048 | R-lens 0..38, S-lens 0..39 | CC-BY-4.0 | Hugging Face |
| `stdlogits/rs-lenses` | R-lens + S-lens (formato de referencia v3.0) | No disponible | No disponible | No disponible | Hugging Face |
| `stdlogits/neuron-lens` v3.0 | Neuron lens (referencia metodologica) | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita a los artefactos de interpretabilidad citados en la model card; no se dispone de datos de otros paquetes de lentes para modelos comparables.

## Limitaciones y advertencias

- El artefacto no es un modelo generativo: no puede usarse para inferencia, chat, codigo ni ninguna tarea predictiva por si solo.
- Las lentes estan ajustadas especificamente para `Qwen/Qwen4-35B-A3B`; aplicarlas a otro modelo o a una version distinta del base produce resultados sin garantia.
- La R-lens omite la capa 39 por diseno (v3.0 penultima capa); las escrituras de la capa 39 deben leerse directamente via `lm_head`, no a traves de `R_out`.
- La fiabilidad split-half de `s-lens/out.pt` se degrada en las ultimas capas (hasta 0.492), por lo que las proyecciones de ese archivo en capas cercanas a la salida deben interpretarse con cautela.
- Las reglas RelP introducen aproximaciones (regla LN, regla de identidad en SiLU, regla de mitad en puertas vectoriales); los jacobianos no son derivadas exactas de la funcion completa.
- El corpus de ajuste tiene 321 documentos de 512 tokens, lo que limita la cobertura de dominios largos y de contextos extensos.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero el modelo base `Qwen/Qwen4-35B-A3B` tiene su propia licencia que debe verificarse por separado.
- No se han publicado evaluaciones de sesgo ni de alucinacion del modelo base en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/lyraaaa/qwen4-rs-lenses
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia de formato: https://huggingface.co/stdlogits/rs-lenses
- Referencia metodologica: https://huggingface.co/stdlogits/neuron-lens
