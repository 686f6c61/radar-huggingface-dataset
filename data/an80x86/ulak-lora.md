# an80x86/ulak-lora

## Resumen

Ulak LoRA es un adaptador LoRA publicado por el usuario an80x86 sobre el modelo base `google/gemma-4-E2B-it`, diseñado específicamente para mejorar la selección de herramientas (tool calling) a partir de lenguaje informal de comerciantes turcos. Forma parte de Ulak, una aplicación de contabilidad offline-first para Android e iOS destinada a pequeños negocios, en la que el modelo se ejecuta íntegramente en el teléfono mediante llama.cpp.

El adaptador se distribuye como LoRA en formato GGUF y se aplica en tiempo de carga sobre la cuantización Q4_K_M del modelo base, sin modificar el archivo del modelo. Está entrenado con el formato y el system prompt propios de la aplicación (unos 4.100 tokens), por lo que no es un adaptador genérico de turco ni de tool calling: fuera de ese contexto aporta poco o ningún beneficio.

Su relevancia radica en la demostración de un caso de uso muy acotado: llevar un modelo de 2B parámetros a un dispositivo móvil (Samsung Galaxy A35 o Mac con Metal) y lograr una precisión alta en selección de herramientas mediante un LoRA de 46 MB entrenado con unos 3.700 ejemplos sintéticos, sin datos reales de clientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 32) sobre modelo base transformer denso `google/gemma-4-E2B-it` |
| Parametros totales | 46 MB de tamaño de adaptador; parámetros del adaptador no detallados. Parámetros del modelo base no disponibles en la información proporcionada |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el system prompt de la aplicación ocupa aproximadamente 4.100 tokens) |
| Tipos de cuantizacion | Adaptador distribuido en GGUF sobre modelo base cuantizado en Q4_K_M; entrenado en bf16 |
| Idiomas soportados | Turco (tr) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (LoRA en llama.cpp); archivo `ulak-lora2.gguf` |

## Arquitectura y entrenamiento

El adaptador es un LoRA con rango 16 y alpha 32, entrenado durante 1 época en precisión bf16 con aproximadamente 3.700 ejemplos sintéticos. Se aplica sobre el modelo base `google/gemma-4-E2B-it` en su versión Q4_K_M (archivo `gemma-4-E2B-it-Q4_K_M.gguf` de `unsloth/gemma-4-E2B-it-GGUF`, SHA-256 `740185b21d22ceb83a11c3aa62ad5842ef32c70f6096d756bbee85a1e4ec34b8`), y el adaptador no toca las tablas de embeddings, por lo que funciona sin cambios con versiones del modelo base con vocabulario podado.

Los datos de entrenamiento son frases sintéticas generadas por modelos más grandes a partir de los esquemas de herramientas y reglas de decisión de la aplicación, filtradas con el parser, la gramática y la capa de decisión exclusivas de Ulak. No se usó ningún dato real de clientes. La salida del modelo está restringida mediante una gramática GBNF y sigue el formato de etiquetas `tool_call` con JSON. El modelo solo propone la acción; la aplicación calcula los importes desde su propia base de datos y muestra una tarjeta de confirmación antes de escribir nada.

## Capacidades

- Selección de herramientas (tool calling) a partir de lenguaje informal de comerciantes turcos, con salida JSON restringida por gramática GBNF y formato de etiquetas `tool_call`.
- Inferencia en dispositivo mediante llama.cpp, con adaptador LoRA cargado en tiempo de ejecución.
- Instrucciones bizantinas: el adaptador distingue intenciones muy parecidas en turco, como «veresiye yaz» (anotar en cuenta) frente a «fatura_kes» (venta a crédito de mercancía), «ödedi» (cobro) frente a «ödedim» (pago).
- Generación de argumentos de llamada con campos como `cari` (cliente) y `tutar` (importe).
- Compatibilidad con modelo base con vocabulario podado (no modifica embeddings).
- No está diseñado para razonamiento general, matemáticas avanzadas, visión, audio ni conversación multilingüe fuera del turco.

## Casos de uso

