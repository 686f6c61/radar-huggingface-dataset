# GeneralReasoning/Relic-Y2K-20B-Base

## Resumen
Relic-Y2K-20B-Base es el checkpoint de pre-entrenamiento del modelo Relic-Y2K-20B de General Reasoning, un transformer denso decoder-only de 20B parámetros entrenado exclusivamente con texto escrito antes del 1 de enero de 2000. Su objetivo es servir de referencia "point-in-time" para investigación que requiere un corte temporal estricto en el corpus, sin contaminación de documentos del siglo XXI.

A diferencia de los modelos estándar, aquí el interés no reside en el rendimiento bruto sino en la pureza del dato: el autor documenta tres defensas contra fugas temporales (clasificador de texto post-1999, búsqueda de términos inexistentes antes de 2000 y auditorías manuales). Se trata además del único de los tres checkpoints abiertos de la familia que no incorpora datos sintéticos generados por modelos modernos, ya que Pheno y Chat sí los usan filtrando el conocimiento posterior a 1999.

Es relevante ahora como pieza para estudiar cómo razonaba un modelo entrenado solo con conocimiento y vocabulario pre-2000, así como punto de partida de la familia Relic-Y2K junto con Pheno (contexto extendido a 131.072 tokens) y Chat (post-entrenamiento con RL). Este checkpoint aporta 4.096 tokens de contexto y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only, atención local/global (cada quinta capa global, resto ventana deslizante de 1.024 tokens), GQA 64 cabezas query / 8 KV, head dim 128, q/k RMSNorm |
| Parametros totales | 20.356.438.400 (20B, dense) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (sin extensión de contexto; la variante Pheno alcanza 131.072) |
| Tipos de cuantizacion | no disponible de forma oficial; al ser bfloat16 safetensors es cuantizable a GGUF/AWQ/GPTQ por herramientas externas |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 40,7 GB, bfloat16), library transformers con código propio `modeling_relic.py` |

Otros datos: 50 capas, RoPE base 1.000.000 en capas globales y 10.000 en capas de ventana deslizante, vocabulario de 131.072 tokens, paso final de pre-entrenamiento 235.300, cutoff de conocimiento 31 de diciembre de 1999.

## Arquitectura y entrenamiento
El modelo sigue un esquema tipo Qwen3 con un calendario de atención local/global mixto: de cada cinco capas, una atiende de forma global y las otras cuatro emplean una ventana deslizante de 1.024 tokens. Esta combinación reduce el coste cuadrático del attention en la mayor parte de la pila mientras mantiene capas globales para información de largo alcance. Usa GQA con 64 cabezas de consulta y 8 de clave-valor, dimensiones de cabeza de 128 y normalización RMSNorm sobre q y k. El tokenizador no añade tokens especiales y no debe insertarse token BOS: el modelo se entrenó sin él.

El entrenamiento partió de cero sobre un billón de tokens de texto filtrado por calidad escrito antes de 2000 (con repeticiones), incluyendo libros de dominio público, web temprana, documentos gubernamentales, literatura científica de acceso abierto y código fuente. La distribución temporal del corpus tiene dos picos (obras antiguas de dominio público y los años 90) y se muestrea con más frecuencia el material más reciente para enfatizar el lenguaje y el conocimiento noventero. Gran parte proviene de documentos escaneados: se puntuó el daño de OCR en ventanas de 1.500 caracteres, se volvió a escanear medio millón de documentos con un modelo OCR y se aplicaron filtros de calidad, repetición y deduplicación.

Para evitar fugas temporales se combinan varias defensas: fechas tomadas de registros de origen (descartando documentos sin fecha), un clasificador entrenado para detectar texto escrito después de 1999 aplicado a cada documento, una búsqueda de términos inexistentes antes de 2000 y auditorías manuales cuyos hallazgos realimentan el clasificador y la lista de términos.

## Capacidades
- Generación de texto en inglés con estilo y vocabulario propios del siglo XX, orientado a continuación de documentos históricos.
- Razonamiento básico y matemáticas elementales (ver benchmarks para las cifras exactas).
- Generación de código, especialmente en el subconjunto evaluado con Perl 5.005 y Python 1.5, aunque con rendimiento muy bajo en las pruebas publicadas.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de visión o audio: al ser un checkpoint base de pre-entrenamiento sin post-entrenamiento, estas competencias no está disponibles.
- Capacidad multilingüe limitada al inglés (único idioma declarado).
- Capacidad especial: corte temporal estricto a 1999 (conocimiento, vocabulario y referencias acotadas), lo que permite experimentos controlados de punto en el tiempo.

## Casos de uso
- Investigación en point-in-time modeling: usar el modelo para evaluar qué sabe una red entrenada solo con datos anteriores a 2000, comparando su conocimiento con modelos contemporáneos sin contaminación del siglo XXI.
- Fine-tuning como base histórica: sirve de checkpoint inicial para adaptarlo a dominios como prensa de los 90, documentación técnica antigua o literatura de dominio público, partiendo de un punto temporal puro.
- Detección y análisis de fuga de datos: al ser el único miembro "vintage" de la familia, permite medir hasta qué punto otros modelos recuerdan acontecimientos posteriores a 1999 y estudiar sesgos de fuga.
- Generación de texto con estilo noventero: continuar informes, noticias o documentos técnicos con una distribución lingüística próxima a la de finales del siglo XX, útil en proyectos de recreación o divulgación histórica.
- Completado de código histórico: completar snippets de Perl 5.005 o Python 1.5 en corpus de estudio o recreación de material antiguo, siempre reconociendo su baja precisión (3,1 en HumanEval-Y2K pass@1).
- Reproducción de experimentos de escalado: al existir tres checkpoints de la misma familia (Base, Pheno, Chat), permite estudiar el impacto de mid-training y post-training con datos controlados temporalmente.
- Línea base de benchmarks: actuar como referencia en suites que comparan modelos entrenados con distintas ventanas de conocimiento, midiendo la evolución de tareas como MMLU o GSM8K antes y después del mid-training.

