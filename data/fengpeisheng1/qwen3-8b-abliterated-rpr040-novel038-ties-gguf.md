# fengpeisheng1/Qwen3-8B-Abliterated-RpR040-Novel038-TIES-GGUF

## Resumen

Qwen3-8B-Abliterated-RpR040-Novel038-TIES-GGUF es una fusión de modelos (model merge) publicada por el usuario fengpeisheng1 sobre la base de Qwen3-8B, el modelo denso de 8.190 millones de parámetros de Alibaba. La receta combina tres linajes mediante el método TIES: un checkpoint "abliterated" (con los mecanismos de rechazo suprimidos) de huihui-ai, un ajuste fino orientado a roleplay e inferencia de ArliAI (RpR v4) y un SFT especializado en narrativa de novela web china de mikuhhn1239. El resultado se distribuye únicamente en formato GGUF, con cuantizaciones Q4_K_M y Q5_K_M.

El objetivo del autor es producir un modelo conversacional sin censura que rinda bien en dos frentes simultáneos: diálogo de rol multi-turno con razonamiento (aprovechando el modo thinking heredado de Qwen3) y generación de ficción serial larga en chino. La ponderación de los vectores de tarea (0,40 para RpR y 0,38 para novela, con densidades de 0,7 y 0,65 respectivamente) busca un equilibrio entre ambos estilos sin que uno domine al otro.

Es relevante para desarrolladores e investigadores que necesitan un modelo de 8B desplegable en hardware de consumo, con licencia Apache 2.0, plantilla ChatML estándar y compatibilidad con llama.cpp y SillyTavern. No obstante, conviene señalar que el repositorio no registra descargas ni valoraciones, y que no se han publicado evaluaciones cuantitativas de la fusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen3) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B; el autor no la declara) |
| Tipos de cuantizacion | Q4_K_M y Q5_K_M (GGUF) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors solo como dato de conteo de parametros en el repo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B: un transformer decoder-only denso con atención por grupos (GQA) y mecanismos de atención estándar de la familia Qwen3. Sobre ese esqueleto no se ha entrenado desde cero, sino que se ha aplicado una fusión de pesos mediante TIES (Trim, Elect Sign, Disjoint Merge) con `post_scale=1.0` y precisión `bfloat16`. TIES recorta los parámetros de menor magnitud de cada vector de tarea, resuelve los conflictos de signo por mayoría y combina los elementos disjuntos, lo que reduce la interferencia entre adaptaciones con objetivos distintos.

Los tres componentes son: (1) `huihui-ai/Huihui-Qwen3-8B-abliterated-v2`, checkpoint con la dirección de rechazo ablacionada, que actúa como base; (2) `ArliAI/DS-R1-Qwen3-8B-ArliAI-RpR-v4-Small`, ajuste fino para roleplay y razonamiento, ponderado a 0,40 con densidad 0,7; y (3) `mikuhhn1239/qwen3-8b-novel-base-sft`, SFT sobre corpus de novela web china, ponderado a 0,38 con densidad 0,65. No se documentan en la información disponible el volumen de tokens de entrenamiento de cada componente, la composición exacta de los datasets ni si hubo etapas de RLHF o DPO posteriores a la fusión. La innovación técnica se limita a la propia receta de merge y a la conservación del modo thinking de Qwen3, activable mediante etiquetas think o desactivable con `/no_think`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML (`<|im_start|>...<|im_end|>`).
- Roleplay e interpretación de personajes, con énfasis en coherencia de personalidad y diálogo sostenido.
- Razonamiento explícito en modo thinking, útil para tramas complejas, worldbuilding y juegos de deducción.
- Generación de narrativa larga en chino, orientada a ficción serial y novela web.
- Modo sin censura: la ablación del checkpoint base suprime los rechazos típicos de los modelos alineados.
- Capacidades bilingües chino-inglés declaradas por el autor.
- No se documenta soporte de tool calling, function calling ni comportamiento agéntico multi-paso en la información disponible.
- No se documenta soporte de visión, audio ni otras modalidades.

## Casos de uso

