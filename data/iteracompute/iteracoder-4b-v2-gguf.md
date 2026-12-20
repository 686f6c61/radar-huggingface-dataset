# IteraCompute/IteraCoder-4B-v2-GGUF

## Resumen

IteraCoder-4B-v2-GGUF es la versión cuantizada en formato GGUF del modelo IteraCoder-4B-v2, desarrollado por IteraCompute a partir del modelo base Qwen/Qwen3.5-4B. Se trata de un modelo de generación de texto orientado a programación y uso de herramientas (tool calling), afinado mediante RLVR (Reinforcement Learning with Verifiable Rewards) y pensado para despliegue en entornos con recursos limitados: GPU de 4 GB o portátiles con 8 GB de memoria unificada.

El modelo cuenta con 4.326.350.848 parámetros y se distribuye en tres cuantizaciones GGUF (Q4_K_M, Q6_K y Q8_0), con un tamaño que va de 2,62 GiB a 4,29 GiB. La propuesta de valor es ofrecer capacidades de agente de código en hardware de gama baja mediante Ollama, LM Studio o llama.cpp, con una mejora declarada de +13,88 puntos porcentuales en Pass@1 frente al modelo base y una reducción del 73,54 % en tokens de razonamiento intermedio.

El modelo está liberado bajo licencia Apache 2.0 y soporta inglés y chino. Es relevante ahora porque demuestra que un modelo de 4B afinado específicamente para código y tool-use puede igualar o superar a bases de mayor tamaño sin ajustar en tareas deterministas de programación, todo ello ejecutable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B, con modo de razonamiento con etiquetas think) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de llama-server) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | Ingles (en), Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors disponible en el repo base IteraCompute/IteraCoder-4B-v2) |

## Arquitectura y entrenamiento

El modelo es una adaptación del base Qwen/Qwen3.5-4B, un transformer de 4B parámetros con modo de razonamiento explícito (etiquetas think). IteraCompute aplicó un proceso de post-entrenamiento denominado RLVR (Reinforcement Learning with Verifiable Rewards), orientado a tareas de programación, matemáticas algorítmicas y uso estructurado de herramientas. El modelo base se distribuye en tres formatos: BF16 nativo (8,68 GiB en dos shards), FP8 (5,36 GiB, formato E4M3 con bloques 128×128) y GGUF.

El ajuste se centró en tres ejes verificables: reducción de la verbosidad en el razonamiento intermedio (los tokens de pensamiento bajan de 455,1 a 120,4 de media, un -73,54 %), cierre limpio de las etiquetas think (del 69,44 % al 97,22 %) y mejora en tareas ejecutables de Python/SWE (+16,67 pp). La cuantización GGUF se realizó con IteraCompute como cuantizador, manteniendo los tres niveles estándar de llama.cpp.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento explícito (etiquetas think).
- Generación de código Python y tareas de ingeniería de software (SWE): el modelo declara un 41,67 % de Pass@1 en 12 tareas ejecutables.
- Matemáticas algorítmicas y de sistemas: 66,67 % de Pass@1 en 12 tareas.
- Uso estructurado de herramientas (tool calling / function calling): 100 % (12/12) en el benchmark determinista del autor.
- Capacidades de agente y razonamiento multi-paso, orientadas a flujos de código y automatización.
- Soporte multilingüe limitado a inglés y chino.
- Compatible con endpoints OpenAI (etiqueta endpoints_compatible) y con servidores locales vía llama.cpp/llama-server.
- Integración con IteraBot Desktop (asistente de escritorio del ecosistema IteraCompute).

## Casos de uso

- Asistente de código en local para portátiles de 8 GB: con la cuantización Q4_K_M (2,62 GiB) el modelo cabe en memoria unificada y permite autocompletado y generación de funciones en editores vía Ollama o LM Studio, sin depender de la nube.
- Agente de tool calling en pipelines de automatización: el 100 % de acierto en las 12 tareas de tool-use lo hace adecuado para orquestar llamadas a APIs y funciones estructuradas en flujos de CI/CD o scripts de operaciones.
- Generación de código en producción con presupuesto de latencia ajustado: la reducción del 73,54 % en tokens de razonamiento y la mejora de 2,58× en latencia media (12,71 s frente a 32,75 s en BF16) lo hacen viable para tareas síncronas de generación de parches o snippets.
- Resolución de problemas algorítmicos y matemáticos en entornos educativos o de evaluación: el 66,67 % en tareas de matemáticas de sistemas permite usarlo como tutor o generador de soluciones con verificación.
- Servidor local compatible con OpenAI para prototipado de aplicaciones: el ejemplo de llama-server con `-c 32768` y `--jinja` permite exponer el modelo en localhost y conectar clientes que esperan la API de OpenAI.
- Asistente integrado en escritorio (IteraBot): el modelo está diseñado para alimentar el harness de IteraCompute, ofreciendo un asistente de código y automatización sin conexión.
- Evaluación comparativa de cuantizaciones en hardware modesto: al ofrecer Q4_K_M, Q6_K y Q8_0 con tamaños y hashes SHA-256 publicados, permite medir el compromiso precisión/latencia en GPUs de 4, 6 y 8 GB.

