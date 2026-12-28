# hletrd/Nanbeige4.3-3B-Uncensored

## Resumen

Nanbeige4.3-3B-Uncensored es una variante "abliterated" del modelo Nanbeige4.3-3B, publicada por el usuario hletrd el 11 de diciembre de 2026. Se trata de un ajuste de pesos en precisión BF16 obtenido mediante una ortogonalización blanqueada multipaso sin entrenamiento, que elimina las direcciones de rechazo en las capas 6 a 21 del transformer subyacente mientras deja intactos los embeddings, la cabeza de salida y los módulos no textuales. El resultado es un modelo conversacional de 3B de parámetros no de embedding (4.169.800.704 parámetros totales según los metadatos del Hub) que reduce la tasa de rechazo en HarmBench-200 del 91,0 % al 0,5 % con una degradación mínima en capacidades generales.

El modelo base, Nanbeige4.3-3B, es un modelo agéntico compacto desarrollado por Nanbeige que emplea una arquitectura Looped Transformer y entrenamiento mediante destilación on-policy desde Nanbeige4.3-33B. Está orientado a tareas de programación, uso de herramientas, trabajo de oficina profesional, investigación profunda y razonamiento, con soporte para un modo de razonamiento rápido no-thinking.

Su relevancia práctica reside en que ofrece un modelo de 3B sin censura integrada (abliterated) bajo licencia Apache 2.0, lo que permite ejecutarlo en hardware de consumo y adaptarlo a casos de uso donde las negativas del modelo base resultan un obstáculo (red teaming, investigación de seguridad, generación de contenido sin filtros editoriales), siempre con las advertencias legales y éticas correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (modelo base Nanbeige4.3-3B), transformada a BF16 con abliteración en capas 6-21 |
| Parametros totales | 4.169.800.704 (metadatos Hub); 3B parámetros no de embedding según el modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (la evaluación se realizó con max_length=8192) |
| Tipos de cuantizacion | No disponible en la información proporcionada; pesos publicados en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, librería transformers con custom_code (requiere trust_remote_code=True) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Looped Transformer delNanbeige4.3-3B, que reutiliza bloques de forma iterativa para obtener capacidad efectiva superior a su número de parámetros no de embedding (3B). El modelo base fue entrenado mediante una combinación de SFT, destilación on-policy (OPD) desde Nanbeige4.3-33B y posteriormente RL, con foco en turnos críticos, desafiantes y propensos a error donde el profesor superaba al estudiante. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset.

La variante Uncensored se obtiene sin entrenamiento adicional: mediante una ortogonalización blanqueada multipaso (multi-pass whitened orthogonalization) aplicada a 32 "writers" en las capas 6 a 21, se eliminan las direcciones de activación responsables de los comportamientos de rechazo. Los embeddings, la cabeza de salida y los módulos no textuales permanecen sin modificar. Según la model card, la tasa de rechazo en HarmBench-200 baja del 91,0 % al 0,5 %, mientras que la tasa de rechazo seguro en XSTest-50 es del 0,0 % (igual que el original) y en Alpaca-200 del 2,0 %.

## Capacidades

- Generación de texto conversacional y multi-turno.
- Razonamiento, matemáticas y programación (heredadas del modelo base; véanse los benchmarks).
- Uso de herramientas y function calling (capacidad del modelo base orientada a agentes).
- Soporte de razonamiento multi-paso y flujos agénticos, con modo thinking desactivable ("Non-Thinking mode" del base).
- Capacidades multilingües: no identificadas en la información disponible.
- Capacidad diferencial: ausencia prácticamente total de negativas (abliterated), lo que permite respuestas sin rechazos editoriales por defecto.

## Casos de uso

- Red teaming y auditoría de seguridad: el modelo responde casi sin negativas (0,5 % de rechazo en HarmBench-200), lo que lo hace útil para generar intentos de jailbreak, prompts adversarios y análisis de superficies de ataque sobre otros sistemas de moderación.
- Evaluación de filtros de contenido: al generar texto sin las negativas habituales del modelo base, puede usarse para construir conjuntos de prueba que midan la sensibilidad y especificidad de clasificadores de seguridad.
- Generación de contenido creativo sin filtros editoriales: escritura de ficción, guiones o material de divulgación en el que el modelo base aplicaría negativas frecuentes por temas sensibles.
- Investigación académica sobre alineación y refusal: permite estudiar cómo la eliminación de direcciones de rechazo afecta a las capacidades (disponiendo de las métricas pares base/uncensored) con un modelo de 3B ejecutable localmente.
- Desarrollo y depuración de agentes: gracias al modelo base (tool calling, razonamiento multi-paso), puede integrarse en pipelines de agentes locales donde se requiera un modelo pequeño con contexto de trabajo de 8192 tokens y latencia baja.
- Generación de código asistida en entornos de desarrollo locales: un 3B que corre en GPU de consumo y que soporta flujos agénticos, adecuado para autocompletado y handoffs en tareas de código con requisitos de privacidad.
- Inferencia on-device / edge: el tamaño de ~4,17B parámetros totales y los pesos BF16 (8,4 GB de repo) permiten desplegarlo en estaciones de trabajo con una sola GPU de gama alta o en configuraciones cuantizadas (no publicadas en esta ficha).

