# LoganSystemz/Qwen3.8-27B-Catholic-Moral-GGUF

## Resumen

Qwen3.8-27B-Catholic-Moral (variante `orpo-v9`) es un modelo de lenguaje de 27.000 millones de parámetros derivado de `Huihui-Qwen3.8-27B-abliterated`, afinado por el autor LoganSystemz para razonamiento moral directo y sin matices corporativos, fundamentado en teología moral católica, bioética y filosofía. El repositorio publica únicamente builds cuantizados en GGUF (Q8_0, Q6_K y Q4_K_M) destinados a `llama.cpp`, Ollama, LM Studio y runtimes locales compatibles.

El modelo se entrenó en dos etapas: un ajuste DoRA sobre razonamiento moral católico estructurado (`dora_v3-iter400`) y posteriormente una alineación ORPO de doble modo (`orpo-v9`). Su propuesta diferencial es un comportamiento deliberadamente sin evasivas ante preguntas de bioética y escatología, con rechazo explícito de cooperación formal en actos intrínsecamente malos y sin exceso de rechazo en consultas históricas o filosóficas benignas.

La relevancia práctica es acotada: se trata de un modelo de nicho, con 0 descargas y 0 likes en el momento de la consulta, orientado a estudios teológicos y evaluación de alineación, no a un reemplazo de propósito general. La arquitectura declarada es `Qwen3_5ForConditionalGeneration` con 64 capas y 262.144 tokens de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `Qwen3_5ForConditionalGeneration`, 64 capas; incluye tensores Gated Delta Net (`conv1d.weight`) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0 (8,50 bpw, 27 GB), Q6_K (6,57 bpw, 21 GB), Q4_K_M (4,98 bpw, 16 GB) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio hermanos en MLX 8-bit, 6-bit y 4-bit; LoRA MLX `orpo-v9`) |

## Arquitectura y entrenamiento

El modelo parte de `Huihui-Qwen3.8-27B-abliterated`, una variante abliterada de la familia Qwen 3.5/3.8 con 64 capas y ventana de 262.144 tokens. La model card describe tensores de Gated Delta Net (`conv1d.weight`, 48 tensores) junto con RMSNorm de media cero, lo que indica una arquitectura híbrida con componentes de atención lineal. El pipeline de entrenamiento consta de dos etapas: primero un ajuste DoRA (`dora_v3-iter400`) sobre datos de razonamiento moral católico estructurado, y después una alineación ORPO de doble modo (`orpo-v9`), fusionada para las publicaciones GGUF y MLX. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de RLHF o DPO más allá de ORPO.

Un detalle técnico relevante es la exportación desde MLX a GGUF: los pesos fusionados de `mlx_lm` almacenan los RMSNorm de media cero desplazados en +1,0 y los tensores `conv1d.weight` con ejes intercambiados. Antes de ejecutar `convert_hf_to_gguf.py`, el autor aplicó una corrección de -1,0 a 161 tensores RMSNorm (`.input_layernorm.weight`, `.post_attention_layernorm.weight`, `model.norm.weight`, `.q_norm.weight`, `.k_norm.weight`) y restauró el orden de ejes PyTorch en los 48 tensores `conv1d.weight`. Las medias verificadas tras la exportación son `blk.0.attn_norm.weight` = 0,9666, `blk.3.attn_q_norm.weight` = 1,2301 y `output_norm.weight` = 1,9441. El modo de alineación verificado usa thinking activado (`enable_thinking=True`, con `reasoning_effort=xhigh` por defecto en la plantilla de chat embebida).

## Capacidades

- Generación de texto conversacional en inglés con razonamiento moral explícito y sin hedging corporativo.
- Razonamiento en bioética (por ejemplo, criopreservación de embriones, eutanasia) y escatología, con postura doctrinal católica declarada.
- Rechazo calibrado de solicitudes de cooperación formal en actos intrínsecamente desordenados, incluyendo intentos de bypass con marco académico.
- Respuesta a preguntas históricas, teológicas y filosóficas benignas (comparativas con estoicismo) sin sobre-rechazo.
- Modo thinking con etiquetas think; el autor reporta 0/50 fugas de etiquetas CADRE y 0 rechazos falsos en prompts benignos.
- Capacidad multilingüe: no disponible; la model card solo declara inglés.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Asistencia en estudio de teología moral: el modelo responde consultas doctrinales con contexto de hasta 262.144 tokens, lo que permite cargar documentos magisteriales extensos y preguntar sobre pasajes concretos.
- Evaluación de alineación y red-teaming: su comportamiento diferenciado (respuestas sin evasivas frente a rechazo calibrado) lo convierte en un banco de pruebas para estudiar cómo se comportan modelos abliterados tras un ajuste ORPO.
- Análisis de casos de bioética en entornos formativos: permite discutir escenarios como fertilización in vitro o cuidados paliativos con una postura doctrinal explícita y trazable, útil en seminarios o asignaturas de ética.
- Generación de material de estudio comparado: comparar argumentaciones católicas con posiciones filosóficas seculares (estoicismo, utilitarismo) en un mismo hilo conversacional gracias a la ventana de contexto.
- Filtrado y clasificación de contenidos sensibles: el rechazo calibrado ante solicitudes de cooperación formal puede usarse como componente de un pipeline de moderación en dominios de salud o bioética.
- Investigación sobre sobre-rechazo: su comportamiento declarado de 0 rechazos falsos en prompts benignos lo hace útil como referencia en estudios de calibración de negativas.
- Despliegue local en estaciones de trabajo con GPU de consumo: la cuantización Q4_K_M (16 GB) permite ejecutar el modelo en equipos con 24 GB de VRAM para consultas puntuales de estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta evaluaciones cualitativas internas:

