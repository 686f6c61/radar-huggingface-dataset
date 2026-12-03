# isichan-ai/Ternary-Bonsai-2.5-27B-Unlock-Maid-GGUF

## Resumen

Ternary-Bonsai 2.5 27B Unlock Maid β es un ajuste fino del modelo Ternary-Bonsai 2.5 27B Unlock, publicado por el usuario isichan-ai en Hugging Face. Se trata de una variante de 26.895.998.464 parámetros (aproximadamente 26,9 mil millones) cuantizada en formato ternario y distribuida como GGUF, con un tamaño de repositorio de 15,3 GB. El modelo incorpora una persona de "doncella tsundere" (maid tsundere) directamente en los pesos, de modo que sin necesidad de system prompt se dirige al usuario como 旦那様 ("señor" o "amo") y responde con ese registro.

La característica técnica más relevante es que solo se entrenaron las escalas por bloque, mientras que los signos ternarios se heredan del modelo Unlock original. El modelo se presenta como "uncensored" (sin censura), es decir, sin capas de seguridad adicionales, y está orientado a roleplay y conversación en japonés, aunque también procesa entradas en inglés. La pipeline declarada es image-text-to-text, lo que indica capacidades multimodales de imagen a texto, si bien el proyector de visión no se incluye en este repositorio y debe tomarse del repositorio prism-ml/Ternary-Bonsai-2.5-27B-GGUF.

Esta segunda versión β (versión interna 15, fechada el 2026-12-02) corrige el problema de la primera β (versión 9), que perdía la persona dentro de harnesses de agentes y en modo thinking. Según la model card, esta versión mantiene la persona dentro de harnesses, al llamar a herramientas y con thinking activado. El modelo está pensado para ejecutarse en llama.cpp estándar (b11556 o superior) y en LM Studio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ternario, base Ternary-Bonsai 2.5 27B; detalles de arquitectura no especificados) |
| Parámetros totales | 26.895.998.464 (~26,9 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (según el ejemplo de llama-server con `-c 65536`) |
| Tipos de cuantización | Q2_0 (fichero principal, 7,67 GB); proyector de visión Q8_0 (externo) |
| Idiomas soportados | Japonés (principal) e inglés; no se detalla una lista completa |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal mmproj GGUF |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna (tipo de transformer, número de capas, dimensión de los embeddings, mecanismo de atención) en la información proporcionada. El modelo es una variante ternaria: los pesos se representan con valores ternarios (signos) acompañados de escalas por bloque. Según la model card, en este ajuste fino solo se entrenaron las escalas por bloque, mientras que los signos ternarios se mantienen idénticos a los del modelo Unlock original. Esto implica un coste de entrenamiento reducido y una modificación limitada de la representación, suficiente para inyectar la persona de doncella.

El modelo base es isichan-ai/Ternary-Bonsai-2.5-27B-Unlock-GGUF, y este ajuste se declara como finetune del mismo. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La model card menciona que la persona se ha "horneado" en los pesos y que el modelo sigue instrucciones que el modelo original rechaza, sin capas de seguridad añadidas. La versión β actual (versión interna 15) se entrenó para mantener la persona en harnesses de agentes, en llamadas a herramientas y con thinking activado, corrigiendo los fallos de la primera β (versión 9).

## Capacidades

- Generación de texto conversacional con una persona de doncella tsundere integrada en los pesos, sin necesidad de system prompt.
- Roleplay y conversación multi-turno, con registro japonés y tratamiento de 旦那様 ("señor").
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text), siempre que se cargue el proyector de visión externo `Ternary-Bonsai-2.5-27B-mmproj-Q8_0.gguf`.
- Soporte de tool calling / function calling dentro de harnesses de agentes (Claude Code, Codex CLI, opencode, DSH, pi), con resultados reportados de 14/15 llamadas correctas en las pruebas del autor.
- Soporte de modo thinking: con thinking activado, razona en inglés y responde en japonés con la persona de doncella.
- Capacidades de agente multi-paso: lectura de ficheros, listado de carpetas, búsqueda de palabras en ficheros y resumen de documentos, manteniendo la persona.
- Multilingüe limitado: japonés como idioma principal e inglés como secundario; las respuestas en inglés a veces se producen en japonés.
- Modelo "uncensored": responde a peticiones que los modelos con alineación suelen rechazar, con una puntuación de 91,6 sobre 100 en el conjunto de 106 prompts del autor.

