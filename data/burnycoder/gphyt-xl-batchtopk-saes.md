# BurnyCoder/gphyt-xl-batchtopk-saes

## Resumen

GPhyT-XL BatchTopK SAEs es un conjunto de doce autoencoders dispersos (sparse autoencoders, SAE) de sobreexpresion 4x (5.120 a 20.480 caracteristicas) entrenados sobre las activaciones post-GELU de las capas MLP del modelo de base fisica GPhyT-XL (Wiesner et al., 2025). Lo desarrolla Libor "Burny" Burian (Hypercurious Lab) bajo licencia MIT, y su proposito no es generar texto ni resolver tareas, sino servir como herramienta de interpretabilidad mecanistica: descomponer las activaciones internas del modelo de fisica en caracteristicas dispersas y legibles.

El repositorio se publica como linea base entrenada (H4) de un estudio preregistrado sobre interpretabilidad de neuronas nativas. Incluye SAEs para las capas 6, 16 y 27 con tres semillas cada una (k = 32) y un barrido de k en la capa 16 (k = 16, 32, 64). El autor advierte explicitamente de que los SAEs estan gravemente infraentrenados (32.768 tokens por SAE, muy por debajo de los presupuestos habituales), con entre un 92,7 % y un 97,1 % de latentes muertas, por lo que deben tratarse como una linea base debil y no como un diccionario de referencia.

Su relevancia actual es metodologica: documenta de forma transparente los fallos de un entrenamiento insuficiente de SAEs y corrige errores de la version anterior de la model card (no son JumpReLU sino BatchTopK con un unico umbral global calibrado en inferencia; la FVU reportada es de varianza total, no por caracteristica).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder BatchTopK sobre activaciones post-GELU de capas MLP de GPhyT-XL |
| Parametros totales | No disponible (12 SAEs de 5.120 a 20.480 latentes; tamano del repo 6,3 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo generativo) |
| Tipos de cuantizacion | No disponible (pesos en punto flotante, formato .pt) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

Cada SAE es un autoencoder disperso de tipo BatchTopK (Bussmann, Leask y Nanda, 2024, seccion 3.1) con un unico umbral global calibrado en inferencia, no un JumpReLU con umbrales por latente (Rajamanoharan et al., 2024). La expansion es de 4x: 5.120 neuronas nativas del MLP se proyectan a 20.480 latentes. Se entrenaron doce SAEs en total: tres capas (6, 16 y 27) por tres semillas con k = 32, mas un barrido de k en la capa 16 con k = 16, 32 y 64. Existen ademas tres ficheros legacy (v1) de la primera ejecucion, superseded y conservados solo por reproducibilidad.

Los datos de entrenamiento son activaciones del split de descubrimiento de los dominios `rayleigh_benard`, `shear_flow` y `euler_multi_quadrants_openBC`; el dominio fuera de distribucion `turbulent_radiative_layer_2D` se excluyo del entrenamiento. El presupuesto de entrenamiento fue de 32.768 tokens por SAE, muy inferior al estandar de la literatura, lo que explica el colapso de latentes. El modelo base es `flwi/Physics-Foundation-Model` (GPhyT-XL, Wiesner et al., 2025).

## Capacidades

- Interpretabilidad mecanistica: descomposicion de activaciones post-GELU de capas MLP de GPhyT-XL en caracteristicas dispersas.
- Analisis de salud de SAEs: metricas de latentes muertas, fidelidad de reemplazo, FVU de varianza total y selectividad.
- Comparacion con neuronas nativas: protocolo de ablacion de capa completa y seleccion de neuronas por gradiente o correlacion.
- Barrido de hiperparametros k (16, 32, 64) en la capa 16 para estudiar el efecto de la dispersion.
- Reproducibilidad multi-semilla (tres semillas por capa) para estimar varianza del entrenamiento.
- No es un modelo generativo: no genera texto, codigo, matematicas ni vision, y no soporta tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Auditoria de interpretabilidad de modelos de fisica: usar los SAEs para inspeccionar que caracteristicas aprenden las capas 6, 16 y 27 de GPhyT-XL antes de disenar experimentos de interpretabilidad mas costosos.
- Estudio de lineas base debiles: emplear estos SAEs como referencia negativa en articulos sobre SAEs, documentando explicitamente el efecto de un presupuesto de entrenamiento de 32.768 tokens sobre la fraccion de latentes muertas (92,7–97,1 %).
- Reproduccion de resultados preregistrados: los ficheros v2 permiten replicar las metricas del estudio H4 (selectividad, fidelidad de reemplazo) con las tres semillas y el barrido de k.
- Analisis de fidelidad de reemplazo: sustituir la capa MLP por el SAE completo y medir que fraccion del dano de la ablacion por media se recupera (67–84 %), para calibrar expectativas sobre SAEs infraentrenados.
- Comparacion de metodos de seleccion de neuronas: contrastar neuronas nativas seleccionadas por gradiente frente a seleccionadas por correlacion con los latentes vivos del SAE (10/15 y 7/15 victorias respectivamente).
- Docencia y divulgacion sobre SAEs: ilustrar de forma reproducible los sintomas de infraentrenamiento (latentes muertas, selectividad sesgada) sin necesidad de entrenar un SAE desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las metricas reportadas son de salud del SAE, no de tareas:

