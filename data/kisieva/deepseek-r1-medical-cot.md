# Kisieva/DeepSeek-R1-Medical-COT

## Resumen
Kisieva/DeepSeek-R1-Medical-COT es un ajuste fino (fine-tuning) publicado por el usuario Kisieva sobre el modelo destilado DeepSeek-R1-Distill-Llama-8B, en su variante cuantizada en 4 bits preparada por Unsloth. Se trata, por tanto, de un modelo derivado de la familia Llama 3.1 de 8.000 millones de parametros, adaptado para tareas de razonamiento encadenado (chain-of-thought) en el ambito medico, segun indica el propio nombre del repositorio.

El modelo hereda la arquitectura transformer decoder-only de Llama y el entrenamiento de destilacion de razonamiento de DeepSeek-R1, aplicado mediante tecnicas de ajuste eficiente de Unsloth. El repositorio tiene un uso practico limitado como referencia publica: no incluye informacion sobre el dataset de entrenamiento, hiperparametros, evaluaciones ni guia de uso, y registra cero descargas y cero "likes" en el momento de la consulta.

Su relevancia es acotada: sirve como ejemplo de adaptacion low-cost de un modelo de razonamiento a un dominio especializado (medicina) con licencia Apache 2.0, pero no dispone de documentacion suficiente para considerarlo un modelo listo para produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama), destilado de DeepSeek-R1 |
| Parametros totales | 8.000 millones (modelo base Llama 8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 8B soporta 131.072 tokens) |
| Tipos de cuantizacion | Base en 4 bits (bnb-4bit); no se detallan otras cuantizaciones del ajuste |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo parte de `unsloth/DeepSeek-R1-Distill-Llama-8B-unsloth-bnb-4bit`, que es una version cuantizada en 4 bits del destilado de DeepSeek-R1 sobre Llama 3.1 8B. DeepSeek-R1-Distill-Llama-8B se entrena destilando las trayectorias de razonamiento de DeepSeek-R1 en el modelo base Llama, de modo que el modelo aprende a generar cadenas de pensamiento antes de la respuesta final, usando etiquetas think.

El ajuste fino se realizo con Unsloth, una libreria de entrenamiento optimizada que reduce el uso de memoria y acelera el entrenamiento (el autor indica "2x faster" en la model card). No se especifican el dataset medico utilizado, el numero de tokens de entrenamiento, la composicion de los datos, la duracion del ajuste ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta si el ajuste se realizo sobre los pesos en 4 bits o si se fusionaron adaptadores (LoRA/QLoRA) en un checkpoint final.

## Capacidades
- Generacion de texto en ingles con razonamiento encadenado (chain-of-thought) mediante etiquetas think, heredado del destilado de DeepSeek-R1.
- Razonamiento orientado a dominio medico, segun la intencion declarada en el nombre del repositorio, aunque sin evaluacion publicada que lo respalde.
- Capacidad potencial de responder preguntas clinicas, explicar conceptos medicos o estructurar razonamientos diagnosticos, sujeta a validacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial, por la naturaleza de cadena de pensamiento del modelo base; no documentado en el ajuste.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso
- Prototipado de asistentes de preguntas medicas en ingles: el modelo puede generar respuestas con razonamiento explicito (etiquetas think) para preguntas de fisiologia o farmacologia, util en entornos de investigacion o educacion, siempre con revision por profesionales.
- Generacion de resumenes de articulos clinicos en ingles: aprovechando la ventana de contexto del modelo base Llama 3.1, puede condensar textos largos, aunque requiere validacion factual por el riesgo de alucinacion.
- Apoyo a la educacion medica: generacion de explicaciones paso a paso de casos clinicos para estudiantes, con la ventaja de exponer el razonamiento intermedio.
- Filtrado y clasificacion de consultas medicas en pipelines de NLP: el modelo puede etiquetar o reescribir consultas en ingles dentro de un sistema de triaje informativo, no diagnostico.
- Base para nuevos ajustes de dominio: al ser Apache 2.0 y estar cuantizado en 4 bits, sirve como punto de partida para fine-tuning adicional en subespecialidades con Unsloth o TRL.
- Experimentacion academica sobre destilacion de razonamiento: permite comparar el efecto de un ajuste medico sobre un destilado de DeepSeek-R1 frente al modelo base sin ajustar.
- Integracion en demos con text-generation-inference: el repositorio incluye la etiqueta endpoints_compatible, lo que facilita desplegarlo en entornos TGI para pruebas internas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: al estar en 4 bits y tener 8.000 millones de parametros, se estima en torno a 5-6 GB de VRAM para los pesos, mas overhead de contexto (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para cuantizacion 4 bits; RTX 3060 Ti, RTX 4070, RTX 4090 para uso local; A100 o H100 para despliegue en servidor con mayor throughput.
- Cabe en GPU de consumo: si, en GPUs consumer con 8 GB o mas de VRAM en 4 bits; en precision completa (fp16) requeriria aproximadamente 16 GB.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM (previa conversion a formato compatible), llama.cpp u Ollama si se convierte a GGUF; Unsloth para reentrenamiento.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kisieva/DeepSeek-R1-Medical-COT | 8B | no disponible (base: 131.072) | Razonamiento medico (fine-tuning) | Apache 2.0 | Hugging Face, sin descargas |
| unsloth/DeepSeek-R1-Distill-Llama-8B-unsloth-bnb-4bit | 8B | 131.072 (base) | Razonamiento general, 4 bits | Apache 2.0 | Hugging Face, ampliamente usado |
| deepseek-ai/DeepSeek-R1-Distill-Llama-8B | 8B | 131.072 | Razonamiento general destilado | MIT | Hugging Face, oficial |
| Llama 3.1 8B Instruct | 8B | 131.072 | Instrucciones generales | Llama 3.1 Community License | Hugging Face, oficial |

La comparativa muestra que el ajuste de Kisieva no aporta datos publicos de rendimiento frente al destilado oficial, y que su principal diferencia es la especializacion declarada en medicina, sin evidencia cuantitativa que la respalde.

## Limitaciones y advertencias
- Ausencia total de documentacion sobre el dataset de entrenamiento: no se puede evaluar la calidad, sesgo ni procedencia de los datos medicos usados.
- Riesgo elevado de alucinacion en contenido clinico: un modelo de 8B ajustado sin evaluacion publicada no debe usarse para decisiones diagnosticas o terapeuticas.
- Sesgos conocidos: no documentados; hereda los sesgos del modelo base Llama 3.1 y de los datos de destilacion de DeepSeek-R1.
- Limitacion idiomatica: solo ingles; no hay soporte declarado de castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Llama 3.1 tiene su propia licencia comunitaria que puede imponer condiciones adicionales segun el uso.
- Caveat de produccion: el checkpoint parte de una version cuantizada en 4 bits (bnb-4bit); la calidad del ajuste sobre pesos cuantizados puede degradarse frente a un fine-tuning en precision completa.
- Cero descargas y cero "likes": no hay evidencia de validacion por la comunidad ni de casos de uso reales.
- No se documenta el pipeline de inferencia ni el chat template esperado, lo que complica su integracion directa.

## Enlaces
- Hugging Face: https://huggingface.co/Kisieva/DeepSeek-R1-Medical-COT
- Modelo base en Hugging Face: https://huggingface.co/unsloth/DeepSeek-R1-Distill-Llama-8B-unsloth-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- DeepSeek-R1-Distill-Llama-8B oficial (referencia del linaje): https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B