## Benchmarks y rendimiento
Datos publicados por el autor en su propia suite de evaluación, comparando este checkpoint con Pheno (mismo modelo tras mid-training). Las pruebas de código son adaptaciones de MBPP, HumanEval y CRUXEval a Perl 5.005 y Python 1.5 (pass@1, few-shot).

| Benchmark | Relic-Y2K-20B-Base | Relic-Y2K-20B-Pheno |
|---|---:|---:|
| MMLU | 52,2 | 54,6 |
| ARC-Challenge | 53,8 | 55,4 |
| GSM8K | 49,7 | 57,1 |
| SVAMP | 66,6 | 70,5 |
| MATH-500 | 18,0 | 21,2 |
| MBPP-Y2K (Perl 5.005) | 10,3 | 20,1 |
| HumanEval-Y2K (Perl 5.005) | 3,1 | 9,4 |
| CRUXEval-O (Python 1.5) | 18,2 | 21,0 |

La model card indica que Pheno ofrece una comparación más amplia frente a Talkie y modelos base abiertos modernos. No hay resultados publicados frente a modelos contemporáneos en esta ficha.

## Requisitos de hardware
- VRAM estimada para inferencia: pesos en bfloat16 aproximadamente 40,7 GB (20,36B parámetros), lo que exige al menos 48 GB de VRAM sin cuantizar. En cuantización de 8 bits rondaría los 20-22 GB y en 4 bits alrededor de 11-13 GB, aunque no hay cifras oficiales publicadas.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para bfloat16 a longitud completa (4.096 tokens). Para cuantización de 8 bits, A6000 48 GB o similar; en 4 bits, RTX 4090 24 GB puede encajar con margen.
- ¿Cabe en GPU de consumo? Sí, en RTX 4090 24 GB con cuantización de 4-8 bits; en RTX 3090 24 GB igual. No cabe en VRAM sin cuantizar en GPUs de 16 GB.
- Opciones de despliegue: transformers con `trust_remote_code=True` y el archivo `modeling_relic.py` incluido; paquetes propios para SGLang y vLLM incluidos en el repo; también es compatible con text-generation-inference por los tags del Hub. No se menciona soporte de llama.cpp ni Ollama en la información proporcionada.
- Latencia y throughput estimados: no disponible.

Advertencia técnica: el código estándar de Qwen3 carga los pesos sin errores pero produce salidas incorrectas, porque no implementa el calendario de atención local/global. Hay que usar el código incluido o los paquetes de SGLang/vLLM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento relevante |
|---|---:|---:|---|---|---|
| Relic-Y2K-20B-Base | 20B dense | 4.096 | Apache 2.0 | Hugging Face | MMLU 52,2; GSM8K 49,7 |
| Relic-Y2K-20B-Pheno | 20B dense | 131.072 | Apache 2.0 | Hugging Face | MMLU 54,6; GSM8K 57,1 |
| Relic-Y2K-20B-Chat | 20B dense | 131.072 | Apache 2.0 | Hugging Face | no disponible en esta ficha |
| Talkie (mencionado por el autor) | no disponible | no disponible | no disponible | no disponible | usado como comparación en la card de Pheno |

Los tres modelos Relic-Y2K comparten arquitectura y tamaño, diferenciándose por la etapa de entrenamiento. El autor menciona Talkie como referencia comparativa pero sin cifras en la información disponible; no se dispone de comparación con modelos abiertos contemporáneos en esta ficha.

## Limitaciones y advertencias
- Conocimiento congelado a 1999: ignora por completo cualquier evento, término, tecnología o entidad posterior a esa fecha; no puede usarse para datos actuales.
- Sin post-entrenamiento: no sigue instrucciones, no tiene modo conversacional ni alineación de seguridad; puede generar contenido sesgado o inapropiado propio del corpus antiguo (incluidos sesgos históricos de la web y prensa temprana).
- Riesgo de alucinación alto y no mitigado al ser un modelo base con benchmarks moderados (MMLU 52,2; MATH-500 18,0).
- Código muy débil en las pruebas publicadas (HumanEval-Y2K 3,1; MBPP-Y2K 10,3), lo que desaconseja su uso en generación de código de producción.
- Fuga temporal residual: aunque el autor aplica varias defensas, la documentación reconoce que cada defensa tiene huecos y no garantiza una pureza absoluta.
- Uso de código: no cargar con código Qwen3 estándar, ya que produce salidas incorrectas; requiere `modeling_relic.py` o los paquetes de SGLang/vLLM.
- Tokenizador: no añadir token BOS; el modelo se entrenó sin él.
- Contexto de 4.096 tokens: inadecuado para tareas de documento largo; usar Pheno si se necesita ventana amplia.
- Solo inglés; no hay soporte multilingüe declarado.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero la calidad de un modelo base sin alineamiento exige filtros adicionales en producción.

## Enlaces
- Hugging Face: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Base
- Relic-Y2K-20B-Pheno: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Pheno
- Relic-Y2K-20B-Chat: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat
- Anuncio del autor: https://gr.inc/releases/relic
- Web del desarrollador: https://gr.inc
- Directorio idéntico en el Hub: https://huggingface.co/GeneralReasoning
