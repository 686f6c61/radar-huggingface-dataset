# Bharathikannan/logo

## Resumen

LOGO-P8 es una reimplementación en PyTorch del modelo LOGO (Yang et al., 2022, *Nucleic Acids Research*), un modelo de lenguaje de ADN entrenado a escala reducida sobre un único cromosoma humano. Lo desarrolla el usuario de Hugging Face Bharathikannan y se publica como artefacto docente y de investigación, no como modelo de producción. Emplea una arquitectura de encoder estilo ALBERT con compartición de pesos entre capas, tokenización por 3-mers y un objetivo de modelado de lenguaje enmascarado (masked language modelling) al 15%.

El modelo tiene 938.754 parámetros, 2 capas, dimensión oculta 256 y 8 cabezas de atención, con una ventana de entrada de 1.000 pares de bases y un vocabulario de 130 tokens. Se entrenó durante 9.000 pasos con batch efectivo de 48 (unas 4,1 pasadas sobre el corpus) usando únicamente el cromosoma 22 del genoma humano hg19, aproximadamente el 1,6% del genoma.

Su relevancia es metodológica: sirve como brazo preentrenado en un experimento que compara inicialización aleatoria frente a preentrenamiento cuando hay pocos datos etiquetados. La precisión en el conjunto de validación enmascarado es de 0,1540, frente al 0,894 que reporta el artículo original a la misma k sobre el genoma hg19 completo con 4xV100; el propio autor advierte que ambas cifras no son comparables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder estilo ALBERT con compartición de pesos entre capas (transformer) |
| Parámetros totales | 938.754 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.000 pares de bases (ventana de entrada) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de secuencias de ADN, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

Parámetros adicionales: tamaño de k-mer 3, capas 2, dimensión oculta 256, cabezas 8, vocabulario de 130 tokens, corpus de entrenamiento hg19 cromosoma 22, 9.000 pasos con batch efectivo 48, enmascarado al 15%, pipeline `fill-mask`.

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer de estilo ALBERT en el que las capas comparten pesos entre sí (cross-layer weight sharing), lo que reduce drásticamente el número de parámetros. La entrada se tokeniza en 3-mers no solapados, con un vocabulario de 130 tokens y una ventana de 1.000 pares de bases. La implementación es propia y no es compatible con `transformers`: requiere el código del proyecto (`logo.config.LogoConfig` y `logo.model.LogoForMaskedLM`) para cargar los pesos desde `model.safetensors`.

El entrenamiento consistió en 9.000 pasos con batch efectivo de 48, equivalentes a unas 4,1 pasadas sobre el cromosoma 22 de hg19, con objetivo de modelado de lenguaje enmascarado al 15%. Se ejecutó en una única GPU RTX 5060 de 8 GB. No se documentan fases de RLHF, DPO ni ajuste supervisado adicional. La innovación técnica del proyecto original (LOGO) es la integración de convolución y autoatención para interpretar regiones no codificantes a resolución de base; esta reimplementación reproduce esa idea a escala reducida.

## Capacidades

- Predicción de tokens enmascarados (`fill-mask`) sobre secuencias de ADN tokenizadas en 3-mers.
- Representaciones contextuales de secuencias de ADN de hasta 1.000 pares de bases.
- Sirve como brazo preentrenado en comparaciones preentrenamiento frente a inicialización aleatoria con datos etiquetados escasos.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües de lenguaje natural.
- No dispone de modo de razonamiento (thinking), visión ni audio.
- No se ha evaluado en ningún benchmark estándar de genómica.

## Casos de uso

