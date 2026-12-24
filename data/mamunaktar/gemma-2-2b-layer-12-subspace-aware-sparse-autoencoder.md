# MamunAktar/gemma-2-2b-layer-12-subspace-aware-sparse-autoencoder

## Resumen

SASA (Subspace-Aware Sparse Autoencoder) es un autoencoder disperso entrenado sobre el flujo residual de la capa 12 de Gemma-2-2B, orientado a interpretabilidad mecanicista. A diferencia de un SAE clásico, que trata cada característica como independiente, SASA organiza las características en grupos de 16 dimensiones, de modo que conceptos que requieren más de una dimensión (por ejemplo, conceptos cíclicos como los meses del año) pueden residir dentro de un mismo grupo activado conjuntamente.

El modelo base es `google/gemma-2-2b` (2304 dimensiones de representación) y el checkpoint final se entrenó sobre aproximadamente 500 millones de tokens de `monology/pile-uncopyrighted`. El repositorio publica diez checkpoints intermedios (de 50M a 500M tokens) con pesos en formato safetensors y `float32`. La importancia actual reside en que SAE y SASA se han convertido en la herramienta estándar para descomponer activaciones en latentes interpretables, y este recurso ofrece checkpoints reutilizables para estudiar la evolución del entrenamiento y el uso de subespacios en modelos de 2B parámetros.

El autor del entrenamiento es Mamun Aktar, siguiendo el código de referencia de Seyed Arshan Dalili y Mehrdad Mahdavi (artículo arXiv 2606.06333). El checkpoint recomendado es el de 500M tokens: mejor reconstrucción (FVE 0.703), menor pérdida de fidelidad (ΔCE +0.250 nats) y solo 23 grupos sin uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `topk_sasa` (autoencoder disperso con subespacios por grupo) |
| Parámetros totales | no disponible (dimensión de entrada 2304; 24.576 latentes; 1536 grupos × 16 dimensiones) |
| Parámetros activos | no disponible (no es MoE; `k_groups` = 10 grupos activos por token → 160 dimensiones activas por token) |
| Longitud de contexto | no aplica al SAE; las activaciones se recolectaron con contexto de 512 tokens |
| Tipos de cuantización | no disponible (pesos publicados en `float32`) |
| Idiomas soportados | inglés (dataset de entrenamiento `monology/pile-uncopyrighted`); la model card declara `language: en` |
| Licencia | Apache-2.0 para los pesos; MIT para el código `sasa/`; aviso de Gemma Terms of Use sobre el modelo base |
| Formato de pesos | `safetensors` (`sae_weights.safetensors`) |

## Arquitectura y entrenamiento

SASA es un autoencoder disperso con top-k por grupos. La entrada es el flujo residual de `blocks.12.hook_resid_post` de Gemma-2-2B con dimensión `d_in = 2304`. El encoder multiplica 2304 × 24576 (o 2304 × 24.576), seguido de normalización `layer_norm`; el decoder tiene 24576 × 2304 y se organiza en 1536 grupos de 16 filas consecutivas, donde cada grupo describe un subespacio de 16 dimensiones. En cada posición de token se activan exactamente 10 grupos (`k_groups = 10`), lo que equivale a 160 dimensiones activas por token.

El entrenamiento siguió la receta de la implementación de referencia: 499.712.000 tokens (122.000 pasos de optimizador), Adam con `lr = 2e-4`, `weight_decay = 0.001`, `gradient_clip = 1.0`, batch de 4096 activaciones, calentamiento de 1000 pasos y decaimiento durante la última quinta parte del entrenamiento, semilla 42. Se aplicó una penalización de norma nuclear con coeficiente 27 sobre el decoder (para fomentar que cada grupo concentre su energía en un subespacio de baja dimensión) y una pérdida auxiliar de grupos muertos con `k_aux = 512` y coeficiente 1.0. Las activaciones se recolectaron ejecutando Gemma-2-2B en `bfloat16` con `center_writing_weights=False`, con BOS antepuesto a cada secuencia y excluyendo BOS y tokens especiales de la pérdida.

## Capacidades

