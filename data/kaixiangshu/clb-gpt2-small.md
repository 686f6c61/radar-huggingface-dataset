# Kaixiangshu/clb-gpt2-small

## Resumen
`Kaixiangshu/clb-gpt2-small` no es un modelo generativo nuevo, sino un conjunto de artefactos de interpretabilidad mecanicista: las bases lexicales contrafactuales (Counterfactual Lexical Basis, CLB) descritas en el articulo "Words as Coordinates: Replacing Sparse Autoencoders with Counterfactual Lexical Bases" de Kaixiang Shu. El repositorio se construye sobre `openai-community/gpt2` (GPT-2 Small) y publica, para distintas capas del transformer, dos tablas de direcciones indexadas por palabra y un backbone lineal ajustado que actuan como diccionario de conceptos lexicales.

Cada bundle corresponde a una combinacion de preset, capa y referencia: `figure1` (capa 1 con 24.576 ventanas y donantes 16/16) y `paper-8x` con referencia `adjacent` en las capas 1 a 12 (196.608 ventanas, donantes 16/1), ademas de un bundle `input` en la capa 11. La propuesta sustituye a los autoencoders dispersos (SAE) como metodo para obtener direcciones interpretables en el espacio de activaciones, usando mediciones contrafactuales sobre ventanas de texto en lugar de reconstruccion dispersa.

