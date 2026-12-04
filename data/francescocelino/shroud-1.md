# FrancescoCelino/shroud-1

## Resumen

Shroud 1 es una exportación ONNX cuantizada a 4 bits del modelo `openai/privacy-filter`, un clasificador de tokens especializado en detección de información personal identificable (PII). Lo publica FrancescoCelino como copia fijada (pinned) y autoalojada para el ensemble de detección de PII que Shroud ejecuta en CPU sobre múltiples plataformas. No es un modelo generativo: es un detector que etiqueta cada token de la entrada con una categoría de PII, y su interés práctico reside en que empaqueta un modelo de OpenAI bajo licencia Apache-2.0 en un artefacto ONNX ligero ejecutable sin GPU.

El artefacto combina dos procedencias: los pesos originales de `openai/privacy-filter` (Apache-2.0) y un grafo ONNX con atención lineal en bandas procedente de `jalbrethsen-highflame/privacy-filter-onnx`, convertido por Justin Albrethsen. El autor declara que los pesos son idénticos byte a byte al upstream y que las modificaciones se limitan a un subconjunto del repositorio y a la variante de cómputo FP32 sobre CPU. El resultado ocupa 0,9 GB en el repositorio, con el blob de pesos de aproximadamente 917 MB.

La relevancia es doble: por un lado, ofrece una vía de despliegue de detección de PII en entornos sin acelerador, con requisitos de runtime muy concretos (onnxruntime 1.32.0 con CPUExecutionProvider); por otro, la atención en bandas reduce el coste de la atención de cuadrático a lineal en la longitud de secuencia, lo que resulta útil para documentos largos. El modelo acumula 12 descargas y ningún "like" en el momento de la consulta, lo que indica una adopción todavía muy incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención lineal en bandas (banded attention), exportado a ONNX |
| Parametros totales | no disponible (el blob de pesos Q4 ocupa 917.120.144 bytes; el número de parámetros no se declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 weight-only (pesos a 4 bits, cómputo en FP32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos y artefactos ONNX); código de conversión de atención en bandas bajo MIT |
| Formato de pesos | ONNX (`onnx/model_q4.onnx` más datos externos en `onnx/model_q4.onnx_data`) |
| Tarea | token-classification (etiquetado de tokens para detección de PII) |
| Runtime | onnxruntime 1.32.0 con CPUExecutionProvider; requiere `tokenizers` y `numpy` |
| Modelo base | openai/privacy-filter |
| Tamano del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

La arquitectura de partida es el modelo `openai/privacy-filter`, un transformer encoder orientado a etiquetado de tokens. La modificación introducida en la cadena de conversión es la sustitución de la atención estándar por una atención lineal en bandas de coste O(n), que limita cada token a un conjunto de vecinos dentro de una banda y evita la matriz de atención completa. Esta variante procede del repositorio de conversión de Justin Albrethsen y se distribuye como grafo ONNX; el autor de Shroud 1 la ha subconjuntuado a la variante Q4 con cómputo FP32 para CPU, sin tocar los pesos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si el modelo base empleó RLHF, DPO u otras fases de ajuste. La model card tampoco detalla la definición exacta de las etiquetas de PII ni el esquema de categorías que produce el clasificador. Lo que sí se documenta es la integridad del artefacto: se publican hashes SHA-256 de todos los ficheros verificados y se indica que `onnx/model_q4.onnx_data` es byte-idéntico al upstream. El repositorio incluye además un fichero `viterbi_calibration.json` (372 bytes), lo que sugiere que la decodificación de etiquetas incorpora una etapa de calibración sobre la secuencia, probablemente para imponer coherencia entre etiquetas consecutivas.

## Capacidades

- Detección y clasificación de PII a nivel de token: etiqueta cada token de la entrada con una categoría de información personal identificable.
- Ejecución en CPU sin GPU, pensada para entornos de escritorio y servidores sin acelerador.
- Atención lineal en bandas, que permite procesar secuencias largas con coste lineal en lugar de cuadrático.
- Integración en un ensemble de detección (el autor lo describe como parte del "cross-platform CPU detector ensemble" de Shroud).
- Carga de datos externos ONNX: requiere ficheros reales, no enlaces simbólicos, para el blob de pesos.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes; el pipeline declarado es exclusivamente token-classification.
- Capacidades multilingües: no disponible.

## Casos de uso

- Redacción de PII en pipelines de datos: el modelo etiqueta tokens con información personal en textos que van a alimentar sistemas posteriores, de modo que un paso previo pueda enmascarar o eliminar esas entidades antes del almacenamiento.
- Cumplimiento y auditoría de registros: integrado como etapa de escaneo sobre logs y documentos, permite localizar nombres, identificadores u otros datos personales antes de exportar o compartir conjuntos de datos, aprovechando que corre en CPU y no exige infraestructura de GPU.
- Preprocesado en entornos de escritorio o edge: al ser un artefacto ONNX con runtime de CPU, puede embeberse en aplicaciones locales que necesitan filtrar PII sin enviar el texto a un servicio externo.
- Enmascarado previo a la inferencia de modelos generativos: colocado delante de un LLM, permite sustituir las entidades detectadas por marcadores antes de que el texto salga del perímetro de confianza.
- Procesamiento de documentos largos: la atención en bandas con coste O(n) hace viable el etiquetado de textos extensos en CPU, donde una atención cuadrática resultaría prohibitiva.
- Construcción de un ensemble de detectores: al estar fijado a una versión y a unos hashes concretos, sirve como componente reproducible dentro de un sistema mayor de detección que combine varios modelos.
- Verificación de integridad en despliegues regulados: los SHA-256 publicados de cada fichero permiten comprobar que el artefacto desplegado coincide exactamente con el auditado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión, recall ni F1 sobre conjuntos de evaluación de PII, ni latencias o throughput medidos.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para ejecución en CPU mediante CPUExecutionProvider.
- Memoria principal: el blob de pesos Q4 ocupa 917.120.144 bytes (aproximadamente 875 MiB), a lo que hay que sumar el tokenizer (27,8 MB) y el overhead del runtime; conviene reservar del orden de 1,5 a 2 GB de RAM para la carga y la inferencia.
- GPU: no se documenta soporte de GPU; el runtime declarado es exclusivamente CPU.
- Cabe en cualquier equipo de consumo con suficiente RAM, incluidos portátiles modestos y dispositivos edge, siempre que se pueda instalar onnxruntime 1.32.0.
- Opciones de despliegue: onnxruntime 1.32.0 con CPUExecutionProvider, más `tokenizers` y `numpy`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisito operativo: usar ficheros reales en lugar de enlaces simbólicos para la carga de datos externos ONNX.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Shroud 1 | Clasificador de tokens PII, ONNX Q4 | no disponible | no disponible | Apache-2.0 | ONNX | Atención lineal en bandas, solo CPU |
| openai/privacy-filter | Clasificador de tokens PII (upstream) | no disponible | no disponible | Apache-2.0 | no disponible | Pesos originales sin cuantizar |
| jalbrethsen-highflame/privacy-filter-onnx | Clasificador de tokens PII, ONNX | no disponible | no disponible | Apache-2.0 (conversor MIT) | ONNX | Grafo con atención en bandas del que deriva Shroud 1 |

Las tres entradas comparten el mismo modelo de base, por lo que la comparación relevante es de empaquetado y despliegue, no de calidad predictiva. No se dispone de datos de benchmarks que permitan comparar el rendimiento de Shroud 1 frente a alternativas de otras familias.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce etiquetas de token-classification; no admite instrucciones ni conversación.
- No se documentan los idiomas soportados; el comportamiento fuera del idioma o idiomas de entrenamiento del modelo base es desconocido.
- No se publican métricas de precisión, recall ni tasas de falsos positivos y negativos, lo que impide evaluar su idoneidad para flujos con requisitos estrictos de cumplimiento sin una validación propia.
- La cuantización a 4 bits puede degradar la calidad de las etiquetas frente al modelo original; el autor no publica una comparación de calidad entre la versión Q4 y el upstream.
- La atención en bandas limita el alcance de la atención a una vecindad; aunque no se documenta la longitud de contexto, conviene verificar el comportamiento en documentos muy largos.
- Dependencia estricta de onnxruntime 1.32.0 y de la carga de datos externos con ficheros reales; los enlaces simbólicos rompen la carga.
- Licencia Apache-2.0 en pesos y artefactos, con código de conversión MIT; se debe conservar el fichero NOTICE con las atribuciones de procedencia.
- Adopción muy baja (12 descargas, 0 likes) y publicación reciente; no hay evidencia de uso en producción.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea de entidades, con implicaciones directas en tareas de privacidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FrancescoCelino/shroud-1
- Modelo base: https://huggingface.co/openai/privacy-filter
- Conversión ONNX de referencia: https://huggingface.co/jalbrethsen-highflame/privacy-filter-onnx (commit `956c63c2e3313da273916e48e688d00213a79ce8`)
