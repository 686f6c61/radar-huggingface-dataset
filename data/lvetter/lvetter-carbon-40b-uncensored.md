# Lvetter/lvetter-carbon-40b-uncensored

## Resumen

Lvetter Carbon 40B Uncensored es una variante "abliterated" (ablación ortogonal de rechazos) del modelo Lvetter Carbon, un modelo de mezcla de expertos (MoE) de 55,52B parámetros totales derivado de `Qwen/Qwen4-35B-A3B` y mantenido por el equipo Lvetter AI. La model card indica que se ha fusionado una fase de ajuste fino supervisado en código (SFT sobre `Magicoder-Evol-Instruct-110K`), la identidad propia de Lvetter Carbon y una ablación ortogonal aplicada sobre 48 proyecciones de salida, con la dirección de rechazo óptima localizada en la capa 32 de 40.

El objetivo declarado es un modelo de propósito general orientado a código y conversación, sin los filtros de rechazo habituales, con capacidades técnicas heredadas del modelo base Qwen4-35B-A3B y etiquetas que apuntan a un perfil MoE de texto. Está publicado en Hugging Face en formato safetensors con licencia Apache 2.0 y soporte declarado para polaco (pl) e inglés (en), lo que lo posiciona como una opción de licencia permisiva para experimentación local y despliegue comercial sin restricciones, si bien su ecosistema de cuantizaciones y soporte de servidores de inferencia aún es incipiente.

