# hudsonmathew/Halo-Hero-AI-8B-v2.2

## Resumen

Halo-Hero-AI-8B-v2.2 es un adaptador LoRA (no un modelo completo) publicado por el usuario hudsonmathew, asociado al estudio HaggLab y su plataforma de asistentes Heros. Se ha entrenado sobre Meta Llama 3.1 8B Instruct en su variante cuantizada a 4 bits de Unsloth (`unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit`), y su objetivo es dotar al asistente "Halo" de identidad propia, respuestas honestas y conocimiento basico de la marca HaggLab/Heros, manteniendo capacidades conversacionales generales.

El entrenamiento se ha realizado en tres fases incrementales mediante QLoRA en una GPU T4 gratuita de Colab, con un total de aproximadamente 3.875 ejemplos repartidos entre datos propios de identidad y datos publicos de OpenAssistant/oasst1. El adaptador ocupa 0,2 GB en el repositorio, con LoRA de rango 16 y alpha 32, y se distribuye bajo la licencia Llama 3.1 Community License.

La relevancia de esta ficha es limitada desde el punto de vista tecnico: no hay descargas ni "likes", no se publican benchmarks ni idiomas declarados, y el propio autor advierte que es un ajuste muy ligero (pocos cientos de ejemplos por fase) sobre un modelo base de 8B. Resulta util como ejemplo de QLoRA de bajo coste y de integracion de identidad de marca con RAG, pero no como modelo de proposito general de alto rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B) con adaptador LoRA sobre la base cuantizada a 4 bits |
| Parametros totales | 8B en el modelo base; el adaptador LoRA no declara su numero de parametros entrenables (r=16, alpha=32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.1 8B soporta hasta 128K tokens, pero el adaptador no lo especifica) |
| Tipos de cuantizacion | Base en 4 bits (bnb-4bit); el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponibles |
| Licencia | llama3.1 (Llama 3.1 Community License Agreement) |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Llama 3.1 8B Instruct cuantizado a 4 bits con Unsloth. La arquitectura subyacente es un transformer decoder-only con atencion por grupos (GQA) y RoPE, propio de la familia Llama 3.1. El adaptador emplea rango r=16 y alpha=32, con perdida calculada unicamente sobre los tokens de completado (completion-only loss), lo que concentra el ajuste en las respuestas del asistente.

El entrenamiento se estructuro en tres etapas: la etapa 1 combino 150 ejemplos propios de identidad, honestidad y caracter general de HaggLab/Heros con 2.500 ejemplos filtrados de OpenAssistant/oasst1 (Apache-2.0), durante 1 epoca con QLoRA en una T4 de Colab; la etapa 2 (v2.1) anadio 323 ejemplos de hechos basicos de HaggLab/Heros y 500 ejemplos generales durante 2 epocas; y la etapa 3 (v2.2) incorporo 102 ejemplos de correccion Zeno/Zuno mas 300 ejemplos generales durante 1 epoca. El autor indica explicitamente que no se ensenaron servicios ni precios porque cambian con frecuencia y deben obtenerse mediante RAG o contexto.

## Capacidades

- Generacion de texto y conversacion general multi-turno.
- Ayuda basica de escritura y de programacion, heredada del modelo base Llama 3.1 8B Instruct.
- Respuestas sobre identidad, servicios y caracter de HaggLab/Heros, siempre que los datos actuales se inyecten por RAG o contexto.
- Comportamiento orientado a honestidad y a no inventar clientes, resenas, precios ni garantias.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (el modelo base Llama 3.1 lo soporta, pero el adaptador no lo declara).
- Razonamiento multi-paso y modo agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; no se declaran idiomas.
- Vision, audio o modo de razonamiento extendido: no disponibles.

## Casos de uso

- Asistente conversacional de marca HaggLab/Heros: el adaptador responde con la identidad y el tono definidos en las fases 1 y 2, y delega los datos actuales de servicios y precios a un sistema RAG conectado al contexto.
- Chatbot de soporte de primer nivel con RAG: se combina el modelo con una base vectorial de documentacion oficial para responder consultas frecuentes sin que el modelo tenga que memorizar informacion cambiante.
- Generacion asistida de textos y borradores: el modelo base Llama 3.1 8B aporta calidad de redaccion suficiente para borradores de correos, publicaciones y documentacion interna.
- Ayuda a la programacion en entornos de desarrollo: al estar basado en Llama 3.1 8B Instruct, puede asistir en explicaciones de codigo y sugerencias basicas, aunque la calidad depende del adaptador y no se han publicado evaluaciones.
- Prototipado rapido de asistentes personalizados con QLoRA: sirve como plantilla reproducible (r=16, alpha=32, completion-only loss) para equipos que quieran crear su propio adaptador de identidad sobre Llama 3.1 con recursos limitados.
- Integracion en pipelines de evaluacion de alineamiento: al ser un adaptador pequeno y de licencia conocida, puede usarse como caso de estudio para medir deriva de comportamiento tras un ajuste ligero sobre datos de identidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Llama 3.1 8B en 4 bits requiere aproximadamente 5-6 GB de VRAM para los pesos, mas overhead de contexto y KV cache; con el adaptador LoRA cargado el consumo es marginalmente superior. En FP16 el modelo base completo necesitaria en torno a 16 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para el modelo base en precision alta; para la variante 4 bits bastan GPUs consumer con 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 3080).
- Cabe en GPU consumer: si, en configuracion 4 bits o mediante cuantizacion adicional a GGUF.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con PEFT para cargar el adaptador sobre la base. El autor entreno con Unsloth en Colab T4.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Halo-Hero-AI-8B-v2.2 (este) | 8B (adaptador LoRA sobre Llama 3.1 8B 4-bit) | No disponible | Llama 3.1 Community | Hugging Face, 0 descargas | Ajuste ligero de identidad, sin benchmarks |
| Meta Llama 3.1 8B Instruct | 8B | Hasta 128K | Llama 3.1 Community | Ampliamente disponible | Modelo base oficial, con evaluaciones publicadas |
| Mistral 7B Instruct | 7B | 32K | Apache 2.0 | Ampliamente disponible | Alternativa de licencia permisiva y tamano similar |
| Qwen2.5 7B Instruct | 7B | Hasta 128K | Apache 2.0 (segun variante) | Ampliamente disponible | Buen rendimiento en codigo y multilingue |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta evaluaciones de sesgo ni de seguridad.
- Riesgo de alucinacion: el propio autor advierte que es un modelo de 8B que puede cometer errores y que los hechos importantes deben verificarse; pide no inventar clientes, resenas, precios ni garantias, pero los outputs requieren revision humana antes de uso con clientes.
- Limitaciones de contexto o idioma: no se declaran idiomas soportados ni longitud de contexto especifica del adaptador; el rendimiento fuera del ingles no esta documentado.
- Restricciones de licencia: el adaptador es derivado de Llama 3.1 y queda sujeto a la Llama 3.1 Community License Agreement, con sus requisitos de atribucion y su politica de uso aceptable; los datos de OpenAssistant/oasst1 son Apache-2.0.
- Caveats para produccion: no conoce servicios ni precios actuales de HaggLab por diseno, por lo que exige un sistema RAG o contexto externo; no tiene acceso a internet salvo que la aplicacion anfitriona lo proporcione; no es un modelo completo sino un adaptador LoRA que debe cargarse sobre la base `unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit`; el repositorio no tiene descargas ni "likes" y no se han publicado evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/hudsonmathew/Halo-Hero-AI-8B-v2.2
- Modelo base: https://huggingface.co/unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit
- Modelo original Llama 3.1: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset OpenAssistant/oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
