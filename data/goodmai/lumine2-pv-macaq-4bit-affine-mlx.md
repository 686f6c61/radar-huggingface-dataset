# goodmai/Lumine2-PV-MACaQ-4bit-Affine-MLX

## Resumen

Lumine2-PV-MACaQ-4bit-Affine-MLX es un checkpoint cuantizado en formato MLX del modelo base LumineResearch/Lumine2, preparado por el usuario goodmai para su ejecución en Apple Silicon. La cuantización aplica PV-MACaQ con 4 bits en expertos y en capas densas, con group_size=64 y hadamard_block=64, y se distribuye a través de la librería mlx con pesos en safetensors.

El paquete ocupa 6,47 GB en el repositorio de Hugging Face y el autor reporta un SQNR medio de 21,64 dB medido sobre 200 módulos PV-MACaQ. Está pensado para servirse con la herramienta Basalt (Swift 6.4 / MLX), que expone endpoints compatibles con OpenAI, Anthropic y MCP. La etiqueta qwen3_5 en los metadatos sugiere que el modelo base pertenece a la familia Qwen 3.5, pero no hay datos confirmados sobre arquitectura, parámetros o contexto en la información disponible.

Su relevancia es práctica: permite ejecutar en Mac con Apple Silicon una versión de 4 bits de Lumine2 con un tamaño de checkpoint manejable y con integración directa en flujos de agentes mediante MCP. No obstante, la licencia del modelo no está especificada, lo que limita su uso en producción sin verificación previa.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta qwen3_5 en metadatos) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits en expertos y capas densas, group_size=64, hadamard_block=64 (PV-MACaQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base LumineResearch/Lumine2 en la documentación proporcionada. La presencia de cuantización diferenciada para "expertos" y capas densas sugiere una arquitectura de mezcla de expertos (MoE), y la etiqueta qwen3_5 apunta a la familia Qwen 3.5 como origen estructural, pero ninguno de estos puntos está confirmado.

El proceso de cuantización se realizó con el método PV-MACaQ, que combina cuantización de 4 bits con transformadas de Hadamard por bloques de 64 elementos y grupos de 64 parámetros. El autor reporta un SQNR medio de 21,64 dB sobre 200 módulos evaluados. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineación (RLHF, DPO u otros).

## Capacidades

- Generación de texto: capacidad esperada por ser un modelo de lenguaje, aunque no está documentada explícitamente.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Soporte de tool calling: no documentado a nivel de modelo, si bien Basalt expone compatibilidad con APIs de OpenAI y Anthropic que pueden incluir herramientas.
- Soporte de agentes: sí, a través de la integración MCP de Basalt (`basalt serve --mcp`).
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- Asistente local en Mac con Apple Silicon: el checkpoint de 6,47 GB cabe en la memoria unificada de la mayoría de equipos Apple Silicon recientes y se sirve con `basalt serve --rest`, lo que permite consumo desde clientes compatibles con OpenAI sin depender de la nube.
- Flujos de agentes con herramientas: mediante MCP, el modelo puede integrarse en pipelines que expongan herramientas externas a través de servidores MCP locales, manteniendo los datos en el equipo.
- Desarrollo y experimentación offline: útil para probar cuantización de 4 bits de Lumine2 en entornos sin GPU NVIDIA, con pesos listos para MLX.
- Compatibilidad con clientes OpenAI y Anthropic: los endpoints `/v1/*` y `/v1/messages` permiten conectar el modelo a aplicaciones existentes que ya hablan estos protocolos sin reescribir el cliente.
- Pruebas de calidad de cuantización: con un SQNR medio reportado de 21,64 dB, el checkpoint sirve para evaluar la degradación introducida por PV-MACaQ a 4 bits frente al modelo base.
- Despliegue en entornos con restricciones de conectividad: al ejecutarse localmente con Basalt y MLX, el modelo puede operar sin acceso a internet, lo que resulta adecuado para prototipos en redes internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de calidad de cuantización reportado por el autor es un SQNR medio de 21,64 dB sobre 200 módulos PV-MACaQ.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es de 6,47 GB y el checkpoint se carga en memoria unificada en Apple Silicon, pero no se especifica el pico de memoria necesario durante la inferencia.
- GPU recomendadas: Apple Silicon (Mac con chip M-series), según las etiquetas apple-silicon y la librería mlx. No se mencionan GPU NVIDIA.
- ¿Cabe en consumer GPU? El modelo está orientado a Apple Silicon, no a GPU NVIDIA de consumo. No hay datos para afirmar compatibilidad con RTX 4090 u otras.
- Opciones de despliegue: Basalt (Swift 6.4 / MLX), con comandos `basalt serve --model goodmai/Lumine2-PV-MACaQ-4bit-Affine-MLX --rest` y `basalt serve --mcp`. No se indican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumine2-PV-MACaQ-4bit-Affine-MLX | no disponible | no disponible | MLX safetensors 4 bits | no disponible | Hugging Face (59 descargas) |
| LumineResearch/Lumine2 | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría. La única referencia es el modelo base del que deriva.

## Limitaciones y advertencias

- Licencia no especificada: el autor advierte explícitamente que cada repositorio de modelo tiene su propia licencia de pesos, por lo que es imprescindible verificar la licencia de LumineResearch/Lumine2 antes de cualquier uso comercial.
- Datos incompletos: no se documentan parámetros, contexto, idiomas ni benchmarks, lo que dificulta evaluar su idoneidad para tareas específicas.
- Cuantización agresiva: los 4 bits en expertos y capas densas introducen degradación medida como SQNR de 21,64 dB; la pérdida real en tareas cognitivas no está cuantificada.
- Riesgo de alucinación: no documentado, aunque es inherente a los modelos de lenguaje; sin benchmarks no se puede estimar su magnitud.
- Sesgos: no disponibles.
- Compatibilidad limitada: depende de MLX y Basalt en Apple Silicon; no hay rutas de despliegue alternativas documentadas.
- Recuento de parámetros sin verificar: el autor no confirma cifras de parámetros, y no debe inferirse tamaño de pesos o VRAM a partir de ellas.
- Pipeline y alcance de uso: el campo pipeline no está definido, por lo que no se garantiza una tarea concreta de la librería Transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/Lumine2-PV-MACaQ-4bit-Affine-MLX
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- Basalt v0.23.0 (GitHub): https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Agent Index (llms.txt): https://bas-alt.vercel.app/llms.txt
- ModelScope Index: https://www.modelscope.ai/models/goodmai/Basalt
- 1-Click Launcher: https://goodmai-run-with-basalt.static.hf.space/