- Roleplay conversacional autoalojado: con Q4_K_M (4,68 GB) el modelo cabe en GPUs de consumo y permite sesiones largas en SillyTavern con llama.cpp, manteniendo personajes consistentes gracias al ajuste RpR fusionado.
- Generación de ficción serial en chino: el vector de novela (peso 0,38) está pensado para producir capítulos de web novel con continuidad narrativa y estilo propio del género.
- Asistencia a escritores de narrativa: generación de borradores, variantes de escena y diálogos con el sampler recomendado (temperatura 0,75-0,85, top-p 0,90) para equilibrar creatividad y coherencia.
- Prototipado de chatbots de personaje sin restricciones de contenido: útil en investigación sobre alineación, donde se necesita un modelo con la capa de rechazo ablacionada como línea base.
- Simulación de diálogos para guionización y preproducción audiovisual: el modo thinking permite razonar sobre motivaciones de personaje antes de emitir la respuesta.
- Experimentación con técnicas de merge: el repositorio documenta la receta TIES completa (pesos, densidades, post_scale), lo que lo convierte en un caso de estudio reproducible para investigar interferencia entre vectores de tarea.
- Despliegue en entornos con recursos limitados: la versión Q5_K_M (5,45 GB) ofrece mayor fidelidad de pesos manteniendo viabilidad en GPUs de 8-12 GB de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones de MMLU, HumanEval, GSM8K ni métricas de roleplay o perplejidad sobre los componentes fusionados.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5-6 GB para Q4_K_M (4,68 GB de pesos más overhead de contexto) y 6-7 GB para Q5_K_M (5,45 GB de pesos más overhead).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para uso local; A100 o H100 no son necesarias para un modelo de este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM usando Q4_K_M; Q5_K_M requiere preferiblemente 8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; SillyTavern como frontend conversacional según el autor. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requerirían convertir a otro formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-8B-Abliterated-RpR040-Novel038-TIES (este) | 8,19B | no disponible | Apache 2.0 | GGUF | Fusión TIES de tres checkpoints, sin benchmarks publicados |
| huihui-ai/Huihui-Qwen3-8B-abliterated-v2 | 8,19B | no disponible | Apache 2.0 | safetensors, GGUF | Base ablacionada sin ajuste de roleplay ni novela |
| ArliAI/DS-R1-Qwen3-8B-ArliAI-RpR-v4-Small | 8,19B | no disponible | no disponible | safetensors | Especializado en roleplay, sin componente de novela china |
| Qwen3-8B (original) | 8,19B | 32.768 tokens (ampliable, según Qwen) | Apache 2.0 | safetensors, GGUF | Modelo alineado con rechazos; referencia de rendimiento general |

## Limitaciones y advertencias

- La ablación de rechazos elimina barreras de seguridad: el modelo puede generar contenido sensible, ofensivo o inapropiado sin filtro, lo que exige controles externos en cualquier despliegue público.
- Riesgo de alucinación inherente a un modelo de 8B sin evaluaciones publicadas; no hay datos que cuantifiquen su fiabilidad factual.
- Idiomas limitados a chino e inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- La fusión TIES puede degradar capacidades generales (matemáticas, código, seguimiento de instrucciones) al combinar vectores de tarea especializados; no hay benchmarks que lo confirmen o descarten.
- El repositorio no registra descargas ni valoraciones, y la fecha de creación es posterior a la de esta ficha; la trazabilidad y el mantenimiento del modelo no están garantizados.
- Aunque la licencia es Apache 2.0, conviene verificar las licencias de los tres componentes fusionados antes de uso comercial, ya que el autor no las detalla individualmente.
- El contexto máximo no está declarado en la model card; asumir el de Qwen3-8B sin confirmación puede provocar fallos en prompts largos.
- El sampler recomendado (repetición 1,05-1,08, min-p 0,05) está pensado para roleplay; otros usos pueden requerir ajustes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fengpeisheng1/Qwen3-8B-Abliterated-RpR040-Novel038-TIES-GGUF
- Modelo base ablacionado: https://huggingface.co/huihui-ai/Huihui-Qwen3-8B-abliterated-v2
- Componente roleplay: https://huggingface.co/ArliAI/DS-R1-Qwen3-8B-ArliAI-RpR-v4-Small
- Componente novela china: https://huggingface.co/mikuhhn1239/qwen3-8b-novel-base-sft
