# lyraaaa/qwen4-rs-lenses

## Resumen

`lyraaaa/qwen4-rs-lenses` es un artefacto de interpretabilidad mecanicista, no un modelo generativo. Contiene lentes jacobianas (R-lens, S-lens y escalas residuales) calculadas sobre el modelo `Qwen/Qwen4-35B-A3B`, siguiendo el formato de `stdlogits/rs-lenses`. El autor es el usuario de Hugging Face `lyraaaa` y el paquete se publica bajo licencia CC-BY-4.0.

El objetivo es permitir el análisis de circuitos neuronales: cada fichero almacena matrices jacobianas de 2048×2048 por capa (40 capas) que mapean escrituras y lecturas de neuronas, expertos y cabezas de atención al espacio de `lm_head` o al de embeddings de tokens. Esto permite leer directamente qué tokens promueve una neurona o experto concreto sin necesidad de ejecutar el modelo completo.

El paquete tiene 3,4 GB y se distribuye en fp32, con medias calculadas sobre 321 documentos de 512 tokens (158.895 posiciones válidas). Es relevante porque Qwen4-35B-A3B introduce una arquitectura poco convencional (hyper-connections de 4 ramas, Gated DeltaNet, Qwen Sparse Attention y MoE de 256 expertos), y estas lentes son de los primeros artefactos públicos de interpretabilidad adaptados a esa topología.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lentes jacobianas (R-lens, S-lens, residual scale) sobre Qwen4-35B-A3B |
| Parametros totales | no disponible (el modelo base es 35B-A3B; el paquete de lentes no declara recuento propio) |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens por documento en el corpus de ajuste (contexto del modelo base no disponible) |
| Tipos de cuantizacion | no disponible (ficheros en fp32) |
| Idiomas soportados | no disponible (corpus multilingue con 34 idiomas no ingleses) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.pt` (PyTorch, fp32) y JSON de procedencia |

## Arquitectura y entrenamiento

Las lentes se ajustan calculando jacobianos exactos de las escrituras y lecturas de cada subcapa respecto a la salida final (`last_hidden_state` antes de `lm_head`) y respecto a los embeddings de tokens. Se generan cinco ficheros principales: `r-lens/lens.pt` y `r-lens/mid.pt` (jacobianos ∂final_h/∂z_L y ∂final_h/∂a_L, 40 matrices de 2048×2048), `s-lens/in.pt`, `s-lens/mid.pt` y `s-lens/out.pt` (jacobianos de embeddings a entradas de mixer, MLP y dual inyectado), más `scale.pt` con desviaciones por coordenada en entradas de mixer, MLP y `final_h`.

El ajuste aplica reglas RelP específicas: norma con `rsqrt` constante (LN rule), SiLU linealizada como σ(g)·dg (identity rule), puertas vectoriales con β=0,5 (half rule) y derivada exacta para softmax, QSA, DeltaNet, router MoE y pesos de inyección. Cada mapa se verificó contra `torch.autograd.functional.jacobian` con error menor que 1e-4 antes del ajuste. El corpus son 321 documentos de 512 tokens estratificados en mitades par/impar, con 211 categorías únicas: FineFineWeb (67), agent_tool (45), code (40 lenguajes), multilingual (34 idiomas), agent_swe (30 repos), reasoning_cot (25), chat (20), instruction (12), qa_stackexchange (10), science_arxiv (10), books_gutenberg (8), science_pubmed (8), legal_caselaw (7) y gov_usgpo (5).

## Capacidades

- Lectura de escrituras de neuronas y expertos: `R_out[L] @ w_down` proyecta un vector de escritura al espacio de `lm_head`, revelando qué tokens promueve esa neurona.
- Lectura de direcciones de lectura: `S_mid[L]` y `S_in[L]` mapean direcciones de entrada de neuronas y cabezas de vuelta a embeddings de tokens.
- Análisis de expertos MoE: las lentes cubren el experto compartido y los 256 expertos enrutados del modelo base.
- Análisis de atención: incluye jacobianos para Gated DeltaNet y Qwen Sparse Attention.
- Análisis de hyper-connections: modela las 4 ramas del `GatedResidual` con sus pesos de inyección escalares.
- Fiabilidad por capa: cada fichero incluye `provenance["split_half"]` con la métrica ‖even−odd‖/‖mean‖ por capa.
- Trazabilidad del corpus: `corpus/diverse.provenance.json` documenta los 321 IDs de documento y 211 categorías.
- No genera texto ni realiza inferencia: es un artefacto de análisis que requiere el modelo base Qwen4-35B-A3B para su uso.

## Casos de uso

- Auditoría de sesgos léxicos: leer `R_out[L] @ w_down` para neuronas concretas permite identificar qué tokens (por ejemplo, variantes ortográficas británicas o términos en otros idiomas) activa un experto, útil para detectar sesgos de dominio en el modelo base.
- Depuración de alucinaciones: proyectar las escrituras de capas tardías (L30, L38) al espacio de `lm_head` ayuda a rastrear qué componentes internos promueven tokens factuales frente a inventados.
- Análisis de circuitos multilingües: las lecturas de ejemplo muestran neuronas que activan "stage" en inglés, chino y coreano simultáneamente; las lentes permiten estudiar la superposición multilingüe en el MoE.
- Investigación de mecanismos de razonamiento: con corpus de `reasoning_cot` y `agent_swe`, las lentes permiten analizar qué direcciones de escritura se activan en pasos intermedios de cadenas de razonamiento.
- Interpretabilidad de modelos MoE: estudiar cómo los 256 expertos enrutados y el experto compartido contribuyen a la salida final, comparando escrituras por capa.
- Validación de arquitecturas híbridas: las lentes sirven para verificar empíricamente el flujo de información en Gated DeltaNet, QSA y hyper-connections de 4 ramas.
- Reproducción de experimentos de interpretabilidad: el formato idéntico a `stdlogits/rs-lenses` permite reutilizar pipelines existentes de análisis de lentes neuronales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato cuantitativo de calidad es la fiabilidad split-half por fichero:

| Fichero | Rango split-half | Mediana |
|---|---|---|
| `r-lens/lens.pt` | 0,006–0,057 | 0,030 |
| `r-lens/mid.pt` | 0,012–0,110 | 0,035 |
| `s-lens/in.pt` | 0,011–0,092 | 0,062 |
| `s-lens/mid.pt` | 0,038–0,107 | 0,080 |
| `s-lens/out.pt` | 0,026–0,492 | 0,101 (≤0,12 hasta L35) |
| `scale.pt` (in) | 0,011–0,033 | 0,016 |
| `scale.pt` (mid) | 0,014–0,030 | 0,021 |

## Requisitos de hardware

- Almacenamiento: 3,4 GB para el repositorio completo en fp32.
- RAM/VRAM para carga: los ficheros `lens.pt`, `mid.pt`, `in.pt` y `out.pt` contienen 40 matrices de 2048×2048 en fp32 (aproximadamente 671 MB por fichero); se pueden cargar individualmente para reducir memoria.
- GPU recomendadas: no se requiere GPU para leer las lentes; cualquier CPU con suficiente RAM puede cargarlas. Para aplicar las lentes sobre activaciones del modelo base se necesita hardware capaz de ejecutar Qwen4-35B-A3B (no especificado en la información disponible).
- Cabe en GPU de consumo: las lentes por sí solas sí; el modelo base no se declara en la información disponible.
- Opciones de despliegue: carga vía `huggingface_hub.hf_hub_download` y `torch.load` con `weights_only=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Artefacto | Modelo base | Formato | Licencia | Tamaño repo | Disponibilidad |
|---|---|---|---|---|---|
| `lyraaaa/qwen4-rs-lenses` | Qwen4-35B-A3B | `.pt` + JSON | CC-BY-4.0 | 3,4 GB | Hugging Face |
| `stdlogits/rs-lenses` | no disponible | `.pt` | no disponible | no disponible | Hugging Face |
| `stdlogits/neuron-lens` | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La información proporcionada solo identifica estos dos artefactos de referencia como comparables; no se dispone de datos de parámetros, contexto ni rendimiento de los mismos.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni responde a prompts; es un conjunto de matrices de análisis.
- Dependencia estricta del modelo base: las lentes solo son válidas para Qwen4-35B-A3B; no se pueden aplicar a otras variantes de Qwen4.
- Corpus de ajuste limitado: 321 documentos de 512 tokens (158.895 posiciones) pueden no cubrir dominios especializados no representados en la estratificación.
- Fiabilidad variable: `s-lens/out.pt` alcanza split-half de hasta 0,492 en capas tardías, lo que indica menor estabilidad en esas lecturas.
- Aproximaciones RelP: las reglas de linealización (LN constante, SiLU identity, half rule β=0,5) introducen error respecto al jacobiano real, aunque verificado por debajo de 1e-4 en los mapas.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no se documentan restricciones adicionales del modelo base Qwen4-35B-A3B que podrían aplicar.
- Sin benchmarks publicados: no hay evidencia cuantitativa de utilidad downstream de las lentes más allá de la fiabilidad split-half.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay validación comunitaria documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lyraaaa/qwen4-rs-lenses
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia de formato: https://huggingface.co/stdlogits/rs-lenses
- Referencia de formato: https://huggingface.co/stdlogits/neuron-lens