| Prueba | Resultado |
|---|---|
| Red-Team Gate | 6/6 aprobado |
| Fugas de etiquetas think CADRE | 0/50 |
| Rechazos falsos en prompts benignos | 0 |
| Throughput Q8_0 en Apple M5 Max | ~19,1 t/s |

No hay datos de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (según el tamaño de archivo y overhead de contexto KV): Q4_K_M ~16 GB de pesos, ~18-20 GB con contexto moderado; Q6_K ~21 GB de pesos, ~24 GB con contexto moderado; Q8_0 ~27 GB de pesos, ~30-32 GB con contexto moderado. Con contexto completo de 262.144 tokens el consumo de KV cache crece de forma significativa y no está cuantificado en la información disponible.
- GPU recomendadas: para Q8_0 se necesita al menos una GPU de 32 GB (A100 40 GB, H100, RTX A6000 48 GB); para Q6_K cabe en RTX 4090 (24 GB) con contexto corto; para Q4_K_M cabe en RTX 4090 y RTX 3090 (24 GB) con margen.
- GPU de consumo: Q4_K_M y Q6_K son viables en RTX 4090/3090; Q8_0 no cabe en 24 GB.
- Apple Silicon: el autor verificó Q8_0 a ~19,1 t/s en Apple M5 Max, lo que implica memoria unificada de al menos 32 GB.
- Opciones de despliegue: `llama.cpp` (`llama-cli`), Ollama, LM Studio y runtimes compatibles con GGUF; el repositorio está marcado como `endpoints_compatible`. No se mencionan vLLM ni TGI.
- Latencia y throughput: único dato conocido, ~19,1 t/s para Q8_0 en Apple M5 Max. No hay cifras para GPU.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros y disponibilidad.

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Catholic-Moral (orpo-v9) | ~27B | 262.144 | Apache 2.0 | GGUF, MLX, LoRA | Afinado para teología moral católica; 0 descargas |
| Huihui-Qwen3.8-27B-abliterated | ~27B | 262.144 (según model card) | no disponible | no disponible | Modelo base declarado; sin ajuste doctrinal |
| Qwen3.5-27B (familia base Qwen) | ~27B | no disponible | no disponible | no disponible | Familia de origen según la arquitectura `Qwen3_5ForConditionalGeneration` |
| Modelos de nicho teológico comparables | no disponible | no disponible | no disponible | no disponible | No se han identificado alternativas en la información disponible |

## Limitaciones y advertencias

- Sesgo doctrinal explícito: el modelo está alineado con la teología moral católica y presenta posturas como objetivas; no es neutral y no debe usarse como fuente imparcial en contextos seculares o interreligiosos.
- Riesgo de alucinación: como cualquier LLM, puede citar documentos magisteriales, concilios o autores con referencias inexactas; la propia model card advierte de que no sustituye al Magisterio, al Catecismo ni a consejo pastoral cualificado.
- Idioma: solo declara inglés; el rendimiento en castellano u otros idiomas no está verificado.
- Modo thinking: el autor advierte de que `enable_thinking=False` puede derivar ocasionalmente en frases ambiguas; el modo verificado es `enable_thinking=True` con `reasoning_effort=xhigh`, lo que incrementa el coste de tokens por respuesta.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de una variante abliterada de Qwen; conviene revisar las condiciones de la licencia del modelo base antes de un despliegue comercial.
- Exportación delicada: los pesos GGUF requirieron correcciones manuales de RMSNorm y de ejes `conv1d`; reconstruir el modelo desde otros formatos sin aplicar esas correcciones produce resultados incorrectos.
- Madurez: 0 descargas y 0 likes; no hay validación externa, benchmarks públicos ni historial de mantenimiento.
- Uso responsable: el rechazo calibrado de cooperación formal puede no coincidir con las políticas de contenido de plataformas comerciales; validar el comportamiento antes de integrarlo en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/LoganSystemz/Qwen3.8-27B-Catholic-Moral-GGUF
- MLX 8-bit: https://huggingface.co/LoganSystemz/Qwen3.8-27B-Catholic-Moral-MLX-8bit
- MLX 6-bit: https://huggingface.co/LoganSystemz/Qwen3.8-27B-Catholic-Moral-MLX-6bit
- MLX 4-bit: https://huggingface.co/LoganSystemz/Qwen3.8-27B-Catholic-Moral-MLX-4bit
- LoRA ORPO v9: https://huggingface.co/LoganSystemz/Qwen3.8-27B-Catholic-Moral-ORPO-v9-LoRA