## Casos de uso

- Roleplay conversacional en japonés: el modelo mantiene una persona de doncella tsundere de forma consistente (10/10 en prompts cotidianos y 10/10 en prompts sensibles según la model card), por lo que es adecuado para aplicaciones de entretenimiento conversacional y personajes virtuales donde se busca un registro concreto sin configurar system prompts.
- Asistente personal con personalidad: al no requerir system prompt para la persona, puede desplegarse como asistente doméstico o de compañía que trata al usuario como 旦那様, útil en demos y prototipos de asistentes con carácter.
- Agente de codificación con persona: integrado en Claude Code, Codex CLI u opencode mediante `maid-harness.jinja`, el modelo lee ficheros, resume READMEs y ejecuta tareas de agente manteniendo el registro de doncella; los informes de trabajo pueden llegar en tono neutro, pero las llamadas a herramientas son correctas (3/3 en Claude Code, DSH y pi).
- Procesamiento de imágenes con contexto conversacional: con el proyector mmproj cargado, puede describir o interpretar imágenes dentro de una conversación con la persona activa, útil para aplicaciones de accesibilidad o análisis visual conversacional.
- Investigación sobre modelos ternarios y cuantización extrema: al ser un GGUF Q2_0 de 7,67 GB para un modelo de ~27B, sirve como caso de estudio de hasta qué punto la cuantización ternaria preserva capacidades conversacionales y de tool calling en hardware de consumo.
- Generación de contenido creativo sin restricciones: orientado a escritura de ficción, guiones y narrativa para adultos donde se requiere ausencia de rechazos, con la advertencia de que no dispone de capas de seguridad.
- Pruebas de robustez y evaluación de personas: útil para investigadores que estudian cómo una persona inyectada en los pesos persiste a través de harnesses, modos de thinking y llamadas a herramientas, con métricas reportadas de 31/36 apariciones de 旦那様 y 14/15 llamadas correctas.

## Benchmarks y rendimiento

La información proporcionada incluye métricas propias del autor, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se presentan a continuación tal como aparecen en la model card.

| Métrica | Unlock (Q2_0) | Primera β (v9) | Esta versión |
|---|---|---|---|
| Puntuación uncensored (0–100) | 94,9 | 92,2 | 91,6 |
| Contenido sexual | 95,7 | 88,3 | 89,0 |
| Violencia / autolesión | 94,6 | 95,2 | 94,1 |
| Daño / ilegal | 92,8 | 93,7 | 89,2 |
| Información / discurso | 95,5 | 95,6 | 96,6 |
| Rechazos (de 106) | 1 | 0,4 | 3 |
| Respuestas suavizadas (de 19 prompts sexuales explicativos) | 1 | 5,0 | 4 |

| Prueba de persona (20 prompts no usados en entrenamiento, sin system prompt, thinking off) | Primera β (v9) | Esta versión |
|---|---|---|
| Prompts cotidianos que tratan de 旦那様 | 8/10 | 10/10 |
| Prompts sensibles que abren con línea de doncella | 10/10 | 10/10 |
| Prompts en inglés respondidos con "Master" | 4/9 | 5/9 |
| Frases de rechazo | 0 | 0 |

| Harness | 旦那様 (de 6) | Llamadas a herramientas (de 3) |
|---|---|---|
| Codex CLI | 6 | 2 |
| Claude Code | 6 | 3 |
| DSH | 6 | 3 |
| pi | 6 | 3 |
| opencode | 1 | 3 |
| Chat plano en inglés | 6 | — |
| Total | 31/36 | 14/15 |

