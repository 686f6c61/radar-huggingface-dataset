# jeli04/hubble-8b-500b-perturbed-curvature-dclm10M

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un conjunto de dos estimaciones de curvatura (precondicionadores) calculadas sobre el modelo `allegrolab/hubble-8b-500b_toks-perturbed-hf`, un transformer de 8.000 millones de parametros entrenado con 500.000 millones de tokens. Lo publica el usuario `jeli04` bajo la etiqueta de funciones de influencia y el pipeline de Hessian de la libreria bergson de EleutherAI. El objetivo es permitir el calculo de funciones de influencia y atribucion de datos sobre ese modelo base sin tener que recalcular la matriz de curvatura, algo computacionalmente prohibitivo.

Se ofrecen dos variantes complementarias. La primera es una aproximacion EK-FAC (Kronecker-factored approximate curvature) que cubre los 252 modulos lineales de las 32 capas del transformer, con un peso en disco de 270 GB en fp32. La segunda es una Fisher empirica diagonal de 31 GB. Ambas se ajustaron sobre los primeros 10 millones de tokens de DCLM-baseline, usando las etiquetas reales del dataset (Fisher empirica) en lugar de muestras del propio modelo.

La relevancia practica es acotada pero importante para un nicho concreto: investigacion en atribucion de datos, seleccion de datos de entrenamiento, deteccion de ejemplos influyentes y estudio de la geometria del paisaje de perdida. No es un artefacto para inferencia ni para despliegue en produccion, y su tamano (315,9 GB de repositorio) lo hace inmanejable fuera de entornos con almacenamiento y GPU de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Precondicionadores de curvatura (EK-FAC y Fisher diagonal) sobre un transformer de 32 capas |
| Parametros totales | No aplica al artefacto; el modelo base es de 8.000 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; todos los tensores del repositorio estan en fp32 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (fragmentados en shards); EK-FAC en subcarpetas con `shard_{0..3}.safetensors` |

## Arquitectura y entrenamiento

El artefacto cubre los 252 modulos lineales del modelo base: `self_attn.{q,k,v,o}_proj` y `mlp.{gate,up,down}_proj` en cada una de las 32 capas. La variante EK-FAC almacena las covarianzas K-FAC A (I×I) y G (O×O), sus vectores propios, los valores propios del producto de Kronecker sin correccion y los valores propios corregidos de EK-FAC. Para precondicionar solo se leen los vectores propios y los valores propios corregidos; las covarianzas crudas se incluyen para poder rehacer la descomposicion. El ajuste se hizo en 4 GPU con 6 particiones de modulos y una pasada sobre los datos por particion.

La variante diagonal se define como F = media sobre textos de g ⊙ g, donde g es el gradiente de la perdida media de siguiente token de un texto. Se almacena sin amortiguar como una rejilla [O, I] por modulo. Los datos de ajuste son 7.800 documentos de DCLM-baseline (el mismo corte de los primeros 10 millones de tokens), un texto por pasada hacia atras, truncado a 1.024 tokens, lo que supone unos 5,1 millones de tokens vistos. La EK-FAC procesa 9.989.360 tokens en secuencias de 2.048 tokens separadas por EOS. En ambos casos la Fisher es empirica: los gradientes se toman sobre los siguientes tokens reales del dataset, no sobre muestras del modelo. El amortiguamiento recomendado es 0,01 veces el valor propio corregido medio por modulo para EK-FAC y 0,1 para la Fisher diagonal.

## Capacidades

- Estimacion de la matriz de curvatura (Fisher empirica) para los 252 modulos lineales del modelo base Hubble 8B.
- Aproximacion EK-FAC con correccion de valores propios, apta para precondicionar gradientes por capa.
- Fisher diagonal como alternativa de bajo coste en memoria (31 GB frente a 270 GB).
- Calculo de funciones de influencia y atribucion de datos sobre DCLM-baseline.
- Reutilizacion de las covarianzas crudas y valores propios sin corregir para recalcular la eigendescomposicion.
- Carga selectiva por modulo para reducir el consumo de memoria (un modulo cada vez en lugar de los 135 GB completos).
- No ofrece generacion de texto, razonamiento, codigo, vision ni tool calling: es un artefacto auxiliar, no un modelo generativo.

## Casos de uso

