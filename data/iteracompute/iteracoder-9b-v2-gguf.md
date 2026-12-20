# IteraCompute/IteraCoder-9B-v2-GGUF

## Resumen

IteraCoder-9B-v2-GGUF es la distribucion cuantizada en formato GGUF del modelo IteraCoder-9B-v2, desarrollado por IteraCompute como un ajuste fino orientado a programacion y uso de agentes sobre la base Qwen/Qwen3.5-9B. El paquete ofrece tres niveles de cuantizacion (Q4_K_M, Q6_K y Q8_0) para ejecutar un modelo de 9.197 millones de parametros en GPUs de consumo desde 8 GB de VRAM o en Macs con Apple Silicon de 16 GB, mediante Ollama, LM Studio o llama.cpp.

El modelo se posiciona como un "flagship" local de codigo y agentes: la model card reporta un Pass@1 del 91,67% en una evaluacion determinista propia de 36 tareas, frente al 52,78% de la base Qwen3.5-9B, lo que supone una mejora de 38,89 puntos porcentuales. Es relevante ahora porque permite ejecutar tareas de generacion de codigo, depuracion y tool calling en hardware modesto sin depender de APIs en la nube.

La ficha se centra en la variante GGUF, pero conviene tener presente que el modelo padre se publica tambien en BF16 (17,98 GiB) y FP8 (11,54 GiB), y que la licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3.5-9B (detalles internos no disponibles) |
| Parametros totales | 9.197.093.888 (aproximadamente 9,2 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explicita; los ejemplos de despliegue usan `-c 32768` (32K) |
| Tipos de cuantizacion | Q4_K_M (5,431 GiB), Q6_K (7,040 GiB), Q8_0 (9,114 GiB) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 23,2 GB con los tres ficheros) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen/Qwen3.5-9B, una arquitectura transformer densa de aproximadamente 9,2 mil millones de parametros. La model card indica que el entrenamiento combina tecnicas de rslora (LoRA de rango reducido), ORPO (optimizacion por preferencias sin modelo de referencia) y RLVR (aprendizaje por refuerzo con recompensas verificables), orientadas a mejorar la generacion de codigo y el comportamiento de agente. No se especifica el numero de tokens de entrenamiento ni la composicion del dataset.

La innovacion principal del paquete es la cuantizacion: los tres ficheros GGUF se generan a partir de los pesos fusionados en BF16 y se acompanan de sumas SHA-256 para verificacion. La model card destaca que la variante Q4_K_M cabe en 8 GB de VRAM dejando margen para contextos de 16K a 32K, y que el modelo esta preparado para integraciones con agentes de IDE como Cursor, Cline, Roo Code u OpenCode. No se mencionan tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y codigo en Python y otros lenguajes, con enfasis en tareas de SWE (ingenieria de software).
- Razonamiento multi-paso y resolucion de problemas de programacion.
- Soporte de tool calling y function calling, segun las etiquetas del repositorio (`tool-use`, `agent`).
- Uso como agente en IDE y entornos de escritorio (IteraBot, Cursor, Cline, Roo Code, OpenCode).
- Conversacion multi-turno (etiqueta `conversational`).
- Capacidades multilingues limitadas a ingles y chino.
- Compatibilidad con endpoints OpenAI a traves de `llama-server --jinja`.
- La model card menciona un "fast-tier thinking" mas corto (-70,1%), aunque no se detalla el mecanismo ni si emplea etiquetas think.

## Casos de uso

- Asistente de codigo en el IDE: el modelo puede integrarse en Cursor, Cline o Roo Code para autocompletar, explicar y refactorizar codigo, aprovechando su soporte de tool calling y su ventana de contexto de hasta 32K en configuraciones de ejemplo.
- Depuracion de Python y tareas SWE: la model card reporta un 91,67% de Pass@1 en 12 tareas ejecutables de Python/SWE, lo que lo hace adecuado para corregir errores y generar parches en pipelines de desarrollo.
- Agente local de escritorio: con IteraBot o llama-server se puede desplegar un asistente que ejecute herramientas locales sin enviar codigo a la nube, util en entornos con requisitos de privacidad.
- Generacion de codigo en CI/CD: mediante la API compatible con OpenAI de llama-server, el modelo puede invocarse desde scripts de integracion continua para revisar diffs o generar tests, siempre que el hardware del runner tenga al menos 8 GB de VRAM.
- Prototipado en portatiles Apple Silicon: la variante Q4_K_M (5,43 GiB) cabe en Macs de 16 GB, permitiendo desarrollar agentes de codigo sin GPU dedicada.
- Educacion y experimentacion: al ser Apache 2.0 y ejecutable en GPUs de consumo, sirve para estudiar tecnicas de ajuste fino (rslora, ORPO, RLVR) y comparar cuantizaciones Q4/Q6/Q8 en tareas de codigo.
- Servicio de API local de bajo coste: la variante Q8_0 (9,11 GiB) ofrece fidelidad cercana a BF16 en GPUs de 12-16 GB, adecuada para servir a un equipo pequeno con vLLM o llama.cpp.