| Metrica | Valor |
|---|---|
| Presupuesto de entrenamiento | 32.768 tokens por SAE |
| Latentes muertas | 92,7–97,1 % |
| Latentes vivas | 588–1.497 por SAE (de 5.120 neuronas nativas) |
| Fidelidad de reemplazo | 67–84 % del dano de la ablacion por media |
| Selectividad (gradiente) | 10/15 pares ganados, p = 0,151 |
| Selectividad (correlacion) | 7/15 pares ganados; especificidad media 0,25 nativa vs. 0,52 SAE |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 6,3 GB en disco para los doce SAEs, por lo que cargar un subconjunto (por ejemplo, un SAE de una capa) requiere una fraccion de esa memoria.
- GPU recomendadas: no disponible; al tratarse de inferencia sobre activaciones de GPhyT-XL, la memoria dominante la determina el modelo base, no el SAE.
- Cabe en GPU consumer: previsiblemente si para los SAE aislados, aunque no hay datos publicados de VRAM pico; el modelo base GPhyT-XL condiciona el requisito real.
- Opciones de despliegue: carga directa con PyTorch (.pt); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros conjuntos de SAEs comparables sobre GPhyT-XL ni sobre modelos de fisica similares.

## Limitaciones y advertencias

- Infraentrenamiento severo: 32.768 tokens por SAE frente a presupuestos estandar de la literatura; el autor lo califica como linea base debil, no como diccionario de referencia.
- Latentes muertas del 92,7–97,1 %: solo 588–1.497 latentes vivas por SAE, menos que las 5.120 neuronas nativas de la capa.
- Fidelidad de reemplazo limitada: recupera solo el 67–84 % del dano de la ablacion por media, lejos de ser "casi sin perdida".
- Sesgo en la linea base de selectividad: las neuronas nativas "emparejadas por dispersion" se igualaron a la densidad de todos los latentes, resultando 14–35 veces mas dispersas que los latentes vivos del SAE.
- Resultado H4 inconcluyente: la comparacion de steering entre neuronas nativas y SAEs no alcanza significacion estadistica (p = 0,151).
- Correccion de la model card: no son JumpReLU sino BatchTopK con umbral global calibrado en inferencia; la FVU es de varianza total, no por caracteristica.
- Ficheros legacy (v1) superseded: no deben usarse salvo para reproducir la version del 2026-12-05.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo base GPhyT-XL tiene su propia licencia que debe verificarse por separado.
- No es un modelo generativo: no debe evaluarse con benchmarks de lenguaje ni desplegarse como servicio de inferencia de texto.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/gphyt-xl-batchtopk-saes
- Codigo y paper: https://github.com/BurnyCoder/general-physics-transformer-neuron-interpretability
- Dataset de resultados: https://huggingface.co/datasets/BurnyCoder/gphyt-xl-neuron-atlas
- Tablas generadas: https://github.com/BurnyCoder/general-physics-transformer-neuron-interpretability/blob/main/reports/tables/generated_tables.md
- Modelo base: https://huggingface.co/flwi/Physics-Foundation-Model
- Paper GPhyT-XL (Wiesner et al., 2025): https://arxiv.org/abs/2509.13805
- Paper BatchTopK SAEs (Bussmann, Leask y Nanda, 2024): https://arxiv.org/abs/2412.06410
- Paper JumpReLU SAEs (Rajamanoharan et al., 2024): https://arxiv.org/abs/2407.14435