- **Contabilidad de pequeño comercio en móvil**: el modelo recibe el system prompt con las herramientas de la aplicación (venta, cobro, gasto, cuenta, presupuesto, entrada de stock, consultas de saldo e informes) y devuelve una llamada JSON; la app valida y confirma con el usuario.
- **Aplicaciones de punto de venta sin conexión**: se ejecuta con llama.cpp en el teléfono (por ejemplo, Samsung Galaxy A35) sin dependencia de la nube, lo que permite operar en locales con conectividad intermitente.
- **Asistentes de voz para comerciantes**: la entrada es texto o voz transcrita con lenguaje coloquial turco, por ejemplo «Ayşe'ye 300 lira veresiye yaz»; el adaptador traduce la frase a la herramienta `veresiye_ekle` con sus argumentos.
- **Diseño de asistentes de nicho con LoRA sobre un modelo de 2B**: sirve como referencia para construir adaptadores pequeños (46 MB) entrenados con unos pocos miles de ejemplos sintéticos y gramática de salida acotada.
- **Prototipado de agentes con tool calling restringido**: el formato de salida con etiquetas `tool_call` y JSON es reutilizable en pipelines donde el modelo solo propone y un parser valida.
- **Investigación sobre datos sintéticos y filtrado por parser**: el flujo descrito (generación sintética, filtrado con parser, gramática y capa de decisión, y conjunto de test nunca mostrado al generador) es replicable para otros dominios.

## Benchmarks y rendimiento

Tests del autor sobre un conjunto de 207 frases de prueba (reservado fuera del entrenamiento; 20 tipos de negocio, jerga, información faltante e intenciones parecidas):

| Metrica | Base Q4_K_M | + `ulak-lora2` |
|---|---|---|
| Elección bruta de herramienta (Samsung Galaxy A35) | 157/185 | 180/185 |
| Elección bruta de herramienta (Mac M3, Metal, seed 42) | 162/185 | 179/185 |
| Argumentos correctos (Mac) | 222/230 | 243/253 |
| Elección final de herramienta tras capa de decisión (Mac) | 204/207 | 207/207 |
| Tiempo medio de respuesta (Mac) | 2,5 s | 2,1 s |

Los resultados brutos cuentan solo los casos en que la herramienta esperada es visible para el modelo; el resultado «final» es el que ve el usuario tras la capa de decisión basada en reglas de la aplicación. En la versión en turco se indica además 279/279 en argumentos con la capa de decisión. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 46 MB; el requisito de VRAM/RAM lo marca el modelo base `gemma-4-E2B-it` en Q4_K_M, cuyas dimensiones exactas no se detallan en la información disponible.
- Se ha probado en un Samsung Galaxy A35 (inferencia en móvil) y en un Mac con chip M3 y Metal.
- No se han publicado requisitos para GPUs de datacenter (A100, H100) ni para tarjetas de consumo (RTX 4090 u otras); no disponible.
- Despliegue: llama.cpp, en concreto `llama-server -m gemma-4-E2B-it-Q4_K_M.gguf --lora ulak-lora2.gguf --jinja`. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia: tiempo medio de respuesta de 2,1 s en Mac M3 con el adaptador (2,5 s sin él); no se detalla throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Idioma | Licencia | Uso previsto |
|---|---|---|---|---|---|
| Ulak LoRA (`ulak-lora2.gguf`) | LoRA sobre Gemma 4 E2B | no disponible | Turco | Gemma | Tool calling restringido para contabilidad de comercio |
| `google/gemma-4-E2B-it` (base sin adaptador) | Modelo base denso | no disponible | Multilingüe | Gemma | Uso general; en el test de Ulak obtiene 157/185 en elección bruta en móvil |
| `unsloth/gemma-4-E2B-it-GGUF` Q4_K_M | Distribución GGUF del modelo base | no disponible | Multilingüe | Gemma | Inferencia cuantizada sobre llama.cpp |

No se dispone de datos de otros adaptadores turcos de tool calling con los que comparar; no disponible.

## Limitaciones y advertencias

- No es un adaptador generalista de turco ni de tool calling: está entrenado con el system prompt de la aplicación Ulak (~4.100 tokens) y sus propias herramientas; con otros prompts o conjuntos de herramientas el beneficio es nulo o mínimo.
- Los datos de entrenamiento son sintéticos y generados por modelos más grandes; pueden heredar sesgos o sesgos lingüísticos de esos generadores.
- El modelo solo propone la llamada; los importes se calculan en la aplicación, y se muestra confirmación antes de escribir. En otros usos sin esa capa de validación aumenta el riesgo de ejecutar acciones erróneas.
- Los resultados de precisión (180/185 brutos, 207/207 finales con capa de decisión) provienen de tests propios del autor y no de benchmarks independientes.
- La licencia Gemma implica cumplir los Gemma Terms of Use y la Prohibited Use Policy; el adaptador es una obra derivada y queda sujeta a esas condiciones.
- Las dimensiones y el contexto del modelo base no se detallan en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/an80x86/ulak-lora
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Prohibited Use Policy de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
