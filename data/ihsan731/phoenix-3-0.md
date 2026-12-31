# Ihsan731/Phoenix-3.0

## Resumen

Phoenix-3.0 es un adaptador LoRA publicado en Hugging Face por el usuario Ihsan731, entrenado mediante SFT sobre el modelo base cuantizado `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`. No se trata de un modelo completo, sino de un conjunto de pesos incrementales (PEFT) que debe cargarse sobre Qwen2.5-1.5B-Instruct para su uso. El repositorio ocupa aproximadamente 0,1 GB, coherente con un adaptador de rango bajo para un modelo de 1.500 millones de parámetros.

La relevancia de esta ficha es limitada y, sobre todo, metodológica: la model card es la plantilla por defecto de Hugging Face sin rellenar, con todos los campos marcados como `[More Information Needed]`, cero descargas y cero "likes" en el momento de la consulta. No hay información pública sobre datos de entrenamiento, hiperparámetros, evaluación ni licencia. Se describe aquí lo que sí puede inferirse de los metadatos del repositorio (tags, librería, modelo base, tamaño) y se marcan explícitamente como no disponibles todos los datos ausentes.

El interés técnico, por tanto, se reduce a un caso de ajuste supervisado (SFT) con LoRA y Unsloth sobre Qwen2.5-1.5B-Instruct en precisión de 4 bits, una combinación habitual para experimentos de bajo coste en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer decoder-only (familia Qwen2.5, modelo base Qwen2.5-1.5B-Instruct). Arquitectura exacta del adaptador no disponible |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 1,5 mil millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en el repositorio; hereda la del modelo base Qwen2.5-1.5B-Instruct (32.768 tokens segun la documentacion publica de Qwen, no verificada en este repositorio) |
| Tipos de cuantizacion | El modelo base de referencia esta en 4 bits (bnb-4bit). El adaptador se distribuye en safetensors; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card no la especifica) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador LoRA en formato PEFT (framework PEFT 0.20.0), entrenado con SFT (supervised fine-tuning) sobre el checkpoint cuantizado en 4 bits `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`. Los tags confirman el uso de las librerías `transformers`, `trl` y `unsloth`, lo que indica un flujo de entrenamiento típico de bajo coste: carga del modelo base en 4 bits, aplicación de LoRA y ajuste supervisado sobre un dataset conversacional (el pipeline declarado es `text-generation` y la tarea, `conversational`).

No hay información sobre número de tokens de entrenamiento, composición del dataset, rango o alpha del adaptador, hiperparámetros de optimización, régimen de precisión ni si se aplicó RLHF o DPO. Tampoco se documenta ninguna innovación técnica más allá del uso de Unsloth para acelerar el ajuste. Cualquier afirmación adicional sobre el proceso de entrenamiento sería especulativa.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento básico y respuesta a instrucciones en un modelo de 1,5 B de parámetros (capacidad limitada por tamaño, no documentada en el repositorio).
- Soporte de tool calling y function calling: no disponible en la información del repositorio; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles.
- Capacidad especial (modo de razonamiento, visión, audio): no documentada.
- No se documenta ningún comportamiento específico del ajuste SFT realizado por el autor.

## Casos de uso

