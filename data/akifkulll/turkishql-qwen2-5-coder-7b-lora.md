# akifkulll/turkishql-qwen2.5-coder-7b-lora

## Resumen

TurkishQL es un adaptador LoRA sobre Qwen2.5-Coder-7B-Instruct, desarrollado por el equipo SQLinguistics (publicado por el usuario akifkulll) en el marco del proyecto final SWE015. Su proposito es convertir preguntas de negocio en turco en consultas SQLite ejecutables sobre un esquema sintetico de una cadena de cafeterias y panaderias. No es un modelo de proposito general, sino un artefacto de investigacion acotado a un dominio concreto y a un pipeline de prompting especifico.

El adaptador se entrena sobre 1.285 pares sinteticos pregunta-SQL generados a partir de 80 plantillas, con validacion de ejecucion de cada consulta. La relevancia actual es metodologica: el autor publica resultados medidos con rigor (test de McNemar incluido) que muestran una mejora en precision de ejecucion relajada de 78,3 % a 83,3 %, pero sin significacion estadistica, y por ello el producto TurkishQL sigue usando el modelo base. Es un ejemplo de publicacion honesta de un fine-tuning que no supera de forma concluyente a su linea base.

El modelo base Qwen2.5-Coder-7B-Instruct aporta la arquitectura transformer densa de 7.600 millones de parametros con contexto de 32.768 tokens; el adaptador anade unos pocos millones de parametros entrenables (rango 16) sobre las proyecciones de atencion y MLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 7.600 millones (modelo base) + adaptador LoRA de rango 16 (tamano del repo: 0,2 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-Coder-7B-Instruct) |
| Tipos de cuantizacion | no disponible en la model card; al ser LoRA en safetensors, admite combinacion con el base en bf16, fp16 o cuantizado (GGUF/AWQ) segun el runtime |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only denso con atencion causal estandar y RoPE. El LoRA usa rango r=16, alpha=32 y dropout 0,05 sobre todas las proyecciones de atencion y MLP, con learning rate 1e-4 y scheduler coseno, una epoca (81 pasos), batch efectivo 16, precision bf16 y calculo de perdida unicamente sobre la respuesta SQL. El entrenamiento completo se ejecuto en una NVIDIA A100 de 40 GB (Google Colab) en 14,7 minutos, con perdida de validacion que bajo de 0,0065 a 0,0053.

Los datos de entrenamiento son 1.285 pares sinteticos pregunta-SQL en turco (142 de validacion) generados desde 80 plantillas rellenadas con valores de una base de datos SQLite sintetica de una cadena de cafeteria y panaderia. El 15 % de las preguntas se generaron sin caracteres turcos y el 8 % con erratas deliberadas. Cada SQL fue ejecutado y verificado. Se eliminaron pares similares al conjunto de test (Jaccard de raiz de pregunta >= 0,5 o similitud de forma SQL >= 0,91). No hay datos personales reales. El adaptador esta disenado para usarse junto al prompt del pipeline TurkishQL (esquema enlazado, glosario de negocio, pistas de valores, pistas de fecha y ejemplos dinamicos few-shot).

## Capacidades

- Generacion de consultas SQLite a partir de preguntas de negocio en turco, dentro del dominio del esquema sintetico de cafeteria y panaderia.
- Robustez parcial ante ausencia de caracteres turcos y ante erratas en la pregunta (entrenado explicitamente con esas variantes).
- Seguimiento de reglas de negocio inyectadas en el prompt: por ejemplo, considerar solo pedidos completados o comparar con el mismo periodo del ano anterior.
- Uso de ejemplos few-shot dinamicos proporcionados por el pipeline TurkishQL.
- Generacion de texto conversacional (heredada del modelo base), aunque el adaptador esta optimizado para text-to-SQL.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Consultas analiticas internas sobre el esquema sintetico de cafeteria y panaderia: el adaptador traduce preguntas de negocio en turco a SQLite ejecutable, adecuado para prototipos de analitica conversacional en ese dominio.
- Evaluacion de pipelines text-to-SQL: sirve como punto de comparacion medido frente al modelo base dentro del mismo prompt y servidor vLLM, util para investigacion sobre fine-tuning de bajo rango.
- Generacion de SQL con tolerancia a erratas: al haberse entrenado con un 8 % de preguntas con typos y un 15 % sin caracteres turcos, es apropiado para entornos donde los usuarios escriben rapido o desde teclados sin caracteres turcos.
- Docencia y reproduccion de experimentos: el codigo, el generador de datos y la evaluacion estan publicados, lo que permite reproducir el entrenamiento (14,7 minutos en A100 40 GB) y el analisis estadistico.
- Base para fine-tunings de dominio en turco: el adaptador y su pipeline de prompt sirven de plantilla para adaptar Qwen2.5-Coder a otros esquemas SQLite con glosarios de negocio propios.
- Verificacion de SQL en modo lectura: integrable en un flujo donde las consultas generadas se validan y ejecutan en solo lectura antes de devolver resultados, tal como hace el producto TurkishQL.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un test turco de 60 preguntas, precision de ejecucion, mismo servidor vLLM (bf16, NVIDIA A100 80 GB), temperatura 0, codigo final congelado (medido el 2026-12-05):