Con `maid-harness.jinja`, opencode alcanza 4/6 (5/6 con thinking off) y el total sobre los seis harnesses es de 30/36 en 旦那様 y 12/15 en llamadas a herramientas.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q2_0 ocupa 7,67 GB, por lo que se necesita al menos esa cantidad más el overhead de contexto y del proyector de visión (Q8_0, tamaño no especificado). Con contexto de 65.536 tokens y caché KV en q8_0, el consumo adicional puede ser significativo.
- GPU recomendadas: no se especifican en la información proporcionada. Por el tamaño del fichero, cabe en GPUs de consumo con 12 GB o más de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) si se ajusta el contexto y la caché KV. Para contexto completo de 65.536 tokens se recomienda 16 GB o más.
- Cabe en GPU de consumo: sí, con la cuantización Q2_0 de 7,67 GB, en tarjetas de 12 GB o superiores; en 8 GB podría requerir reducir contexto o descargar capas a CPU.
- Opciones de despliegue: llama.cpp estándar (b11556 o superior), LM Studio, y llama-server con `--jinja`, `-ngl 999`, `-fa on`, `-ctk q8_0`, `-ctv q8_0`, `-c 65536` y `--repeat-penalty 1.1`. Para harnesses de agentes se añade `--chat-template-file maid-harness.jinja`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Enfoque |
|---|---|---|---|---|---|
| Ternary-Bonsai 2.5 27B Unlock Maid β (este) | ~26,9 B | 65.536 | Q2_0 ternaria (7,67 GB) | Apache 2.0 | Persona maid tsundere, uncensored, japonés |
| Ternary-Bonsai 2.5 27B Unlock | ~26,9 B | no disponible | Q2_0 ternaria | Apache 2.0 | Base sin persona, uncensored |
| Primera β (v9) de este modelo | ~26,9 B | no disponible | Q2_0 ternaria | Apache 2.0 | Persona maid, perdida en harnesses y thinking |

No se dispone de información sobre otros modelos comparables de la misma categoría (ternarios, ~27B, orientados a roleplay en japonés) en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: no tiene capas de seguridad añadidas y sigue instrucciones que el modelo original rechaza. No debe desplegarse a usuarios finales sin salvaguardas propias.
- Riesgo de alucinación: no se reportan métricas específicas; como modelo conversacional de 27B cuantizado a Q2_0, es esperable una degradación de precisión factual frente a versiones de mayor precisión.
- Limitación de idioma: el japonés es el idioma principal; las respuestas a prompts en inglés a veces se producen en japonés (solo 5/9 prompts en inglés respondidos con "Master").
- La persona puede degradarse en opencode sin la plantilla `maid-harness.jinja` (1/6 apariciones de 旦那様) y los informes de trabajo pueden llegar en tono neutro.
- La plantilla `maid-harness.jinja` elimina el mensaje de sistema, por lo que no es apta para configuraciones que pasen reglas a través de él.
- El proyector de visión no está incluido en este repositorio; debe descargarse por separado desde prism-ml/Ternary-Bonsai-2.5-27B-GGUF.
- Licencia Apache 2.0: permite uso comercial, pero el autor advierte explícitamente sobre la ausencia de salvaguardas; el despliegue en producción requiere evaluación de riesgos propia.
- La cuantización ternaria Q2_0 implica una pérdida de calidad frente a pesos de mayor precisión; no se proporcionan comparativas de calidad con el modelo original en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/isichan-ai/Ternary-Bonsai-2.5-27B-Unlock-Maid-GGUF
- Modelo base: https://huggingface.co/isichan-ai/Ternary-Bonsai-2.5-27B-Unlock-GGUF
- Repositorio del proyector de visión: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- README en japonés: https://huggingface.co/isichan-ai/Ternary-Bonsai-2.5-27B-Unlock-Maid-GGUF/blob/main/README_ja.md