- Prototipado de asistentes conversacionales en GPU de consumo: el adaptador puede cargarse sobre Qwen2.5-1.5B-Instruct en 4 bits y ejecutarse en una tarjeta de 8 GB, lo que permite experimentar con respuestas ajustadas a un dominio sin infraestructura dedicada.
- Investigación sobre SFT de bajo coste: sirve como ejemplo reproducible de un pipeline Unsloth + TRL + PEFT, útil para comparar configuraciones de LoRA en modelos pequeños.
- Ajuste de estilo o tono de respuesta: al ser un adaptador LoRA, puede combinarse o sustituirse fácilmente para experimentar con preferencias de formato (listas, respuestas breves, etc.), siempre que el entrenamiento se haya orientado a ello (no documentado).
- Evaluación comparativa de adaptadores: útil como punto de partida en estudios sobre el efecto de LoRA en modelos de 1,5 B antes de escalar a modelos mayores.
- Generación de texto en entornos con memoria muy limitada: el peso del adaptador (0,1 GB) más el modelo base en 4 bits permite despliegue en CPU o GPU modesta mediante llama.cpp/Ollama tras convertir el modelo fusionado a GGUF.
- Educación y demos técnicas: ejemplo de repositorio PEFT con safetensors para explicar el flujo de carga de adaptadores con `PeftModel.from_pretrained`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa unos 0,1 GB; el modelo base Qwen2.5-1.5B-Instruct en 4 bits requiere aproximadamente 1-1,5 GB de VRAM, más overhead de activaciones y KV cache (estimación orientativa, no documentada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM es suficiente para el modelo base en 4 bits; para el ajuste con Unsloth se recomienda RTX 3060/4060 o superior.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3050, RTX 4060, RTX 4090, Apple Silicon con Metal o incluso CPU con llama.cpp.
- Opciones de despliegue: transformers con PEFT (carga directa del adaptador), fusión del adaptador con el modelo base y conversión a GGUF para llama.cpp/Ollama; vLLM y TGI son posibles tras fusionar, aunque no hay configuración documentada en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Phoenix-3.0 (Ihsan731) | Adaptador LoRA sobre 1,5 B | No disponible (hereda Qwen2.5) | No disponible | Hugging Face, 0 descargas | Model card sin rellenar; sin datos de entrenamiento ni evaluación |
| Qwen2.5-1.5B-Instruct (Alibaba) | 1,5 B | 32.768 tokens (documentación oficial) | Apache 2.0 (según documentación oficial; no verificada aquí) | Hugging Face, ampliamente usado | Modelo base del adaptador; benchmarks publicados por el autor original |
| Adaptadores LoRA comunitarios sobre Qwen2.5-1.5B | Variable | Heredado | Variable | Hugging Face | Categoría amplia sin comparativa individual documentada |

No se dispone de datos de benchmark del adaptador para establecer una comparación de rendimiento con alternativas; la única comparación posible es estructural (tamaño, licencia y disponibilidad).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar el comportamiento del modelo base Qwen2.5-1.5B-Instruct, arrastra los sesgos típicos de ese modelo y de su dataset de ajuste, no analizados por el autor.
- Riesgo de alucinación: propio de un modelo de 1,5 B de parámetros; no se ha evaluado específicamente el efecto del adaptador.
- Limitaciones de contexto o idioma: no disponibles; la longitud de contexto efectiva depende del modelo base.
- Restricciones de licencia: la licencia no está indicada en el repositorio. No se puede asumir uso comercial libre; es imprescindible contactar con el autor o verificar la licencia del modelo base (Qwen2.5-1.5B-Instruct, publicada como Apache 2.0 según su documentación oficial) antes de cualquier despliegue en producción.
- Model card sin información: todos los campos relevantes (descripción, uso previsto, datos, evaluación, hiperparámetros) están marcados como pendientes, lo que impide auditar el ajuste realizado.
- Repositorio sin tracción: 0 descargas y 0 "likes" en la fecha de consulta; no hay evidencia de uso o validación por terceros.
- Al ser un adaptador PEFT y no un modelo fusionado, requiere cargar primero el modelo base con `trust_remote_code` y la versión compatible de PEFT (0.20.0); posibles incompatibilidades de versión con `transformers` o `trl`.
- El modelo base está cuantizado en 4 bits (bnb-4bit); cargar el adaptador sobre una versión no cuantizada puede requerir ajustes y no está documentado.
- No hay información sobre evaluación de seguridad, toxicidad o sesgos; no apto para producción sin validación adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ihsan731/Phoenix-3.0
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit
- Paper de referencia citado en los tags del repositorio (Lacoste et al., 2019, sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact#compute
