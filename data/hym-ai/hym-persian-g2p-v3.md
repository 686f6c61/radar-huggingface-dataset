# hym-ai/hym-persian-g2p-v3

## Resumen

hym-persian-g2p-v3 es un modelo de conversión de grafemas a fonemas (G2P) para persa (farsi) desarrollado por hym-ai, orientado a la producción de pronunciaciones fonéticas correctas en texto persa. Se construye mediante ajuste fino de HooshvareLab/bert-fa-zwnj-base, un modelo BERT para persa, y se distribuye en formato ONNX cuantizado a int8, lo que reduce su huella de memoria y facilita su despliegue en entornos de inferencia optimizados.

El problema que resuelve es específico y relevante en procesamiento de voz y síntesis de habla para persa: el texto persa omite vocales cortas y presenta homógrafos (palabras con la misma grafía y distinta pronunciación) y ezafe (el clítico vocálico -e que marca relación genitiva o adjetival), lo que complica la lectura automática. El modelo se formula como una tarea de etiquetado de tokens (token-classification) que asigna pronunciaciones o marcas prosódicas a cada token del texto, con soporte explícito para ezafe y homógrafos.

Con 1,2 GB de tamaño de repositorio y una ventana de contexto derivada de la arquitectura BERT base (típicamente 512 tokens, aunque no se confirma en la información disponible), es un componente de bajo coste pensado para integrarse en pipelines de TTS, ASR y corrección lingüística en persa. Su relevancia ahora radica en que cubre una carencia habitual en sistemas de voz en persa, donde los modelos multilingües genéricos no modelan bien la ezafe ni la desambiguación de homógrafos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), base model HooshvareLab/bert-fa-zwnj-base; formulada como token-classification |
| Parametros totales | no disponible (base BERT-fa-zwnj, típicamente ~110 M, no confirmado en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (distribución en ONNX cuantizado) |
| Idiomas soportados | fa (persa/farsi) |
| Licencia | no disponible |
| Formato de pesos | ONNX (cuantizado int8) |
| Modelo base | HooshvareLab/bert-fa-zwnj-base |
| Tarea | token-classification (G2P) |
| Acceso | restringido (gated), requiere aceptar condiciones en Hugging Face |
| Tamaño del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

El modelo se basa en un transformer encoder tipo BERT, concretamente HooshvareLab/bert-fa-zwnj-base, un modelo preentrenado específicamente para persa que incorpora el carácter ZWNJ (zero-width non-joiner) en su vocabulario, algo relevante para el manejo de palabras compuestas y afijos persas. Sobre esa base, hym-persian-g2p-v3 aplica un ajuste fino para una tarea de etiquetado de tokens orientada a G2P, con etiquetas que cubren la pronunciación fonética, la marcación de ezafe y la desambiguación de homógrafos.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF o DPO ni otras innovaciones técnicas. La cuantización a int8 se aplica en la exportación a ONNX, lo que reduce el tamaño y acelera la inferencia en CPU y GPU sin cambiar la arquitectura subyacente. No se ha publicado información sobre técnicas de decodificación específicas, decodificación especulativa ni mecanismos de atención optimizada.

## Capacidades

- Conversión de grafemas a fonemas (G2P) para texto persa, asignando pronunciaciones a tokens.
- Marcación de ezafe, el clítico vocálico -e que marca relación genitiva o adjetival en persa.
- Desambiguación de homógrafos: distingue pronunciaciones de palabras con la misma grafía.
- Etiquetado de tokens (token-classification) apto para incorporar en pipelines de TTS o ASR.
- Soporte de texto persa con manejo de ZWNJ propio del modelo base.
- Distribución en ONNX int8 para inferencia optimizada.
- No se ha documentado soporte de tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo de etiquetado, no de generación conversacional).
- No se ha documentado capacidad multilingüe más allá del persa.
- No se ha documentado visión, audio ni modo de pensamiento (thinking mode).

