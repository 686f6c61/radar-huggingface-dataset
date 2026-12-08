# AdaptiveChunking/tok26s1_flex_fixed_s0

## Resumen

tok26s1_flex_fixed_s0 es un modelo de investigación desarrollado por el colectivo AdaptiveChunking, centrado en el estudio de la tokenización dinámica a nivel de byte. No es un modelo de lenguaje conversacional al uso, sino un experimento de arquitectura H-Net (hierarchical network) entrenado con el framework beetle-hnet, cuyo objetivo es aprender a segmentar y agrupar secuencias de bytes de forma adaptativa mediante un mecanismo de chunking dinámico.

El modelo se entrenó sobre 5090 pasos con lotes de 32 secuencias de 1024 bytes, abarcando seis idiomas (inglés, turco, ruso, hindi, tailandés y chino), lo que sugiere un interés explícito en evaluar la tokenización byte-level en lenguas con sistemas de escritura diversos. El objetivo declarado es "flex" con un esquema de dechunking basado en media móvil exponencial (EMA) y semilla 0.

Con 22.516.992 parámetros totales, se trata de un modelo pequeño orientado a la investigación de representaciones y tokenización, no a la generación de texto en producción. Su relevancia actual radica en el creciente interés por alternativas al tokenizador BPE clásico y por arquitecturas que aprenden la granularidad de la secuencia de forma diferenciable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | H-Net (hierarchical network), byte-level, dynamic chunking |
| Parámetros totales | 22.516.992 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 bytes por secuencia de entrenamiento |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en, tr, ru, hi, th, zh (según entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con pesos atados almacenados una sola vez), checkpoint.pt para estado del entrenador |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura H-Net implementada en beetle-hnet, un diseño jerárquico que opera directamente sobre bytes en lugar de sobre tokens predefinidos. Incorpora un mecanismo de chunking dinámico que agrupa bytes en unidades de mayor nivel de forma aprendida, con un objetivo de entrenamiento de tipo "flex" y un esquema de dechunking basado en media móvil exponencial (EMA). La configuración incluye pesos atados, de modo que `model.safetensors` almacena cada tensor una sola vez y `config.json["tied_weights"]` mapea los nombres eliminados a los almacenados.

El entrenamiento se realizó durante 5090 pasos con lotes de 32 secuencias de 1024 bytes, sobre un corpus multilingüe que cubre inglés, turco, ruso, hindi, tailandés y chino. El repositorio organiza los checkpoints en ramas `step-N` siguiendo un calendario log2 por fases (0, 1, 2, 4, 6, 8, 16, ..., 2^k), e incluye el estado completo del entrenador para reanudación. No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset, ni si hubo fases de RLHF o DPO (poco probables dado el objetivo de investigación en tokenización).

## Capacidades

- Modelado de secuencias a nivel de byte con segmentación adaptativa aprendida.
- Entrenamiento y evaluación multilingüe en seis idiomas con sistemas de escritura diversos (latino, cirílico, devanagari, tailandés, han).
- Capacidad de reanudación de entrenamiento gracias al estado completo del entrenador incluido en cada checkpoint.
- Evaluación de fronteras de segmentación mediante las pruebas FLORES+ incluidas en la rama `main` (`probe/`).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- No se documenta generación de texto conversacional ni instrucciones de uso para inferencia estándar.

## Casos de uso

- Investigación en tokenización alternativa: el modelo sirve como banco de pruebas para comparar chunking dinámico byte-level frente a tokenizadores BPE o SentencePiece en tareas de modelado de lenguaje.
- Estudio de multilingüismo sin tokenizador: al operar sobre bytes, permite analizar cómo una misma arquitectura maneja lenguas con alfabetos distintos sin vocabulario compartido, útil para investigar transferencia entre escrituras.
- Evaluación de arquitecturas jerárquicas: los checkpoints por fase permiten trazar la evolución del aprendizaje de la segmentación a lo largo del entrenamiento.
- Reproducción de experimentos: el estado completo del entrenador y el calendario de checkpoints facilitan replicar o extender el entrenamiento con otras semillas o configuraciones.
- Análisis de fronteras de segmentación: las pruebas FLORES+ incluidas permiten medir la calidad de las fronteras aprendidas en distintos idiomas.
- Base para experimentos de compresión o representación: el chunking adaptativo puede estudiarse como mecanismo de reducción de longitud efectiva de secuencia en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (22,5 M de parámetros, aproximadamente 90 MB en fp32), aunque el repositorio ocupa 6,8 GB por incluir múltiples checkpoints y estados del entrenador.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM (GTX 1050, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el uso previsto es mediante PyTorch y el framework beetle-hnet.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (H-Net byte-level con chunking dinámico) con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Modelo de investigación sin pipeline de inferencia documentado; no está pensado para uso en producción ni para generación de texto directa.
- Contexto limitado a 1024 bytes por secuencia durante el entrenamiento, insuficiente para la mayoría de aplicaciones reales de contexto largo.
- Solo se entrenó en seis idiomas; el comportamiento en otras lenguas o escrituras no está validado.
- Riesgo de alucinación no evaluado; no se han publicado métricas de calidad de generación.
- Sesgos desconocidos: no se documenta la composición del corpus ni posibles sesgos de los datos de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentación de inferencia y de benchmarks hace desaconsejable su uso en entornos productivos sin validación previa.
- El tamaño del repositorio (6,8 GB) se debe a los múltiples checkpoints y estados del entrenador, no al modelo en sí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdaptiveChunking/tok26s1_flex_fixed_s0
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
