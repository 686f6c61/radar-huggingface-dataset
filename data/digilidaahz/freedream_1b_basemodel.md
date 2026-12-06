# Digilidaahz/Freedream_1B_BaseModel

## Resumen

Freedream 1B es un modelo de lenguaje decoder-only de aproximadamente 977 millones de parametros entrenado desde cero por un desarrollador individual (Digilidaahz) en una unica GPU NVIDIA RTX 5080 de 16 GB. El modelo se distribuye como base model, sin ajuste de instrucciones por defecto, y su proposito declarado es la investigacion sobre modelos de lenguaje pequenos, el fine-tuning para tareas concretas y el uso educativo. Emplea una arquitectura transformer clasica con RoPE, SwiGLU y embeddings atados por pesos, junto con un tokenizador BPE propio de 32.001 tokens.

El repositorio agrupa varias instantaneas de entrenamiento segun el numero de tokens vistos: 7B, 20B, 24B y 50B. La version de 20B se presenta como la que alcanza aproximadamente el punto optimo de Chinchilla para 1B de parametros, con una perdida final en torno a 2,6, y sirve de base para los modelos ajustados Freedream-1B-Instruct-V1 y V1.1. La version de 50B introduce un dataset mixto con Stack-v3, matematicas, FineWeb-Edu y DCLM-Edu, y esta previsto continuar su entrenamiento hasta 100B tokens para alimentar una futura version Instruct-V3.

