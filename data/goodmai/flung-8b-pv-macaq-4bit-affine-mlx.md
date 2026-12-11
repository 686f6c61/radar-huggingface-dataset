# goodmai/flung-8b-PV-MACaQ-4bit-Affine-MLX

## Resumen

flung-8b es un modelo de lenguaje de 9.032.779.136 parámetros desarrollado por Black Forest Labs (el mismo laboratorio detrás de FLUX). Este repositorio concreto, publicado por el usuario goodmai, no contiene los pesos originales sino una cuantización de 4 bits en formato MLX, optimizada para ejecutarse en Apple Silicon. La cuantización emplea una técnica propietaria denominada PV-MACaQ, con un esquema de 4 bits para expertos y 4 bits para capas densas, `group_size=64` y `hadamard_block=64`, y reporta un SQNR medio de 21,69 dB sobre 136 módulos cuantizados.

El checkpoint ocupa 9,22 GB, lo que lo hace manejable en equipos Mac con memoria unificada de 16 GB o superior. La librería de referencia es MLX, el framework de Apple para cómputo en silicio propio, y el autor lo integra en su herramienta `goodmai/basalt`. El modelo base pertenece a la familia flung de Black Forest Labs, si bien la información pública disponible sobre arquitectura, entrenamiento y capacidades del modelo original es muy limitada en este repositorio.

La relevancia de esta ficha radica en que documenta un caso de cuantización agresiva de un modelo de ~9B para hardware de consumo Apple, un escenario cada vez más habitual entre desarrolladores que quieren ejecutar modelos localmente sin GPU dedicada. No obstante, conviene advertir que el repositorio no incluye model card detallada, licencia declarada ni resultados de evaluación, por lo que muchas especificaciones quedan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base black-forest-labs/flung-8b; presumiblemente transformer, sin confirmar) |
| Parámetros totales | 9.032.779.136 |
| Parámetros activos | no disponible (no se confirma que sea MoE, aunque la model card menciona "expertos") |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits en expertos y 4 bits en capas densas, `group_size=64`, `hadamard_block=64` (esquema PV-MACaQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), cuantización de 4 bits |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base. La model card del checkpoint cuantizado menciona explícitamente "expertos" y "capas densas" por separado, lo que sugiere una estructura de mezcla de expertos (MoE) con componentes densos, pero no se confirma el número de expertos, el enrutamiento ni los parámetros activos por token. El modelo base es `black-forest-labs/flung-8b`, del que no se aportan datos de entrenamiento, número de tokens, composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica documentada en este repositorio es la cuantización PV-MACaQ aplicada sobre MLX, con un SQNR medio de 21,69 dB medido sobre 136 módulos. El uso de `hadamard_block=64` indica una rotación de Hadamard por bloques previa a la cuantización, técnica habitual para reducir valores atípicos y mejorar la fidelidad en regímenes de 4 bits. No se especifica si el proceso incluyó calibración con datos, destilación o ajuste posterior a la cuantización.

## Capacidades

- Generación de texto: capacidad esperable en un modelo de ~9B, aunque no verificada en este repositorio.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Visión: no disponible (el modelo base lo publica Black Forest Labs, laboratorio conocido por modelos de imagen, pero no se confirma que flung-8b sea multimodal).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Mac: el checkpoint está empaquetado en MLX y ocupa 9,22 GB, por lo que puede cargarse en un Mac con memoria unificada de 16 GB o más para prototipado offline sin conexión a servicios en la nube.
- Evaluación de cuantización: investigadores que estudien el impacto de PV-MACaQ a 4 bits pueden usar este checkpoint como referencia frente a los pesos originales en fp16/bf16 y medir degradación con su propio conjunto de validación.
- Desarrollo de aplicaciones de escritorio para macOS: al integrarse con MLX, el modelo puede incrustarse en apps nativas que aprovechen la GPU y la Neural Engine de Apple sin depender de CUDA.
- Pruebas de integración con `goodmai/basalt`: el autor publica esta herramienta junto al checkpoint, de modo que sirve como caso de prueba para validar pipelines de carga, tokenización y generación en ese ecosistema.
- Generación de texto asistida en entornos con requisitos de privacidad: al ejecutarse localmente, los datos no salen del equipo, lo que encaja en flujos con información sensible.
- Benchmarking de hardware Apple: útil para medir latencia y throughput de un modelo de ~9B cuantizado a 4 bits en distintos chips de la familia M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de calidad reportado por el autor es el SQNR medio de 21,69 dB sobre 136 módulos PV-MACaQ, que mide fidelidad de la cuantización, no capacidad del modelo.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint pesa 9,22 GB; para inferencia conviene reservar al menos 12-16 GB de memoria unificada para pesos, caché KV y overhead del runtime.
- GPU recomendadas: Apple Silicon (familias M1, M2, M3, M4 y variantes Pro/Max/Ultra). No es compatible de forma nativa con CUDA.
- ¿Cabe en GPU de consumo? Sí, en equipos Apple con 16 GB o más de memoria unificada. En GPUs NVIDIA de consumo requeriría reconversión a otro formato (GGUF, AWQ, GPTQ), no incluida en este repositorio.
- Opciones de despliegue: MLX (`mlx-lm`) y la herramienta `goodmai/basalt`. No se proporcionan pesos en GGUF, por lo que llama.cpp u Ollama no son utilizables directamente sin conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/flung-8b-PV-MACaQ-4bit-Affine-MLX | 9,03B | no disponible | no disponible | safetensors MLX 4-bit | Hugging Face |
| black-forest-labs/flung-8b (base) | ~8B (por nombre) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de ~8-9B en MLX | no disponible | no disponible | no disponible | MLX | no disponible |

No se dispone de datos suficientes para comparar rendimiento con modelos de la misma categoría. La comparación con el modelo base es la más directa, pero no se han publicado métricas de degradación tras la cuantización más allá del SQNR.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se especifican términos de uso comercial, por lo que su explotación en producción requiere contactar con el autor o consultar la licencia del modelo base.
- Sin model card completa: no hay información sobre sesgos, idiomas, contexto ni datos de entrenamiento, lo que impide evaluar riesgos de alucinación o cobertura lingüística.
- Cuantización agresiva a 4 bits: aunque el SQNR de 21,69 dB es razonable, puede haber degradación en tareas sensibles a precisión (matemáticas, código, razonamiento largo). Conviene validar con benchmarks propios.
- Dependencia de Apple Silicon: el formato MLX limita su uso a hardware Apple; no es portable a CUDA sin conversión.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validación externa.
- Fecha de creación futura (2026-12-11): conviene verificar la integridad y procedencia del checkpoint antes de usarlo en entornos críticos.
- Riesgo de alucinación: no cuantificado por el autor; aplicable el riesgo habitual de modelos de ~9B sin evaluación publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goodmai/flung-8b-PV-MACaQ-4bit-Affine-MLX
- Modelo base: https://huggingface.co/black-forest-labs/flung-8b
- Herramienta del autor: https://huggingface.co/goodmai/basalt
- Framework MLX: https://github.com/ml-explore/mlx
- MLX-LM: https://github.com/ml-explore/mlx-lm
