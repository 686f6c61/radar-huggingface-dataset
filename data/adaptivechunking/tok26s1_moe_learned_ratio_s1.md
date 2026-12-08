# AdaptiveChunking/tok26s1_moe_learned_ratio_s1

## Resumen

tok26s1_moe_learned_ratio_s1 es un modelo experimental de investigación desarrollado por el colectivo AdaptiveChunking, orientado al estudio de la tokenización dinámica a nivel de byte y de mecanismos de enrutamiento tipo Mixture of Experts (MoE) dentro de la arquitectura H-Net. No es un modelo de lenguaje conversacional al uso, sino un artefacto de investigación sobre cómo segmentar flujos de bytes en unidades (chunks) de longitud variable y cómo aprendir la ratio de fragmentación mediante un router MoE. Se entrenó con el framework beetle-hnet bajo la arquitectura `hnet_moe_router` y el objetivo `ratio`.

El modelo tiene 23.045.125 parámetros totales (unos 23 millones), lo que lo sitúa en la escala de un modelo pequeño de investigación. Se entrenó durante 6000 pasos con batches de 32 secuencias de 1024 bytes, sobre un corpus multilingüe que incluye inglés, turco, ruso, hindi, tailandés y chino. La relevancia actual reside en que explora una vía alternativa a la tokenización BPE/Unigram fija: el aprendizaje de fronteras de chunk a nivel de byte, lo que potencialmente mejora la robustez multilingüe y la eficiencia en lenguajes con escrituras no latinas.

El repositorio se publica con licencia Apache 2.0, formato de pesos safetensors y estructura de ramas por checkpoint (`step-N`) siguiendo el layout Beetle. No se han publicado resultados de benchmarks ni una model card orientada a uso en producción, por lo que debe considerarse un artefacto de investigación reproducible más que un modelo listo para despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | H-Net con router MoE (`hnet_moe_router`), tokenización byte-level con chunking dinámico |
| Parámetros totales | 23.045.125 |
| Parámetros activos | no disponible (el número de expertos y su activación no se detalla en la información proporcionada) |
| Longitud de contexto | 1024 bytes por secuencia de entrenamiento (no se especifica ventana de inferencia) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en, tr, ru, hi, th, zh (idiomas del corpus de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con tensores atados, mapeados vía `config.json["tied_weights"]`); estado del entrenador en `training_state/checkpoint.pt` |

## Arquitectura y entrenamiento

El modelo se basa en H-Net, una familia de arquitecturas que opera directamente sobre bytes y aprende a agruparlos en chunks de longitud variable, sustituyendo la tokenización estática por un mecanismo dinámico. En esta variante concreta (`hnet_moe_router`) se incorpora un router de tipo Mixture of Experts que decide, presumiblemente, la ratio de chunking o la asignación de expertos por segmento. El objetivo de entrenamiento es `ratio`, con un esquema de decodificación de chunking basado en media móvil exponencial (`dechunk=ema`) y sin programación de fases (`schedule=None`).

El entrenamiento se realizó con el framework beetle-hnet (seed 1) durante 6000 pasos, con un batch efectivo de 32 secuencias de 1024 bytes cada una, sobre un corpus multilingüe de seis idiomas (inglés, turco, ruso, hindi, tailandés y chino). No se especifica en la información proporcionada el número total de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco probables en un modelo de esta escala y naturaleza). El repositorio conserva checkpoints intermedios en una programación logarítmica por fases (pasos 0, 1, 2, 4, 6, 8, 16, ... hasta 2^k) más el paso final, lo que facilita el análisis de la evolución del aprendizaje del chunking. Los pesos se almacenan con tensores atados una sola vez, y `config.json` mapea los nombres eliminados a los almacenados.

## Capacidades