Es relevante ahora porque combina tres elementos poco frecuentes a la vez: arquitectura MoE de gran tamaño, licencia Apache 2.0 y un proceso de abliteración documentado (capa objetivo y número de proyecciones), lo que permite reproducir el procedimiento y auditar su efecto. Al tratarse de un repositorio recién publicado, con 0 descargas y 0 likes en el momento de la consulta y una model card muy escueta, gran parte de las métricas técnicas no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen4_moe_text`), derivado de `Qwen/Qwen4-35B-A3B` |
| Parametros totales | 55,52B (model card); el recuento de parametros de Hugging Face no esta verificado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors publicados; sin GGUF ni AWQ declarados) |
| Idiomas soportados | pl, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe un modelo de mezcla de expertos enmarcado en la familia Qwen4, con 55,52B parámetros totales y una arquitectura base identificada como `Qwen/Qwen4-35B-A3B`. El proceso de construcción combina tres pasos: ajuste fino supervisado en código con el conjunto `Magicoder-Evol-Instruct-110K`, inyección de la identidad de Lvetter Carbon y una ablación ortogonal de rechazos aplicada sobre 48 proyecciones de salida. La dirección de rechazo óptima se identifica en la capa 32 sobre un total de 40 capas, dato que sugiere una profundidad de 40 capas en el modelo base.

No se proporciona información sobre el número total de tokens de entrenamiento, la composición del corpus, la existencia de fases de RLHF o DPO, ni sobre innovaciones técnicas específicas como decodificación especulativa o mecanismos de atención lineal. Tampoco se detallan los hiperparámetros de la ablación (escala, métrica de selección de la dirección de rechazo ni evaluación de degradación de capacidades).

## Capacidades

- Generación de texto en inglés y polaco según los idiomas declarados.
- Generación de código, reforzada mediante el ajuste fino sobre `Magicoder-Evol-Instruct-110K`.
- Comportamiento "uncensored": ausencia deliberada de rechazos ante peticiones que los modelos alineados suelen declinar, gracias a la ablación de 48 proyecciones de salida.
- Identidad propia del modelo (Lvetter Carbon), integrada durante el ajuste.
- No hay información disponible sobre tool calling, function calling, soporte de agentes, modo de razonamiento ("etiquetas think"), visión, audio ni razonamiento matemático específico.

## Casos de uso

- Generación de código en pipelines propios: el modelo hereda el ajuste sobre `Magicoder-Evol-Instruct-110K`, por lo que es adecuado para autocompletar funciones, generar pruebas unitarias y refactorizar fragmentos en un entorno de desarrollo interno donde no se requiere moderación de salida.
- Investigación sobre ablación de rechazos: al estar documentada la capa objetivo (32 de 40) y el número de proyecciones (48), sirve como referencia reproducible para estudiar el efecto de la abliteración en un MoE de gran tamaño.
- Evaluación de seguridad y red-teaming interno: un modelo sin rechazos es útil como "modelo adversario" controlado para auditar filtros y clasificadores de seguridad de otros sistemas, siempre que el despliegue sea aislado.
- Procesamiento de texto en polaco e inglés: los dos únicos idiomas declarados lo hacen apto para tareas de análisis, resumen y traducción bidireccional entre ambos en entornos con esos pares lingüísticos.
- Soporte a desarrolladores con licencia permisiva: la licencia Apache 2.0 permite integrarlo en productos comerciales sin las restricciones habituales de licencias de modelos "community", lo que facilita su uso en prototipos corporativos.
- Experimentación con arquitecturas MoE: con 55,52B parámetros totales y una estructura Mixture-of-Experts, sirve para comparar el comportamiento de routers y expertos frente a modelos densos en tareas de código, siempre que se disponga de hardware adecuado.
- Ámbito educativo y de demostración offline: su publicación en safetensors permite desplegarlo en infraestructura propia para demostraciones que no dependan de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

La model card advierte explícitamente de que el recuento de parámetros de Hugging Face no está verificado y no deben inferirse tamaños de pesos ni VRAM de él. Con esa advertencia, y partiendo únicamente del tamaño del repositorio (172,2 GB) y de los 55,52B parámetros declarados:

- VRAM estimada para inferencia: no disponible como dato oficial. A nivel orientativo, un MoE de 55,52B en BF16 requeriría del orden de 110-120 GB de memoria para pesos, sin contar KV cache ni activaciones.
- GPU recomendadas: no disponible en la documentación. Por tamaño, encajaría en configuraciones multigpu con H100 80GB o A100 80GB; en GPUs de consumo (RTX 4090, 24 GB) solo sería viable con cuantizaciones muy agresivas y no se han publicado ficheros GGUF ni AWQ.
- Cabe en consumer GPU: no disponible, no hay cuantizaciones publicadas que lo confirmen.
- Opciones de despliegue: solo pesos safetensors en el repositorio; no se enumeran formatos compatibles con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lvetter Carbon 40B Uncensored | 55,52B (MoE) | no disponible | no disponible | Apache 2.0 | Hugging Face, safetensors, 0 descargas |
| Lvetter Carbon (`Lvetter/lvetter-carbon-40b`) | 55,52B (MoE) | no disponible | no disponible | no especificada en la informacion | Hugging Face, safetensors |
| `Qwen/Qwen4-35B-A3B` | 35B totales / 3B activos (según nomenclatura) | no disponible | no disponible | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- La ablación ortogonal de rechazos elimina la moderación aprendida; el modelo puede generar contenido dañino, ilegal o desinformación y no debe exponerse a usuarios finales sin una capa de filtrado externa.
- No hay evaluaciones de degradación de capacidades tras la abliteración: es posible que el rendimiento en razonamiento, matemáticas o seguridad se haya resentido, y no existen benchmarks que lo cuantifiquen.
- Riesgo de alucinación no evaluado: no se han publicado métricas de fidelidad o de tasa de alucinación.
- Cobertura lingüística limitada a polaco e inglés; el resto de idiomas no están soportados explícitamente.
- Recuento de parámetros no verificado por Hugging Face, lo que impide dimensionar el despliegue con fiabilidad.
- Repositorio recién creado (28 de diciembre de 2026) con 0 descargas y 0 likes; no hay evidencia de la comunidad ni cuantizaciones de terceros.
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal sobre el contenido generado por un modelo sin moderación.
- No hay información sobre el modelo base `Qwen/Qwen4-35B-A3B` en la documentación proporcionada, por lo que no se puede verificar su contexto máximo ni su proceso de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lvetter/lvetter-carbon-40b-uncensored
- Modelo base: https://huggingface.co/Lvetter/lvetter-carbon-40b
- Modelo de referencia declarado: `Qwen/Qwen4-35B-A3B` (no se ha proporcionado la URL específica)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
