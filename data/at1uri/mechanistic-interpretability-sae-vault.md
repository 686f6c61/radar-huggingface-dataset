# At1uri/mechanistic-interpretability-sae-vault

## Resumen

`At1uri/mechanistic-interpretability-sae-vault` no es un modelo de lenguaje, sino un repositorio de investigacion publicado en Hugging Face que contiene implementaciones de referencia de algoritmos fundamentales para el campo de la interpretabilidad mecanistica. Lo desarrolla Ramprasad Atluri (usuario `At1uri`) y se distribuye bajo licencia MIT. El contenido se centra en cuatro pilares: modelos de juguete de superposicion, cotas de interferencia basadas en Equiangular Tight Frames (ETF), autoencoders dispersos Top-K (SAE) y conservacion de la atribucion directa de logits.

El repositorio resuelve un problema concreto para investigadores: proporciona codigo verificable y matematicamente fundamentado para estudiar como los modelos neuronales empaquetan mas conceptos que dimensiones disponibles (superposicion) y como descomponer representaciones internas en caracteristicas interpretables mediante diccionarios dispersos. Incluye una cota inferior de Welch que acota la interferencia minima entre vectores de concepto cuando M > d, y demuestra que la igualdad se alcanza solo con estructuras ETF.

Es relevante porque ofrece una base reproducible (con manifiesto de integridad SHA-256 y suite de verificacion) para validar tecnicas de SAE y atribucion de circuitos, areas centrales en la investigacion actual sobre transparencia de modelos. No incluye pesos entrenados ni un modelo desplegable: es codigo Python de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de algoritmos: SAE Top-K, modelos de superposicion, atribucion de logits) |
| Parametros totales | No disponible (no contiene pesos de modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (codigo y documentacion en ingles) |
| Licencia | MIT |
| Formato de pesos | No aplica (codigo fuente Python; manifiesto SHA-256 en `MANIFEST.json`) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo generativo. Implementa tres componentes tecnicos. Primero, `superposition_toy_model.py` incluye la cota inferior de Welch para superposicion polisemantica: dados M vectores unitarios en dimension d, la interferencia maxima por pares satisface max|⟨w_i, w_j⟩| ≥ sqrt((M−d)/(d(M−1))), con igualdad si y solo si los vectores forman un Equiangular Tight Frame (por ejemplo, M=3 en d=2 con |cos θ| = 0,5000). Segundo, `sparse_autoencoder.py` implementa un SAE Top-K sobrecompleto con la formulacion z = TopK(ReLU(W_enc(h − b_dec) + b_enc), K) y reconstruccion h_hat = W_dec^T z + b_dec, incluyendo proyeccion a norma unitaria. Tercero, `circuit_attribution.py` implementa atribucion directa de logits con conservacion aditiva: la suma de atribuciones de cada atomo del diccionario equivale al producto interno de la representacion reconstruida con la direccion del logit objetivo, ademas de estadisticas de latentes muertos y alineacion MMCS.

No se especifican datos de entrenamiento, numero de tokens ni procesos de RLHF/DPO, ya que no hay modelo entrenado. La innovacion tecnica reside en la formalizacion matematica y en la suite de verificacion `benchmarks/eval_sae_interpretability.py`, que comprueba las propiedades de Welch/ETF, las cotas de L0 y la conservacion de atribuciones.

## Capacidades

- Implementacion de referencia de la cota de Welch para interferencia en superposicion.
- Construccion y relajacion de Equiangular Tight Frames (relajacion de Thomson).
- Autoencoder disperso Top-K sobrecompleto con control explicito de la dispersion L0.
- Atribucion directa de logits con conservacion aditiva verificable.
- Analisis de latentes muertos (dead latent statistics) en diccionarios SAE.
- Alineacion MMCS para comparacion de caracteristicas.
- Suite de verificacion automatica de propiedades matematicas.
- Manifiesto de integridad criptografica SHA-256 para reproducibilidad.
- No soporta generacion de texto, tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Investigacion en interpretabilidad mecanistica: usar el SAE Top-K para descomponer activaciones de un transformer en caracteristicas dispersas y estudiar su polisemia, aprovechando la implementacion con control de L0.
- Validacion de cotas teoricas: emplear `superposition_toy_model.py` para reproducir experimentos de superposicion y comprobar empiricamente la cota de Welch en distintas configuraciones de M y d.
- Auditoria de atribuciones en circuitos: aplicar `circuit_attribution.py` para verificar que las contribuciones de cada atomo suman exactamente la contribucion total al logit, util para depurar analisis de circuitos.
- Docencia y formacion: usar los modelos de juguete y las formulas documentadas como material practico en cursos sobre representaciones y superposicion.
- Desarrollo de nuevas tecnicas de SAE: partir de esta base como referencia para comparar variantes (por ejemplo, distintos valores de K o esquemas de normalizacion).
- Reproducibilidad de experimentos: integrar el manifiesto SHA-256 y la suite de benchmarks en pipelines de CI para garantizar que las propiedades matematicas se mantienen tras modificaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye una suite de verificacion (`benchmarks/eval_sae_interpretability.py`) que comprueba propiedades matematicas (Welch/ETF, cotas de L0, conservacion de atribucion), pero no reporta metricas comparativas de rendimiento.

## Requisitos de hardware

- No requiere GPU: es codigo Python de investigacion sin pesos de modelo.
- Ejecutable en cualquier maquina con Python y dependencias cientificas (NumPy, etc.; las dependencias exactas no estan detalladas en la informacion disponible).
- No aplica VRAM de inferencia ni despliegue con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput no disponibles; el coste depende del tamano de los experimentos de juguete y de los SAE que se construyan.

## Comparativa con modelos similares

| Aspecto | Este repositorio | SAELens (biblioteca de SAE) | TransformerLens (herramientas de interpretabilidad) |
|---|---|---|---|
| Tipo | Codigo de investigacion (algoritmos) | Biblioteca de entrenamiento/analisis de SAE | Biblioteca de hooks y analisis de circuitos |
| Parametros | No aplica | No aplica | No aplica |
| Contexto | No aplica | No aplica | No aplica |
| Licencia | MIT | MIT (segun informacion publica) | MIT (segun informacion publica) |
| Disponibilidad | Hugging Face, 0 descargas | Ampliamente adoptada | Ampliamente adoptada |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparacion se limita a proposito y licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni puede desplegarse como servicio de inferencia.
- Sin pesos entrenados: los SAE incluidos son implementaciones de referencia, no diccionarios preentrenados sobre activaciones reales.
- Documentacion y codigo solo en ingles; no hay soporte multilingue declarado.
- Sin resultados de benchmarks publicados; el rendimiento practico en analisis reales no esta validado en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes, por lo que no cuenta con validacion de la comunidad.
- Aunque la licencia MIT permite uso comercial, el codigo es material de investigacion sin garantias de produccion.
- Riesgo de mal uso si se interpretan las atribuciones como explicaciones causales sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/At1uri/mechanistic-interpretability-sae-vault
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