- Descomposición de activaciones en 24.576 latentes organizados en 1536 grupos de subespacios de 16 dimensiones.
- Codificación y decodificación de activaciones del flujo residual de la capa 12 de Gemma-2-2B.
- Representación de conceptos multidimencionales (conceptos cíclicos o covariantes) dentro de un mismo grupo, gracias a la estructura de subespacios.
- Activación dispersa controlada: 10 grupos (160 dimensiones) activos por token.
- Análisis de la fidelidad de la reconstrucción frente al modelo original (FVE, ΔCE, KL, loss recovered) mediante inserción del autoencoder en el flujo de Gemma-2-2B.
- Estudio longitudinal del entrenamiento: diez checkpoints desde 50M hasta 500M tokens permiten analizar la dinámica del aprendizaje de grupos y subespacios.
- No es un modelo generativo: no produce texto, código ni razonamiento; su función es instrumental sobre las representaciones internas de Gemma-2-2B.

## Casos de uso

- Interpretabilidad mecanicista de Gemma-2-2B en la capa 12: extraer activaciones del flujo residual con transformers y codificarlas con el checkpoint de 500M para obtener firmas de grupo interpretables por token.
- Detección de conceptos contiene un grupo concreto (tarea de clasificación de activación de grupo) con 1536 "etiquetas" latentes y una dispersión de 10 grupos por token que reduce el ruido de análisis.
- Análisis de conceptos cíclicos o multidimencionales: la geometría de subespacios de 16 dimensiones permite estudiar representaciones como meses, días o direcciones sin fragmentarlas entre latentes independientes, algo relevante para estudios de ruedas semánticas.
- Monitoreo de entrenamiento de SAE: los diez checkpoints (50M a 500M) permiten ajustar curvas de FVE, ΔCE, KL, pérdida recuperada y grupos muertos (de 151 en 50M a 23 en 500M) para diseñar escalado y programación de aprendizaje.
- Auditoría de activaciones en producción: usar el autoencoder como extractor de características fijas para clasificar o agrupar prompts y respuestas de Gemma-2-2B, con la dispersión de grupos como representación compacta (160 dimensiones activas por token).
- Investigación en seguridad de modelos: reconstruir la activación y estudiar el incremento de entropía cruzada (ΔCE de +0.250 nats en el checkpoint final) para cuantificar qué información pierde el SAE y qué direcciones controlan comportamientos específicos.
- Base para comparativas de método SAE vs SASA: entrenar o evaluar variantes con el mismo código `sasa/model.py` en el mismo punto de enganche y el mismo corpus, usando los números publicados como línea base.

## Benchmarks y rendimiento

Evaluación sobre 32.654 tokens reservados. La pérdida limpia de Gemma-2-2B en ese texto es 2.566 y la pérdida con la capa 12 abortada (zero-ablation) es 13.90.

| Checkpoint | FVE | ΔCE (nats) | KL | Pérdida recuperada | Grupos sin uso |
|---|---|---|---|---|---|
| 50M | 0,673 | +0,315 | 0,327 | 0,972 | 151 |
| 100M | 0,678 | +0,302 | 0,311 | 0,973 | 116 |
| 150M | 0,666 | +0,325 | 0,335 | 0,971 | 86 |
| 200M | 0,687 | +0,276 | 0,288 | 0,976 | 73 |
| 250M | 0,689 | +0,276 | 0,288 | 0,976 | 61 |
| 300M | 0,685 | +0,279 | 0,290 | 0,975 | 45 |
| 350M | 0,689 | +0,273 | 0,284 | 0,976 | 36 |
| 400M | 0,681 | +0,267 | 0,277 | 0,977 | 36 |
| 450M | 0,698 | +0,252 | 0,264 | 0,978 | 25 |
| 500M | **0,703** | **+0,250** | **0,260** | **0,978** | **23** |

Para el checkpoint de 500M, alrededor de 805 de los 1536 grupos están efectivamente en uso y el grupo mediano tiene un rango estable de aproximadamente 2,0. No hay comparación cuantitativa con SAE estándar en la información disponible.

## Requisitos de hardware

