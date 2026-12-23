# dendriteholdings/Ingot-I-Affine-9B

## Resumen

Ingot-I-Affine-9B es un modelo de lenguaje de 9B parámetros publicado por dendriteholdings como espejo público de una cuantización ganadora en Ingot, una subred de Bittensor en la que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que más se aproxima a él. El modelo deriva de `dendriteholdings/Affine-9B-head` (relación `quantized`) y se distribuye en formato GGUF con la librería llama.cpp.

Su relevancia es doble: por un lado, documenta un caso real de cuantización competitiva evaluada con divergencia KL frente al profesor en BF16 (0,11960 en la evaluación ganadora, frente a 0,63735 del "king" al que superó); por otro, sirve como referencia para quien quiera reproducir el pipeline de evaluación o desplegar el modelo con el fork específico de llama.cpp que lo soporta. El repositorio ocupa 4,1 GB y acumula más de 525.000 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante; derivada de Affine-9B-head) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantización propia del formato Ingot; no se detalla el esquema exacto) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (`Ingot-I-Affine-9B.gguf`) |
| Modelo base | dendriteholdings/Affine-9B-head |
| Tamano del repositorio | 4,1 GB |
| Libreria | llama.cpp (fork Dendrite) |

## Arquitectura y entrenamiento

El modelo es una cuantización de `Affine-9B-head`, un modelo de ~8,95B parámetros. No se publican detalles sobre la arquitectura interna (número de capas, atención, tipo de normalización) ni sobre los datos de entrenamiento del modelo base; la model card se centra exclusivamente en el proceso de cuantización y evaluación.

El entrenamiento relevante aquí es el proceso de cuantización competitiva de la subred Ingot: los mineros suben cuantizaciones de un profesor fijo y el validador mide la divergencia KL por token de respuesta entre el profesor en BF16 y el modelo cuantizado, ponderando dominios por su peso en las muestras. La innovación técnica destacable es el propio formato GGUF con layout y tokenizador de `Ingot-genesis-Affine-9B-4GB`, que requiere el fork de Dendrite de llama.cpp (commit `40e2018`) y no funciona con llama.cpp estándar. El modelo ganó con KL 0,11960 frente a 0,63735 del modelo que ostentaba el título.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Compatible con endpoints (tag `endpoints_compatible`).
- Razonamiento y código: no hay evidencia publicada específica; las capacidades heredadas dependen de `Affine-9B-head`, no detalladas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Evaluación de pipelines de cuantización: usar el modelo como referencia de "cuantización ganadora" para comparar la divergencia KL de nuevas cuantizaciones frente al profesor BF16, replicando la metodología de Ingot.
- Despliegue local en servidor con llama-server: el comando documentado (`llama-server -m Ingot-I-Affine-9B.gguf -ngl 99 -fa on --jinja`) permite servir el modelo con aceleración CUDA y flash attention para aplicaciones conversacionales.
- Chat conversacional en producción con presupuesto de memoria ajustado: al ocupar 4,1 GB en GGUF, es adecuado para entornos donde un modelo de 9B en BF16 (~18 GB) no cabe.
- Investigación sobre Bittensor e incentivos de cuantización: el modelo y su historial de submission (uid 161, hotkey documentada) sirven como caso de estudio reproducible de la subred Ingot.
- Integración en endpoints compatibles: el tag `endpoints_compatible` permite conectarlo a clientes que hablan la API de OpenAI a través de llama-server.
- Benchmarking de fidelidad de cuantizaciones: comparar la KL de 0,11960 con la de otras cuantizaciones del mismo profesor para calibrar qué nivel de compresión mantiene calidad aceptable.

## Benchmarks y rendimiento

| Metrica | Este modelo | King al que supero |
|---|---|---|
| KL(profesor ‖ modelo) por token de respuesta, ponderada por dominio | 0,11960 | 0,63735 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~4,5-6 GB para inferencia con el GGUF de 4,1 GB, dependiendo de la longitud de contexto y del número de capas descargadas a GPU (`-ngl 99` descarga todas).
- GPU recomendadas: cualquier GPU con ≥6 GB de VRAM; funciona en RTX 3060/4060 y superiores. Para mayor throughput, A100/H100 no son necesarias dado el tamaño, pero aceleran la inferencia.
- Cabe en GPU de consumo: sí, en tarjetas de 6-8 GB o más.
- Opciones de despliegue: exclusivamente el fork de Dendrite de llama.cpp (commit `40e2018`), con `llama-server` o los binarios del fork. llama.cpp estándar, Ollama, vLLM y TGI no están soportados según la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ingot-I-Affine-9B | ~8,95B | no disponible | no disponible | GGUF, requiere fork de llama.cpp |
| dendriteholdings/Affine-9B-head (profesor) | ~9B (no confirmado) | no disponible | no disponible | Hugging Face |
| dendriteholdings/Ingot-genesis-Affine-9B-4GB | ~9B (no confirmado) | no disponible | no disponible | GGUF, mismo layout/tokenizador |

No se dispone de datos comparativos de rendimiento frente a modelos de la misma categoría fuera de la familia Affine/Ingot.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor antes de usarlo en producción.
- Idiomas no declarados: no hay garantía de cobertura multilingüe.
- Requiere un fork específico de llama.cpp (commit `40e2018`); llama.cpp estándar no lo ejecuta, lo que complica el mantenimiento y la portabilidad.
- Es una cuantización: la fidelidad al profesor es buena (KL 0,11960) pero no perfecta, y puede degradar más en dominios poco representados en la evaluación.
- Riesgo de alucinación inherente a modelos de 9B; no hay evaluaciones de seguridad ni de sesgos publicadas.
- La model card no documenta capacidades de tool calling, agentes ni contexto largo; no asumirlas.
- El modelo es un espejo del upload de un minero; el crédito y la responsabilidad del contenido recaen en el minero (hotkey documentada en la model card).

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-I-Affine-9B
- Modelo base: https://huggingface.co/dendriteholdings/Affine-9B-head
- Modelo de referencia de layout: https://huggingface.co/dendriteholdings/Ingot-genesis-Affine-9B-4GB
- Fork de llama.cpp: https://github.com/DendriteLabs/llama.cpp
- Commit utilizado en la evaluación: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
