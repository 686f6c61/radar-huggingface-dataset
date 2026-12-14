# 11-47/Kimi-K3.1-Pro

## Resumen

Kimi K3.1 Pro es un modelo multimodal nativo de pesos abiertos desarrollado por Moonshot AI, presentado como su modelo más capaz de la clase 3T hasta la fecha y el primero de la serie K3.1. Se trata de un Mixture-of-Experts (MoE) con 2,8 billones de parámetros totales y 104.000 millones activados por token, entrenado mediante post-entrenamiento desde Kimi K3 con aprendizaje por refuerzo conjunto a gran escala en cientos de dominios.

El modelo incorpora una ventana de contexto de 1 millón de tokens y una composición de capas de atención híbrida: 69 capas KDA (atención lineal) y 24 capas Gated DSA (atención dispersa con índice top-K de 2048), lo que permite manejar contextos muy largos con un coste de atención reducido. Su enfoque es explícitamente agéntico y multimodal, con mejoras declaradas en programación, creación 3D, investigación financiera y precisión factual.

La relevancia actual radica en que combina escala de frontera (clase 3T) con pesos abiertos y contexto de 1M tokens, un perfil poco frecuente en el ecosistema open source. No obstante, el repositorio en Hugging Face bajo el identificador `11-47/Kimi-K3.1-Pro` no es la publicación oficial de Moonshot AI, y el tamaño del repositorio (1561,4 GB) y la ausencia de descargas o likes sugieren un espejo o réplica no verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atención híbrida: 69 capas KDA + 24 capas Gated DSA |
| Parametros totales | 2,8T |
| Parametros activos | 104B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 8-bit (tag `compressed-tensors`); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | kimi-k3.1-pro (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors |
| Capas totales | 93 (1 capa densa) |
| Dimension oculta de atención | 7168 |
| Cabezas de atención | 96 |
| Dimensión de cabeza del índice DSA | 128 |
| Cabezas del índice DSA | 32 |
| Top-K del índice DSA | 2048 |
| Dimensión latente MoE | 3584 |
| Dimensión oculta MoE por experto | 3072 |
| Número de expertos | 896 |
| Expertos seleccionados por token | 16 |
| Expertos compartidos | 2 |
| Tamaño de vocabulario | 160K |
| Pipeline | image-text-to-text |
| Librería | transformers (requiere `custom_code`) |

## Arquitectura y entrenamiento

Kimi K3.1 Pro es un transformer MoE de 93 capas con una única capa densa y 896 expertos, de los cuales se activan 16 por token más 2 expertos compartidos. La dimensión latente del MoE es de 3584 y cada experto tiene una dimensión oculta de 3072. El diseño de atención es híbrido: 69 capas emplean KDA (atención lineal) y 24 capas emplean Gated DSA (atención dispersa con selección top-K de 2048 tokens indexados mediante 32 cabezas de índice de dimensión 128). Esta combinación reduce el coste cuadrático de la atención estándar y hace viable el contexto de 1 millón de tokens.

El entrenamiento parte de Kimi K3 y aplica post-entrenamiento con aprendizaje por refuerzo conjunto a gran escala en cientos de dominios downstream. La model card no detalla el número de tokens de preentrenamiento, la composición del dataset, ni si se emplearon técnicas específicas como RLHF o DPO más allá de la mención genérica al refuerzo conjunto. Tampoco se especifican innovaciones adicionales como decodificación especulativa. El modelo es multimodal nativo, con pipeline `image-text-to-text`, pero no se documenta la arquitectura del codificador visual ni el tratamiento de audio.

## Capacidades

- Generación de texto y razonamiento de propósito general en un modelo de clase 3T.
- Capacidades multimodales nativas de entrada de imagen y texto (pipeline `image-text-to-text`).
- Programación y tareas de código, con mejoras declaradas en el post-entrenamiento.
- Creación 3D, según la model card.
- Investigación financiera y análisis de documentos extensos.
- Precisión factual mejorada respecto a Kimi K3.
- Capacidades agénticas y razonamiento multi-paso, con aprendizaje por refuerzo en dominios downstream.
- Ventana de contexto de 1 millón de tokens para documentos y conversaciones largas.
- Compatibilidad con endpoints (`endpoints_compatible`) y modo conversacional.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Análisis de repositorios completos: con 1 millón de tokens de contexto, el modelo puede ingerir un monorepo de tamaño medio y responder preguntas de arquitectura, localizar definiciones y proponer refactors sin trocear el código en fragmentos que pierdan dependencias entre módulos.
- Asistentes de investigación financiera: el modelo está post-entrenado específicamente en dominios financieros, por lo que puede resumir informes anuales, extraer métricas de tablas y comparar ejercicios dentro de una misma ventana de contexto larga.
- Generación de código en pipelines de CI/CD: su orientación agéntica y las mejoras declaradas en programación lo hacen adecuado para revisar diffs, generar pruebas y proponer parches automáticos en flujos de integración continua.
- Agentes multimodales de escritorio o navegador: al aceptar imagen y texto, puede interpretar capturas de pantalla y decidir la siguiente acción en un bucle agéntico multi-paso.
- Creación y edición 3D asistida: la model card cita mejoras en creación 3D, lo que permite usarlo como copiloto para generar descripciones de escenas, scripts de modelado o parámetros de materiales.
- Procesamiento de contratos y expedientes legales: la ventana de 1M tokens permite cargar un contrato marco con todos sus anexos y hacer preguntas de cláusulas concretas sin recuperación externa.
- Soporte técnico multi-turno con historial largo: conversaciones de atención al cliente que arrastran cientos de mensajes previos caben en contexto sin truncado agresivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El repositorio ocupa 1561,4 GB y los pesos están en 8-bit según la etiqueta `compressed-tensors`; el recuento de parámetros del repositorio no está verificado y no debe usarse para inferir el tamaño en memoria.
- GPU recomendadas: no disponible en la información proporcionada. Por la escala del modelo (2,8T parámetros totales, 104B activos), el despliegue en producción requeriría clústeres multi-GPU de gama数据中心, no una GPU individual.
- ¿Cabe en GPU de consumo? No disponible; con 104B parámetros activos y pesos en 8-bit, es improbable que quepa en una RTX 4090 de 24 GB sin cuantización adicional muy agresiva.
- Opciones de despliegue: la librería declarada es `transformers` con `custom_code`, lo que exige `trust_remote_code=True`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la información proporcionada. La comparativa se limita a los datos declarados en la model card:

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi K3.1 Pro | 2,8T | 104B | 1.000.000 | kimi-k3.1-pro (other) | Pesos abiertos (repo no oficial en HF) |
| Kimi K3 | no disponible | no disponible | no disponible | no disponible | Modelo base del que deriva K3.1 Pro |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio `11-47/Kimi-K3.1-Pro` no pertenece a la organización oficial `moonshotai`; se trata de una réplica o espejo no verificado, con 0 descargas y 0 likes. Para uso en producción debe acudirse a la publicación oficial de Moonshot AI.
- La licencia `kimi-k3.1-pro` está etiquetada como `other` en Hugging Face; no se detallan en la información disponible las restricciones de uso comercial, por lo que deben revisarse los términos completos antes de desplegar.
- El tamaño del repositorio (1561,4 GB) y la etiqueta `8-bit` implican requisitos de almacenamiento y memoria muy elevados; no es desplegable en hardware de consumo.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para estimar VRAM.
- No se especifican los idiomas soportados; el rendimiento multilingüe, especialmente en castellano, no está documentado.
- No hay datos de benchmarks publicados en la información disponible, por lo que las mejoras declaradas en programación, 3D y finanzas no pueden validarse de forma independiente.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo de gran escala, requiere verificación de hechos en dominios sensibles como el financiero.
- Sesgos conocidos: no disponible.
- El uso de `custom_code` obliga a ejecutar código remoto del autor del repositorio, lo que introduce un riesgo de seguridad si no se audita la implementación.
- No se documenta soporte de tool calling, modo de razonamiento explícito ni cuantizaciones alternativas (GGUF, AWQ, GPTQ), lo que limita las opciones de integración.

## Enlaces

- Repositorio en Hugging Face (no oficial): https://huggingface.co/11-47/Kimi-K3.1-Pro
- Organización oficial en Hugging Face: https://huggingface.co/moonshotai
- Modelo oficial de referencia: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Licencia oficial: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
- Blog técnico: https://www.kimi.ai/blog/kimi-k3-1-pro
- Guía rápida de API: https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart
- Sitio de chat: https://www.kimi.ai
- Página de Moonshot AI: https://www.moonshot.ai
- X (Twitter): https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
- ModelScope: https://modelscope.cn/organization/moonshotai
