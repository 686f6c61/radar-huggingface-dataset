# mradermacher/Triolet-1.7B-GGUF

## Resumen

Triolet-1.7B es un modelo de lenguaje de 1.728.801.600 parámetros (aproximadamente 1,7 mil millones) desarrollado por Zual, distribuido en este repositorio en formato GGUF por el cuantizador mradermacher. El modelo se construye sobre una arquitectura denominada lfm3 y emplea entrenamiento consciente de cuantización (quantization-aware training) con pesos ternarios, además de destilación y transformadas de Hadamard como técnicas de apoyo. Su orientación principal es la conversación en francés e inglés, y se distribuye bajo la licencia lfm1.0.

La relevancia de este modelo radica en su enfoque de cuantización ternaria nativa: en lugar de cuantizar a posteriori un modelo entrenado en precisión completa, el entrenamiento incorpora la restricción ternaria, lo que permite obtener pesos extremadamente compactos (0,6-0,7 GB en los cuantizados publicados) manteniendo el comportamiento del modelo. Esto lo hace atractivo para despliegues en entornos con recursos muy limitados, incluidos navegadores mediante WebAssembly (wasm) y Apple Silicon vía MLX, según las etiquetas del repositorio.

Este repositorio concreto (mradermacher/Triolet-1.7B-GGUF) no contiene el modelo original, sino cuantizados estáticos en formato GGUF de los tipos TQ1_0 y TQ2_0, generados a partir de Zual/Triolet-1.7B. Es, por tanto, un artefacto de distribución pensado para su uso con llama.cpp y herramientas compatibles, no una nueva versión del modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | lfm3 (según etiquetas del repositorio); detalles internos no disponibles |
| Parámetros totales | 1.728.801.600 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | TQ1_0 (0,6 GB), TQ2_0 (0,7 GB); cuantización ternaria |
| Idiomas soportados | francés (fr), inglés (en) |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (el modelo base Zual/Triolet-1.7B se distribuye en safetensors vía transformers) |

## Arquitectura y entrenamiento

La información disponible identifica la arquitectura como lfm3, pero no detalla su estructura interna (número de capas, dimensión oculta, mecanismo de atención, etc.). Las etiquetas del repositorio indican que el modelo combina entrenamiento consciente de cuantización con pesos ternarios (ternary), destilación (distillation) y transformadas de Hadamard (hadamard), una técnica habitualmente empleada para reducir valores atípicos en las activaciones y facilitar la cuantización de baja precisión. También aparecen las etiquetas custom_code, wasm y mlx, que sugieren soporte para ejecución en navegador y en Apple Silicon.

No se dispone de datos sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. El modelo base es Zual/Triolet-1.7B, del que este repositorio es una conversión GGUF estática; el autor de la cuantización indica que no hay cuantizados ponderados o con imatrix disponibles en el momento de la publicación.

## Capacidades

- Generación de texto conversacional en francés e inglés, según los idiomas declarados.
- Entrenamiento orientado a cuantización ternaria, lo que permite inferencia con huella de memoria muy reducida.
- Etiquetado como "conversational", lo que indica ajuste para diálogo multi-turno.
- Posible soporte de ejecución en WebAssembly y MLX, según las etiquetas del repositorio (wasm, mlx).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponibles.

## Casos de uso

- Chat conversacional en francés e inglés en dispositivos de bajos recursos: el tamaño de 0,6-0,7 GB de los cuantizados permite ejecutar el modelo en portátiles modestos o incluso en el navegador mediante WebAssembly, gestionando diálogos multi-turno con una latencia aceptable.
- Asistentes embebidos en aplicaciones de escritorio: al caber en memoria de sistemas con poca RAM, puede integrarse como asistente local sin depender de la nube, lo que resulta útil en entornos con requisitos de privacidad.
- Prototipado rápido de aplicaciones conversacionales: los cuantizados TQ1_0 y TQ2_0 permiten validar flujos de diálogo en llama.cpp antes de decidir si se necesita un modelo mayor.
- Demostraciones educativas de cuantización ternaria: el modelo sirve como caso de estudio práctico de quantization-aware training y de las técnicas de Hadamard para reducir valores atípicos.
- Inferencia en Apple Silicon vía MLX: para desarrolladores que trabajan en macOS y quieren un modelo pequeño de conversación en francés o inglés sin salir del ecosistema Apple.
- Filtrado y clasificación ligera de texto en pipelines: con un modelo de 1,7B parámetros cuantizado a ternario, se pueden realizar tareas de etiquetado o resumen breve en francés e inglés con un coste computacional mínimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB para el cuantizado TQ1_0 y 0,7 GB para TQ2_0, más la memoria necesaria para el contexto y el runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre; también es viable en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna (GTX 1050 en adelante) e incluso en iGPU.
- Opciones de despliegue: llama.cpp y herramientas compatibles con GGUF; las etiquetas sugieren también soporte wasm y MLX. No se indica compatibilidad con vLLM o TGI para estos cuantizados ternarios.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Triolet-1.7B (este repo, GGUF) | 1,73B | no disponible | lfm1.0 | GGUF (TQ1_0, TQ2_0) | Cuantización ternaria nativa; fr/en |
| Zual/Triolet-1.7B (base) | 1,73B | no disponible | lfm1.0 | safetensors | Modelo original en transformers |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de benchmarks ni de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Solo se declaran los idiomas francés e inglés; el rendimiento en castellano no está garantizado.
- La cuantización ternaria (TQ1_0, TQ2_0) puede degradar la calidad frente al modelo base en precisión completa; no se han publicado métricas de perplejidad comparativas en este repositorio.
- Riesgo de alucinación inherente a un modelo de 1,7B parámetros, especialmente en tareas de conocimiento factual.
- La licencia lfm1.0 ("other") debe revisarse antes de cualquier uso comercial; no se detallan aquí sus restricciones.
- No hay información sobre sesgos conocidos, longitud de contexto máxima ni soporte de tool calling, lo que limita su uso en pipelines de agentes.
- El repositorio no incluye cuantizados ponderados o con imatrix, lo que puede afectar a la calidad en comparación con cuantizados más elaborados.
- Es un artefacto de cuantización de terceros; la responsabilidad sobre el modelo original recae en Zual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Triolet-1.7B-GGUF
- Modelo base: https://huggingface.co/Zual/Triolet-1.7B
- Página de descargas del cuantizador: https://hf.tst.eu/model#Triolet-1.7B-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizados de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