Su relevancia actual es fundamentalmente metodologica: demuestra que es posible entrenar un modelo de ~1B de parametros desde cero en hardware de consumo, con precision FP8 y AdamW de 8 bits, y publicar los checkpoints intermedios. No obstante, el propio autor advierte que no es adecuado para razonamiento matematico complejo ni para generacion de codigo en produccion, y la licencia incluye restricciones de marca que condicionan su reutilizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (RoPE, SwiGLU, weight tying) |
| Parametros totales | 977.300.992 (~977M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | No disponible (no se publican GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | CreativeML OpenRAIL-M, con clausula adicional de nombre reservado y marca "Freedream" |
| Formato de pesos | PyTorch (repo de 17,7 GB); no se indica safetensors ni GGUF |
| Capas | 24 |
| Dimension oculta | 1792 |
| Cabezas de atencion | 16 |
| Dimension por cabeza | 112 |
| Dimension FFN | 4736 |
| Vocabulario | 32.001 tokens (tokenizer_v2); tokenizer_v1 para las versiones de 7B y 20B tokens |
| Precision de entrenamiento | FP8 (la version de 7B tokens en bf16) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only convencional con 24 capas, dimension oculta de 1792, 16 cabezas de atencion de dimension 112 y FFN de 4736 con activacion SwiGLU. Usa codificacion posicional rotatoria (RoPE) y ata los embeddings de entrada y salida (weight tying), lo que reduce el recuento de parametros hasta los ~977M. El tokenizador es un BPE propio con vocabulario de 32.001 tokens; la version v2 corrige el problema de la version v1, en la que el caracter `{` se tokenizaba como token desconocido, algo especialmente problematico para codigo y JSON.

El entrenamiento se realizo en una sola RTX 5080 de 16 GB bajo WSL2 (Ubuntu 24.04), con precision FP8 (bf16 en la primera version de 7B tokens), optimizador AdamW de 8 bits, batch size de 1 y acumulacion de gradientes de 16, lo que da 65.536 tokens efectivos por paso. El dataset declarado ronda los 45B tokens e incluye FineWeb-Edu, Cosmopedia, FineMaths y TinyBrain; la version de 50B tokens anade Stack-v3, datasets de matematicas, FineWeb-Edu y DCLM-Edu. No se menciona RLHF, DPO ni ninguna fase de alineacion: todos los checkpoints publicados son base models.

## Capacidades

- Generacion de texto en ingles con fluidez moderada en las versiones de 20B tokens o superiores.
- Modelado de lenguaje autoregresivo puro; no hay modo de razonamiento explicito ni etiquetas think.
- Capacidad limitada de seguir instrucciones: el autor indica que no esta ajustado para instrucciones por defecto.
- Razonamiento logico basico mejorado en la version de 20B tokens respecto a la de 7B.
- Matematicas y codigo: solo de forma incidental; la version de 50B tokens incorpora datos de Stack-v3 y matematicas, pero el autor desaconseja su uso general en esas areas.
- Multilingue: unicamente ingles declarado.
- Tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponibles de forma nativa.
- Vision o audio: no soportados.

## Casos de uso

- Investigacion academica sobre modelos pequenos: sirve como punto de partida reproducible para estudiar el efecto del numero de tokens vistos (7B, 20B, 24B, 50B) sobre la perdida y la calidad del texto, ya que se publican varios checkpoints intermedios de la misma arquitectura.
- Fine-tuning supervisado para tareas de dominio: al ser un base model de ~977M, se puede ajustar con SFT sobre datasets pequenos en una GPU de consumo, siempre que se respete la atribucion exigida por la licencia.
- Experimentos educativos de entrenamiento desde cero: la model card documenta hiperparametros concretos (FP8, AdamW 8-bit, acumulacion 16, 65.536 tokens por paso) utiles para replicar el pipeline en hardware similar.
- Generacion de texto creativo en ingles con contexto corto: con 4096 tokens de ventana puede redactar parrafos y continuaciones narratives, aunque con riesgo de errores factuales.
- Prototipado de pipelines de inferencia: permite probar integraciones con text-generation-inference o PyTorch antes de migrar a modelos mayores, dado su bajo coste de computo.
- Estudio de tokenizadores BPE: la comparacion entre tokenizer_v1 y tokenizer_v2 (correccion del token `{`) ofrece un caso practico para analizar el impacto del vocabulario en tareas de codigo y JSON.
- Base para destilacion o experimentos de alineacion: al no estar ajustado, es un sustrato limpio para aplicar DPO o RLHF y medir el efecto sobre un modelo de 1B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida final de la version de 20B tokens, en torno a 2,6, sin detallar el conjunto de evaluacion ni la tokenizacion empleada para calcularla.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 2 GB para los pesos (~977M parametros) mas memoria para el contexto de 4096 tokens y el estado de activaciones; en la practica, entre 3 y 5 GB.
- VRAM estimada en FP32: en torno a 4 GB solo para pesos, mas overhead.
- GPU recomendadas: cualquier GPU con 8 GB o mas; una RTX 3060, RTX 4060 o RTX 5080 es suficiente. Para entrenamiento o fine-tuning, se recomienda al menos 16 GB, como la RTX 5080 usada por el autor.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 8 GB o mas.
- Opciones de despliegue: PyTorch nativo e integracion con text-generation-inference (segun los tags del repositorio). No se han publicado pesos GGUF, por lo que llama.cpp u Ollama requeririan conversion manual.
- Latencia y throughput: no disponibles. El autor no publica mediciones de tokens por segundo ni de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Freedream 1B | ~977M | 4096 | CreativeML OpenRAIL-M + restriccion de marca | Hugging Face (86 descargas) | Base model, solo ingles, sin benchmarks |
| TinyLlama 1.1B | 1,1B | 2048 | Apache 2.0 | Hugging Face, ampliamente adoptado | Entrenado con 3T tokens, version chat disponible |
| Llama 3.2 1B | 1,24B | 128k | Llama 3.2 Community License | Hugging Face, Meta | Instruido, multilingue, tool calling |
| Qwen2.5 0.5B | 0,49B | 32k | Apache 2.0 | Hugging Face, Alibaba | Multilingue, version instruct disponible |

La comparativa muestra que Freedream 1B compite en tamano con TinyLlama y Llama 3.2 1B, pero con un presupuesto de entrenamiento mucho menor (45B tokens frente a billones) y sin fase de instruccion. Su ventaja es la transparencia del proceso y los checkpoints intermedios; su desventaja es la ausencia de benchmarks, el soporte unicamente en ingles y una licencia mas restrictiva que Apache 2.0.

## Limitaciones y advertencias

- No esta ajustado para instrucciones: puede generar texto incoherente o alucinado si se usa como asistente conversacional.
- Ventana de contexto limitada a 4096 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- El autor desaconseja explicitamente su uso para matematicas complejas y codigo, incluso en la version de 50B tokens.
- Riesgo elevado de errores factuales, especialmente en la version de 7B tokens, y conocimiento limitado a la fecha de corte de los datos de entrenamiento.
- No apto para aplicaciones medicas, legales o de seguridad critica.
- Licencia CreativeML OpenRAIL-M con clausulas adicionales: prohibicion de usar el nombre "Freedream" o variantes en obras derivadas, cuantizaciones o fine-tunes sin permiso escrito, y obligacion de mostrar "Built with Freedream" o "Based on Freedream" con enlace al repositorio original.
- El incumplimiento de las clausulas de marca puede dar lugar a solicitudes de retirada en Hugging Face y acciones legales segun el autor.
- No se publican pesos en formato GGUF ni cuantizaciones oficiales, lo que limita el despliegue en entornos de bajo consumo sin conversion manual.
- El repo ocupa 17,7 GB, probablemente por incluir multiples checkpoints y estados del optimizador; conviene revisar que archivos se descargan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Digilidaahz/Freedream_1B_BaseModel
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
