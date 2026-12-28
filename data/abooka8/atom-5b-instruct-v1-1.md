# abooka8/ATOM-5B-Instruct-v1.1

## Resumen

ATOM-5B-Instruct-v1.1 es un modelo de generacion de texto e imagen-texto-a-texto derivado de Qwen3.5-4B, publicado por el usuario abooka8 el 28 de diciembre de 2026. Se trata de un ajuste fino (fine-tuning) sobre ATOM-5B-Instruct-v1.0, orientado a razonamiento matematico en ruso e ingles, con especial enfasis en reducir la verbosidad de las soluciones en problemas de matematicas competitivas. La model card declara 4,54 miles de millones de parametros.

El modelo es relevante ahora porque la version 1.1 corrige un problema concreto de eficiencia: repite menos los calculos ya terminados, de modo que un mayor numero de respuestas completas cabe dentro del limite de tokens de generacion. En la evaluacion declarada por el autor sobre 1.780 tareas no vistas en entrenamiento, v1.1 resuelve 1.392 frente a 1.362 de v1.0, con aproximadamente un 10% menos de tokens consumidos. La mejora se concentra integramente en matematicas estilo competicion.

Soporta dos idiomas (ruso e ingles), se distribuye bajo licencia Apache 2.0 en safetensors (FP16) y GGUF (Q8_0), y se sirve mediante Transformers y llama.cpp. La model card documenta que el modo de razonamiento debe desactivarse explicitamente porque la plantilla de chat lo activa por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (clase `Qwen3_5ForConditionalGeneration`; pipeline `image-text-to-text`) |
| Parametros totales | 4,54B (declarado en la model card) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (los ejemplos usan `-c 4096`) |
| Tipos de cuantizacion | FP16 (safetensors), FP32, Q8_0 GGUF; no se publica Q4_K_M para esta version |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Qwen3.5 y se instancia con `Qwen3_5ForConditionalGeneration`, una arquitectura transformer con soporte para entrada de imagen y texto (la model card recomienda usar `--no-mmproj` en llama.cpp, lo que indica que la ruta multimodal no se esta empleando en las pruebas). El autor indica que la model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; estos datos figuran como no disponibles.

El punto de partida es Qwen3.5-4B, sobre el que se encadenan dos ajustes finos instructivos: primero ATOM-5B-Instruct-v1.0 y despues una ejecucion de entrenamiento corta adicional que produce v1.1. El autor describe el cambio como una reduccion de las re-verificaciones de calculos ya concluidos, lo que acorta las soluciones y aumenta la tasa de finalizacion dentro del presupuesto de tokens. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal ni arquitecturas hibridas.

## Capacidades

- Generacion de texto conversacional en ruso e ingles.
- Razonamiento matematico: matematicas de nivel escolar (GSM8K) y matematicas de competicion (MATH).
- Generacion y evaluacion de codigo en tareas de Programacion limitadas (100 tareas evaluadas).
- Procesamiento de imagen y texto en la arquitectura base (pipeline declarado `image-text-to-text`), aunque el autor no documenta evaluaciones de vision y recomienda `--no-mmproj` en llama.cpp.
- Modo de razonamiento configurable: la plantilla de chat arranca en modo pensamiento, activado con etiquetas think, y debe desactivarse explicitamente con `enable_thinking=False` en Transformers o `--reasoning off --reasoning-budget 0` en llama.cpp.
- Generacion determinista verificado en las evaluaciones con decodificacion greedy (`--temp 0`).
- No se documenta soporte explicito de tool calling, function calling, agentes ni multi-step reasoning fuera del modo de pensamiento.

## Casos de uso

- Tutoria de matematicas de competicion en ruso e ingles: el modelo esta optimizado para MATH en estilo olimpiada; con un limite de 1.536 tokens nuevos resuelve 858 de 1.100 tareas evaluadas, y el modo pensamiento permite razonamiento interno antes de responder.
- Resolucion de problemas aritmeticos escolares (GSM8K): con 184 de 200 tareas resueltas, es adecuado para asistencia de tareas de primaria y secundaria con explicaciones breves.
- Enrutamiento de consultas matematicas en pipelines de agentes: el modelo puede servir como sub-modelo de razonamiento cuando se prioriza un consumo bajo de tokens, ya que v1.1 usa un 10% menos de tokens que v1.0 para la misma carga.
- Asistencia conversacional bilingue ruso-ingles: con 287 de 380 tareas de idioma ruso resueltas, es utilizable en soporte y conversacion en estos dos idiomas dentro del contexto probado de 4.096 tokens.
- Evaluacion de codigo en tareas acotadas: con 63 de 100 tareas de codigo resueltas, sirve para asistencia puntual de programacion, no como generador de codigo de produccion.
- Despliegue embebido en CPU o GPU de gama media via llama.cpp: el GGUF Q8_0 (4,48 GB) obtiene 989 de 1.240 tareas frente a 995 de la version F16, sin diferencia estadisticamente significativa, lo que permite ejecutar el modelo en equipos con recursos limitados.
- Comparacion experimental de presupuestos de generacion: el modelo esta documentado con resultados a 768, 1.536 y 3.072 tokens, y es un sujeto util para estudiar la relacion entre limite de tokens y exactitud.

## Benchmarks y rendimiento

Evaluaciones declaradas por el autor. Ambas versiones ejecutadas en F16 con llama.cpp, decodificacion greedy, modo pensamiento desactivado y limite de 1.536 tokens nuevos para matematicas dificiles y 768 para el resto.

Conjunto de confirmacion (1.780 tareas no vistas en entrenamiento):