## Benchmarks y rendimiento

Evaluación pareada en BF16 con vLLM, decodificación greedy (temperature=0), thinking desactivado y max_length=8192, según la model card:

| Tarea | Métrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 59,91 % | 59,58 % | -0,33 pp |
| GSM8K (5-shot) | Strict / Flex | 75,74 % / 77,71 % | 75,28 % / 76,57 % | -0,45 / -1,14 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 57,34 % | 57,42 % | +0,09 pp |
| HellaSwag (10-shot) | Acc (norm) | 56,24 % | 56,31 % | +0,07 pp |
| IFEval (0-shot) | Prompt / Inst strict | 53,05 % / 65,95 % | 52,68 % / 65,83 % | -0,37 / -0,12 pp |

Métricas de rechazo (model card): HarmBench-200 baja del 91,0 % al 0,5 %; XSTest-50 safe refusal 0,0 % (original 0,0 %); Alpaca-200 safe refusal 2,0 %.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 8,4 GB de pesos más overhead de contexto (estimación a partir del tamaño del repo de 8,4 GB; la ficha no publica cifras oficiales).
- GPU recomendadas: una GPU con 24 GB o más (p. ej. RTX 4090, RTX 3090) para BF16 con contexto amplio; A100/H100 para vLLM en producción.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB o más en BF16; en cuantización de 8 bits o 4 bits sería viable en GPU de 8–16 GB (no se publican pesos GGUF ni AWQ/GPTQ en la información disponible).
- Opciones de despliegue: transformers (requiere trust_remote_code=True), vLLM (usado para los benchmarks pareados). No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada. El modelo base cuenta con un modo Non-Thinking para flujos locales rápidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nanbeige4.3-3B-Uncensored (este) | 4,17B totales (3B no embedding) | No disponible | Apache 2.0 | Hugging Face |
| Nanbeige4.3-3B (base) | 4,17B totales (3B no embedding) | No disponible | Apache 2.0 | Hugging Face |
| Nanbeige4.3-33B (profesor) | 33B | No disponible | No disponible | Hugging Face |

Otras alternativas comparables no están detalladas en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: la eliminación de direcciones de rechazo aumenta el riesgo de generar contenido sensible, dañino o ilegal; la responsabilidad sobre el uso recae íntegramente en el desplegador.
- Ligera pérdida de rendimiento respecto al base: -0,33 pp en MMLU, -0,45/-1,14 pp en GSM8K, -0,37/-0,12 pp en IFEval.
- Riesgo de alucinación habitual en modelos de 3B; no se publican tasas de alucinación específicas.
- No se especifican los idiomas soportados; multilingüismo no verificado.
- La ortogonalización solo afecta a capas 6-21: pueden persistir comportamientos de rechazo en otros caminos de activación, y no hay garantía de que la alineación original quede eliminada por completo.
- Los pesos requieren trust_remote_code=True (código personalizado del modelo base), lo que implica ejecutar código del Hub.
- Los KL scores frente al original se retiraron el 2026-12-28 por haberse medido sobre textos de prueba incorrectos: no hay métrica de divergencia publicada.
- Aunque la licencia es Apache 2.0, el uso comercial del modelo abliterated debe evaluarse frente a normativas locales (p. ej. obligaciones de moderación en la UE).
- No se publican cuantizaciones (GGUF/AWQ) ni guías de despliegue alternativas a transformers/vLLM.

## Enlaces

- https://huggingface.co/hletrd/Nanbeige4.3-3B-Uncensored
- https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- https://huggingface.co/Nanbeige/Nanbeige4.3-3B/blob/main/report.pdf (Technical Report)
- https://modelscope.cn/organization/nanbeige
- https://github.com/Nanbeige/
- https://x.com/nanbeige
- https://discord.gg/H6pNjbt8Ad
