# Lord-H4D3ZS/qwen-neon

## Resumen

qwen-neon es un modelo de lenguaje publicado por el usuario Lord-H4D3ZS en Hugging Face, distribuido como un fine-tune con fusión de LoRA sobre Qwen/Qwen3.8-27B y orientado a tareas de código. El autor lo presenta como una build unificada para investigación en seguridad autorizada, CTF y DFIR (respuesta a incidentes y forense digital). Se distribuye principalmente en formato GGUF bajo licencia Apache 2.0.

La ficha presenta una discrepancia importante entre la metadata y el contenido: el campo `base_model` apunta a un modelo de 27B, pero el recuento real de parámetros en safetensors es de 159.383.552 (aproximadamente 159 millones), y el único artefacto GGUF listado ocupa 0,32 GB. Es decir, los pesos publicados no corresponden a un modelo de 27B, sino a un modelo de escala mucho menor. Esta inconsistencia debe tenerse en cuenta antes de cualquier evaluación.

El modelo tiene un interés limitado para producción: no hay pipeline declarado, no se especifican idiomas, no hay benchmarks y la model card es mínima. Su relevancia es principalmente como artefacto de experimentación comunitaria en el ecosistema Qwen, no como modelo listo para despliegue serio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen; detalles no disponibles) |
| Parametros totales | 159.383.552 (según safetensors); el autor declara base de 27B, dato inconsistente |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `-c 8192`) |
| Tipos de cuantizacion | GGUF (cuantización concreta no especificada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La información disponible no permite reconstruir la arquitectura con rigor. El autor indica que se trata de un "unified LoRA-merged coder build", es decir, un fine-tune sobre Qwen/Qwen3.8-27B en el que se han fusionado los adaptadores LoRA en los pesos base y posteriormente se ha convertido a GGUF. No se especifican la composición del dataset de ajuste, el número de tokens de entrenamiento, ni si hubo etapas de RLHF o DPO.

Tampoco se detalla ninguna innovación técnica (atención lineal, decodificación especulativa, modos de razonamiento, etc.). La model card aclara únicamente que esta build no está "abliterated" (sin censura eliminada) y remite a una variante separada para ese fin. Dado que el recuento de parámetros de los safetensors no coincide con el modelo base declarado, no es posible confirmar qué arquitectura subyace realmente a los pesos publicados.

## Capacidades

- Generación de texto y código: el autor la etiqueta como build "coder", orientada a tareas de programación.
- Investigación en seguridad: uso declarado para CTF, DFIR y seguridad autorizada.
- Conversión a GGUF: compatible con el ecosistema llama.cpp y llama-server.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Experimentación con fine-tunes comunitarios de Qwen: sirve para probar pipelines de fusión de LoRA y conversión a GGUF antes de aplicarlos a modelos mayores.
- Laboratorios de CTF: el modelo puede usarse como asistente local para generar y explicar scripts de explotación en entornos controlados, siempre dentro de un marco de seguridad autorizada.
- Forense digital (DFIR): apoyo en la redacción de consultas y scripts de análisis de artefactos, con revisión humana obligatoria.
- Inferencia local en hardware modesto: al ocupar 0,32 GB en GGUF, puede ejecutarse en CPU o GPU de gama baja para pruebas rápidas de concepto.
- Evaluación comparativa de cuantizaciones: útil como banco de pruebas para medir degradación de calidad entre formatos GGUF en modelos pequeños.
- Docencia y demostraciones: permite ilustrar el flujo completo de publicación de un modelo (safetensors, GGUF, model card) sin requerir infraestructura pesada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en GGUF de 0,32 GB; los safetensors de 159M parámetros ocupan aproximadamente 0,6 GB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es más que suficiente; también funciona en CPU.
- Cabe holgadamente en GPU consumer y en sistemas integrados con suficiente RAM.
- Despliegue: llama.cpp / llama-server (comando de ejemplo en la model card: `llama-server -m qwen27b-unified-lora.gguf -c 8192 -ngl 99 --jinja`), Ollama y potencialmente vLLM si se convierten los safetensors.
- Latencia y throughput: no disponibles; por el tamaño, se espera latencia muy baja, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lord-H4D3ZS/qwen-neon | 159M (safetensors) | no disponible | Apache 2.0 | Hugging Face, 175 descargas |
| Qwen/Qwen3.8-27B (base declarado) | 27B | no disponible | no disponible en la información | Hugging Face |
| Lord-H4D3ZS/qwen-neon-abliterated | no disponible | no disponible | no disponible | Hugging Face (variante del autor) |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Inconsistencia crítica de metadata: el `base_model` declarado (27B) no concuerda con los 159M parámetros reales en safetensors ni con el tamaño del GGUF (0,32 GB). Verificar los pesos antes de usarlos.
- Ausencia de benchmarks: no hay evidencia publicada de calidad en código, matemáticas o razonamiento.
- Model card mínima: sin información sobre datos de entrenamiento, idiomas ni sesgos.
- Riesgo de alucinación: inherente a los modelos de lenguaje; sin evaluación específica, no puede acotarse.
- Uso declarado restringido por el autor a seguridad autorizada, CTF y DFIR; el uso comercial no está avalado por documentación técnica, aunque la licencia sea Apache 2.0.
- Contexto no confirmado: el ejemplo de la model card usa 8192 tokens, pero no se garantiza como máximo soportado.
- Sin pipeline declarado en Hugging Face: la integración automática con la API de inferencia no está disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lord-H4D3ZS/qwen-neon
- Modelo base declarado: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante abliterated mencionada por el autor: https://huggingface.co/Lord-H4D3ZS/qwen-neon-abliterated
- Repositorio de llama.cpp (para el comando de despliegue): https://github.com/ggerganov/llama.cpp