- VRAM para inferencia del propio SAE: cuatro tensores en `float32` (W_enc 2304×24576, W_dec 24576×2304, b_enc, b_dec), lo que supone del orden de 0,8–1 GB de pesos; sumado a Gemma-2-2B en `bfloat16` (unos 5,2 GB con todos los pesos) el despliegue completo ronda los 6–7 GB.
- GPU recomendadas: cualquiera con ≥ 8 GB de VRAM para ejecutar Gemma-2-2B con activaciones del autoencoder; A100/H100 si se procesa el corpus completo de tokens reservados o se hacen experimentos de barrido de 24.576 latentes × posiciones.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 (24 GB) incluso acumulando activaciones de varias capas o lotes grandes.
- Opciones de despliegue: carga directa de safetensors con `safetensors`/PyTorch; el paquete `sae-lens` incluye utilidades para SAE sobre Gemma-2-2B, pero no se confirma compatibilidad directa con la arquitectura `topk_sasa`. No hay soporte anunciado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles. Repo de 4,5 GB: corresponde a diez checkpoints con pesos `float32` y documentación/código.

## Comparativa con modelos similares

| Modelo | Base | Arquitectura | Latentes / dispersión | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SASA Gemma-2-2B L12 (este) | google/gemma-2-2b | `topk_sasa`, 1536 grupos × 16 dim | 24.576 / 10 grupos por token | ~500M tokens, Pile uncopyrighted | Apache-2.0 (pesos), MIT (código) | Hugging Face, 10 checkpoints |
| SAE estándar Gemma-2-2B (referencia SAELens) | google/gemma-2-2b | SAE top-k sin subespacios | no disponible en esta búsqueda | no disponible | no disponible | no disponible |
| SASA (implementación de referencia de los autores) | variable | `topk_sasa` | idéntico esquema de grupos | no disponible | MIT (código) | GitHub arshandalili/sasa |

Para el segundo y tercer modelo no se dispone de cifras de benchmark en la información proporcionada; la comparativa es fundamentalmente estructural.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para completar texto, código ni para responder preguntas; solo infiere y decodifica activaciones del punto de enganche 12 de Gemma-2-2B.
- Entrenado sobre un único punto de enganche (`blocks.12.hook_resid_post`) y una única longitud de contexto (512 tokens); no hay validación para otras capas ni para secuencias más largas.
- Solo inglés: el corpus de entrenamiento es `monology/pile-uncopyrighted` y la model card declara `language: en`; el comportamiento multilingüe no está evaluado.
- Idiomas del repo: la metadata de Hugging Face no declara idiomas (no disponibles), aunque la esquema de datos indica `en`.
- Riesgo de alucinación en la representación: el SAE introduce una pérdida de fidelidad medible (ΔCE +0,250 nats en 500M; KL 0,260), por lo que las interpretaciones derivadas deben contrastarse con la activación original.
- Sesgos heredados de Gemma-2-2B y del corpus Pile: cualquier sesgo en las representaciones del modelo base se refleja en las firmas de los grupos; no hay análisis de sesgo publicado para este SAE.
- Licencias: los pesos son Apache-2.0, el código `sasa/` es MIT, pero el modelo base está sujeto a Gemma Terms of Use, por lo que el uso está condicionado a esos términos (se incluye NOTICE en el repositorio).
- En producción: las herramientas de SAELens no garantizan compatibilidad directa con la clase `topk_sasa`; conviene usar `sasa/model.py` incluido en el repo.
- Metadata de publicación: 0 descargas y 0 likes en el momento de la consulta, pipeline no disponible; carece de la validación social de un recurso más establecido.
- No se publican resultados de comparación frente a SAE estándar, por lo que la ventaja del enfoque de subespacios no se cuantifica en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/MamunAktar/gemma-2-2b-layer-12-subspace-aware-sparse-autoencoder
- Artículo SASA: https://arxiv.org/abs/2606.06333
- Código de referencia de los autores: https://github.com/arshandalili/sasa
- Modelo base: https://huggingface.co/google/gemma-2-2b
- Dataset de entrenamiento: https://huggingface.co/datasets/monology/pile-uncopyrighted
- Formato safetensors: https://github.com/huggingface/safetensors