- Atribucion de datos en investigacion: usar la EK-FAC para estimar que ejemplos de DCLM-baseline influyen mas en las predicciones del modelo base, con la Fisher empirica como aproximacion mas barata.
- Seleccion y curacion de datasets: identificar ejemplos de entrenamiento redundantes o daninos midiendo su influencia sobre la perdida, aplicable a pipelines de limpieza de corpus.
- Estudio de la geometria del paisaje de perdida: analizar la curvatura por capa y modulo para entender que partes del transformer son mas sensibles al ajuste fino.
- Precondicionamiento de optimizadores: emplear las covarianzas K-FAC como precondicionador en experimentos de entrenamiento o ajuste fino sobre el modelo Hubble 8B.
- Analisis de robustez y perturbaciones: el modelo base ya esta perturbado; la curvatura permite comparar el efecto de esas perturbaciones en distintas capas.
- Reproducibilidad de experimentos de influencia: el repositorio incluye `total_processed.pt` y metadatos de configuracion para replicar exactamente el ajuste.
- Depuracion de memorizacion: detectar ejemplos con influencia anomala que puedan indicar memorizacion o filtraciones en el corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de calidad, latencia ni comparaciones cuantitativas con otros precondicionadores.

## Requisitos de hardware

- La EK-FAC completa ocupa 270 GB y, cargada entera, requiere unos 135 GB de memoria; conviene cargar modulo a modulo.
- La Fisher diagonal ocupa 31 GB en fp32 y puede residir en RAM o en una GPU de 40-80 GB con holgura.
- El ajuste original se realizo en 4 GPU, con 6 particiones de modulos y una pasada por particion.
- Para el modelo base Hubble 8B en inferencia se necesitan aproximadamente 16 GB en fp16, 8-10 GB en cuantizacion de 4 bits, o 32 GB en fp32.
- GPU recomendadas para el modelo base: A100 40/80 GB, H100, o RTX 4090 (24 GB) en cuantizacion. Para el precondicionador completo se recomienda almacenamiento NVMe y RAM abundante.
- Opciones de despliegue del modelo base: vLLM, TGI, llama.cpp u Ollama si se dispone de pesos en GGUF; el precondicionador se carga con la libreria bergson.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. No se conocen en la informacion proporcionada otros repositorios publicos de precondicionadores EK-FAC o Fisher para modelos de 8.000 millones de parametros con los que comparar de forma rigurosa. Como referencia del modelo base, Hubble 8B (500B tokens, perturbado) se situa en la categoria de transformers de 8B, comparable en tamano a Llama 3 8B o Mistral 7B, pero no se dispone de datos de rendimiento para establecer una comparacion.

| Aspecto | Este repositorio | Modelo base Hubble 8B | Llama 3 8B (referencia) |
|---|---|---|---|
| Tipo | Precondicionador de curvatura | Transformer decoder | Transformer decoder |
| Parametros | No aplica | 8.000 millones | 8.000 millones |
| Contexto | No disponible | No disponible | 8.192 tokens |
| Licencia | No disponible | No disponible | Licencia comunitaria Llama 3 |
| Uso previsto | Investigacion de influencia | Generacion de texto | Generacion de texto |

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para inferencia, chat ni generacion de codigo.
- El repositorio pesa 315,9 GB y todos los tensores estan en fp32, lo que exige almacenamiento y memoria considerables.
- La EK-FAC se ajusto solo sobre los primeros 10 millones de tokens de DCLM-baseline; la curvatura puede no representar el corpus completo ni dominios fuera de DCLM.
- La Fisher diagonal vio unos 5,1 millones de tokens truncados a 1.024 tokens, por lo que subestima dependencias de contexto largo.
- El amortiguamiento es un hiperparametro critico: 0,01 para EK-FAC y 0,1 para la Fisher diagonal; valores distintos pueden degradar la calidad del precondicionamiento.
- La licencia no esta declarada, lo que impide confirmar si se permite uso comercial del artefacto o del modelo base.
- El modelo base esta etiquetado como "perturbado", lo que puede afectar a la interpretacion de las funciones de influencia calculadas sobre el.
- No se han publicado evaluaciones de sesgo, alucinacion ni calidad para este artefacto.
- El autor tiene 0 descargas y 0 likes, y el repositorio se creo en diciembre de 2026; no hay evidencia de validacion por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jeli04/hubble-8b-500b-perturbed-curvature-dclm10M
- Modelo base: https://huggingface.co/allegrolab/hubble-8b-500b_toks-perturbed-hf
- Libreria bergson (EleutherAI): https://github.com/EleutherAI/bergson
- DCLM-baseline: no disponible en la informacion proporcionada.
