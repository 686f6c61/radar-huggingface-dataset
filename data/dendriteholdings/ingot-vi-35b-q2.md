# dendriteholdings/Ingot-VI-35B-Q2

## Resumen

Ingot-VI-35B-Q2 es una cuantización de 2 bits del modelo Qwen/Qwen4-35B-A3B, presentada como espejo público de una submission ganadora en Ingot, un subnet de Bittensor en el que los mineros compiten por producir la cuantización que más se aproxima al modelo profesor original. El autor del repositorio es dendriteholdings, que actúa como espejo; los pesos pertenecen al minero que los subió (hotkey `5H95uAQLfEqzgtfznD1sfGj3UkM7ed7L6AsThohyoP9jtCMZ`, uid 119).

El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35B de parámetros, del que se derivan 55.518.065.792 parámetros totales según los metadatos del Hub. La cuantización resultante ocupa 18,1 GB en formato GGUF y emplea una rotación Hadamard y un layout propios (herencia de Ingot-genesis-35B-Q2) que no son compatibles con llama.cpp estándar: requieren el fork de Dendrite.

La relevancia del modelo radica en su método de evaluación: la calidad se mide como divergencia KL entre las distribuciones de siguiente token del modelo cuantizado y del profesor en BF16, por token de respuesta y ponderada por dominio. En su evaluación ganadora obtuvo KL 0,26921 frente a 0,28661 del modelo que destronó, lo que lo convierte en un caso de estudio de cuantización extrema (2 bits) guiada por fidelidad distribucional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), derivada de Qwen/Qwen4-35B-A3B |
| Parametros totales | 55.518.065.792 (metadatos del Hub) |
| Parametros activos | no disponible (el modelo base se denomina 35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2 (2 bits), con rotación Hadamard y layout propietario; archivo `Ingot-VI-35B-PQ2_0.gguf` |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (18,1 GB); requiere el fork de Dendrite de llama.cpp, commit `40e2018` |

## Arquitectura y entrenamiento

El modelo es una cuantización del profesor Qwen/Qwen4-35B-A3B, un transformer MoE. No se ha entrenado desde cero: los pesos son la upload del minero, byte a byte, y la model card indica explícitamente que el crédito corresponde al minero. La innovación técnica central es el esquema de cuantización a 2 bits con rotación Hadamard, que redistribuye la energía de los pesos antes de cuantizar para reducir el error, junto con un layout y tokenizer propios definidos en Ingot-genesis-35B-Q2.

El proceso de selección es competitivo: Ingot es un subnet de Bittensor donde los mineros cuantizan un profesor fijo y el validador corona la copia más cercana a él. La métrica es la KL(profesor ‖ modelo) de las distribuciones de siguiente token sobre los tokens de respuesta de cada dominio, ponderada por la cuota de muestras de cada dominio. No se dispone de información sobre datos de entrenamiento, número de tokens, RLHF/DPO ni detalles del dataset, ya que el modelo no se entrena sino que se cuantiza.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta multi-turno, heredados del modelo base Qwen4-35B-A3B.
- Capacidad multimodal opcional: se puede añadir la torre de visión de Ingot-genesis-35B-Q2 como proyector (`mmproj`), aunque la calidad de imagen no está probada y Ingot solo evalúa el modelo de texto.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Decodificación especulativa mediante `--spec-type ngram-mod` en el fork de Dendrite.
- Soporte de plantillas de chat vía `--jinja`.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en hardware con VRAM limitada: con 18,1 GB en Q2, el modelo cabe en GPUs de consumo de gama alta (por ejemplo, 24 GB) y permite servir un MoE de 35B donde la versión BF16 no cabría, a costa de una fidelidad distribucional medida de KL 0,26921.
- Investigación en cuantización extrema: sirve como referencia reproducible para estudiar cómo se degrada un MoE a 2 bits y para comparar esquemas de rotación Hadamard frente a cuantizaciones estándar.
- Evaluación de fidelidad distribucional: útil para replicar la métrica KL(profesor ‖ modelo) de Ingot y validar pipelines de selección de cuantizaciones en subnets de Bittensor.
- Generación de texto conversacional en local: con el fork de Dendrite y `llama-server`, se puede montar un servicio de chat multi-turno en una estación de trabajo con una sola GPU.
- Prototipado multimodal de bajo coste: añadiendo el `mmproj` de Ingot-genesis-35B-Q2 se puede experimentar con entrada de imagen, asumiendo que la calidad no está garantizada.
- Reproducción de benchmarks de cuantización: al fijar el commit `40e2018` del fork, se pueden repetir las evaluaciones de Ingot de forma determinista para auditar resultados de mineros.

## Benchmarks y rendimiento

La model card solo publica la métrica de fidelidad al profesor (KL por token de respuesta, ponderada por dominio):

| Modelo | KL (menor es mejor) |
|---|---|
| Ingot-VI-35B-Q2 (esta submission) | 0,26921 |
| Rey al que destronó, misma evaluación | 0,28661 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF pesa 18,1 GB; con overhead de contexto y KV cache, se recomienda al menos 20-24 GB de VRAM para inferencia cómoda.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para uso local; A100/H100 para servir con contextos largos o mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB o más; en 16 GB requeriría offload parcial a CPU.
- Opciones de despliegue: exclusivamente el fork de Dendrite de llama.cpp en el commit `40e2018` (llama.cpp estándar no lo ejecuta); vLLM, Ollama y TGI no están soportados según la información disponible.
- Comando de referencia: `build/bin/llama-server -m Ingot-VI-35B-PQ2_0.gguf -ngl 99 -fa on --jinja --spec-type ngram-mod`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-VI-35B-Q2 | 55,5B totales (MoE, base 35B-A3B) | no disponible | Q2 (18,1 GB) | no disponible | GGUF, fork de Dendrite |
| Qwen/Qwen4-35B-A3B (profesor) | 35B-A3B | no disponible | BF16 | no disponible | Hub de Qwen |
| Ingot-genesis-35B-Q2 | 35B-A3B | no disponible | Q2 | no disponible | GGUF, fork de Dendrite |

No se dispone de datos de rendimiento comparables (MMLU, HumanEval) para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización a 2 bits introduce degradación respecto al profesor; la KL de 0,26921 cuantifica esa distancia, no implica equivalencia.
- No funciona con llama.cpp estándar: requiere el fork de Dendrite en el commit exacto `40e2018`; otras versiones pueden no cargar el archivo.
- La licencia no está disponible, por lo que el uso comercial queda sin garantías jurídicas explícitas; conviene verificar la licencia del modelo base Qwen/Qwen4-35B-A3B.
- La torre de visión es la del modelo genesis, no la de estos pesos; la calidad de imagen no está probada y Ingot solo evalúa texto.
- No se especifican idiomas soportados ni longitud de contexto, lo que dificulta planificar despliegues multilingües o con contextos largos.
- Riesgo de alucinación inherente al modelo base, potencialmente amplificado por la cuantización agresiva.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de funcionamiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-VI-35B-Q2
- Modelo genesis de referencia: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2
- Proyector de visión Q8_0: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-Q8_0.gguf
- Proyector de visión BF16: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-BF16.gguf
- Fork de llama.cpp de Dendrite (commit de evaluación): https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
