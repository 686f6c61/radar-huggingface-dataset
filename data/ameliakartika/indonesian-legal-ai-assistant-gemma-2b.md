# ameliakartika/indonesian-legal-ai-assistant-gemma-2b

## Resumen

El modelo `ameliakartika/indonesian-legal-ai-assistant-gemma-2b` es un ajuste fino (fine-tuning) de `unsloth/gemma-2b-it-bnb-4bit`, la version instructiva de Gemma 2B de Google cuantizada a 4 bits por Unsloth. Lo publica el usuario ameliakartika en Hugging Face con licencia Apache 2.0 y la etiqueta de idioma `en`, aunque su nombre sugiere un proposito de asistencia legal en indonesio. Es, por tanto, un modelo pequeno (2 mil millones de parametros) orientado a generacion de texto, entrenado mediante la libreria Unsloth y TRL.

La relevancia de esta ficha es limitada pero instructiva: se trata de un ejemplo tipico de fine-tuning ligero sobre un modelo base pequeno, sin model card detallada, sin benchmarks publicados y con cero descargas en el momento de la consulta. Sirve para ilustrar el flujo Unsloth + Gemma 2B, pero no debe considerarse un modelo de produccion sin una evaluacion propia.

La informacion disponible es escasa: no hay datos de composicion del dataset, numero de tokens de entrenamiento ni resultados de evaluacion. Todo lo que sigue se basa en los metadatos del repositorio y en las caracteristicas conocidas del modelo base Gemma 2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2B, base `unsloth/gemma-2b-it-bnb-4bit`) |
| Parametros totales | 2 mil millones (aproximado, heredado del base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el base Gemma 2B soporta 8192 tokens |
| Tipos de cuantizacion | pesos base en 4 bits (bnb-4bit); el repositorio publica safetensors |
| Idiomas soportados | etiquetado como `en`; el nombre sugiere uso en indonesio, no confirmado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint `unsloth/gemma-2b-it-bnb-4bit`, que a su vez es la version instructiva de Gemma 2B de Google cuantizada a 4 bits con bitsandbytes por Unsloth. La arquitectura subyacente es un transformer decoder-only de 2 mil millones de parametros, con las innovaciones propias de Gemma (RoPE, GeGLU, normalizacion RMSNorm y atencion multi-cabeza con GQA en variantes mayores). El entrenamiento del ajuste fino se realizo con Unsloth y TRL, segun indica la model card, que afirma que el modelo "fue entrenado 2x mas rapido con Unsloth".

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion linguistica ni si hubo RLHF o DPO en esta etapa. La model card es practicamente un placeholder generado por la plantilla de Unsloth. No se documentan innovaciones tecnicas adicionales mas alla del uso de Unsloth para acelerar el fine-tuning y la cuantizacion 4-bit del base.

## Capacidades

- Generacion de texto en ingles (idioma etiquetado), con posible soporte de indonesio por el nombre del modelo, no verificado.
- Razonamiento basico y respuesta a instrucciones, heredados de Gemma 2B-it.
- Generacion de codigo y matematicas a nivel de modelo pequeno (capacidad limitada).
- Soporte de tool calling: no disponible de forma nativa en Gemma 2B.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas; el base Gemma 2B tiene cobertura multilingue parcial, pero este ajuste esta etiquetado solo en `en`.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Prototipado de asistentes legales en indonesio: el modelo puede usarse como base para experimentar con respuestas a consultas legales simples, aunque requiere validacion humana y datos adicionales.
- Fine-tuning educativo: sirve como ejemplo de flujo Unsloth + TRL para desarrolladores que quieran replicar el pipeline en modelos pequenos.
- Generacion de borradores de texto administrativo: util para producir plantillas o resumenes de documentos legales en entornos de baja criticidad.
- Clasificacion y extraccion de entidades en textos legales: con prompting adecuado, puede extraer campos de contratos o regulaciones, aunque con alta tasa de error esperada.
- Chatbot de FAQ legales: para responder preguntas frecuentes sobre procedimientos, con contexto limitado y supervision humana.
- Experimentacion con cuantizacion 4-bit: permite probar tecnicas de inferencia eficiente en GPU de consumo.
- Base para investigacion sobre sesgos en dominios legales: util para estudiar como modelos pequenos manejan terminologia juridica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB en cuantizacion 4-bit; 5-6 GB en fp16.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090 para inferencia local; A100 o H100 para entrenamiento o lotes grandes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers, text-generation-inference (TGI), llama.cpp (requiere conversion a GGUF), Ollama (previa conversion), vLLM (soporte limitado para Gemma 2B).
- Latencia y throughput estimados: no disponibles; en una RTX 4090 se espera un throughput alto (cientos de tokens por segundo) por el tamano reducido, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ameliakartika/indonesian-legal-ai-assistant-gemma-2b | 2B | no disponible (base 8192) | Apache 2.0 | Hugging Face |
| google/gemma-2b-it | 2B | 8192 | Gemma Terms of Use | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.5B | 32768 | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B-Chat | 1.1B | 2048 | Apache 2.0 | Hugging Face |

El modelo se posiciona en la misma categoria que otros modelos pequenos instructivos, pero carece de evaluacion publica y de documentacion que permita comparar su rendimiento real. Qwen2.5-1.5B-Instruct ofrece mayor contexto y licencia Apache 2.0 con soporte multilingue mas amplio; TinyLlama es aun mas ligero pero con contexto menor.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del base Gemma 2B, no evaluados en este ajuste.
- Riesgo de alucinacion: alto, especialmente en dominio legal, donde el modelo puede inventar normativa o citas.
- Limitaciones de contexto o idioma: la model card solo declara `en`; el uso en indonesio no esta verificado ni documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el base Gemma tiene sus propios terminos que deben respetarse.
- Caveat para produccion: sin benchmarks, sin dataset documentado y con cero descargas, no es recomendable para uso en produccion sin evaluacion exhaustiva.
- El repositorio tiene un tamano de 0.3 GB, coherente con pesos cuantizados, pero no se detalla la configuracion exacta de cuantizacion del checkpoint publicado.

## Enlaces

- Hugging Face: https://huggingface.co/ameliakartika/indonesian-legal-ai-assistant-gemma-2b
- Modelo base: https://huggingface.co/unsloth/gemma-2b-it-bnb-4bit
- Unsloth: https://github.com/unslothai/unsloth
- Gemma (Google): https://huggingface.co/google/gemma-2b-it
