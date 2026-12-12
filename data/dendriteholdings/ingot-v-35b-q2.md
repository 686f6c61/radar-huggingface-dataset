# dendriteholdings/Ingot-V-35B-Q2

## Resumen

Ingot-V-35B-Q2 es una cuantización GGUF de 2 bits del modelo Qwen/Qwen4-35B-A3B, publicada por dendriteholdings como espejo público de una submission ganadora en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que se mantiene más cercana a él. El modelo no ha sido entrenado por el autor: los pesos son la subida del minero, byte a byte, y la autoría intelectual corresponde al minero con hotkey `5Fwr47ziiX52H1pMs7cyRzLsnuxz7A63SXszJV8QpcHXRKxz` (uid 111).

La relevancia de esta ficha es doble. Por un lado, documenta un caso de cuantización competitiva orientada a minimizar la divergencia KL respecto al profesor en BF16, con una métrica declarada de 0,28897 frente a 0,30942 del modelo que destronó. Por otro, advierte de una dependencia crítica de tooling: el archivo no funciona con llama.cpp estándar y requiere un fork concreto (Dendrite fork de PrismML) en el commit `40e2018`, además de una rotación Hadamard y un layout específicos heredados de Ingot-genesis-35B-Q2.

El repositorio ocupa 18,1 GB y declara 55.518.065.792 parámetros reales en safetensors, un dato que no concuerda con la nomenclatura "35B-A3B" del modelo base y que conviene tratar con cautela. La información pública disponible es escasa: no hay licencia declarada, no hay idiomas declarados y no hay benchmarks estándar publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen4-35B-A3B); cuantización GGUF con rotación Hadamard |
| Parametros totales | 55.518.065.792 (dato real en safetensors); la nomenclatura del base indica 35B |
| Parametros activos | no disponible (el base se denomina A3B, pero no se confirma el número activo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2 (2 bits); el archivo se denomina PQ2_0.gguf |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (`Ingot-V-35B-PQ2_0.gguf`); requiere llama.cpp fork de Dendrite |
| Tamano del repositorio | 18,1 GB |
| Modelo base | Qwen/Qwen4-35B-A3B (relación: quantized) |
| Librería | llama.cpp |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es una cuantización, no un entrenamiento. La arquitectura subyacente corresponde a Qwen/Qwen4-35B-A3B, un transformer del que la model card no detalla capas, atención ni configuración de expertos; la etiqueta "A3B" sugiere un diseño con parámetros activos reducidos, pero no se confirma en la información disponible. Sobre esa base, el minero aplicó una cuantización de 2 bits con un layout, un tokenizer y una rotación Hadamard heredados de dendriteholdings/Ingot-genesis-35B-Q2. Esa rotación es la razón por la que llama.cpp estándar no puede cargar el archivo: el fork de Dendrite en el commit `40e2018` implementa el soporte necesario.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO, porque el modelo no se ha entrenado en este paso. La innovación técnica destacable es el propio procedimiento de cuantización competitiva: el subnet Ingot evalúa la divergencia KL por token de respuesta entre el profesor en BF16 y el candidato, ponderando por dominio según la cuota de muestras. El resultado declarado para esta submission es KL = 0,28897, frente a 0,30942 del modelo que ganó. La model card también menciona decodificación especulativa mediante el flag `--spec-type ngram-mod` en el servidor de llama.cpp.

## Capacidades

- Generación de texto conversacional, según el tag `conversational` y el pipeline `text-generation`.
- Razonamiento y código: capacidades heredadas del modelo base Qwen4-35B-A3B, no verificadas de forma independiente en esta cuantización.
- Soporte de tool calling y function calling: presumiblemente heredado del base, no documentado en la model card.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no declaradas; los idiomas figuran como no disponibles.
- Visión: no integrada en el archivo de texto. Para entrada de imágenes hay que añadir el proyector multimodal de Ingot-genesis-35B-Q2 (`mmproj-Q8_0.gguf` o `mmproj-BF16.gguf`), que fue creado para genesis y no para estos pesos; la calidad de imagen no está probada.
- Modo thinking: la información disponible no menciona etiquetas think ni modo de razonamiento explícito.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere despliegue vía Inference Endpoints, aunque la dependencia del fork complica su uso directo.

## Casos de uso

- Investigación sobre cuantización extrema: sirve como referencia reproducible para estudiar cómo se degrada la distribución de siguiente token al bajar a 2 bits, usando la métrica KL frente al profesor BF16 como indicador objetivo.
- Evaluación de subnets de Bittensor: útil para auditar el procedimiento de Ingot, comparar submissions y verificar que la métrica de divergencia se calcula de forma consistente entre dominios.
- Despliegue en hardware con VRAM muy limitada: con 18,1 GB de pesos, el modelo cabe en GPUs de consumo alto (por ejemplo, 24 GB) y permite experimentar con un modelo de la familia Qwen4 sin disponer de un clúster.
- Pruebas de tooling de inferencia: caso de estudio para validar forks de llama.cpp con rotaciones Hadamard y layouts no estándar, y para medir la compatibilidad de servidores alternativos.
- Generación de texto conversacional de bajo coste: para prototipos y demos donde la fidelidad absoluta al profesor no es crítica y prima el coste por token.
- Reproducción de resultados de la model card: ejecutar el comando exacto documentado con el commit `40e2018` para verificar el KL declarado y compararlo con el modelo destronado.
- Análisis de multimodalidad experimental: combinando el archivo de texto con el proyector mmproj de genesis para explorar entrada de imágenes, asumiendo que la calidad no está garantizada.

## Benchmarks y rendimiento

La model card solo publica la métrica de divergencia del subnet. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

| Metrica | Este modelo | Modelo destronado (misma eval) |
|---|---|---|
| KL(profesor ‖ modelo) por token de respuesta | 0,28897 | 0,30942 |

Menor es mejor. La evaluación pondera dominios según su cuota de muestras y compara contra el profesor en BF16 leyendo la misma respuesta.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 18-20 GB para cargar los pesos GGUF de 18,1 GB, más overhead de contexto y KV cache. Con contexto largo, prever 24 GB o más.
- GPU recomendadas: RTX 4090 (24 GB) para uso en consumo; A100 40/80 GB o H100 para despliegues con contexto amplio y concurrencia.
- ¿Cabe en GPU de consumo? Sí, en RTX 4090 y, con contexto reducido, en GPUs de 24 GB. En 16 GB no cabe con holgura.
- Opciones de despliegue: exclusivamente llama.cpp fork de DendriteLabs en el commit `40e2018879d328e41cb0695ecaa862755172612c`, con `-ngl 99 -fa on --jinja --spec-type ngram-mod`. No es compatible con llama.cpp estándar, vLLM, TGI ni Ollama en su forma actual.
- Latencia y throughput: no disponibles. La decodificación especulativa con `ngram-mod` puede mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ingot-V-35B-Q2 | 55,5B (safetensors) / 35B nominal | no disponible | no disponible | GGUF Q2 | Requiere fork de llama.cpp; KL 0,28897 |
| Qwen/Qwen4-35B-A3B (base) | 35B nominal, A3B | no disponible | no disponible | safetensors | Profesor de referencia; sin cuantizar |
| Ingot-genesis-35B-Q2 | 35B nominal | no disponible | no disponible | GGUF Q2 | Mismo layout y tokenizer; incluye mmproj para visión |

No se dispone de datos de benchmarks estándar para establecer una comparación de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Dependencia crítica de tooling: no funciona con llama.cpp estándar. Requiere el fork de DendriteLabs y el commit exacto `40e2018`; cualquier actualización puede romper la compatibilidad.
- Licencia no declarada: no se puede asumir uso comercial. Hay que contactar con el autor o con el titular del modelo base antes de producción.
- Idiomas no declarados: no hay garantía de comportamiento multilingüe más allá de lo que herede del base.
- Cuantización de 2 bits: la degradación respecto al profesor es medible (KL 0,28897) y probablemente afecta a razonamiento, código y matemáticas de forma más acusada que en cuantizaciones de 4 u 8 bits.
- Discrepancia de parámetros: el dato real en safetensors (55,5B) no concuerda con la nomenclatura "35B" del base; conviene verificar el conteo antes de planificar recursos.
- Visión no validada: el proyector mmproj procede de genesis y no fue entrenado para estos pesos; la calidad de imagen es desconocida.
- Riesgo de alucinación: inherente al modelo base y potencialmente amplificado por la cuantización agresiva; no hay evaluaciones de fidelidad factual publicadas.
- Sesgos: no documentados; se heredan del modelo base Qwen4-35B-A3B y del corpus de evaluación del subnet.
- Procedencia: los pesos son una subida de un minero anónimo; no hay auditoría independiente más allá de la métrica KL del validador.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de que los problemas de compatibilidad estén resueltos por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-V-35B-Q2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo de referencia de layout y tokenizer: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2
- Proyector multimodal Q8_0: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-Q8_0.gguf
- Proyector multimodal BF16: https://huggingface.co/dendriteholdings/Ingot-genesis-35B-Q2/blob/a07ee8476d10a82f390a2714537cb53fa9f01c37/Ingot-genesis-35B-Q2-mmproj-BF16.gguf
- Fork de llama.cpp: https://github.com/DendriteLabs/llama.cpp
- Commit de referencia: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