- Modelado de lenguaje a nivel de byte con chunking dinámico aprendido.
- Enrutamiento MoE para la asignación de segmentos o ratios de chunking (según la arquitectura `hnet_moe_router`).
- Procesamiento multilingüe sobre seis idiomas con escrituras diversas (latina, cirílica, devanagari, tailandesa, han).
- Reproducibilidad de experimentos: checkpoints intermedios con estado completo del entrenador (`training_state/checkpoint.pt`).
- Evaluación de fronteras de chunk mediante las sondas FLORES+ incluidas en la rama `main` (`probe/`).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en tokenización: analizar cómo evoluciona la ratio de chunking aprendida a lo largo de los checkpoints (`step-0` a `step-2^k`) para entender la dinámica de convergencia del router.
- Estudio comparativo de segmentación byte-level frente a BPE/Unigram: usar las sondas FLORES+ del directorio `probe/` para medir la calidad de las fronteras de chunk en los seis idiomas del corpus.
- Experimentos de robustez multilingüe: evaluar si el chunking dinámico mejora el manejo de escrituras no latinas (hindi, tailandés, chino) frente a tokenizadores estáticos.
- Reproducción de experimentos: reanudar el entrenamiento desde cualquier checkpoint `step-N` gracias al estado completo del entrenador incluido en el repositorio.
- Base para ablaciones de arquitectura: partir de este modelo para comparar variantes de router MoE o de decodificación de chunking (`ema` frente a otras estrategias).
- Docencia e investigación académica: modelo pequeño (23 M parámetros) y de licencia permisiva que cabe en una sola GPU consumer para experimentos de laboratorio.
- Integración en pipelines de investigación de NLP: servir como componente de tokenización aprendida dentro de estudios más amplios sobre eficiencia de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente menciona la existencia de sondas de fronteras FLORES+ en el directorio `probe/` de la rama `main` una vez finalizado el entrenamiento, pero no se aportan métricas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 23 M parámetros; en FP32 ocupa aproximadamente 92 MB y en FP16 unos 46 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, A100, H100). No requiere hardware de gama alta.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU modernas e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: al ser un modelo PyTorch con arquitectura H-Net personalizada, requiere el código de beetle-hnet para cargar los pesos; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin adaptación.
- Latencia y throughput estimados: no disponible; al operar a nivel de byte y con chunking dinámico, la latencia dependerá de la implementación del dechunking y no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tok26s1_moe_learned_ratio_s1 | 23 M | 1024 bytes (entrenamiento) | H-Net + MoE, chunking dinámico byte-level | Apache 2.0 | Hugging Face |
| Modelos BPE clásicos (p. ej. tokenizers de SentencePiece) | N/A (no neuronal) | N/A | Tokenización estática subword | Apache 2.0 / MIT | Amplia |
| Modelos byte-level estándar (p. ej. ByT5-small) | ~300 M | 1024 tokens | Transformer byte-level sin chunking aprendido | Apache 2.0 | Hugging Face |
| Otros experimentos H-Net | no disponible | no disponible | H-Net con distintas variantes de chunking | variable | Repositorios de investigación |

La comparación directa con modelos de lenguaje convencionales no es significativa, ya que este artefacto está orientado a la investigación de tokenización y no a tareas generativas de propósito general.

## Limitaciones y advertencias

- Modelo de investigación: no está diseñado ni validado para uso en producción, atención al cliente ni generación de texto de calidad.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en tareas downstream (MMLU, HumanEval, GSM8K, etc.).
- Sesgos desconocidos: el corpus de entrenamiento (en, tr, ru, hi, th, zh) puede introducir sesgos lingüísticos y culturales no documentados; no se detalla la composición ni la procedencia de los datos.
- Riesgo de alucinación: al ser un modelo de 23 M parámetros, su capacidad de generar texto factual es muy limitada; cualquier uso generativo producirá salidas poco fiables.
- Limitación de contexto: la ventana de entrenamiento es de 1024 bytes, muy inferior a la de modelos conversacionales; no se especifica si admite secuencias más largas en inferencia.
- Dependencia de código externo: requiere el framework beetle-hnet para cargar y ejecutar los pesos; no es plug-and-play con librerías estándar.
- Licencia Apache 2.0: permite uso comercial, pero al no haber validación de calidad, el uso comercial no está recomendado.
- Idiomas: solo se entrenó en seis idiomas; el rendimiento en otros idiomas es desconocido.
- Fecha de creación futura (2026-12-08) en los metadatos de Hugging Face, lo que puede indicar un artefacto de prueba o un error de registro.

## Enlaces

- Hugging Face: https://huggingface.co/AdaptiveChunking/tok26s1_moe_learned_ratio_s1
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
- No se han encontrado otros enlaces (papers, blogs, demos) en la información proporcionada.
