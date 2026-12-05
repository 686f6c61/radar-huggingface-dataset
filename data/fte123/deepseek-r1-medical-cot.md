# fte123/DeepSeek-R1-Medical-COT

## Resumen

DeepSeek-R1-Medical-COT es un ajuste fino (fine-tuning) del modelo destilado DeepSeek-R1-Distill-Llama-8B, publicado por el usuario fte123 en Hugging Face. El modelo parte de la version cuantizada a 4 bits en formato bnb-4bit del destilado de DeepSeek-R1 sobre la arquitectura Llama de 8 mil millones de parametros, y ha sido entrenado adicionalmente con la libreria Unsloth para tareas de razonamiento medico con cadena de pensamiento (chain of thought, COT).

El modelo hereda la arquitectura transformer decoder-only de Llama 3.1 de 8B, sobre la que DeepSeek aplico destilacion de su modelo R1 para transferir capacidades de razonamiento. El ajuste fino posterior de fte123 busca especializar el modelo en el dominio medico, manteniendo el formato de razonamiento con etiquetas think caracteristico de la familia R1.

La relevancia de este modelo es limitada: se trata de un experimento de la comunidad con cero descargas y cero likes en el momento de la consulta, sin model card detallada, sin datos de entrenamiento publicados y sin benchmarks. Resulta util como ejemplo de pipeline de fine-tuning con Unsloth sobre un destilado de R1, pero no debe considerarse un modelo listo para produccion sin una evaluacion exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B, destilado de DeepSeek-R1) |
| Parametros totales | 8 mil millones (aproximado, heredado del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Llama 3.1 soporta 131072 tokens, pero no se confirma en este ajuste) |
| Tipos de cuantizacion | el modelo base se distribuye en bnb-4bit; el repo contiene safetensors |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del destilado DeepSeek-R1-Distill-Llama-8B, que a su vez combina la arquitectura Llama 3.1 de 8B con la destilacion de capacidades de razonamiento del DeepSeek-R1 original. La arquitectura es un transformer decoder-only con atencion por cabezas agrupadas (GQA) y RoPE, caracteristica de la familia Llama 3. La version de partida esta cuantizada a 4 bits con bitsandbytes (bnb-4bit) y empaquetada por Unsloth para acelerar el entrenamiento.

El ajuste fino se realizo con Unsloth, segun indica la model card, con un entrenamiento "2x mas rapido" respecto a un fine-tuning convencional. No se especifica el numero de tokens de entrenamiento, la composicion del dataset medico, ni si se aplico RLHF, DPO o simplemente supervised fine-tuning. Tampoco se detalla si se preservo el formato de razonamiento con etiquetas think del modelo base. La ausencia de esta informacion impide evaluar la calidad y el alcance real del ajuste.

## Capacidades

- Generacion de texto en ingles con soporte de razonamiento paso a paso (heredado del destilado de DeepSeek-R1), presumiblemente con etiquetas think, aunque no se confirma en la model card.
- Especializacion declarada en dominio medico y cadena de pensamiento (COT), si bien no se documenta el dataset ni la evaluacion.
- Razonamiento matematico y de codigo basico heredado del modelo base, sin garantias tras el ajuste fino.
- Capacidades multilingues limitadas: la model card solo declara ingles.
- Soporte de tool calling y function calling: no disponible de forma explicita.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Vision y audio: no soportados.

## Casos de uso

- Prototipado de asistentes de razonamiento medico en ingles: el modelo puede generar cadenas de pensamiento sobre casos clinicos sinteticos, util para explorar formatos de respuesta en investigación, siempre con revision humana.
- Experimentacion academica con destilados de R1: sirve como punto de partida para estudiar como afecta el fine-tuning con Unsloth a las capacidades de razonamiento de un destilado de 8B.
- Generacion de explicaciones paso a paso en educacion medica: el modelo puede producir razonamientos estructurados sobre fisiopatologia o farmacologia basica, utiles como material de estudio no validado.
- Base para pipelines de anotacion asistida: en tareas de etiquetado de textos medicos en ingles, el modelo puede proponer razonamientos que un revisor humano valida despues.
- Evaluacion de tecnicas de cuantizacion: al partir de una version bnb-4bit, permite comparar el impacto de la cuantizacion en el razonamiento frente al modelo base sin cuantizar.
- Demostracion de fine-tuning eficiente: como ejemplo reproducible de entrenamiento con Unsloth sobre hardware consumer, util en talleres y tutoriales.
- Investigacion sobre sesgos en modelos medicos: permite analizar como un ajuste fino pequeno y no documentado puede alterar el comportamiento del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB en cuantizacion 4 bits (el repo pesa 0.2 GB, lo que sugiere pesos parciales o un ajuste LoRA fusionado de forma incompleta; conviene verificar antes de desplegar), y en torno a 16 GB en FP16 para los 8B parametros completos.
- GPU recomendadas: RTX 3060 12 GB o superior para 4 bits; RTX 4090, A100 o H100 para FP16 y mayor throughput.
- Cabe en GPU consumer: si, en tarjetas con al menos 8-12 GB de VRAM usando cuantizacion 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (tag declarado), llama.cpp/Ollama previa conversion a GGUF, y vLLM con soporte de Llama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| fte123/DeepSeek-R1-Medical-COT | 8B | no disponible | apache-2.0 | Hugging Face, 0 descargas |
| DeepSeek-R1-Distill-Llama-8B | 8B | 131072 (segun modelo base) | MIT (modelo original) | Hugging Face, ampliamente usado |
| Llama 3.1 8B Instruct | 8B | 131072 | Llama 3.1 Community License | Hugging Face, muy extendido |
| Qwen2.5-7B-Instruct | 7B | 131072 | Apache 2.0 | Hugging Face, muy extendido |

El modelo de fte123 no aporta benchmarks que permitan comparar rendimiento real frente a estas alternativas; su principal diferencia es la especializacion medica declarada y el uso de Unsloth en el entrenamiento.

## Limitaciones y advertencias

- Modelo practicamente sin validacion: cero descargas y cero likes, sin benchmarks ni evaluacion publicada.
- Riesgo elevado de alucinacion en dominio medico: no hay evidencia de que el ajuste fino reduzca errores factuales; no debe usarse para diagnostico ni consejo clinico.
- Dataset de entrenamiento no documentado: se desconoce la composicion, el tamano y la calidad de los datos medicos usados.
- Solo ingles declarado: no se garantiza un rendimiento correcto en castellano ni en otros idiomas.
- Longitud de contexto no confirmada para este ajuste, aunque el modelo base soporta 131072 tokens.
- El repo pesa solo 0.2 GB, lo que es anomalo para un modelo de 8B; puede tratarse de un adaptador LoRA o de una subida incompleta. Verificar antes de usar en produccion.
- Licencia apache-2.0 declarada por el autor, pero conviene revisar las condiciones del modelo base (Llama 3.1) y del destilado original de DeepSeek antes de un uso comercial.
- Sesgos conocidos: no documentados; se heredan los del modelo base y los del dataset medico no especificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fte123/DeepSeek-R1-Medical-COT
- Modelo base: https://huggingface.co/unsloth/DeepSeek-R1-Distill-Llama-8B-unsloth-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Modelo original DeepSeek-R1-Distill-Llama-8B: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B
- Paper de DeepSeek-R1: https://arxiv.org/abs/2501.12948
