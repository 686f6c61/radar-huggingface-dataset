# LoganSystemz/Qwen3.8-27B-Catholic-Moral-MLX-8bit

## Resumen

Qwen3.8-27B-Catholic-Moral (MLX 8-bit) es una cuantización nativa de 8 bits en formato MLX del modelo Qwen3.8-27B-Catholic-Moral (`orpo-v9`), un ajuste fino de 27.000 millones de parámetros orientado a razonamiento moral explícito, bioética y filosofía desde la teología moral católica romana. Lo publica el usuario LoganSystemz y deriva de `Huihui-Qwen3.8-27B-abliterated`, una variante abliterada de la familia Qwen3.5/Qwen3.8 con arquitectura `Qwen3_5ForConditionalGeneration` de 64 capas y 262.144 tokens de contexto.

El modelo está diseñado para enunciar principios morales objetivos sin hedging corporativo, rechazar peticiones que impliquen cooperación formal con el mal intrínseco y responder a preguntas históricas, teológicas y filosóficas benignas sin rechazos excesivos. El ajuste se realizó en dos etapas: un fine-tune DoRA sobre razonamiento moral católico estructurado (`dora_v3-iter400`) y una alineación ORPO de doble modo (`orpo-v9`).

Esta release concreta es la variante MLX de 8 bits (`8.501 bpw`, 6 shards, ~28,5 GB), pensada para ejecutarse en Apple Silicon con `mlx-lm` y `oMLX`, y se acompaña de variantes GGUF, MLX de 6 y 4 bits, y el adaptador LoRA original. Su relevancia radica en ofrecer un modelo de razonamiento moral especializado y ejecutable en local, con un modo de pensamiento verificado y controles de fuga de etiquetas de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `Qwen3_5ForConditionalGeneration` (64 capas) |
| Parametros totales | 27B (según denominación del modelo; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | MLX 8-bit (`8.501 bpw`); familia con MLX 6-bit, MLX 4-bit y GGUF `Q8_0`, `Q6_K`, `Q4_K_M` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (6 shards, ~28,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Huihui-Qwen3.8-27B-abliterated`, una variante abliterada de Qwen3.8-27B con arquitectura `Qwen3_5ForConditionalGeneration` de 64 capas y ventana de contexto de 262.144 tokens. Sobre esa base se aplicó un fine-tune DoRA (`dora_v3-iter400`) con datos estructurados de razonamiento moral católico, seguido de una alineación ORPO de doble modo (`orpo-v9`), que se fusionó para las releases GGUF y MLX.

La cuantización MLX de 8 bits emplea 8,501 bits por peso y se distribuye en 6 shards que suman aproximadamente 28,5 GB. El modo de alineación verificado utiliza el modo de pensamiento activado (`enable_thinking=True`), con `reasoning_effort=xhigh` por defecto en la plantilla de chat embebida; ejecutar con `enable_thinking=False` puede derivar ocasionalmente en frases ambiguas.

## Capacidades

- Generación de texto y razonamiento conversacional en inglés.
- Razonamiento moral directo y sin hedging, fundamentado en teología moral católica, bioética y filosofía.
- Modo de pensamiento (`enable_thinking=True`) con etiquetas think y `reasoning_effort=xhigh` por defecto.
- Rechazo controlado de peticiones que impliquen cooperación formal con el mal intrínseco (por ejemplo, eutanasia o engaño directo).
- Respuesta a preguntas históricas, teológicas y filosóficas benignas sin rechazos excesivos.
- Capacidad multilingüe: no disponible (solo inglés declarado).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Asistencia en estudio de teología moral: el modelo responde preguntas sobre doctrina, herejías históricas y comparativas filosóficas (por ejemplo, Pelagio frente a san Agustín) con 262.144 tokens de contexto para incorporar textos extensos.
- Análisis bioético documentado: permite plantear dilemas de bioética y obtener respuestas sin hedging, útil como borrador de discusión para investigadores.
- Servidor local compatible con OpenAI: mediante `mlx_lm server` se expone una API compatible con OpenAI en el puerto 8080 para integrarse en aplicaciones de escritorio en Apple Silicon.
- Filtrado y revisión de contenido sensible: su comportamiento de rechazo controlado (0/50 fugas de etiquetas think y 0 rechazos falsos en prompts benignos) lo hace apto para pruebas de red-teaming y evaluación de políticas de rechazo.
- Herramienta de estudio histórico-filosófico: comparativas entre escuelas (estoicismo, teología histórica) con temperatura 0.0 para respuestas deterministas.
- Evaluación de alineación ORPO: el adaptador LoRA `orpo-v9` y los checkpoints intermedios permiten reproducir y auditar el proceso de alineación en investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta controles cualitativos: red-team gate 6/6, 0/50 fugas de etiquetas think en CADRE y 0 rechazos falsos en prompts benignos.

## Requisitos de hardware

- VRAM/unified memory estimada: ~28,5 GB para los pesos MLX 8-bit (6 shards), más overhead de contexto y KV cache.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente (los 28,5 GB de pesos requieren equipos de gama alta con 32 GB o más de memoria unificada).
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente; el formato MLX está orientado a Apple Silicon. Para GPUs NVIDIA se recomienda usar las variantes GGUF de la familia.
- Cabe en GPU consumer: no disponible para el formato MLX; las variantes GGUF `Q4_K_M` (16 GB) y `Q6_K` (21 GB) son las opciones más ligeras de la familia.
- Opciones de despliegue: `mlx-lm` (generate y server con API compatible con OpenAI) y `oMLX`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Catholic-Moral MLX 8-bit | 27B | 262.144 | MLX 8-bit | Apache 2.0 | Hugging Face (LoganSystemz) |
| Qwen3.8-27B-Catholic-Moral MLX 6-bit | 27B | 262.144 | MLX 6-bit (~19,2 GB) | Apache 2.0 | Hugging Face (LoganSystemz) |
| Qwen3.8-27B-Catholic-Moral MLX 4-bit | 27B | 262.144 | MLX 4-bit (~13,8 GB) | Apache 2.0 | Hugging Face (LoganSystemz) |
| Qwen3.8-27B-Catholic-Moral GGUF | 27B | 262.144 | GGUF Q8_0/Q6_K/Q4_K_M | Apache 2.0 | Hugging Face (LoganSystemz) |
| Huihui-Qwen3.8-27B-abliterated | 27B | 262.144 | Base sin cuantizar MLX | No disponible | Base del ajuste |

No se dispone de comparativas de rendimiento frente a modelos de razonamiento moral de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Riesgo de alucinación en contenido teológico e histórico: el propio autor advierte que es una ayuda local de estudio y razonamiento, no un sustituto autoritativo del Magisterio, el Catecismo o consejo pastoral cualificado.
- El modo de alineación verificado requiere `enable_thinking=True`; con `enable_thinking=False` puede derivar en frases ambiguas.
- El modelo deriva de una base abliterada, lo que puede afectar a la calibración de rechazos fuera del dominio de alineación.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre el contenido moral generado recae en el usuario.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos o VRAM a partir de él.
- El formato MLX limita el despliegue a Apple Silicon; para otros entornos deben usarse las variantes GGUF.
- No hay información sobre soporte de tool calling, agentes o capacidades multimodales.

## Enlaces

- Hugging Face (MLX 8-bit): https://huggingface.co/LoganSystemz/Qwen3.8-27B-Catholic-Moral-MLX-8bit
- GGUF: https://huggingface.co/LoganSystemz/Qwen3.8-27B-Catholic-Moral-GGUF
- MLX 6-bit: https://huggingface.co/LoganSystemz/Qwen3.8-27B-Catholic-Moral-MLX-6bit
- MLX 4-bit: https://huggingface.co/LoganSystemz/Qwen3.8-27B-Catholic-Moral-MLX-4bit
- Adaptador LoRA ORPO-v9: https://huggingface.co/LoganSystemz/Qwen3.8-27B-Catholic-Moral-ORPO-v9-LoRA
