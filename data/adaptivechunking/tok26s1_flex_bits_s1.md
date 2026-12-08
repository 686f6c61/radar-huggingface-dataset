# AdaptiveChunking/tok26s1_flex_bits_s1

## Resumen

tok26s1_flex_bits_s1 es un modelo de investigación publicado por el usuario AdaptiveChunking, centrado en tokenización dinámica a nivel de byte mediante una arquitectura H-Net (hierarchical network). El modelo se entrena con el framework beetle-hnet, un proyecto open source que implementa variantes de H-Net para explorar esquemas de chunking adaptativo en lugar de tokenizadores estáticos convencionales. Con 22.516.992 parámetros, es un modelo de escala reducida orientado a experimentación, no a producción general.

El objetivo declarado es `flex`, con un esquema de dechunking `ema` y un entrenamiento de 4985 pasos sobre lotes de 32 secuencias de 1024 bytes, abarcando seis idiomas (inglés, turco, ruso, hindi, tailandés y chino). Esto lo sitúa en la línea de investigación de modelos byte-level que evitan el vocabulario fijo y segmentan la entrada de forma dinámica, un área relevante para lenguas con tokenización ineficiente en los tokenizadores BPE habituales.

La relevancia actual es fundamentalmente metodológica: el repositorio conserva checkpoints intermedios en una programación log2 por fases, junto con el estado completo del entrenador, lo que facilita la reproducibilidad y el estudio de la dinámica de entrenamiento. No es un modelo conversacional ni un asistente; es un artefacto de investigación sobre tokenización y arquitecturas jerárquicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net (hierarchical network) byte-level, con dynamic chunking |
| Parametros totales | 22.516.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 bytes por secuencia (longitud de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, tr, ru, hi, th, zh (idiomas de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con pesos atados almacenados una sola vez), estado del entrenador en checkpoint.pt |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura H-Net implementada en beetle-hnet, un diseño jerárquico que opera sobre bytes en lugar de tokens de subpalabra. La innovación central es el chunking dinámico: en lugar de un vocabulario fijo, el modelo agrupa bytes de forma adaptativa, y el objetivo `flex` con dechunking `ema` (media móvil exponencial) regula ese agrupamiento durante el entrenamiento. Los pesos atados se almacenan una sola vez en `model.safetensors`, y `config.json` incluye un mapa `tied_weights` que relaciona los nombres eliminados con los almacenados.

El entrenamiento comprende 4985 pasos con lotes de 32 secuencias de 1024 bytes, sobre un corpus multilingüe de seis idiomas que incluye lenguas con escrituras no latinas (turco, ruso, hindi, tailandés y chino), lo que resulta coherente con la motivación de evaluar tokenización byte-level en idiomas donde BPE es ineficiente. No se especifica en la información disponible el número total de tokens, la composición exacta del dataset ni si hubo fases de RLHF o DPO. El repositorio conserva checkpoints en una programación log2 por fases (0, 1, 2, 4, 6, 8, 16, ... hasta 2^k) y el estado resumible del entrenador, lo que permite reanudar o inspeccionar el proceso.

## Capacidades

- Modelado de lenguaje byte-level sobre secuencias de hasta 1024 bytes.
- Segmentación dinámica de entrada mediante chunking adaptativo (no requiere tokenizador BPE externo).
- Procesamiento multilingüe en inglés, turco, ruso, hindi, tailandés y chino.
- Sondas de frontera FLORES+ incluidas en la rama `main` tras finalizar el entrenamiento, orientadas a evaluar la calidad del chunking.
- Checkpoints intermedios reanudables para análisis de dinámica de entrenamiento.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación sobre tokenización byte-level: el modelo permite estudiar cómo el chunking dinámico afecta a la segmentación en lenguas con escrituras no latinas, comparando los checkpoints intermedios de la programación log2.
- Evaluación de arquitecturas H-Net: sirve como banco de pruebas reproducible para medir el efecto del objetivo `flex` y del dechunking `ema` frente a variantes con otros objetivos.
- Análisis de fronteras de chunking con FLORES+: las sondas incluidas permiten inspeccionar dónde segmenta el modelo en textos paralelos multilingües.
- Reproducción de experimentos: el estado completo del entrenador en `training_state/checkpoint.pt` facilita reanudar el entrenamiento o auditar la trayectoria de pérdida.
- Estudio de eficiencia multilingüe: al cubrir hindi, tailandés y chino, permite cuantificar la sobrecarga de tokenización de BPE frente a byte-level en esos idiomas.
- Docencia y formación: como modelo pequeño (22,5 M de parámetros) es adecuado para ilustrar conceptos de chunking adaptativo y arquitecturas jerárquicas en cursos de PLN.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona sondas de frontera FLORES+ en la carpeta `probe/`, pero no se proporcionan métricas numéricas en la información accesible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 22,5 M de parámetros (unos 90 MB de pesos); el tamaño del repo (6,7 GB) se debe a los múltiples checkpoints y al estado del entrenador, no al modelo en sí.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobradamente suficiente; también cabe en CPU.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos 1 GB de VRAM.
- Opciones de despliegue: PyTorch nativo mediante `huggingface_hub` y `torch.load`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tok26s1_flex_bits_s1 | 22,5 M | 1024 bytes | H-Net byte-level con chunking dinámico | Apache 2.0 | Hugging Face |
| Modelos byte-level tipo ByT5 | no disponible en esta ficha | no disponible | Transformer byte-level sin tokenizador | no disponible | no disponible |
| Tokenizadores BPE estándar (referencia conceptual) | no aplica | no aplica | Segmentación estática de subpalabras | varía | amplia |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo de investigación con 22,5 M de parámetros: su capacidad de generación de texto útil es muy limitada y no está pensado para uso en producción.
- Contexto de 1024 bytes, insuficiente para la mayoría de aplicaciones reales.
- No se documentan sesgos específicos, pero el corpus multilingüe de seis idiomas puede introducir desequilibrios entre lenguas.
- Riesgo de alucinación y salidas incoherentes inherente a un modelo de este tamaño y a un objetivo de entrenamiento orientado a tokenización, no a instrucciones.
- No se especifica si el modelo ha pasado por ajuste instruccional; probablemente no es apto para diálogo directo.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación de calidad desaconseja cualquier despliegue productivo.
- El repositorio incluye estados de entrenador y checkpoints múltiples; conviene cargar únicamente los pesos necesarios para evitar consumir espacio innecesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdaptiveChunking/tok26s1_flex_bits_s1
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
