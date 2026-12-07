# mradermacher/ScarletKc-3.0-Flash-i1-GGUF

## Resumen

ScarletKc-3.0-Flash-i1-GGUF es una colección de cuantizaciones en formato GGUF del modelo ScarletKc-3.0-Flash, publicada por el usuario mradermacher en Hugging Face. Se trata de una conversión de pesos a cuantizaciones de tipo i1 (imatrix), generadas a partir del modelo original alojado en el repositorio ScarletKc/ScarletKc-3.0-Flash, con el objetivo de facilitar la inferencia local en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo base cuenta con 56.376.690.560 parámetros (aproximadamente 56,4 mil millones), según los datos de safetensors del repositorio, lo que lo sitúa en la categoría de modelos de gran tamaño. El repositorio ocupa 54,1 GB e incluye más de veinte variantes de cuantización distintas, desde IQ1_S hasta Q6_K, lo que permite ajustar el equilibrio entre calidad y requisitos de memoria.

La relevancia de esta ficha radica en que se trata de una publicación reciente (diciembre de 2026) sin descargas ni likes registrados, y con información muy limitada sobre el modelo original: no se dispone de licencia, idiomas, pipeline ni datos de entrenamiento. La model card únicamente documenta el proceso de cuantización, no las características del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 56.376.690.560 (~56,4 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q2_K_S, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_XS, IQ4_NL (small), Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado, con imatrix) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base ScarletKc-3.0-Flash: la model card del repositorio cuantizado no describe el tipo de transformer, si emplea mezcla de expertos, atención lineal u otra innovación, ni detalla el número de tokens de entrenamiento, la composición del dataset o si se aplicaron técnicas de alineación como RLHF o DPO.

Lo único documentado es el proceso de cuantización: se han generado cuantizaciones ponderadas con imatrix (matriz de importancia) a partir del modelo original, siguiendo el flujo habitual de llama.cpp. Los metadatos internos indican `quantize_version: 2` y `output_tensor_quantised: 1`, y la etiqueta `nicoboss` aparece en los tags del proceso, sin más contexto sobre su significado.

## Capacidades

- Generación de texto conversacional: el tag `conversational` sugiere un modelo ajustado para diálogo, aunque no se detallan capacidades específicas.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede servirse mediante infraestructura de inferencia compatible con la API de Hugging Face.
- Capacidades de razonamiento, código, matemáticas, visión, tool calling, agentes o multilingüismo: no disponible.
- Modo de pensamiento (etiquetas think), audio u otras capacidades especiales: no disponible.

## Casos de uso

- Despliegue local de un modelo de ~56 B en hardware de consumo: gracias a las cuantizaciones de baja precisión (IQ1_S, IQ2_XXS), es posible ejecutar el modelo en GPUs con VRAM limitada, sacrificando calidad por viabilidad.
- Experimentación con cuantizaciones i1: útil para investigadores que quieran comparar el impacto de distintas cuantizaciones imatrix (de IQ1 a Q6_K) sobre la calidad de salida en una misma familia de modelos.
- Servicio conversacional autoalojado: el tag `conversational` y la compatibilidad con endpoints permiten montar un chatbot interno sin depender de APIs externas, siempre que se valide la licencia del modelo base.
- Evaluación comparativa de cuantizaciones en pipelines de CI: al existir más de veinte variantes en un mismo repositorio, se pueden automatizar pruebas de calidad y latencia por cuantización.
- Prototipado con llama.cpp u Ollama: el formato GGUF permite integrar el modelo en aplicaciones de escritorio o servidores ligeros sin infraestructura de GPU dedicada.
- Investigación sobre degradación por cuantización extrema: las variantes IQ1 e IQ2 son un caso de estudio para medir la pérdida de coherencia en modelos de gran tamaño comprimidos agresivamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximación según el tamaño de cada cuantización; el repositorio completo ocupa 54,1 GB):
  - IQ1_S / IQ1_M: en torno a 15-20 GB.
  - IQ2_XXS / IQ2_XS / IQ2_S / IQ2_M: en torno a 18-24 GB.
  - Q3_K_S / Q3_K_M / Q3_K_L: en torno a 24-30 GB.
  - Q4_K_S / Q4_K_M / IQ4_XS / IQ4_NL: en torno a 30-36 GB.
  - Q5_K_S / Q5_K_M: en torno a 36-42 GB.
  - Q6_K: en torno a 45-50 GB.
- GPU recomendadas: A100 80 GB o H100 para las cuantizaciones altas; RTX 4090 (24 GB) solo para las variantes IQ1/IQ2; configuraciones multi-GPU para Q4 en adelante.
- ¿Cabe en GPU de consumo? Las cuantizaciones IQ1 e IQ2 podrían caber en una RTX 4090 o RTX 3090 con offloading parcial; el resto requiere múltiples GPUs o CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; también endpoints compatibles según los tags.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de información sobre el modelo base ni sobre alternativas comparables de la misma categoría, por lo que no es posible establecer una comparación rigurosa de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Información del modelo base inexistente: se desconoce la arquitectura, el contexto, los idiomas y el proceso de entrenamiento, lo que impide evaluar su idoneidad para producción.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del modelo original ScarletKc/ScarletKc-3.0-Flash antes de cualquier despliegue.
- Riesgo de alucinación: inherente a los modelos generativos; sin datos de alineación ni benchmarks, no se puede estimar su magnitud.
- Degradación por cuantización: las variantes IQ1 e IQ2 pueden producir pérdidas notables de coherencia y precisión; se recomienda validar la cuantización elegida con evaluaciones propias.
- Sesgos: no disponible; no se han documentado sesgos conocidos ni composición del dataset de entrenamiento.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta, lo que reduce la validación comunitaria y el soporte disponible.
- Fecha de creación futura (diciembre de 2026): conviene verificar la integridad y procedencia de los pesos antes de usarlos en entornos sensibles.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ScarletKc-3.0-Flash-i1-GGUF
- Modelo base: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash
