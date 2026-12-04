# DCTR/FlashRobo-27B-DFlash2

## Resumen

FlashRobo-27B-DFlash2 es un modelo *drafter* de decodificación especulativa (speculative decoding) desarrollado por DCTR, diseñado específicamente para acelerar la inferencia del modelo objetivo DCTR/FlashRobo-27B. No es un modelo de lenguaje autónomo: es un componente auxiliar que propone tokens candidatos que el modelo objetivo verifica, de modo que la distribución de salida final es idéntica a la del modelo base. Emplea la técnica DFlash2 de difusión por bloques (block-diffusion) para predicción multi-token, con 5 capas de draft y un tamaño de bloque de 8.

El modelo se apoya en la arquitectura Qwen3.8 del modelo objetivo: lee los estados ocultos de las capas 5, 19, 33, 47 y 61 del target y reutiliza su embedding y su `lm_head`, por lo que solo funciona emparejado con FlashRobo-27B (o su variante NVFP4). El repositorio contiene 1.924.404.480 parámetros en safetensors (aproximadamente 1,9 mil millones), lo que lo convierte en un componente ligero frente al modelo objetivo de 27B.

Su relevancia es práctica: con esta familia de drafters, la decodificación resulta aproximadamente 3,5 veces más rápida que sin drafter (233 frente a 66 tok/s en BF16 sobre 2 x H100, con 4,2 tokens aceptados por verificación). El fine-tune mantiene el rendimiento de su inicialización (aceptación offline +0,2%, 479 frente a 481 tok/s en serving), lo que lo hace adecuado para despliegues de robótica y agentes que requieren baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 block-diffusion drafter (5 capas de draft, block size 8) sobre arquitectura Qwen3.8 |
| Parametros totales | 1.924.404.480 (aprox. 1,9 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo objetivo dispone de variante NVFP4) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El drafter sigue el esquema DFlash2 de difusión por bloques para predicción multi-token: genera propuestas en bloques de 8 tokens que el modelo objetivo verifica en paralelo. Consta de 5 capas de draft que leen los estados ocultos del target en las capas 5, 19, 33, 47 y 61, y reutiliza el embedding y el `lm_head` del modelo objetivo, lo que reduce drásticamente su huella de parámetros (1,9 B frente a los 27 B del target). Esta dependencia estructural implica que el drafter solo es válido con FlashRobo-27B y su variante NVFP4.

El entrenamiento se detalla en la sección 2.2 de la página del proyecto. El fine-tune parte de una inicialización previa y mantiene su rendimiento (aceptación offline +0,2%, 479 frente a 481 tok/s en serving). Sobre los propios round de FlashRobo-27B, el modelo alcanza 4,06 tokens aceptados por paso de verificación (ponderado por token sobre 44.623 rondas de decisión en LIBERO y LIBERO-Pro), frente a 3,2 del drafter DFlash2 original de Qwen3.8-27B.

## Capacidades

- Predicción multi-token especulativa: propone bloques de 8 tokens candidatos para verificación por el modelo objetivo.
- Aceleración de decodificación: aproximadamente 3,5x de velocidad frente a la inferencia sin drafter.
- Preservación exacta de la distribución: cada token propuesto es verificado por el target, por lo que la salida final es idéntica a la del modelo base.
- Integración con SGLang: soporte mediante el algoritmo DFLASH y el backend de atención fa3.
- Compatibilidad con el modelo objetivo FlashRobo-27B en BF16 y con su variante NVFP4.
- No soporta tool calling, agentes, visión ni capacidades multilingües por sí mismo: hereda las del modelo objetivo, no las implementa.

## Casos de uso

- Aceleración de inferencia en robótica: desplegado junto a FlashRobo-27B para políticas de robot en tiempo real, reduce la latencia de decodificación de 66 a 233 tok/s en 2 x H100, lo que permite ciclos de control más rápidos en tareas LIBERO y LIBERO-Pro.
- Serving de agentes de baja latencia: en pipelines de agentes multi-paso donde cada turno requiere varias generaciones, el drafter reduce el tiempo por token manteniendo la calidad del target, lo que mejora el throughput global del servidor.
- Evaluación de políticas robóticas: al acelerar la generación de rondas de decisión, permite ejecutar más episodios de evaluación en el mismo tiempo de cómputo.
- Despliegue en producción con SGLang: se integra mediante `--speculative-algorithm DFLASH` y `--speculative-draft-model-path`, lo que facilita añadir aceleración a un servicio existente de FlashRobo-27B sin cambiar el modelo principal.
- Reducción de coste en clústeres GPU: al multiplicar por 3,5 el throughput por GPU, disminuye el número de instancias necesarias para una carga de trabajo dada.
- Investigación en decodificación especulativa: sirve como referencia reproducible de un drafter DFlash2 fine-tuneado sobre un target concreto, útil para estudiar tasas de aceptación y técnicas de block-diffusion.

## Benchmarks y rendimiento

| Metrica | FlashRobo-27B-DFlash2 | DFlash2 original de Qwen3.8-27B |
|---|---|---|
| Throughput (BF16, 2 x H100) | 233 tok/s | 66 tok/s (sin drafter) |
| Tokens aceptados por verificación | 4,2 | no disponible |
| Tokens aceptados por verificación (rondas LIBERO/LIBERO-Pro) | 4,06 | 3,2 |
| Aceptación offline (fine-tune vs. inicialización) | +0,2% | referencia |
| Throughput en serving (fine-tune vs. inicialización) | 479 tok/s | 481 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible, ya que el drafter no se evalúa como modelo autónomo sino por su tasa de aceptación y aceleración.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 1,9 B de parámetros en BF16 el drafter ocupa aproximadamente 3,8 GB, además de los 27 B del modelo objetivo.
- GPU recomendadas: el ejemplo oficial usa 2 x H100 con tensor parallelism 2 y backend de atención fa3.
- Cabe en GPU de consumo: no confirmado; el tamaño del drafter es reducido, pero el modelo objetivo de 27B condiciona el requisito global.
- Opciones de despliegue: SGLang 0.5.23 o superior con soporte DFlash2; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 233 tok/s en BF16 sobre 2 x H100 (frente a 66 tok/s sin drafter); 479 tok/s en serving con el fine-tune.
- Requisito crítico: `--speculative-num-draft-tokens` debe ser igual al block size (8); un valor distinto produce resultados silenciosamente incorrectos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlashRobo-27B-DFlash2 | 1,9 B (drafter) | no disponible | Acelerar FlashRobo-27B | Apache 2.0 | Hugging Face |
| DFlash2 drafter de Qwen3.8-27B | no disponible | no disponible | Acelerar Qwen3.8-27B | no disponible | Referenciado en la model card |
| FlashRobo-27B (target) | 27 B | no disponible | Política VLM para robótica | Apache 2.0 | Hugging Face |
| FlashRobo-27B-NVFP4 | 27 B (cuantizado) | no disponible | Variante cuantizada del target | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autónomo: solo funciona emparejado con FlashRobo-27B o su variante NVFP4, ya que reutiliza su embedding y su `lm_head`.
- Configuración frágil: si `--speculative-num-draft-tokens` no coincide con el block size (8), la ejecución falla de forma silenciosa sin error explícito.
- Dependencia de versión: requiere SGLang 0.5.23 (soporte DFlash2); versiones anteriores no lo soportan.
- Sin datos de sesgos, alucinación o idiomas: la model card no documenta comportamientos lingüísticos propios, que en todo caso dependen del target.
- Adopción muy baja: 19 descargas y 0 likes en el momento de la consulta, lo que implica poca validación comunitaria.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo objetivo y de las dependencias (SGLang, fa3).
- Sin benchmarks de calidad publicados: la evaluación se limita a métricas de aceptación y throughput.

## Enlaces

- Hugging Face: https://huggingface.co/DCTR/FlashRobo-27B-DFlash2
- Modelo objetivo: https://huggingface.co/DCTR/FlashRobo-27B
- Variante NVFP4: https://huggingface.co/DCTR/FlashRobo-27B-NVFP4
- Página del proyecto: https://xiyuanyang45.github.io/FlashRobo/
- Repositorio de código: https://github.com/xiyuanyang45/FlashRobo
- Repositorio DFlash2: https://github.com/z-lab/dflash