Es relevante para investigadores de interpretabilidad que quieran reproducir o auditar el metodo sin reentrenar los diccionarios: el repositorio incluye los pesos archivados en precision original (FP32 para las direcciones, FP64 para el backbone) y shards opcionales de reproduccion con las extracciones congeladas de entrenamiento. No es un checkpoint para generar texto ni para desplegar en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 Small (transformer decoder-only) como modelo base; artefactos CLB con backbone lineal ajustado |
| Parametros totales | No disponible para los artefactos CLB; GPT-2 Small tiene 124 M de parametros en el modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base, GPT-2 Small usa 1024 tokens) |
| Tipos de cuantizacion | No disponible (los artefactos se distribuyen en FP32 y FP64 sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 para las direcciones y el backbone CLB; el modelo base se rige por la licencia de OpenAI GPT-2; el texto de WikiText queda bajo CC BY-SA y GFDL |
| Formato de pesos | safetensors (tamano del repo: 1,9 GB) |

## Arquitectura y entrenamiento
Los artefactos CLB se definen sobre las activaciones internas de GPT-2 Small, con numeracion de capas uno-based, tomadas despues del bloque y antes de la normalizacion final. Para cada capa se calculan dos tablas de direcciones indexadas por palabra (una para donantes propios y otra para donantes de contexto) junto a un backbone lineal ajustado que restringe la combinacion de direcciones. Los bundles disponibles son `figure1` (capa 1, 24.576 ventanas, 16/16 donantes), `paper-8x` con referencia `adjacent` para las capas 1 a 12 (196.608 ventanas, 16/1 donantes) y un bundle `input` en la capa 11 (16/16 donantes) asociado al experimento de reconstruccion de 12 capas.

El entrenamiento se basa en mediciones contrafactuales sobre pasajes muestreados de WikiText-2 y WikiText-103 (raw-v1) de Salesforce, tokenizados para GPT-2. El metodo sustituye a los sparse autoencoders por un diccionario cuyas coordenadas son palabras y cuyas direcciones se derivan de intervenciones contrafactuales; los parametros del backbone y las direcciones se archivan en doble precision (FP64 y FP32 respectivamente) para evitar deriva numerica en la reproduccion. Los shards `reproduction/` contienen las extracciones congeladas de entrenamiento que permiten reconstruir los diccionarios.

## Capacidades
- Extraccion de direcciones interpretables por palabra en las activaciones de GPT-2 Small para capas concretas.
- Sustitucion de SAE como diccionario de conceptos: permite medir la contribucion de una direccion lexical a una activacion lineal sin entrenar un autoencoder.
- Reconstruccion de activaciones capa a capa en el banco de 12 capas (`paper-8x`, 196.608 ventanas).
- Analisis contrafactual: los presets distinguen referencia `input` y referencia `adjacent` para comparar el efecto del contexto.
- Carga selectiva por capa: descarga solo el catalogo, config, vocabulario y tensores de la capa solicitada.
- Reproduccion de experimentos con las extracciones congeladas disponibles en `reproduction/`.
- No genera texto, no hace tool calling, no soporta agentes ni razonamiento multi-paso; no es un modelo desplegable como chatbot o API.

## Casos de uso
- Auditoria de interpretabilidad en GPT-2 Small: cargar un bundle con `CLB.from_pretrained` y analizar que direcciones lexicales explican la activacion de una palabra concreta, como en el ejemplo de la model card (`pine [self]` a +1.083 en la oracion del bosque de la Figura 1).
- Replicacion de resultados del articulo: seleccionar `figure1` o `paper-8x` segun el experimento y fijar `revision=` para documentar la run exacta en un paper o informe.
- Comparacion de metodos: usar las tablas CLB como baseline frente a diccionarios de sparse autoencoders en tareas de descomposicion de activaciones sobre las mismas capas de GPT-2 Small.
- Analisis de sensibilidad al contexto: comparar los bundles con referencia `input` y `adjacent` en la capa 11 para medir como cambia la contribucion de una direccion cuando se usan donantes de contexto frente a donantes propios.
- Reproduccion de diccionarios en entornos aislados: reconstruir el diccionario desde `reproduction/` para verificar reproducibilidad numerica antes de publicar un resultado.
- Investigacion educativa sobre mecanismos internos: usar GPT-2 Small por su bajo coste computacional para ensenar interpretabilidad con un diccionario indexado por palabras en lugar de latentes anonimos.
- Analisis de sesgos lexicales en activaciones: inspeccionar que direcciones lexicales se activan con mayor o menor contexto para estudiar asociaciones sesgadas en un modelo base conocido.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo base GPT-2 Small (124 M de parametros) cabe en aproximadamente 0,5 GB en FP32 y por debajo de 300 MB en FP16; los 1,9 GB del repositorio corresponden al conjunto completo de artefactos y shards, no a la memoria necesaria para cargar una sola capa.
- Carga por capa: segun la model card, al cargar una capa se descargan solo el catalogo, la config, el vocabulario y el fichero de tensores de esa capa, lo que reduce el pico de memoria y de disco frente al repo completo.
- GPU recomendadas: cualquier GPU consumer reciente (por ejemplo RTX 3060, RTX 4090) es suficiente para ejecutar GPT-2 Small y aplicar las direcciones; para lotes grandes de ventanas (196.608 en el preset `paper-8x`) es recomendable una GPU de 24 GB o superior.
- Calcule en CPU: viable para analisis puntuales, aunque los experimentos de 196.608 ventanas requieren aceleracion por GPU.
- Opciones de despliegue: no es un modelo servible via vLLM, llama.cpp, Ollama ni TGI; el uso previsto es con el paquete `clb` desde Python (`from clb import CLB`), cargando GPT-2 Small de forma independiente.
- Latencia y throughput: no disponibles. El cuello de botella previsto es la extraccion de activaciones de GPT-2, no la aplicacion del backbone lineal.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Uso previsto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kaixiangshu/clb-gpt2-small | Artefactos CLB sobre GPT-2 Small | No disponible (base GPT-2 Small, 124 M) | No disponible (heredado, 1024) | Interpretabilidad mecanicista | Apache 2.0 (artefactos) / OpenAI GPT-2 (base) | Hugging Face |
| Diccionarios de sparse autoencoders sobre GPT-2 | SAE (artefactos de interpretabilidad) | No disponible | No aplica | Interpretabilidad mecanicista | No disponible | No disponible |
| openai-community/gpt2 | Transformer decoder-only generativo | 124 M | 1024 | Generacion de texto y fine-tuning | OpenAI GPT-2 | Hugging Face |
| kaixiangshu (autor) otros presets | No disponible | No disponible | No disponible | Interpretabilidad | Apache 2.0 | No disponible |

## Limitaciones y advertencias
- No es un modelo para generar texto ni para usarse como servicio: la tarea declarada es `other` y el pipeline no es de generacion.
- Los artefactos solo cubren GPT-2 Small de `openai-community/gpt2` en el commit `607a30d7`; no son transferibles directamente a otras versiones de GPT-2 ni a modelos de mayor tamano.
- Las direcciones son especificas de capa y de preset: usar una capa o referencia distinta a la fijada en la config produce resultados sin validez documentada.
- La model card no reporta benchmarks, evaluaciones ni numero de idiomas; no hay evidencia publicada de rendimiento en tareas aguas abajo.
- Las mediciones contrafactuales dependen de los muestreos de WikiText-2 y WikiText-103 (raw-v1); cualquier conclusion sobre activaciones esta condicionada por esa distribucion de entrenamiento.
- La licencia de los artefactos es Apache 2.0, pero el modelo base queda bajo la licencia de OpenAI GPT-2 y los pasajes de WikiText bajo CC BY-SA y GFDL: revisar obligaciones de atribucion antes de redistribuir los shards `reproduction/`.
- La numeracion de capas uno-based y la evaluacion de activaciones despues del bloque y antes de la normalizacion final son detalles criticos; un error de una capa invalida el analisis.
- Riesgo de interpretacion excesiva: una direccion lexical activada no implica que el modelo haya "entendido" el concepto; el metodo solo mide la contribucion lineal de la direccion en la activacion analizada.
- El repositorio se actualizo por ultima vez el 18 de diciembre de 2026 y no tiene descargas ni likes registrados, por lo que no hay evidencia de uso comunitario ni de soporte.
- No se ha publicado informacion sobre sesgos especificos del diccionario ni sobre robustez frente a dominios fuera de WikiText.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Kaixiangshu/clb-gpt2-small
- Articulo: https://huggingface.co/papers/2612.09835 ("Words as Coordinates: Replacing Sparse Autoencoders with Counterfactual Lexical Bases", Kaixiang Shu)
- Codigo: https://github.com/k-Jayus/CLB
- Modelo base: https://huggingface.co/openai-community/gpt2/tree/607a30d783dfa663caf39e06633721c8d4cfcd7e
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
- Data card de WikiText fijada: https://huggingface.co/datasets/Salesforce/wikitext/blob/b08601e04326c79dfdd32d625aee71d232d685c3/README.md
