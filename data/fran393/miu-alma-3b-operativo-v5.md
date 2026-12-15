# Fran393/miu-alma-3b-operativo-v5

## Resumen

MIU ALMA 3B operativo v5 es un adaptador LoRA (QLoRA de 4 bits, rango 16) entrenado sobre el modelo base Qwen2.5-3B-Instruct, desarrollado por el usuario Fran393. Forma parte del ecosistema "MIU" y está especializado en tareas "operativas" dentro de ese ecosistema, con foco en el idioma español. El adaptador se entrenó mediante SFT (supervised fine-tuning) con TRL sobre una mezcla estratificada de 1.691 filas del dataset Fran393/miu-alma-operativo-v5, que combina datos operativos v3 densos con "replay sináptico", sin solape doble y sin contaminación del set fijo de 20 preguntas de evaluación.

El modelo es relevante como ejemplo de fine-tuning ligero y reproducible sobre un modelo base pequeño (3B parámetros), con un enfoque experimental de gestión de olvido catastrófico (replay de datos, gate EWC). La versión v5 corrige la dilución observada en v4, donde el replay solo redujo la puntuación a 7,0/20 frente a los 11,5/20 de v3. El adaptador no está fusionado al modelo base y su evaluación contra el set fijo de 20 y el gate EWC estaban pendientes en el momento de publicación; el experto operativo en producción seguía siendo v3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA 4-bit, rango 16) sobre Qwen2.5-3B-Instruct (transformer decoder-only) |
| Parametros totales | 3B (modelo base); adaptador LoRA de rango 16 (tamaño del repo: 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-3B-Instruct: 32.768 tokens segun especificaciones publicas de Qwen, no confirmado en la model card) |
| Tipos de cuantizacion | QLoRA 4-bit durante el entrenamiento; cuantizaciones del modelo base no especificadas |
| Idiomas soportados | es (espanol) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parámetros. El fine-tuning se realizó con QLoRA en 4 bits y rango 16, usando la librería PEFT y TRL para SFT. El dataset de entrenamiento (Fran393/miu-alma-operativo-v5) contiene 1.691 filas organizadas como mezcla estratificada: datos operativos de la versión v3 más una componente de replay sináptico, sin solape doble y sin contaminar el set fijo de 20 preguntas usado para evaluación.

La innovación metodológica destacable es la gestión del olvido catastrófico mediante replay y un gate EWC (Elastic Weight Consolidation) con política `no_merge`. La model card documenta que en v4 el replay solo provocó dilución (7,0/20 frente a 11,5/20 de v3), y que v5 busca corregir ese efecto. El adaptador no se ha fusionado al modelo base; la evaluación contra el set fijo de 20 y el gate EWC quedaban pendientes antes de integrarlo en el router del ecosistema MIU.

## Capacidades

- Generación de texto en español orientada a tareas "operativas" del ecosistema MIU.
- Fine-tuning supervisado (SFT) sobre instrucciones, heredando el formato instructivo de Qwen2.5-3B-Instruct.
- Razonamiento y conversación multi-turno básicos, limitados por el tamaño del modelo base (3B).
- Soporte de tool calling y function calling: no disponible de forma explícita en la model card (heredado potencialmente del base, no confirmado).
- Soporte de agentes y multi-step reasoning: no disponible de forma explícita.
- Capacidades multilingües: limitadas al español según la metadata (`language: es`).
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Asistente operativo interno en español: el adaptador puede desplegarse sobre Qwen2.5-3B-Instruct para gestionar consultas operativas del ecosistema MIU, aprovechando el ajuste específico sobre 1.691 filas de dominio.
- Prototipado rápido de fine-tuning reproducible: sirve como referencia metodológica para experimentos de QLoRA con replay y gate EWC sobre modelos de 3B, con dataset y receta documentados.
- Evaluación de olvido catastrófico: útil en investigación para comparar estrategias de replay (v3 denso frente a v4 replay solo frente a v5 mezcla estratificada) midiendo contra el set fijo de 20 preguntas.
- Despliegue en hardware modesto: al ser un adaptador sobre un modelo de 3B, puede ejecutarse en GPUs de consumo con cuantización 4-bit, integrándose en entornos locales para tareas de asistencia en español.
- Base para especialización vertical: el adaptador puede servir de punto de partida para añadir nuevas capacidades operativas manteniendo el conocimiento del modelo base mediante técnicas de replay.
- Experimentación con routers de expertos: el gate EWC y la política `no_merge` sugieren su uso en arquitecturas de router con múltiples adaptadores especializados, donde v5 sería un candidato a integrar una vez superada la evaluación pendiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta métricas internas sobre un set fijo de 20 preguntas:

| Metrica | v3 (denso) | v4 (replay solo) | v5 (mezcla estratificada) |
|---|---|---|---|
| Set fijo de 20 preguntas | 11,5/20 | 7,0/20 | pendiente de evaluacion |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-8 GB en FP16 para el modelo base de 3B; unos 2-3 GB en cuantización 4-bit (estimación orientativa, no confirmada en la model card).
- GPU recomendadas: RTX 3090, RTX 4090, A10, A100 o H100 para entrenamiento o inferencia en precisión completa; GPUs de consumo con 8 GB o más para inferencia cuantizada.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando cuantización 4-bit (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070).
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; llama.cpp u Ollama tras fusionar el adaptador al modelo base y convertir a GGUF; vLLM o TGI tras fusionar el adaptador (el adaptador en sí no se despliega directamente en estos servidores sin fusión).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MIU ALMA 3B operativo v5 | 3B (base) + LoRA r16 | no disponible (base Qwen2.5: 32.768 tokens) | apache-2.0 | Adaptador especializado en español, ecosistema MIU, evaluación pendiente |
| Qwen2.5-3B-Instruct | 3B | 32.768 tokens | apache-2.0 | Modelo base generalista multilingüe |
| Llama 3.2 3B Instruct | 3B | 128.000 tokens | Llama 3.2 Community License | Modelo generalista, licencia con restricciones |
| Gemma 2 2B IT | 2B | 8.192 tokens | Gemma Terms of Use | Modelo generalista, licencia con restricciones |

## Limitaciones y advertencias

- Evaluación incompleta: la model card indica que la evaluación contra el set fijo de 20 y el gate EWC estaban pendientes en el momento de publicación; el experto operativo en producción seguía siendo v3.
- Riesgo de dilución: la versión v4 mostró una caída de rendimiento (7,0/20 frente a 11,5/20 de v3) por replay solo; v5 busca corregirlo pero no hay resultados publicados que lo confirmen.
- Sesgos conocidos: no disponibles; al ser un adaptador sobre Qwen2.5-3B-Instruct, hereda los sesgos del modelo base.
- Riesgo de alucinación: propio de modelos de 3B parámetros; mayor en tareas de conocimiento factual fuera del dominio operativo entrenado.
- Limitaciones de idioma: el adaptador está entrenado solo en español (`language: es`); el rendimiento en otros idiomas no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-3B-Instruct también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Caveat de producción: el adaptador no está fusionado al modelo base; para desplegar en vLLM, TGI, llama.cpp u Ollama es necesario fusionarlo previamente con PEFT y convertir el formato.
- Tamaño del dataset: 1.691 filas es un volumen pequeño; el riesgo de sobreajuste y de generalización limitada es relevante.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Fran393/miu-alma-3b-operativo-v5
- Dataset: https://huggingface.co/datasets/Fran393/miu-alma-operativo-v5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
