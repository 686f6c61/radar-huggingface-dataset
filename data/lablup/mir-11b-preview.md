# lablup/MIR-11B-preview

## Resumen
MIR-11B-preview es un modelo de lenguaje de tipo *diffusion-language-model* (dLLM) con *block diffusion*, desarrollado por lablup y publicado en Hugging Face como checkpoint temprano y experimental. Se trata de un ajuste supervisado (SFT) con DPO adicional sobre el modelo base beomi/MIR-11B-base-preview, y está orientado a generación de texto y conversación. Su arquitectura declarada usa la etiqueta `deepseek_v4` y el sufijo nominal "11B", aunque el recuento de parámetros no está verificado oficialmente.

El modelo resulta relevante por su enfoque de generación no autoregresiva mediante difusión por bloques, una alternativa experimental a los transformers autoregresivos clásicos, y por estar adaptado específicamente al inglés y al coreano. La ficha técnica aún es incompleta: el modelo está marcado como investigación, experimento y checkpoint temprano, y el acceso está restringido (gated), por lo que no se dispone de datos detallados sobre entrenamiento, cuantizaciones ni benchmarks publicados.

Para desarrolladores e investigadores, MIR-11B-preview sirve como referencia temprana para evaluar modelos de difusión de lenguaje en tareas conversacionales, con la advertencia de que su estado experimental y los 33,4 GB de repositorio no permiten presentarlo todavía como una base de producción madura.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion language model (dLLM) con block diffusion; etiqueta de arquitectura `deepseek_v4` |
| Parametros totales | No disponible (tamaño nominal del modelo: 11B; recuento de parámetros sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento
MIR-11B-preview se presenta como un *diffusion-language-model* con *block diffusion*, una arquitectura híbrida en la que el texto se genera mediante un proceso de difusión sobre bloques de tokens en lugar de la generación autoregresiva convencional token a token. En la metadata de Hugging Face figura la etiqueta `deepseek_v4`, lo que podría indicar la familia arquitectónica o el componente de backbone empleado, pero no se proporciona detalle técnico que permita confirmar cómo se integra con el mecanismo de difusión por bloques.

El proceso de entrenamiento indicado incluye una etapa de ajuste supervisado (SFT) y otra de DPO sobre el modelo base `beomi/MIR-11B-base-preview`, lo que indica una alineación posterior orientada a conversación y preferencias. No se dispone de información publicada sobre el número de tokens de entrenamiento, la composición del dataset, la mezcla de idiomas ni los datos utilizados en SFT/DPO. Tampoco se describe ninguna innovación técnica adicional como decodificación especulativa o mecanismos de atención lineal.

## Capacidades
- Generación de texto en inglés y coreano.
- Conversación multi-turno, según el pipeline declarado `text-generation` y las etiquetas `conversational`.
- Generación no autoregresiva mediante difusión por bloques (*block diffusion*), orientada a experimentación en decodificación paralela.
- Alineación mediante SFT y DPO, lo que indica soporte para respuestas ajustadas a preferencias.
- No se especifica explícitamente soporte de tool calling o function calling.
- No se especifica soporte explícito de razonamiento por etapas, agentes o modo de pensamiento.
- No se especifican capacidades multimodales (visión, audio) ni de código y matemáticas.

## Casos de uso
- Investigación en modelos de difusión de lenguaje: MIR-11B-preview puede usarse como punto de partida para experimentos con block diffusion y comparar su calidad frente a modelos autoregresivos de tamaño similar, dado su estado experimental y su licencia Apache 2.0.
- Generación de texto conversacional controlada: el modelo está ajustado con SFT y DPO para respuestas conversacionales y soporta inglés y coreano, por lo que puede emplearse en prototipos de chat bilingües bajo condiciones de acceso aprobadas.
- Evaluación académica de alineación: permite estudiar el efecto de DPO sobre un modelo base de difusión y analizar diferencias de calidad y consistencia respecto al checkpoint base.
- Desarrollo de pipelines de decodificación paralela: al tratarse de un dLLM con block diffusion, puede integrarse en experimentos sobre latencia y paralelismo en inferencia frente a la decodificación autoregresiva estándar.
- Pruebas de herramientas de inferencia emergentes: sirve para validar soporte de arquitecturas no autoregresivas en frameworks y runtimes de experimentación antes de que se consoliden.
- Investigación bilingüe inglés-coreano: el modelo cubre ambos idiomas declarados, por lo que puede utilizarse en experimentos de transferencia lingüística y evaluación de consistencia entre idiomas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 33,4 GB, pero el recuento oficial de parámetros no está verificado, por lo que no se debe inferir VRAM a partir de ese dato.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumidor: no disponible.
- Opciones de despliegue: no disponible en la documentación proporcionada; el formato de pesos es safetensors y el pipeline es `text-generation`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No disponible. No se han proporcionado datos comparativos con otros modelos de difusión de lenguaje ni con alternativas del mismo tamaño.

## Limitaciones y advertencias
- Checkpoint temprano, experimental y orientado a investigación: no está planteado como modelo estable para producción.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo.
- El recuento de parámetros no está verificado oficialmente; el tamaño nominal "11B" no debe usarse para estimar recursos sin validación.
- Idiomas limitados a inglés y coreano; no hay información sobre soporte de español u otros idiomas.
- No se han publicado benchmarks ni evaluaciones de seguridad, por lo que existe riesgo desconocido de alucinación y sesgos.
- No se describen datos de entrenamiento (composición, volumen, filtrado), lo que dificulta evaluar sesgos y calidad.
- Aunque la licencia es Apache 2.0, el acceso gated y las condiciones de aceptación deben revisarse antes de cualquier uso comercial.
- La falta de especificación sobre tool calling, agentes y contexto máximo limita su uso en aplicaciones con requisitos estrictos de integración.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/lablup/MIR-11B-preview
- Modelo base: https://huggingface.co/beomi/MIR-11B-base-preview
- No se han encontrado en la información proporcionada otros enlaces relevantes (papers, blogs, repositorios o demos).