- Docencia de pipelines de modelos de lenguaje genómicos: permite recorrer de extremo a extremo la tokenización por k-mers, el enmascarado y el entrenamiento en una sola GPU de consumo, con un coste computacional mínimo.
- Experimento controlado de preentrenamiento: se usa como inicialización preentrenada frente a una inicialización aleatoria para medir si el preentrenamiento ayuda cuando hay pocas etiquetas, que es la pregunta central del proyecto.
- Prueba de integración de infraestructura: al pesar menos de 4 MB, sirve para validar pipelines de carga de safetensors, servicio de inferencia y dashboards sin consumir recursos.
- Reproducción de resultados a pequeña escala: permite verificar el comportamiento del enmascarado y de la tokenización no solapada antes de escalar a corpus mayores.
- Análisis de la cota de recuperación por k-mer: útil para estudiar cuánta información de un token enmascarado es recuperable de sus vecinos (el predictor basado en conteo llega a 0,131 en k=3 sobre estos datos, y el modelo alcanza 0,154).
- Prototipado de tareas de `fill-mask` sobre ADN en entornos sin GPU de datacenter, dado que el modelo cabe holgadamente en 8 GB de VRAM.

## Benchmarks y rendimiento

| Métrica | LOGO-P8 | LOGO original (Yang et al., 2022) |
|---|---|---|
| Precisión en masked-LM (validación, misma k) | 0,1540 | 0,894 |
| Corpus de evaluación | hg19, cromosoma 22 | hg19 completo |
| Hardware de entrenamiento | 1x RTX 5060 (8 GB) | 4x V100 |
| Predictor por conteo de vecinos (k=3) | 0,131 | no disponible |

No se han publicado resultados en benchmarks estándar de genómica en la información disponible. El autor advierte explícitamente que las cifras de LOGO-P8 y del artículo original no son comparables por diferencias de corpus y escala.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint safetensors ocupa prácticamente nada (repositorio de 0,0 GB) y el modelo tiene menos de un millón de parámetros.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; se entrenó en una RTX 5060 de 8 GB.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 3050, RTX 4060 y superiores; también funciona en CPU.
- Opciones de despliegue: no es compatible con vLLM, TGI ni Ollama al no ser un modelo `transformers`; requiere el código propio del proyecto con PyTorch y `safetensors`. La cuantización no está documentada.
- Latencia y throughput: no disponibles; por el tamaño del modelo se espera latencia de milisegundos en GPU y de decenas de milisegundos en CPU, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión masked-LM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LOGO-P8 | 938.754 | 1.000 pb | 0,1540 (cromosoma 22) | MIT | Hugging Face |
| LOGO (Yang et al., 2022) | no disponible | no disponible | 0,894 (hg19 completo) | no disponible | Artículo y código del paper |
| DNABERT | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparación con DNABERT y otros modelos de lenguaje de ADN no está disponible en la información proporcionada. La única referencia cuantitativa fiable es el LOGO original, que opera a una escala muy superior y sobre el genoma completo.

## Limitaciones y advertencias

- Entrenado solo con el cromosoma 22: ha visto aproximadamente el 1,6% del genoma humano, por lo que su generalización a otras regiones es muy limitada.
- Tokenización por 3-mers no solapados: limita la información recuperable de un token enmascarado a partir de sus vecinos y acota el techo de precisión.
- Precisión de 0,1540 en masked-LM, muy por debajo del 0,894 del artículo original; no debe presentarse como equivalente al modelo LOGO.
- Sin evaluación en ningún benchmark estándar de genómica.
- No es un modelo `transformers`: requiere código propio, lo que complica su integración en ecosistemas estándar.
- No dispone de datos sobre sesgos, alucinación en sentido lingüístico ni comportamiento multilingüe, al operar sobre secuencias de ADN.
- Licencia MIT: permite uso comercial, pero el autor declara explícitamente que no es un modelo de producción y desaconseja su despliegue en genómica.
- No hay información sobre cuantización, por lo que las estimaciones de despliegue en entornos con restricciones de memoria deben validarse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bharathikannan/logo
- Artículo de referencia: Yang, M. et al. (2022). Integrating convolution and self-attention improves language model of human genome for interpreting non-coding regions at base-resolution. *Nucleic Acids Research* 50(14):e81.
- Repositorio del proyecto: el autor remite al README del proyecto en GitHub, sin URL concreta en la información disponible.