## Benchmarks y rendimiento

La model card incluye resultados de la evaluacion propia `IteraCoder-36-Deterministic-Eval-v1` sobre el modelo padre fusionado en BF16 (`do_sample=False`, `max_new_tokens=768`):

| Metrica | Base Qwen3.5-9B | IteraCoder-9B-v2 | Delta |
|---|---|---|---|
| Overall Pass@1 (36 tareas) | 52,78% | 91,67% | +38,89 pp |
| Python / SWE ejecutable (12 tareas) | 50,00% | 91,67% | +41,67 pp (parcial en la informacion) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Tampoco hay datos de rendimiento especificos para las versiones cuantizadas GGUF; los valores anteriores corresponden al modelo padre en BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M 5,43 GiB, Q6_K 7,04 GiB, Q8_0 9,11 GiB (mas overhead de contexto KV).
- GPU recomendadas segun la model card: RTX 4060/3060 8 GB para Q4_K_M; RTX 3060 12G o RTX 4070 para Q6_K; RTX 4060 Ti 16G para Q8_0.
- Cabe en GPU de consumo: si, desde 8 GB de VRAM con Q4_K_M; en Mac de 16 GB para Q4_K_M y Q6_K, y de 24 GB o mas para Q8_0.
- Opciones de despliegue: Ollama (`ollama run hf.co/IteraCompute/IteraCoder-9B-v2-GGUF:Q4_K_M`), LM Studio, llama.cpp (`llama-server -hf ... --jinja`) y, para el modelo padre, vLLM/SGLang/Transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-9B-v2-GGUF | 9,2B | Hasta 32K en ejemplos | 91,67% Pass@1 en eval propia de 36 tareas | Apache 2.0 | Hugging Face, Ollama, LM Studio |
| Qwen3.5-9B (base) | 9,2B | No disponible | 52,78% Pass@1 en la misma eval | No disponible en la informacion | Hugging Face |
| IteraCoder-9B-v2 (BF16) | 9,2B | No disponible | 91,67% Pass@1 (referencia) | Apache 2.0 | Hugging Face, 17,98 GiB |
| IteraCoder-9B-v2-FP8 | 9,2B | No disponible | No disponible | Apache 2.0 | Hugging Face, 11,54 GiB |

No se dispone de datos de otros modelos de codigo de tamano similar (por ejemplo, familias Qwen2.5-Coder o DeepSeek-Coder) en la informacion proporcionada, por lo que la comparativa se limita a las variantes de la propia familia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al derivar de Qwen3.5-9B y entrenarse principalmente en ingles y chino, es probable un sesgo hacia esos idiomas y culturas.
- Riesgo de alucinacion: no se cuantifica; como todo modelo de codigo, puede generar APIs o funciones inexistentes.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino; el espanol no figura como idioma soportado. La longitud de contexto no se especifica de forma oficial, aunque los ejemplos usan 32K.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones relevantes, siempre que se conserve el aviso de licencia.
- Caveats para produccion: los benchmarks son una evaluacion propia del autor (36 tareas) y no han sido verificados de forma independiente; no hay datos de latencia ni throughput; el repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion todavia muy limitada.
- Las cuantizaciones Q4_K_M y Q6_K introducen perdida de precision frente a BF16; para tareas criticas se recomienda Q8_0 o el modelo padre.

## Enlaces

- Repositorio GGUF: https://huggingface.co/IteraCompute/IteraCoder-9B-v2-GGUF
- Modelo padre BF16: https://huggingface.co/IteraCompute/IteraCoder-9B-v2
- Variante FP8: https://huggingface.co/IteraCompute/IteraCoder-9B-v2-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Coleccion IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Pagina de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
