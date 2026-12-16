# AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-zho-b-s1

## Resumen

`beetle-hnet125m-monolingual-fineweb-2b-zho-b-s1` es un modelo de investigación de 125 millones de parámetros entrenado con la arquitectura H-Net (un transformer con segmentación dinámica de secuencias a nivel de byte) mediante el framework `beetle-hnet`. Lo publica el usuario AdaptiveChunking dentro de una batería de experimentos sobre tokenización dinámica y objetivos de paridad, con la variante `zho` orientada al chino y semilla 1.

El modelo se entrena sobre datos de FineWeb-2 en modo monolingüe, procesando 15 804 pasos de 32 secuencias de 2048 bytes cada uno (aproximadamente 1 000 millones de bytes vistos), con una ventana efectiva de 65 536 bytes por paso. Su interés no es tanto el rendimiento final como la reproducibilidad: cada checkpoint conserva el estado completo del entrenador y se organiza en ramas `step-N` con una cadencia logarítmica de potencias de dos.

Es relevante para investigadores que estudian alternativas a la tokenización BPE fija, en particular H-Net, que aprende a agrupar bytes en chunks de forma dinámica y reduce la longitud efectiva de la secuencia que ve el transformer. No es un modelo listo para producción: es un artefacto de experimentación con 0 descargas y sin benchmarks publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | H-Net (transformer con dynamic chunking a nivel de byte) |
| Parámetros totales | 124 979 328 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 bytes por secuencia en entrenamiento; ventana efectiva de 65 536 bytes por paso (32 x 2048) |
| Tipos de cuantización | no disponible (pesos en safetensors, presumiblemente fp32/bf16) |
| Idiomas soportados | entrenamiento multilingüe con lista de 12 idiomas: en, de, vi, tr, fi, ru, el, hi, ta, th, zh, my; la variante es monolingüe `zho` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con pesos atados almacenados una sola vez y mapeados vía `config.json["tied_weights"]`), más `training_state/checkpoint.pt` en PyTorch |

## Arquitectura y entrenamiento

H-Net es una arquitectura que sustituye la tokenización estática por un mecanismo de chunking dinámico: el modelo decide cómo agrupar bytes en representaciones de mayor nivel antes de aplicar la atención, de modo que la secuencia que procesa el transformer es más corta que la secuencia de bytes original. El objetivo de entrenamiento declarado es `parity`, con un esquema de decodificación `dechunk=ema` (media móvil exponencial para el dechunking). El scheduler de checkpoints es `schedule=B`, con ramas `step-N` en potencias de dos (0, 1, 2, 4, 6, 8, 16, ..., 2^k) más el paso final.

El entrenamiento se realizó sobre FineWeb-2 en modo monolingüe para el idioma `zho`, con 15 804 pasos de batch 32 y longitud 2048 bytes, semilla 1. No se documentan detalles sobre el número exacto de tokens, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. El repositorio incluye sondas de frontera FLORES+ en `probe/` para evaluar la calidad de la segmentación, lo que sugiere que el foco del experimento es la calidad del chunking más que la generación de texto.

## Capacidades

- Modelado de lenguaje a nivel de byte con segmentación dinámica aprendida.
- Entrenamiento multilingüe declarado sobre 12 idiomas (en, de, vi, tr, fi, ru, el, hi, ta, th, zh, my), con esta variante enfocada en chino.
- Objetivo de paridad (`objective=parity`) y decodificación por media móvil exponencial (`dechunk=ema`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se documenta una interfaz de chat ni plantilla de prompt; es un modelo base de investigación.

## Casos de uso

- Investigación en tokenización: comparar H-Net con BPE y con tokenizadores byte-level fijos usando las sondas FLORES+ incluidas en `probe/` para medir la calidad de las fronteras de chunk.
- Estudio de escalado de ventana efectiva: aprovechar la ventana de 65 536 bytes por paso para analizar cómo el chunking dinámico reduce el coste computacional frente a un transformer byte-level equivalente.
- Reproducción de experimentos: el estado completo del entrenador (`training_state/checkpoint.pt`) permite reanudar el entrenamiento y verificar resultados con la semilla 1.
- Análisis de ablaciones de arquitectura: las ramas `step-N` en potencias de dos permiten estudiar la evolución del modelo a lo largo del entrenamiento sin reentrenar.
- Evaluación de multilingüismo de bajo recurso: el modelo cubre idiomas como birmano (`my`), tamil (`ta`) y tailandés (`th`), útiles para estudiar el comportamiento de H-Net en escrituras no latinas.
- Base para fine-tuning experimental: al ser Apache 2.0 y de 125 M de parámetros, puede ajustarse en una sola GPU consumer para tareas de clasificación o modelado de lenguaje en chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,5 GB en fp32 (125 M de parámetros), aproximadamente 0,25 GB en bf16/fp16; el repo completo ocupa 23,0 GB por incluir todos los checkpoints y estados del entrenador.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia; para reanudar el entrenamiento con el estado completo se recomienda una GPU con 16 GB o más (RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, en cualquier RTX moderna (3060 en adelante) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo (el repo usa `library_name: pytorch`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al ser una arquitectura H-Net con chunking dinámico es probable que no esté soportada por esos motores sin implementación específica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beetle-hnet125m-monolingual-fineweb-2b-zho-b-s1 | 125 M | 2048 bytes/seq (65 536 bytes/paso) | H-Net con chunking dinámico, byte-level | Apache 2.0 | Hugging Face (0 descargas) |
| GPT-2 small | 124 M | 1024 tokens | Transformer decoder con BPE | MIT | Muy extendido |
| SmolLM-135M | 135 M | 2048 tokens | Transformer decoder con BPE | Apache 2.0 | Muy extendido |
| ByT5-small | 300 M | 1024 bytes | Transformer encoder-decoder byte-level sin tokenizador | Apache 2.0 | Extendido |

La comparación directa con GPT-2 small y SmolLM-135M es por tamaño, pero el objetivo es distinto: aquellos son modelos de propósito general con benchmarks publicados, mientras que este es un artefacto de investigación sobre tokenización dinámica sin evaluación de generación publicada. ByT5 es el comparable más cercano en filosofía byte-level, aunque con el doble de parámetros y sin chunking dinámico.

## Limitaciones y advertencias

- Modelo de investigación sin benchmarks publicados: no hay evidencia de calidad de generación, razonamiento ni seguimiento de instrucciones.
- No se documenta plantilla de chat ni ajuste por instrucciones; no debe usarse como asistente conversacional sin fine-tuning previo.
- Sesgos conocidos: no disponibles; el entrenamiento sobre FineWeb-2 hereda los sesgos del corpus web, pero no se han medido.
- Riesgo de alucinación: no evaluado; al ser un modelo base de 125 M, la coherencia a largo plazo será limitada.
- Limitaciones de contexto: la ventana por secuencia es de 2048 bytes, muy inferior a la de modelos actuales en tokens; la ventana efectiva de 65 536 bytes es por paso de entrenamiento, no necesariamente por inferencia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no está validado para producción.
- Caveat de producción: el repo pesa 23,0 GB por los estados del entrenador; para desplegar solo hay que descargar `model.safetensors` y `config.json` de la rama deseada, teniendo en cuenta que los pesos atados se almacenan una sola vez y requieren aplicar `config.json["tied_weights"]`.
- La variante es monolingüe `zho` pese a listar 12 idiomas en la configuración de entrenamiento; el rendimiento en otros idiomas no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-zho-b-s1
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
- FineWeb-2 (dataset de entrenamiento): no disponible en la información proporcionada
- Paper de H-Net: no disponible en la información proporcionada
- Demo: no disponible