| Tema | Tareas | v1.0 | v1.1 | Corregidas / perdidas | p (McNemar exacto) |
|---|---:|---:|---:|---:|---:|
| Matematicas dificiles (MATH) | 1.100 | 823 | 858 | 72 / 37 | 0,001 |
| Matematicas escolares (GSM8K) | 200 | 186 | 184 | 1 / 3 | 0,63 |
| Codigo | 100 | 63 | 63 | 0 / 0 | 1 |
| Ruso | 380 | 290 | 287 | 5 / 8 | 0,58 |
| Total | 1.780 | 1.362 | 1.392 | 78 / 48 | 0,0095 |

Otros conjuntos y cuantizaciones:

| Conjunto / configuracion | Tareas | v1.0 | v1.1 | Notas |
|---|---:|---:|---:|---|
| Conjunto anterior | 1.240 | 972 | 995 | 53 / 30, p = 0,015 |
| Conjuntos antiguos | 872 | 695 | 693 | Empate |
| Conjuntos antiguos | 1.075 | 863 | 863 | Empate |
| Limites duplicados con ultima linea forzada | 1.240 | 1.078 | 1.071 | p = 0,48 |
| GGUF Q8_0 v1.1 | 1.240 | — | 989 | Comparado con F16 v1.1: 995 (p = 0,57) |
| GGUF Q4_K_M v1.1 | 1.240 | — | 955 | Inferior a v1.0 en F16 (972); no se publica |
| Recuento corregido (dos primeros conjuntos) | 3.020 | 2.355 | 2.412 | 135 / 78 |

## Requisitos de hardware

- FP16 safetensors: fichero de 9,08 GB, precision probada por el autor. Con margen para activaciones y KV cache, se recomienda como minimo una GPU con 16-24 GB de VRAM.
- Ejecucion en CPU: el ejemplo de Transformers necesita aproximadamente 18 GB de memoria en CPU.
- GGUF Q8_0: 4,48 GB, apto para GPU de consumo con 8-12 GB de VRAM y para equipos con memoria unificada.
- El autor recomienda analisis de precision FP16 o FP32; redondear a BF16 cambio aproximadamente el 0,5% de los tokens predichos.
- Despliegue soportado: Transformers (probado con Transformers 5.27.1 y PyTorch 2.14.1, `attn_implementation="eager"`, `use_kernels=False`) y llama.cpp (`llama-cli`).
- No se documentan opciones de despliegue para vLLM, TGI u Ollama, ni cifras de latencia o throughput.
- La model card senala compatibilidad con endpoints (`endpoints_compatible` en los tags), pero no detalla configuracion.
- No se han facilitado datos de rendimiento para A100, H100 ni RTX 4090; no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento evaluado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ATOM-5B-Instruct-v1.1 | 4,54B | No disponible | MATH 858/1.100; GSM8K 184/200; ruso 287/380; codigo 63/100 | Apache 2.0 | Safetensors, GGUF Q8_0 |
| ATOM-5B-Instruct-v1.0 (modelo base del fine-tuning) | 4,54B | No disponible | MATH 823/1.100; GSM8K 186/200; ruso 290/380; codigo 63/100 | Apache 2.0 | Safetensors, GGUF |
| Qwen3.5-4B (modelo origen de la familia) | 4B | No disponible | No disponible | No disponible | No disponible |

Otros modelos comparables de la misma categoria o tamano no han sido proporcionados en la informacion disponible.

## Limitaciones y advertencias

- El modo de pensamiento se activa por defecto en la plantilla de chat; si no se desactiva explicitamente (`enable_thinking=False` o `--reasoning off --reasoning-budget 0`), el comportamiento y el consumo de tokens difieren de los resultados publicados.
- Los resultados publicados se obtuvieron con decodificacion greedy (`do_sample=False`, `--temp 0`); el rendimiento con muestreo no esta documentado.
- Se recomienda un maximo de un mensaje de sistema y colocarlo en primer lugar; otros formatos no estan validados.
- La mejora de v1.1 frente a v1.0 se limita a matematicas de competicion; en codigo, ruso y matematicas escolares no hay diferencia demostrada, y en ruso se registraron ligeras perdidas (287 frente a 290).
- El propio autor advierte de que su evaluador de matematicas rechaza algunas respuestas correctas escritas en otro orden de factores (por ejemplo, `(x+2)(x+1)` frente a `(x+1)(x+2)`); las tablas reflejan la calificacion original y el recuento corregido se publica aparte.
- Con un limite de 3.072 tokens, las dos versiones empatan en exactitud y v1.1 solo ahorra un 12% de tokens; la ventaja de v1.1 depende del presupuesto de generacion.
- No se publica GGUF Q4_K_M para esta version porque rinde por debajo de v1.0 en F16 (955 frente a 972 de 1.240).
- La cuantizacion a BF16 altera aproximadamente el 0,5% de los tokens predichos.
- El modelo solo cubre ruso e ingles; no hay resultados para castellano ni para otros idiomas.
- No existe informacion sobre sesgos, riesgo de alucinacion en dominios no matematicos, ni sobre el conjunto de datos de entrenamiento.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion por terceros.
- La licencia Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; no se documentan restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abooka8/ATOM-5B-Instruct-v1.1
- Modelo base (v1.0): https://huggingface.co/abooka8/ATOM-5B-Instruct-v1.0
- Modelo origen de la familia, Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Pesos safetensors: https://huggingface.co/abooka8/ATOM-5B-Instruct-v1.1/blob/main/model.safetensors
- GGUF Q8_0: https://huggingface.co/abooka8/ATOM-5B-Instruct-v1.1/blob/main/gguf/ATOM-5B-Instruct-v1.1-Q8_0.gguf
- Sumas de verificacion SHA256: https://huggingface.co/abooka8/ATOM-5B-Instruct-v1.1/blob/main/SHA256SUMS