## Casos de uso

- Síntesis de voz (TTS) en persa: el modelo produce la representación fonética y las marcas de ezafe necesarias para que un front-end de TTS genere audio inteligible en lugar de una lectura literal sin vocales.
- Reconocimiento automático de voz (ASR) en persa: se emplea en la normalización y en la generación de léxicos de pronunciación para mejorar la decodificación de palabras con homógrafos.
- Corrección y anotación lingüística de corpus persas: etiquetado automático de ezafe y pronunciación para construir datasets anotados o validar transcripciones existentes.
- Desambiguación de homógrafos en motores de búsqueda y recuperación: mejora la coincidencia fonética cuando un término puede leerse de varias formas.
- Lectura automática y accesibilidad: lectores de pantalla y aplicaciones de lectura en voz alta para contenido persa, donde la ezafe y las vocales cortas omitidas afectan a la inteligibilidad.
- Integración en pipelines de subtitulado y doblaje: alineación de texto y audio con pronunciación correcta para la generación de pistas de voz o subtítulos.
- Procesamiento por lotes en CPU con ONNX int8: para volúmenes altos de texto persa donde no se requiere generación, sino etiquetado rápido y ligero.
- Preprocesado para modelos de diálogo o resumen en persa: normalización fonética previa que ayuda a un modelo posterior a desambiguar palabras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al estar basado en un BERT base (del orden de 110 M de parámetros, no confirmado) y distribuirse en ONNX int8, el modelo es muy ligero; la huella real no se especifica en la información disponible.
- GPU recomendadas: no hay requisitos publicados; por tamaño típico de un BERT base sería cómodo en RTX 3090, RTX 4090, A100 o H100, aunque no se confirma.
- Cabe en GPU de consumo: casi con certeza sí en cualquier GPU con unos pocos GB de VRAM (GTX 16xx, RTX 2060 o superiores), aunque no se aporta dato oficial.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio); conversión a otros runtimes no documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hym-persian-g2p-v3 | no disponible | no disponible | G2P / token-classification (ezafe, homógrafos) | no disponible | gated, ONNX int8 |
| HooshvareLab/bert-fa-zwnj-base | no disponible | no disponible | Modelo base persa (BERT) | no disponible | no disponible |
| Alternativas G2P para persa | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye modelos comparables con especificaciones verificables. Como referencia estructural, el modelo base HooshvareLab/bert-fa-zwnj-base es el punto de partida, pero no se dispone de datos de rendimiento para una comparación cuantitativa. No disponible para alternativas adicionales.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si se permite uso comercial, modificación o redistribución; conviene contactar con el autor antes de integrarlo en producción.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face para descargar los pesos, lo que puede complicar la automatización en CI/CD.
- Sesgos conocidos: no se han publicado; al ser un modelo de etiquetado entrenado sobre datos persas, puede heredar sesgos del corpus y del modelo base.
- Riesgo de alucinación: es un modelo discriminativo de token-classification, no generativo, por lo que el riesgo de alucinación se traduce en etiquetas erróneas (pronunciación incorrecta o ezafe mal marcada), no en texto inventado.
- Cobertura lingüística: limitada a persa (fa); no es multilingüe.
- Contexto: no disponible; la dependencia de la arquitectura BERT base puede limitar el manejo de contextos muy largos.
- Producción: no hay benchmarks publicados que avalen su precisión frente a otros G2P persas; conviene evaluarlo localmente en el vocabulario específico del caso de uso antes de desplegarlo.
- Tamaño del repositorio: 1,2 GB, lo que hay que tener en cuenta al empaquetar el modelo en imágenes de contenedor.

## Enlaces

- Hugging Face: https://huggingface.co/hym-ai/hym-persian-g2p-v3
- Modelo base: HooshvareLab/bert-fa-zwnj-base (referenciado en la tarjeta del modelo, sin URL directa proporcionada en la información)
