# maga0166/dari-3b-instruct-v5

## Resumen

Dari 3B Instruct v5 es un ajuste fino mediante LoRA del modelo Qwen/Qwen2.5-3B-Instruct, publicado por el usuario maga0166 en Hugging Face. El modelo está orientado a generación de texto conversacional en ruso, con etiquetas que mencionan "dari" y "russian", lo que sugiere un enfoque en un dominio o variante lingüística concreta del ruso. Se distribuye tanto el adaptador LoRA como el modelo fusionado en precisión fp16.

El repositorio ocupa 6,4 GB e incluye un archivo `model.safetensors` con el modelo fusionado y una carpeta `adapter/` con el adaptador LoRA. El entrenamiento se realizó durante 2 épocas sobre un conjunto de datos denominado "Dari's dataset v5" en una GPU Tesla T4 de Google Colab, con un rango LoRA de 16. La model card advierte explícitamente de que no debe desplegarse antes de superar una evaluación de calidad ("quality gate") equivalente a los exámenes v3/v4.

La relevancia de este modelo es limitada y experimental: no presenta métricas publicadas, no tiene descargas ni likes, y su licencia no está especificada. Es un artefacto de ajuste fino personal sobre una base conocida (Qwen2.5-3B-Instruct), útil únicamente como referencia para quien quiera reproducir o evaluar el pipeline de ajuste LoRA sobre esa base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, basado en Qwen/Qwen2.5-3B-Instruct) con adaptador LoRA (r=16) |
| Parámetros totales | No disponible (el tamaño del repo es de 6,4 GB, pero no se especifica el recuento de parámetros) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (se distribuye en fp16; no se documentan cuantizaciones GGUF, AWQ, GPTQ, etc.) |
| Idiomas soportados | Ruso (ru); el modelo base Qwen2.5-3B-Instruct soporta múltiples idiomas, pero la model card solo declara ruso |
| Licencia | No disponible |
| Formato de pesos | safetensors (modelo fusionado fp16) y adaptador LoRA en `adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only de la familia Qwen2.5. Sobre esa base se aplicó un ajuste fino con LoRA de rango 16 (`r=16`), entrenado durante 2 épocas sobre "Dari's dataset v5" en una Tesla T4 de Google Colab. El repositorio contiene tanto el adaptador LoRA como el modelo fusionado en fp16 (`model.safetensors`).

No se documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF, DPO o SFT adicionales. Tampoco se describen innovaciones técnicas propias: se trata de un ajuste LoRA estándar sobre una base existente. La model card menciona una "quality gate" basada en exámenes v3/v4 que el modelo debe superar antes de su despliegue, pero no se publican los resultados de dicha evaluación.

## Capacidades

- Generación de texto conversacional en ruso, heredada del ajuste sobre Qwen2.5-3B-Instruct.
- Capacidad multilingüe potencial del modelo base (Qwen2.5-3B-Instruct), aunque la model card solo declara ruso.
- Soporte de tool calling / function calling: no documentado en la información disponible (el modelo base Qwen2.5-Instruct lo soporta, pero no se confirma para este ajuste).
- Razonamiento multi-paso y uso como agente: no documentado.
- Modo de razonamiento explícito (etiquetas think): no documentado.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Evaluación de pipelines de ajuste LoRA: el repositorio sirve como ejemplo reproducible de un ajuste LoRA (r=16, 2 épocas, T4) sobre Qwen2.5-3B-Instruct, útil para investigadores que quieran validar su propio flujo de entrenamiento.
- Experimentación con modelos conversacionales en ruso: puede emplearse en entornos de prueba para generar respuestas en ruso y comparar con el modelo base sin ajustar.
- Investigación sobre dominio "dari": si "dari" hace referencia a una variante o dominio lingüístico concreto del ruso, el modelo puede usarse para estudiar el efecto del ajuste LoRA en ese dominio.
- Prototipado de asistentes conversacionales en ruso a pequeña escala, siempre que se supere previamente la evaluación de calidad mencionada en la model card.
- Comparación de adaptadores LoRA frente a modelos fusionados: el repo incluye ambas variantes (`adapter/` y `model.safetensors`), lo que permite medir diferencias de rendimiento y tamaño.
- Base para futuros ajustes: al estar fusionado en fp16 y ser compatible con transformers, puede servir como punto de partida para nuevos ajustes supervisados.
- Integración en pipelines de text-generation-inference (TGI): el tag `text-generation-inference` y `endpoints_compatible` indica compatibilidad con ese ecosistema, aunque no hay pruebas de rendimiento publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una evaluación interna ("v3/v4 eval exam") como puerta de calidad, pero no se incluyen puntuaciones ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El modelo base Qwen2.5-3B-Instruct en fp16 requiere aproximadamente 6-7 GB de VRAM para pesos, más memoria para el contexto y el estado de la caché KV; el repositorio ocupa 6,4 GB en disco.
- GPU recomendadas: no documentadas. El entrenamiento se realizó en una Tesla T4 (16 GB), lo que sugiere que la inferencia en fp16 es viable en GPUs con al menos 8-12 GB de VRAM.
- ¿Cabe en GPU de consumo? Probablemente sí en GPUs con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 3070), aunque no hay datos confirmados.
- Opciones de despliegue: compatible con transformers y text-generation-inference según los tags; no se documenta soporte para llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dari 3B Instruct v5 | No disponible (base Qwen2.5-3B) | No disponible | Sin benchmarks publicados | No disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32 768 tokens (según documentación pública de Qwen2.5) | Benchmarks públicos de Qwen2.5 | Apache 2.0 (según documentación pública de Qwen2.5) | Hugging Face, ampliamente usado |
| Otros ajustes LoRA sobre Qwen2.5-3B | Variable | Variable | No disponible | Variable | Hugging Face |

La comparativa directa con alternativas de la misma categoría (ajustes LoRA de Qwen2.5-3B para ruso) no está disponible en la información proporcionada. El único punto de referencia sólido es el modelo base Qwen2.5-3B-Instruct, del que este modelo hereda arquitectura y capacidades generales.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido. Es imprescindible contactar con el autor o consultar la licencia del modelo base (Qwen2.5-3B-Instruct) antes de cualquier despliegue.
- La model card advierte explícitamente: "Do not deploy before passing the same v3/v4 eval exam (quality gate)". No se han publicado los resultados de esa evaluación, por lo que no hay garantía de calidad.
- Sin benchmarks ni métricas: no hay evidencia cuantitativa de mejora frente al modelo base.
- Sin descargas ni likes: el modelo no ha sido validado por la comunidad.
- Dataset de entrenamiento no documentado: se desconoce la composición de "Dari's dataset v5", lo que impide evaluar sesgos y cobertura.
- Idioma declarado únicamente ruso: el comportamiento en otros idiomas no está garantizado, aunque el modelo base sea multilingüe.
- Riesgo de alucinación: inherente a los modelos de 3B parámetros; no hay evaluación específica.
- Contexto no documentado: no se confirma la longitud de contexto efectiva tras el ajuste.
- Fecha de creación inusual (2026-12-31): posible metadato erróneo o artefacto del repositorio; conviene verificar la procedencia.

## Enlaces

- Hugging Face: https://huggingface.co/maga0166/dari-3b-instruct-v5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