## Benchmarks y rendimiento

Resultados del benchmark determinista del autor (`IteraCoder-36-Deterministic-Eval-v1`, BF16 fusionado, `do_sample=False`, `max_new_tokens=768`):

| Metrica | Base Qwen3.5-4B | IteraCoder-4B-v2 | Delta |
|---|---|---|---|
| Pass@1 global (36 tareas) | 55,56 % | 69,44 % | +13,88 pp |
| Python / SWE ejecutable (12 tareas) | 25,00 % | 41,67 % | +16,67 pp |
| Matematicas algoritmicas / sistemas (12 tareas) | 41,67 % | 66,67 % | +25,00 pp |
| Tool-use estructurado (12 tareas) | 100,00 % | 100,00 % | +0,00 pp |
| Precision en nivel rapido (14 tareas) | 78,57 % | 92,86 % | +14,29 pp |
| Precision en nivel profundo (22 tareas) | 40,91 % | 54,55 % | +13,64 pp |
| Tasa de cierre limpio de etiquetas think | 69,44 % | 97,22 % | +27,78 pp |
| Tokens think medios en nivel rapido | 321,4 | 50,1 | -84,40 % |
| Tokens think medios en nivel profundo | 540,2 | 165,2 | -69,42 % |
| Tokens think medios globales (36 tareas) | 455,1 | 120,4 | -73,54 % |
| Latencia media en BF16 fusionado | 32,75 s | 12,71 s | 2,58× mas rapido |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos anteriores provienen exclusivamente del benchmark propio del autor.

## Requisitos de hardware

- VRAM estimada para inferencia:
  - Q4_K_M (2,623 GiB / 2,82 GB): GPU de 4 GB o Mac/portatil de 8 GB.
  - Q6_K (3,318 GiB / 3,56 GB): GPU de 6-8 GB o Mac de 8-16 GB.
  - Q8_0 (4,294 GiB / 4,61 GB): GPU de 8 GB o Mac de 16 GB (paridad casi sin perdida con BF16).
- GPU recomendadas: el autor cita RTX 3060 12G y RTX 4060 Ti 16G para BF16, RTX 4060 y L4 para FP8; para GGUF basta una GPU de 4 GB o un portatil de 8 GB.
- Cabe en GPU de consumo: si, en cualquier GPU con 4 GB o mas para Q4_K_M, y en Apple Silicon de 8 GB.
- Opciones de despliegue: Ollama (`ollama run hf.co/IteraCompute/IteraCoder-4B-v2-GGUF:Q4_K_M`), LM Studio, llama.cpp (`llama-server -hf ... -c 32768 -ngl 99 --jinja`) y endpoints compatibles con la API de OpenAI. Para el modelo en BF16/FP8, vLLM, SGLang y Transformers.
- Latencia y throughput: el autor reporta 12,71 s de latencia media en BF16 fusionado frente a 32,75 s del base (2,58×); no se proporcionan cifras de throughput en tokens/s para las cuantizaciones GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 (benchmark autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-4B-v2-GGUF | 4,33B | 32.768 | 69,44 % (36 tareas) | Apache 2.0 | GGUF (Q4_K_M, Q6_K, Q8_0) |
| Qwen/Qwen3.5-4B (base) | 4B aprox. | no disponible | 55,56 % (36 tareas) | Apache 2.0 (segun repo base) | BF16 y cuantizaciones |
| IteraCoder-4B-v2 (BF16) | 4,33B | 32.768 | 69,44 % | Apache 2.0 | safetensors, FP8 |
| Bases sin ajustar de 27B y 35B | 27B / 35B | no disponible | inferior localmente segun el autor | variable | no disponible |

La comparativa se basa unicamente en las afirmaciones del autor en la model card ("Beats Un-Tuned 27B & 35B Bases Locally"); no se dispone de datos independientes ni de resultados propios de los modelos de 27B y 35B mencionados.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se proporcionan tasas de alucinacion; el modelo es de 4B y su uso en codigo debe ir acompañado de tests y verificacion.
- Limitaciones de contexto e idioma: solo ingles y chino; el contexto de 32.768 tokens es el valor del ejemplo de llama-server y puede verse reducido en cuantizaciones con ventana efectiva menor.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen/Qwen3.5-4B, por lo que conviene verificar las condiciones heredadas del base.
- Caveats para produccion: los benchmarks son propios del autor y no han sido verificados de forma independiente; la cuantizacion Q4_K_M introduce perdida de precision respecto a BF16; el modelo esta orientado a codigo y tool-use, no a tareas generales de conocimiento; el repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de comunidad.
- La fecha de creacion en el Hub (2026-12-20) es posterior a la fecha de consulta habitual y debe tratarse con cautela.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/IteraCompute/IteraCoder-4B-v2-GGUF
- Repositorio base BF16: https://huggingface.co/IteraCompute/IteraCoder-4B-v2
- Repositorio FP8: https://huggingface.co/IteraCompute/IteraCoder-4B-v2-FP8
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Coleccion IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- API de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