| Modelo | Metodo | EX estricta | EX relajada | Ejecutable | Latencia p50 |
|---|---|---|---|---|---|
| Qwen2.5-Coder-7B (base) | pipeline TurkishQL | 66,7 % | 78,3 % | 100 % | 0,67 s |
| + este LoRA | pipeline TurkishQL | 68,3 % | 83,3 % | 96,7 % | 0,76 s |
| Qwen2.5-Coder-7B (base) | zero-shot | 23,3 % | 31,7 % | 65,0 % | 0,45 s |
| + este LoRA | zero-shot | 26,7 % | 33,3 % | 55,0 % | 0,51 s |

Por dificultad (pipeline TurkishQL, base -> LoRA): facil 80,0 -> 86,7; medio 77,8 -> 74,1; dificil 38,9 -> 44,4. El autor reporta 5 preguntas corregidas y 4 rotas, con test exacto de McNemar p = 1,0, por lo que la diferencia no es estadisticamente significativa.

## Requisitos de hardware

- VRAM para inferencia: el adaptador en safetensors ocupa 0,2 GB; sumado al modelo base Qwen2.5-Coder-7B-Instruct, se requiere aproximadamente 15-16 GB en bf16/fp16 y en torno a 5-6 GB con cuantizacion de 4 bits del base.
- GPU recomendadas: el autor uso una NVIDIA A100 80 GB para la evaluacion con vLLM; una A100 40 GB basto para el entrenamiento del LoRA. Para inferencia en bf16 son suficientes GPUs de 24 GB (RTX 4090, L4, A10G).
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 y en GPUs de 8-12 GB si se cuantiza el modelo base a 4 bits, siempre que el runtime soporte LoRA sobre pesos cuantizados.
- Despliegue: el autor documenta vLLM con `--enable-lora --max-lora-rank 16 --lora-modules turkishql-ft=...`; tambien es viable con PEFT + transformers, y con llama.cpp/Ollama si se fusiona o convierte el adaptador al formato correspondiente (no documentado por el autor).
- Latencia: p50 de 0,76 s con el pipeline TurkishQL en A100 80 GB (frente a 0,67 s del base); 0,51 s en zero-shot (frente a 0,45 s del base). No se publica throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EX relajada (test TurkishQL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este LoRA (TurkishQL) | 7.600 M + LoRA r=16 | 32.768 | 83,3 % (pipeline) | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen2.5-Coder-7B-Instruct (base) | 7.600 M | 32.768 | 78,3 % (pipeline) | Apache 2.0 | Hugging Face |
| Alternativas genericas text-to-SQL en turco | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados que permitan comparar este adaptador con otros modelos text-to-SQL en turco sobre el mismo test; la unica comparacion medida es contra su modelo base.

## Limitaciones y advertencias

- Entrenado sobre datos generados por plantillas: aprende las reglas de negocio del proyecto (solo pedidos completados, mismo periodo del ano anterior) pero tambien sobreaplica habitos de plantilla, como anadir `status = 'Tamamlandı'` o `is_active = 1` donde no corresponde, o devolver columnas de mas.
- Especifico de un unico esquema SQLite sintetico; no es un modelo general de text-to-SQL en turco.
- Funciona mejor con el prompt del pipeline TurkishQL; sin el, la tasa de consultas ejecutables cae (55,0 % en zero-shot frente a 96,7 % con pipeline).
- La mejora frente al modelo base no es estadisticamente significativa (McNemar p = 1,0); el producto TurkishQL usa el modelo base.
- La tasa de consultas ejecutables con el adaptador (96,7 %) es inferior a la del base (100 %) en el pipeline, lo que introduce riesgo de errores de sintaxis o de referencia.
- El SQL generado debe validarse y ejecutarse en modo solo lectura antes de usarse en produccion.
- Riesgo de alucinacion de tablas, columnas o valores no presentes en el esquema si el prompt no los delimita con claridad.
- Licencia Apache 2.0 en el adaptador, pero conviene verificar la licencia y condiciones del modelo base Qwen2.5-Coder-7B-Instruct para uso comercial.
- No se documentan sesgos especificos mas alla de los derivados de los datos sinteticos y del dominio acotado.

## Enlaces

- Hugging Face: https://huggingface.co/akifkulll/turkishql-qwen2.5-coder-7b-lora
- Codigo, generador de datos y evaluacion: https://github.com/ata-sesli/llm-term-project
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
