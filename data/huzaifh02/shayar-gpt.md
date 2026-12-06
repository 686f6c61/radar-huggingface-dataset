# huzaifh02/shayar-gpt

## Resumen

Shayar-GPT es un modelo de lenguaje generativo de escala muy reducida entrenado desde cero para componer poesía en urdu. Lo desarrolla el autor independiente huzaifh02 siguiendo el tutorial *Let's build GPT* de Andrej Karpathy, y se distribuye con licencia MIT. El modelo se entrena sobre 38.154 coplas (pareados) en urdu de 42 poetas clásicos y contemporáneos, entre ellos Ghalib, Iqbal, Faiz, Meer y Jaun Elia.

Se trata de un GPT a nivel de carácter, no de subpalabra: su vocabulario es de solo 56 caracteres, lo que le permite modelar la escritura urdu sin depender de un tokenizador BPE. Con 3,22 millones de parámetros (4 capas, 4 cabezas de atención, 256 canales y una ventana de contexto de 128 caracteres), el modelo es ante todo una pieza educativa y experimental, no una herramienta de producción.

Su relevancia actual es acotada: sirve como ejemplo reproducible de entrenamiento desde cero en un idioma de bajos recursos y como demostración de cómo condicionar la generación por estilo de autor mediante etiquetas de poeta. Los pesos se ofrecen en formato PyTorch y ONNX, y hay una demo pública en Hugging Face Spaces.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT), a nivel de carácter |
| Parámetros totales | 3,22 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 caracteres |
| Tipos de cuantización | no disponible (no se documentan) |
| Idiomas soportados | urdu (ur) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) y ONNX (`model.onnx` + `meta.json`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo GPT con 4 capas, 4 cabezas de atención, dimensión de modelo de 256 y una ventana de contexto de 128 caracteres. Trabaja a nivel de carácter sobre un vocabulario de 56 símbolos, lo que simplifica el preprocesamiento pero limita la coherencia a escalas muy cortas: 128 caracteres cubren apenas uno o dos versos de una copla.

El entrenamiento se realizó desde cero sobre 38.154 coplas en urdu recopiladas de 42 poetas, con datos obtenidos de la Rekhta Foundation. No se documentan detalles sobre número total de tokens, composición exacta del dataset, ni fases de RLHF o DPO; el autor describe el proyecto como educativo y no comercial. La pérdida de validación reportada es de 1,6259 de entropía cruzada por carácter. La innovación técnica destacable es el condicionamiento por estilo: se antepone al texto una etiqueta con el nombre del poeta (por ejemplo, una etiqueta con el nombre de Ghalib) seguida de un salto de línea, y el modelo continúa imitando ese registro.

## Capacidades

- Generación de texto poético en urdu a nivel de carácter, orientada a coplas y ghazales.
- Condicionamiento por estilo de autor mediante etiquetas de poeta al inicio del texto.
- Continuación de texto corto dentro de una ventana de 128 caracteres.
- Exportación a ONNX Runtime, que devuelve logits del siguiente carácter y pesos de atención de la última posición.
- No dispone de tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No soporta visión, audio ni modo de razonamiento explícito.
- Multilingüismo limitado al urdu; no cubre otros idiomas.

## Casos de uso

- Demostración educativa de entrenamiento de un GPT desde cero: sirve para ilustrar el ciclo completo (tokenización a nivel de carácter, entrenamiento, muestreo y exportación a ONNX) en cursos y talleres.
- Generación de borradores poéticos en urdu: dado un inicio de verso, el modelo continúa en el estilo del poeta indicado, útil como fuente de inspiración o ejercicio creativo.
- Estudio de modelado de idiomas de bajos recursos: permite analizar cómo se comporta un modelo a nivel de carácter con un vocabulario mínimo en un sistema de escritura complejo como el urdu.
- Prototipado de interfaces de poesía generativa: la demo en Spaces y la exportación ONNX facilitan integrar el modelo en aplicaciones web ligeras sin infraestructura GPU.
- Investigación sobre condicionamiento por autor: el esquema de etiquetas de poeta permite experimentar con control de estilo en modelos pequeños.
- Enseñanza de métricas de lenguaje: la pérdida de validación por carácter (1,6259) sirve como ejemplo práctico para explicar entropía cruzada y perplejidad en clase.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la pérdida de validación de 1,6259 (entropía cruzada por carácter).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 3,22 M de parámetros, los pesos ocupan unos pocos megabytes en fp32.
- GPU recomendadas: cualquiera, incluida una GPU integrada; no requiere aceleradores dedicados.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: PyTorch nativo mediante `sample.load_model` del repositorio de GitHub, y ONNX Runtime con `model.onnx` y `meta.json`.
- Latencia y throughput: no disponibles; por el tamaño del modelo se espera una latencia muy baja en CPU, pero no se han publicado cifras.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de generación poética en urdu a nivel de carácter con los que establecer una comparación rigurosa.

## Limitaciones y advertencias

- Ventana de contexto de solo 128 caracteres, insuficiente para mantener coherencia más allá de uno o dos versos.
- Modelado a nivel de carácter con 3,22 M de parámetros: alta probabilidad de texto incoherente, repeticiones y errores ortográficos.
- Entrenado únicamente con coplas de 42 poetas, por lo que puede reproducir fragmentos del corpus de entrenamiento y presenta sesgos propios de esa selección.
- Riesgo elevado de alucinación y de generar palabras inexistentes en urdu.
- Solo soporta urdu; no es utilizable para otros idiomas.
- Licencia MIT, pero el autor describe el proyecto como educativo y no comercial y los datos provienen de la Rekhta Foundation; conviene revisar los términos de uso de esa fuente antes de cualquier explotación.
- No apto para producción: carece de soporte para tool calling, agentes o razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huzaifh02/shayar-gpt
- Repositorio de código, pipeline de datos y notebook de entrenamiento: https://github.com/huzaifh02/shayar-gpt
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/huzaifh02/shayar-gpt
- Fuente de los datos poéticos (Rekhta Foundation): https://www.rekhta.org
