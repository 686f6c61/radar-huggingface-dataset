# Bharathikannan/logo

## Resumen

LOGO-P8 es una reimplementación en PyTorch del modelo LOGO (Yang et al., 2022, *Nucleic Acids Research*), un modelo de lenguaje de ADN entrenado a escala reducida en una única GPU consumer. Lo desarrolla el usuario Bharathikannan y se publica en Hugging Face bajo licencia MIT. Su propósito es servir como artefacto docente y de investigación para validar un pipeline de extremo a extremo, no como modelo de producción.

El modelo emplea una arquitectura de tipo encoder ALBERT con compartición de pesos entre capas, tokenización por k-mers de tamaño 3 y un objetivo de modelado de lenguaje enmascarado (masked language modelling) con un 15 % de enmascaramiento. Cuenta con 938.754 parámetros totales, 2 capas, dimensión oculta de 256, 8 cabezas de atención y una ventana de entrada de 1.000 pares de bases, con un vocabulario de 130 tokens.

Su relevancia es acotada: se entrenó exclusivamente sobre el cromosoma 22 humano (aproximadamente el 1,6 % del genoma), y su precisión de modelado de lenguaje enmascarado en validación es de 0,1578, frente al 0,894 que reporta el artículo original sobre el genoma hg19 completo. El propio autor advierte que ambas cifras no son comparables. El modelo sirve como brazo preentrenado en una comparación preentrenamiento frente a inicialización aleatoria cuando los datos etiquetados son escasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder estilo ALBERT con compartición de pesos entre capas |
| Parametros totales | 938.754 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de entrada de 1.000 pb |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (secuencias de ADN; no disponible como idioma natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (también disponible en PyTorch) |

## Arquitectura y entrenamiento

LOGO-P8 es un encoder transformer de estilo ALBERT en el que las capas comparten pesos entre sí, lo que reduce drásticamente el número de parámetros. La configuración concreta es de 2 capas, dimensión oculta 256, 8 cabezas de atención y un vocabulario de 130 tokens correspondiente a k-mers de tamaño 3. La tokenización es por k-mers no solapados, una decisión que limita la cantidad de información recuperable de un token enmascarado a partir de sus vecinos.

El entrenamiento se realizó sobre el cromosoma 22 del genoma humano hg19, con 9.000 pasos a un tamaño de lote efectivo de 48, lo que equivale a unas 4,3 pasadas sobre el corpus. El objetivo fue modelado de lenguaje enmascarado con un 15 % de enmascaramiento. No se menciona uso de RLHF, DPO ni datos adicionales. El modelo se entrenó en una única GPU RTX 5060 de 8 GB, lo que da cuenta de su escala reducida. No se reportan innovaciones técnicas adicionales más allá de la propia reimplementación del artículo de referencia.

## Capacidades

- Predicción de tokens enmascarados (fill-mask) sobre secuencias de ADN tokenizadas en k-mers de tamaño 3.
- Modelado de lenguaje de ADN a nivel de base, limitado a la ventana de 1.000 pb.
- Reimplementación funcional del pipeline LOGO para fines docentes y de validación.
- Capacidad de servir como brazo preentrenado en experimentos de comparación preentrenamiento frente a inicialización aleatoria.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües en el sentido de lenguajes naturales.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.

## Casos de uso

- Docencia sobre modelos de lenguaje aplicados a genómica: el modelo permite ilustrar el flujo completo de tokenización por k-mers, enmascaramiento y entrenamiento en una GPU consumer, con un coste computacional mínimo.
- Validación de pipelines de bioinformática: sirve para comprobar que la carga de pesos safetensors, la configuración y la inferencia funcionan de extremo a extremo antes de escalar a modelos mayores.
- Comparación preentrenamiento frente a inicialización aleatoria: es el brazo preentrenado de un experimento controlado sobre si el preentrenamiento ayuda cuando hay pocos datos etiquetados.
- Reproducción de resultados a pequeña escala: permite replicar la metodología del artículo de Yang et al. (2022) con recursos limitados para verificar la implementación.
- Generación de material didáctico interactivo: el dashboard que sirve el modelo puede usarse en talleres para mostrar predicciones de tokens enmascarados sobre secuencias de ADN.
- Pruebas de integración de infraestructura: al tener menos de un millón de parámetros, es útil para probar sistemas de despliegue de modelos (servidores de inferencia, contenedores) sin consumir recursos de GPU significativos.

## Benchmarks y rendimiento

| Metrica | LOGO-P8 | LOGO (artículo, hg19 completo, 4xV100) |
|---|---|---|
| Precisión MLM en validación (k=3) | 0,1578 | 0,894 |
| Predictor basado en conteo (referencia del autor) | 0,131 | No disponible |
| Corpus | Cromosoma 22 (~1,6 % del genoma) | hg19 completo |
| Pasos de entrenamiento | 9.000 (lote efectivo 48) | No disponible |

No se han publicado resultados en benchmarks estándar de genómica. El propio autor indica que no hay evaluación sobre ningún benchmark de genómica estándar y que las cifras no son comparables con las del artículo original.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene menos de un millón de parámetros y se entrenó en una GPU de 8 GB.
- GPU recomendadas: cualquier GPU consumer moderna; el entrenamiento se realizó en una RTX 5060 de 8 GB.
- Cabe en cualquier GPU consumer, incluidas las de gama baja, y probablemente en CPU para inferencia.
- Opciones de despliegue: al no ser un modelo de `transformers`, requiere el código propio del proyecto (`logo.config.LogoConfig` y `logo.model.LogoForMaskedLM`) con carga mediante `safetensors.torch.load_file`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Corpus | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LOGO-P8 | 938.754 | 1.000 pb | Cromosoma 22 | MIT | Hugging Face |
| LOGO (Yang et al., 2022) | No disponible | No disponible | hg19 completo | No disponible | Referencia académica |
| DNABERT (referencia de la categoría) | No disponible en la información | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa rigurosa con alternativas de la misma categoría. El único punto de comparación documentado es el modelo original del artículo, cuyas cifras de precisión MLM (0,894) corresponden a un régimen de entrenamiento muy distinto (genoma completo, 4xV100).

## Limitaciones y advertencias

- Sesgos conocidos: entrenado únicamente sobre el cromosoma 22 humano, por lo que no representa la diversidad del genoma ni de otras especies.
- Riesgo de alucinación: como modelo MLM, puede producir predicciones de tokens plausibles pero incorrectas; la precisión de validación de 0,1578 es baja.
- Limitaciones de contexto: ventana de 1.000 pb y tokenización por k-mers no solapados, lo que limita la información recuperable de tokens enmascarados.
- Limitaciones de idioma: no aplica a lenguajes naturales; solo secuencias de ADN.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero el autor advierte explícitamente que no es un modelo de producción.
- Caveat para producción: el autor indica que es un artefacto docente y de investigación; no debe desplegarse para genómica real. No ha sido evaluado en ningún benchmark estándar de genómica.
- No es un modelo de `transformers`, por lo que no se integra con las herramientas habituales del ecosistema sin código propio.

## Enlaces

- Hugging Face: https://huggingface.co/Bharathikannan/logo
- Repositorio del proyecto: https://github.com/ (el autor remite al README del proyecto, sin URL completa en la model card)
- Artículo de referencia: Yang, M. et al. (2022). Integrating convolution and self-attention improves language model of human genome for interpreting non-coding regions at base-resolution. *Nucleic Acids Research* 50(14):e81.
