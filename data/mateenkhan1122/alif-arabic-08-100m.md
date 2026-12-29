# Mateenkhan1122/alif-arabic-08-100m

## Resumen

MSSE-100M-Arabic-8 es un modelo de generación de texto en árabe de la familia MSSE (Multi-scale Sparse Expert), desarrollado desde cero por Abdul Mateen (autor del repositorio Mateenkhan1122). Se trata de un modelo base causal de tipo Mixture-of-Experts con 98.550.272 parámetros totales y aproximadamente 61 millones activos por token, construido con 12 capas, dimensión oculta de 512, atención con 8 cabezas de consulta y 2 de clave-valor (GQA) y un vocabulario de 48.000 tokens. Su contexto de entrenamiento fue de 2048 tokens, aunque la configuración soporta hasta 8192.

El modelo resuelve el problema de disponer de un LM árabe pequeño y de código abierto con arquitectura MoE dispersa para investigación y experimentación. Es relevante ahora porque se publica bajo licencia CC-BY-4.0 con pesos en safetensors FP16, lo que permite uso comercial con atribución, y porque forma parte de una familia más amplia (variantes Urdu y otros) con el mismo pipeline de entrenamiento.

No obstante, es un modelo base sin ajuste por instrucciones ni alineación de seguridad, entrenado con un objetivo de 625 millones de tokens y una pérdida reportada de forma aproximada entre 2 y 3. No se han publicado benchmarks. Su uso está orientado a investigación educativa y como punto de partida para fine-tuning, no a producción sin evaluación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con MoE dispersa (12 capas, hidden size 512, GQA 8Q/2KV, RMSNorm, RoPE theta 500.000, embeddings atados) |
| Parametros totales | 98.550.272 |
| Parametros activos | ~61 millones por token |
| Longitud de contexto | 2048 tokens entrenados; máximo configurado 8192 (atención global en capas 3, 7 y 11; ventana deslizante de 4096 en el resto) |
| Tipos de cuantizacion | No disponible (solo se publican pesos FP16 safetensors) |
| Idiomas soportados | Árabe (ar) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal con atención multi-escala: las capas locales usan una ventana deslizante de 4096 tokens y las capas 3, 7 y 11 (contando desde 0) aplican atención global. Cada capa incorpora un experto compartido que siempre se ejecuta y seis expertos enrutados de los que se activan los dos mejores por token, con bloques SwiGLU de tamaño intermedio 512. El enrutador se entrena con una pérdida auxiliar de balanceo de carga con coeficiente 0,01. El desglose de parámetros es: 66.060.288 en expertos, 24.576.000 en el embedding de tokens (atado a la salida), 7.864.320 en atención, 36.864 en routers y 12.800 en normalización. No hay términos de sesgo en las capas lineales.

El entrenamiento se realizó con AdamW (betas 0,9 y 0,95), tasa de aprendizaje pico de 6e-4 con 200 pasos de calentamiento y decaimiento coseno hasta el 10 %, weight decay de 0,1, recorte de gradiente de 1,0 y precisión mixta (bfloat16 o float16). El objetivo era de aproximadamente 4769 pasos con 131.072 tokens por paso, lo que suma unos 625 millones de tokens. Los datos provienen del dataset MSSE-Dataset-Arabic: se extrae el texto de cada registro, se unen campos como instrucción y respuesta con saltos de línea, se tokeniza cada documento terminándolo con `</s>` y se empaqueta en secuencias de longitud fija. No hubo etapa de RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto causal en árabe (modelo base, no ajustado a instrucciones).
- Razonamiento y generación de código o matemáticas: no disponibles de forma fiable al ser un modelo base de 100M sin ajuste.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado de forma nativa.
- Capacidades multilingües: limitadas al árabe; el autor advierte de resultados débiles fuera de ese idioma.
- Capacidad especial: arquitectura MoE dispersa con atención multi-escala (ventana local de 4096 y capas globales), pensada para investigación sobre modelos MoE pequeños.

## Casos de uso

- Investigación sobre MoE pequeños: el modelo permite estudiar el comportamiento de enrutadores con 1 experto compartido y top-2 de 6 expertos en un tamaño manejable (98,5M parámetros), comparando pérdida y uso de expertos frente a modelos densos equivalentes.
- Experimentación educativa: sirve para ilustrar el entrenamiento desde cero de un LM causal en árabe, incluyendo tokenización con vocabulario de 48.000, empaquetado de secuencias y decodificación con muestreo top-k/temperatura.
- Punto de partida para fine-tuning: al ser un modelo base con pesos FP16 y licencia CC-BY-4.0, puede ajustarse con datos específicos de dominio (por ejemplo, texto técnico árabe) para tareas concretas.
- Generación de texto exploratoria en árabe: con prompts cortos y decodificación muestreada (temperatura 0,8 en el ejemplo oficial) puede producir continuaciones de texto para prototipos y demos.
- Estudio de atención multi-escala: las capas globales en posiciones 3, 7 y 11 permiten analizar el impacto de ventanas locales frente a atención global en secuencias de hasta 2048 tokens.
- Base para comparativas de familia: al compartir configuración y semilla de inicialización (1234) con las variantes Urdu de la familia MSSE, permite comparar el efecto del idioma de entrenamiento con la misma arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una pérdida aproximada de 2 a 3, sin métricas de MMLU, HumanEval, GSM8K ni similares, y advierte que la pérdida por sí sola no indica la utilidad o precisión de la salida.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,2 GB de pesos (98,5M parámetros), más overhead de activaciones y caché KV; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre (RTX 3060, RTX 4090, A100, H100); también es viable en CPU.
- Cabe en GPU consumer: sí, en todas las gamas actuales, e incluso en dispositivos integrados.
- Opciones de despliegue: al usar código propio (`model.py`), `AutoModelForCausalLM` no lo carga; el despliegue requiere cargar los pesos con `safetensors` y la clase `ALIF`/`Cfg` del repositorio, junto con el tokenizer MSSE-Tokenizer. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de rendimiento ni de modelos comparables de la misma categoría (LM árabe de ~100M con MoE) en la información disponible. Dentro de la propia familia MSSE existen variantes Urdu (MSSE-100M-Urdu-1 a 8) con la misma arquitectura y objetivo de 625M tokens, pero no se aportan métricas comparativas.

## Limitaciones y advertencias

- Es un modelo base pequeño: puede generar texto falso, repetitivo o incoherente.
- Puede no seguir instrucciones, al no haber recibido ajuste por instrucciones ni alineación de seguridad.
- Riesgo de alucinación elevado y sin evaluación cuantitativa publicada.
- Puede reflejar sesgos, errores o contenido ofensivo presentes en los datos de entrenamiento.
- Entrenado solo en árabe; se esperan resultados débiles en otros idiomas.
- Contexto entrenado de 2048 tokens, aunque la configuración soporte 8192; no se garantiza calidad más allá de 2048.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el autor añade peticiones de uso responsable que no modifican la licencia.
- Fuera de alcance: decisiones médicas, legales, financieras o de seguridad, y cualquier uso donde un error pueda causar daño.
- Requiere código propio del repositorio para cargar el modelo; no es compatible con `AutoModelForCausalLM`.

## Enlaces

- Hugging Face: https://huggingface.co/Mateenkhan1122/alif-arabic-08-100m
- Tokenizer: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Dataset: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Arabic
- Variante de familia (ejemplo): https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1
