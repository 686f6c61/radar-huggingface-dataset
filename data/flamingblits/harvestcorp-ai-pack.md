# Flamingblits/harvestcorp-ai-pack

## Resumen

HarvestCorp AI pack es un paquete de artefactos de inferencia local publicado por el usuario Flamingblits para el videojuego HarvestCorp. No es un modelo entrenado de forma original, sino un contenedor que agrupa varios componentes de IA conversacional y de voz que el juego descarga automáticamente en el primer arranque: un modelo de chat Qwen2.5-1.5B-Instruct en formato GGUF, reconocimiento de voz basado en Whisper base.en en ggml, un modelo de síntesis de voz denominado Pocket TTS con voces diseñadas por el estudio y los servidores llama.cpp y whisper.cpp que los ejecutan.

El repositorio pesa aproximadamente 1,8 GB y declara 1.777.088.000 parámetros en safetensors, cifra que corresponde al agregado de los componentes y no a un único transformer monolítico. La licencia es mixta: cada componente se rige por su propia licencia, recogida en el archivo LICENSES.txt, y el conjunto se etiqueta como "other" con nombre "mixed".

Su relevancia es acotada y muy específica: sirve como referencia de cómo empaquetar una pila de IA local (LLM, ASR y TTS) para un producto de consumo con verificación de integridad por SHA-256 y commit fijado. Para desarrolladores e investigadores no es un modelo evaluable de forma aislada, sino un bundle reproducible de dependencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete multi-componente: transformer decoder (Qwen2.5-1.5B-Instruct), encoder-decoder tipo Whisper (base.en) y modelo TTS propietario (Pocket TTS) |
| Parametros totales | 1.777.088.000 (agregado del repositorio en safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-1.5B-Instruct, no declarada en el repo) |
| Tipos de cuantizacion | GGUF para el modelo de chat; ggml para Whisper; safetensors en el repo |
| Idiomas soportados | no disponible (Whisper base.en esta orientado a ingles) |
| Licencia | mixta ("other" / "mixed"), con detalle en LICENSES.txt |
| Formato de pesos | safetensors, GGUF, ggml |

## Arquitectura y entrenamiento

El paquete no documenta entrenamiento propio. El componente de lenguaje es Qwen2.5-1.5B-Instruct, un transformer decoder denso de la familia Qwen2.5, distribuido en GGUF y ejecutado mediante llama.cpp. El componente de reconocimiento de voz es Whisper base.en en formato ggml, un encoder-decoder de OpenAI orientado a ingles y ejecutado con whisper.cpp. El componente de síntesis de voz se denomina Pocket TTS y, según la model card, sus voces fueron diseñadas a partir de descripciones textuales, no clonadas de grabaciones reales; algunas son caricaturas cómicas de figuras públicas.

La innovación técnica del repositorio no está en los modelos, sino en el mecanismo de distribución: el juego fija un commit exacto del repositorio y verifica el SHA-256 de cada archivo contra un manifiesto embebido en el binario. No se declaran volúmenes de tokens, composición del dataset, RLHF ni DPO para ninguno de los componentes.

## Capacidades

- Generación de texto conversacional mediante Qwen2.5-1.5B-Instruct en GGUF.
- Reconocimiento de voz en ingles con Whisper base.en (ggml).
- Síntesis de voz con voces diseñadas específicamente para el juego (Pocket TTS).
- Ejecución local de los servidores llama.cpp y whisper.cpp incluidos en el paquete.
- Integración pensada para un runtime de videojuego, con descarga automática en el primer arranque.
- Verificación de integridad por SHA-256 y fijado de commit.
- Tool calling, agentes, visión, audio de entrada arbitrario o modo de razonamiento: no disponible en la información proporcionada.

## Casos de uso

- Diálogo con NPC en un videojuego: el paquete proporciona el modelo de chat y el TTS necesarios para que personajes no jugables mantengan conversaciones habladas sin conexión a servicios en la nube, con la ventaja de que todo el peso corre en local.
- Entrada por voz del jugador: Whisper base.en transcribe comandos o diálogo libre y el LLM genera la respuesta, lo que permite interacción manos libres en escenas de juego.
- Distribución de contenido de IA en un título comercial: el mecanismo de commit fijado y verificación SHA-256 sirve como patrón para empaquetar dependencias de IA de forma reproducible y auditable.
- Prototipado de pipelines de voz a voz locales: un desarrollador puede reutilizar la combinación llama.cpp + whisper.cpp + TTS como base para demos de asistentes conversacionales sin infraestructura externa.
- Estudio de licencias mixtas en productos: LICENSES.txt documenta cómo conviven componentes con licencias distintas dentro de un mismo artefacto, útil como referencia legal-técnica.
- Pruebas de integración de ASR/TTS en motores de juego: el paquete incluye los servidores ya compilados, lo que simplifica la validación de latencia y compatibilidad en el runtime del título.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia, Qwen2.5-1.5B-Instruct en GGUF cuantizado a 4 bits ocupa del orden de 1 GB, y Whisper base.en en ggml alrededor de 150 MB; el repositorio completo pesa 1,8 GB.
- GPU recomendadas: no disponible. Por tamaño, el componente de lenguaje podría ejecutarse en GPUs de consumo, pero el paquete no declara requisitos.
- Cabe en GPU de consumo: probablemente sí para el modelo de chat cuantizado, aunque no está confirmado en la información proporcionada.
- Opciones de despliegue: llama.cpp y whisper.cpp son los servidores incluidos; vLLM, TGI u Ollama no se mencionan.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HarvestCorp AI pack | 1.777.088.000 (agregado) | no disponible | mixta | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.500 millones aprox. | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Whisper base.en | 74 millones aprox. | no aplica | no disponible en esta ficha | Hugging Face / OpenAI |

La comparación directa no es significativa porque HarvestCorp AI pack no es un modelo único sino un bundle de componentes de terceros; los datos de los modelos de referencia no se han verificado en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: es un paquete de runtime para un videojuego concreto, por lo que su reutilización fuera de ese contexto requiere desensamblar los componentes.
- Licencia mixta: cada componente tiene su propia licencia y debe revisarse LICENSES.txt antes de cualquier uso comercial.
- Idiomas: Whisper base.en está orientado a ingles; el soporte multilingüe del conjunto no está declarado.
- Riesgo de alucinación: heredado de Qwen2.5-1.5B-Instruct, un modelo pequeño con capacidad limitada de razonamiento factual.
- Las voces incluyen caricaturas cómicas de figuras públicas, lo que puede plantear riesgos de imagen y reputación si se reutilizan fuera del juego.
- Sin datos de benchmarks, contexto, hardware ni latencia publicados; no es posible evaluar su rendimiento de forma rigurosa.
- Cero descargas y cero likes en el momento de la consulta, lo que reduce la evidencia de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Flamingblits/harvestcorp-ai-pack
- Licencias del paquete: https://huggingface.co/Flamingblits/harvestcorp-ai-pack/blob/main/LICENSES.txt
