# batool23/gated-cot-reasoner

## Resumen

Gated-CoT Reasoner es un conjunto de adaptadores LoRA y pesos de compuertas (gates) desarrollados por el usuario batool23 como proyecto de curso sobre Gated Attention (Qiu et al., 2025). No se trata de un modelo completo, sino de adaptadores PEFT que deben cargarse sobre modelos base de 1.500 millones de parametros: Qwen2.5-1.5B-Instruct y DeepSeek-R1-Distill-Qwen-1.5B.

El repositorio incluye varias fases de entrenamiento: una fase de SFT con QLoRA (r=16) que ensena el formato de etiquetas think y answer sobre Qwen2.5-1.5B-Instruct, y una fase posterior con adaptadores LoRA sobre DeepSeek-R1-Distill-Qwen-1.5B, con y sin compuertas de atencion (headwise y elementwise). El objetivo es evaluar si las compuertas de atencion mejoran el razonamiento matematico en tareas de cadena de pensamiento.

Su relevancia es principalmente academica y de investigacion: el propio autor reporta que las compuertas no mejoraron la precision en MATH-500 respecto al control LoRA en tres semillas. El repositorio ocupa 0,3 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA/QLoRA sobre transformers Qwen2.5-1.5B (con compuertas de atencion opcionales) |
| Parametros totales | No disponible (adaptadores LoRA, r=16; el modelo base tiene 1.500 millones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenamiento con QLoRA; no se especifican formatos de inferencia) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptadores PEFT) y gates.pt (pesos de compuertas) |

## Arquitectura y entrenamiento

El proyecto se basa en la arquitectura Gated Attention de Qiu et al. (2025), aplicada mediante adaptadores LoRA sobre modelos transformer de 1.500 millones de parametros. La fase 2 consiste en un adaptador QLoRA con rango 16 entrenado sobre Qwen2.5-1.5B-Instruct para ensenar el formato de etiquetas think y answer. La fase 3 parte de DeepSeek-R1-Distill-Qwen-1.5B y compara tres configuraciones: control LoRA sin compuertas, LoRA con compuertas headwise (gates.pt) y LoRA con compuertas elementwise (gates.pt), con multiples semillas. Existe ademas una variante headwise_b0_seed42 con compuertas inicializadas semiabiertas (bias 0).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. La innovacion tecnica principal es la incorporacion de compuertas de atencion entrenables sobre la atencion estandar del transformer, evaluada frente a un control LoRA equivalente.

## Capacidades

- Generacion de texto y razonamiento en formato de cadena de pensamiento con etiquetas think y answer.
- Razonamiento matematico evaluado sobre el conjunto MATH-500.
- Adaptacion mediante PEFT/LoRA sobre modelos Qwen2.5-1.5B y DeepSeek-R1-Distill-Qwen-1.5B.
- Compuertas de atencion headwise y elementwise entrenables (fase 3).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues especificas.
- No se documenta modo de pensamiento adicional distinto del formato think/answer ensenado en la fase 2.

## Casos de uso

- Investigacion academica sobre mecanismos de atencion: el repositorio permite reproducir el experimento de Gated Attention comparando compuertas headwise y elementwise frente a un control LoRA en MATH-500.
- Estudio de formatos de razonamiento: el adaptador de la fase 2 sirve para analizar como un modelo de 1.500 millones aprende el formato de etiquetas think y answer mediante QLoRA con rango 16.
- Reproduccion de experimentos con multiples semillas: la estructura de carpetas (none_seed*, headwise_seed*, elementwise_seed*) facilita replicar resultados y analizar varianza entre semillas.
- Evaluacion de inicializacion de compuertas: la variante headwise_b0_seed42 permite estudiar el efecto de inicializar las compuertas semiabiertas con bias 0.
- Docencia y proyectos de curso: el codigo de descarga y evaluacion (scripts/download_weights.py y evaluate.py) sirve como material practico para ensenar PEFT y evaluacion de modelos.
- Base para experimentos de destilacion de razonamiento: al partir de DeepSeek-R1-Distill-Qwen-1.5B, puede usarse como punto de partida para estudiar tecnicas de adaptacion sobre modelos destilados de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks detallados en la informacion disponible. El autor indica que las compuertas no mejoraron la precision en MATH-500 respecto al control LoRA en tres semillas, pero no se proporcionan cifras concretas.

| Modelo | MATH-500 | Notas |
|---|---|---|
| Gated-CoT (headwise/elementwise) | No disponible | Sin mejora sobre el control segun el autor |
| Control LoRA (sin compuertas) | No disponible | Referencia del experimento |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de adaptadores sobre un modelo de 1.500 millones de parametros, la inferencia en precision completa requiere aproximadamente 3-4 GB de VRAM, y en cuantizacion de 4 bits alrededor de 1-2 GB (estimacion orientativa, no confirmada en la documentacion).
- GPU recomendadas: no especificadas por el autor; el modelo base de 1.500 millones cabe en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090.
- Cabe en GPU de consumo: si, al estar basado en un modelo de 1.500 millones de parametros.
- Opciones de despliegue: carga mediante PEFT sobre el modelo base; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gated-CoT Reasoner (adaptadores) | Base 1.500 millones | No disponible | Sin mejora sobre control LoRA en MATH-500 | MIT | Hugging Face (batool23/gated-cot-reasoner) |
| Qwen2.5-1.5B-Instruct | 1.500 millones | No disponible | No disponible en esta ficha | No disponible | Hugging Face (Qwen/Qwen2.5-1.5B-Instruct) |
| DeepSeek-R1-Distill-Qwen-1.5B | 1.500 millones | No disponible | No disponible en esta ficha | No disponible | Hugging Face (deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B) |

## Limitaciones y advertencias

- No son modelos completos: son adaptadores LoRA y pesos de compuertas que requieren cargarse sobre el modelo base con el codigo del repositorio de GitHub.
- El propio autor reporta que las compuertas de atencion no mejoraron la precision en MATH-500 frente al control LoRA en tres semillas, por lo que el beneficio practico no esta demostrado.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma.
- No se dispone de informacion sobre el dataset de entrenamiento ni sobre tecnicas de alineacion.
- El repositorio tiene 0 descargas y 0 likes, y fue creado como proyecto de curso, sin senales de mantenimiento o soporte en produccion.
- La licencia MIT permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener sus propias restricciones no documentadas aqui.

## Enlaces

- Hugging Face: https://huggingface.co/batool23/gated-cot-reasoner
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo base DeepSeek-R1-Distill-Qwen-1.5B: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Referencia citada: Qiu et al., 2025 (Gated Attention); no se proporciona enlace en la informacion disponible.
