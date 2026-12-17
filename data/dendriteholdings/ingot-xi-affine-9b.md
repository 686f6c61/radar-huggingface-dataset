# dendriteholdings/Ingot-XI-Affine-9B

## Resumen

Ingot-XI-Affine-9B es un modelo de lenguaje de 8.953.803.264 parámetros (aproximadamente 9B) distribuido en formato GGUF y publicado por dendriteholdings como espejo público de una submission ganadora en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que se mantiene más cerca de él. El modelo deriva de dendriteholdings/Affine-9B-head mediante cuantización y está etiquetado como text-generation y conversational.

Su relevancia no reside en una arquitectura novedosa, sino en el mecanismo de selección: la fidelidad medida como divergencia KL entre las distribuciones de siguiente token del profesor en BF16 y las del modelo cuantizado. En la evaluación ganadora, Ingot-XI-Affine-9B obtuvo una KL de 0,01002 frente a 0,01173 del modelo rey al que superó, lo que lo convierte en un caso interesante para estudiar cuantización de precisión reducida guiada por fidelidad distribucional.

El repositorio ocupa 6,0 GB y contiene un único GGUF con el layout y el tokenizador de dendriteholdings/Ingot-genesis-Affine-9B-6GB. No es ejecutable con llama.cpp estándar: requiere el fork de DendriteLabs de llama.cpp en el commit 40e2018. La información pública disponible es muy limitada: no se declaran licencia, idiomas, datos de entrenamiento ni benchmarks convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: dendriteholdings/Affine-9B-head; no se detalla en la información proporcionada) |
| Parametros totales | 8.953.803.264 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (nivel de cuantizacion exacto no disponible; repo de 6,0 GB para ~9B parámetros) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (Ingot-XI-Affine-9B.gguf) |
| Modelo base | dendriteholdings/Affine-9B-head (relación: quantized) |
| Libreria | llama.cpp (fork de DendriteLabs, commit 40e2018) |
| Pipeline | text-generation |
| Tamano del repo | 6,0 GB |
| Fecha de creacion | 2026-12-17 |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo base Affine-9B-head en la documentación disponible. Los metadatos indican únicamente que Ingot-XI-Affine-9B es una versión cuantizada de ese modelo base y que se distribuye como GGUF con el layout y el tokenizador de Ingot-genesis-Affine-9B-6GB.

El proceso de obtención es el propio de la competición Ingot: un minero (hotkey 5EUN2DrXfqEQtnQD5YvDM4Fn8onBSES5ZrY2wmNcJZrW2sjx, uid 150) subió una cuantización del profesor fijo y el validador la coronó a partir de la submission e0cd92bd-238a-45e5-9ee3-f76b076cd06b. La métrica de selección es la divergencia KL entre las distribuciones de siguiente token del profesor en BF16 y las del candidato, calculada por token de respuesta y ponderada por dominio según la proporción de muestras. Los pesos publicados son exactamente los subidos por el minero, byte a byte. No se especifican número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Fidelidad distribucional al profesor Affine-9B-head en BF16, medida por KL de 0,01002 en la evaluación ganadora.
- Ejecución mediante llama-server del fork de DendriteLabs de llama.cpp, con soporte de plantilla Jinja (--jinja) y Flash Attention (-fa on).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Estudio de cuantización guiada por fidelidad: usar el modelo como referencia empírica de cuánto se degrada la distribución de salida de un profesor de ~9B al cuantizarlo a ~6 GB, comparando la KL reportada (0,01002) con la de otras cuantizaciones del mismo profesor.
- Evaluación de forks de llama.cpp: servir el modelo con el commit 40e2018 del fork de DendriteLabs para validar la compatibilidad del layout GGUF y del tokenizador de Ingot-genesis-Affine-9B-6GB en pipelines propios.
- Investigación sobre subnets de Bittensor: reproducir el flujo de validación de Ingot (submission, evaluación por KL por dominio y coronación) usando este modelo como candidato de referencia.
- Despliegue conversacional ligero en GPU de consumo: con 6,0 GB de pesos GGUF, el modelo cabe en tarjetas de 8 GB o más y puede servirse con llama-server para prototipos de chat de baja latencia.
- Generación de texto en entornos con recursos limitados: al ser una cuantización de un modelo de ~9B, permite ejecutar inferencia local en estaciones de trabajo sin GPU de datacenter.
- Benchmarking de infraestructura: usar el modelo como carga fija para medir throughput y latencia de llama-server con Flash Attention activada en distintas GPU.

## Benchmarks y rendimiento

La única métrica publicada es la divergencia KL frente al profesor BF16 en la evaluación ganadora:

| Metrica | Ingot-XI-Affine-9B | Modelo rey superado |
|---|---|---|
| KL(teacher ‖ model), misma eval | 0,01002 | 0,01173 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 6,0 GB solo para los pesos en GGUF; con overhead de contexto y KV cache, se recomienda un mínimo de 8 GB de VRAM.
- GPU recomendadas: no hay datos específicos del autor; por tamaño, cualquier GPU con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090, A100, H100) debería poder cargarlo.
- Cabe en GPU de consumo: sí, previsiblemente en modelos con 8 GB o más de VRAM, dado el tamaño del archivo GGUF.
- Opciones de despliegue: llama-server del fork de DendriteLabs de llama.cpp en el commit 40e2018, compilado con -DGGML_CUDA=ON; llama.cpp estándar no lo ejecuta según la model card. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-XI-Affine-9B | 8.953.803.264 | no disponible | KL 0,01002 frente al profesor | no disponible | GGUF en HF, requiere fork de llama.cpp |
| dendriteholdings/Affine-9B-head | no disponible | no disponible | no disponible | no disponible | modelo base en HF |
| dendriteholdings/Ingot-genesis-Affine-9B-6GB | no disponible | no disponible | no disponible | no disponible | GGUF en HF, mismo layout y tokenizador |

No se dispone de datos suficientes para comparar con modelos de ~9B de otras familias (contexto, benchmarks, licencia) en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no hay información sobre permisos de uso comercial, redistribución ni modificación; debe consultarse con el autor antes de usarlo en producción.
- Idiomas no declarados: no se puede asumir cobertura multilingüe.
- No ejecutable con llama.cpp estándar: requiere el fork de DendriteLabs en el commit 40e2018, lo que limita la portabilidad y el soporte a largo plazo.
- Sin benchmarks convencionales: la única métrica es la KL frente al profesor en la evaluación de Ingot, que mide fidelidad distribucional y no calidad de tarea.
- Riesgo de alucinación: no evaluado en la información disponible; al ser una cuantización de un modelo base sin documentación, no hay garantías sobre comportamiento en dominios sensibles.
- Sesgos conocidos: no disponibles.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas que requieran ventanas largas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario inexistentes.
- Los pesos son la subida literal del minero; la responsabilidad sobre su procedencia y calidad recae en el autor de la submission.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XI-Affine-9B
- Modelo base: https://huggingface.co/dendriteholdings/Affine-9B-head
- Referencia de layout y tokenizador: https://huggingface.co/dendriteholdings/Ingot-genesis-Affine-9B-6GB
- Fork de llama.cpp de DendriteLabs: https://github.com/DendriteLabs/llama.cpp
- Commit utilizado en la evaluación: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
