# Kype720184/Corydoras-1-Mini-1.7B-Adapters

## Resumen

Corydoras-1-Mini-1.7B-Adapters es un conjunto de adaptadores (adapters) de ajuste fino publicados por el usuario Kype720184 sobre el modelo base SmolLM2-1.7B de Hugging Face (identificado en la model card como «unsloth/SmolLM2-1.7B»). El repositorio contiene únicamente los pesos de los adaptadores, no los pesos completos del modelo base, y ocupa aproximadamente 0,1 GB en el hub. Según la model card, se trata del primer modelo de la serie Corydoras 1 de «Yukmo», un grupo descrito como dos estudiantes de 13 años de Dorset (Reino Unido), con un ajuste fino «muy corto» realizado por Kype720184.

El modelo hereda la arquitectura y la ventana de contexto del SmolLM2-1.7B original: un transformer decoder-only de aproximadamente 1.700 millones de parámetros, orientado a generación de texto en inglés. El ajuste fino se realizó con la librería TRL de Hugging Face mediante el formato de adaptadores compatible con Unsloth, y está publicado bajo licencia Apache 2.0, lo que permite uso comercial con atribución.

Su relevancia es limitada pero ilustrativa: es un ejemplo de cómo un modelo pequeño de 1,7B puede ajustarse con recursos de consumo y publicarse como adaptadores ligeros que se aplican sobre el modelo base. No hay evidencia de benchmarks, datos de entrenamiento detallados ni evaluación de calidad en la información disponible, por lo que debe tratarse como un artefacto experimental y no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B) |
| Parametros totales | ~1,7 mil millones (modelo base); adaptadores de tamano reducido (repo de 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base SmolLM2-1.7B soporta 8.192 tokens segun su documentacion publica) |
| Tipos de cuantizacion | no disponible en la model card; los adaptadores se publican en safetensors, lo que permite cuantizacion posterior del modelo fusionado (p. ej. 4/8 bits via GGUF o bitsandbytes) |
| Idiomas soportados | Ingles (etiqueta `en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA/Unsloth); el modelo base es requerido para la inferencia |

## Arquitectura y entrenamiento

El modelo no define una arquitectura propia: reutiliza la de SmolLM2-1.7B, un transformer decoder-only de aproximadamente 1,7B parámetros con atención estándar y tokenizador ajustado para inglés. El repositorio aloja adaptadores de bajo rango (LoRA/Unsloth) en formato safetensors que se superponen sobre los pesos del modelo base `unsloth/SmolLM2-1.7B`, que debe descargarse por separado.

Los datos de entrenamiento no están detallados: la model card no indica número de tokens, composición del dataset ni si se aplicó RLHF o DPO. Se menciona únicamente que el ajuste fino fue «muy corto» (very short finetuning) y que se utilizó TRL, la librería de transformers de Hugging Face, junto con Unsloth para optimizar la memoria. No se describen innovaciones técnicas destacables (atención lineal, decodificación especulativa ni Mixture of Experts). Todo lo relacionado con el protocolo de entrenamiento debe considerarse no disponible.

## Capacidades

- Generación de texto en inglés, heredada del modelo base SmolLM2-1.7B.
- Razonamiento básico y respuesta a instrucciones propias de un modelo de 1,7B; no hay evaluación específica de los adaptadores.
- Generación de código y matemáticas limitada, dependiente del rendimiento del base; no hay benchmarks que lo confirmen.
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Agentic workflows y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no; la etiqueta de idioma es solo `en`.
- Capacidad especial: únicamente la de cargarse como adaptadores sobre un base ya entrenado via PEFT/Unsloth; no hay modo «thinking», visión ni audio.

## Casos de uso

- Experimentación académica con adaptadores LoRA/Unsloth: sirve para estudiar cómo se publica y aplica un adaptador sobre SmolLM2-1.7B, útil como plantilla didáctica en cursos de fine-tuning con TRL.
- Prototipado local de chatbots en inglés: puede desplegarse en una GPU de consumo (~4-8 GB de VRAM en cuantización 4/8 bits) para pruebas tempranas de generación de texto con baja latencia.
- Evaluación de cadenas de fine-tuning: comparar el efecto de adaptadores de corta duración sobre el comportamiento del base, como ejercicio de ablación en un pipeline de investigación.
- Demostraciones educativas sobre PEFT: explicar en una clase cómo un archivo safetensors de ~0,1 GB reinventa el ajuste sin redistribuir los 3,4 GB de pesos del modelo base.
- Generación de texto en entornos con restricciones de memoria: el modelo fusionado y cuantizado cabe en GPUs integrales o Apple Silicon, por lo que sirve para tareas de prueba sin infraestructura dedicada.
- Reproducción de resultados propios: si el autor publica datos y código del ajuste, el adaptador permite reproducir el experimento y compararlo con el base sin retrain.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo fusionado, sin cuantizar): ~3,5 GB en FP16/BF16; ~2 GB en 8 bits; ~1-1,5 GB en 4 bits.
- GPU recomendadas: cualquier GPU de consumo con >= 4 GB (RTX 3050, RTX 4060, RTX 4090) puede alojar el modelo fusionado; para entrenar/ajustar el adaptador se recomienda >= 8 GB.
- Cabe en GPU de consumo: si, en cuantizacion 4/8 bits o en FP16 con tarjetas de 6-8 GB; tambien en Apple Silicon (M1/M2/M3) con >= 8 GB de RAM unificada via llama.cpp/MLX.
- Opciones de despliegue: transformers (cargando el base + adaptadores PEFT), vLLM (sobre el modelo fusionado), llama.cpp/GGUF (requiere fusionar y convertir), Ollama (conversion previa), TGI (compatible segun la model card). Unsloth no es un runtime de inferencia, sino una librería de entrenamiento.
- Latencia y throughput estimados: no disponibles; no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Corydoras-1-Mini-1.7B-Adapters | ~1,7B (base) | no disponible | Apache 2.0 | Solo adaptadores; requiere el base SmolLM2-1.7B | Joven, sin benchmarks ni evaluacion publicada |
| SmolLM2-1.7B | ~1,7B | 8.192 tokens | Apache 2.0 | Pesos completos en HF | Modelo base; documentacion y evaluacion publicas |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32.768 tokens | Apache 2.0 | Pesos completos en HF | Multilingue, benchmarks publicados, soporta tool calling |
| TinyLlama-1.1B-Chat | ~1,1B | 2.048 tokens | Apache 2.0 | Pesos completos en HF | Modelo pequeno de referencia, ampliamente evaluado |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar el base `unsloth/SmolLM2-1.7B` y aplicar los adaptadores; sin el base no es utilizable.
- Sin evaluacion publica ni benchmarks: no hay garantia de que el ajuste mejore las capacidades del base; puede incluso degradarlas.
- Entrenamiento muy corto segun el autor: el riesgo de alucinacion y de respuestas incoherentes es alto, especialmente fuera del registro del ajuste.
- Solo ingles: la model card y los tags indican `en`; no hay soporte documentado de castellano.
- Sesgos: no se documentan sesgos conocidos, pero el modelo base SmolLM2 tiene sesgos conocidos por su dataset web; el ajuste fino corto puede amplificarlos sin control.
- Licencia: Apache 2.0 permisiva para uso comercial, pero el adaptador debe respetar tambien la licencia del base (tambien Apache 2.0) y citar atribucion.
- Control de calidad nulo en el hub: 0 descargas y 0 likes en el momento de la consulta; el repositorio es un artefacto experimental de un autor individual, no un modelo producido por un laboratorio establecido.
- No se documenta el dataset de entrenamiento: riesgo de contaminacion o de aprendizaje de contenidos indeseados no conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/Kype720184/Corydoras-1-Mini-1.7B-Adapters
- Modelo base (repo referenciado en la model card): https://huggingface.co/Kype720184/Corydoras-1-Mini-1.7B
- Organizacion autora (sitio web mencionado): https://www.yukmo.com
- Modelo base de Hugging Face: https://huggingface.co/unsloth/SmolLM2-1.7B
- Paper de SmolLM2 (referencia para el base): https://arxiv.org/abs/2502.02737
- Libreria TRL: https://github.com/huggingface/trl
- Libreria Unsloth: https://github.com/unslothai/unsloth
