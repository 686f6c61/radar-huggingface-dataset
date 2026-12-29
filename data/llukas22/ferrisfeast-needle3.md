# LLukas22/ferrisfeast-needle3

## Resumen

FerrisFeast Needle 3 es un ajuste fino mediante LoRA del modelo Cactus Needle 3, desarrollado por el usuario LLukas22, orientado a la conversion de frases breves en aleman sobre alimentos en llamadas a herramientas de busqueda nutricional. El modelo resuelve un problema acotado: transformar entradas como "200 g Magerquark" en una de cuatro posibles llamadas de funcion (tool calling) dentro de un flujo de busqueda de alimentos.

El modelo parte de Cactus-Compute/needle3 y se ha reexportado en formato `.cact` (W4A8) para ejecutarse en el motor Cactus basado en WebAssembly, lo que permite inferencia en el navegador sin servidor. El repositorio ocupa 0,1 GB y el artefacto principal `needle3.cact` pesa 63 MB, lo que lo hace adecuado para despliegues en dispositivo (on-device) y entornos web.

Su relevancia radica en que demuestra un caso de uso especializado de function calling en un idioma y dominio concretos (alimentacion en aleman) con mejoras sustanciales frente al modelo base en la tarea especifica, aunque con degradacion notable en el rechazo de frases fuera de dominio. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA rango 16 fusionado sobre Cactus Needle 3 (arquitectura base no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 en el export `.cact`; adaptador LoRA en safetensors |
| Idiomas soportados | aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.cact` (motor Cactus), `.safetensors` (adaptador LoRA), `tools.json` (definiciones de herramientas) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA de rango 16 y alpha 32 sobre Cactus-Compute/needle3. El adaptador se fusiono y se reexporto con `cactus-compute` 4.4.1 en cuantizacion W4A8. El export resultante no incluye cabeza de confianza (`confidence` es `null`). La arquitectura interna del modelo base no se detalla en la informacion disponible, mas alla de que el pipeline es de generacion de texto y que el motor de ejecucion es Cactus (WebAssembly).

El entrenamiento se realizo con 1.622 frases sinteticas (162 reservadas para validacion) construidas a partir de nombres de alimentos de la base de datos alemana BLS (Bundeslebensmittelschlussel, version 4.0, Max Rubner-Institut, 2025, CC BY 4.0). Se usaron 3 epocas, tamano de lote 4 y tasa de aprendizaje 1e-4. No se emplearon datos de usuarios. Las frases fueron acortadas y combinadas con cantidades para formar las entradas de entrenamiento.

## Capacidades

- Generacion de texto orientada a tool calling y function calling sobre definiciones de herramientas proporcionadas en `tools.json`.
- Conversion de frases breves en aleman sobre alimentos en una de cuatro llamadas de busqueda de alimentos.
- Ejecucion en dispositivo y en navegador mediante el motor Cactus (WebAssembly).
- Extraccion de nombre de alimento y cantidad de la frase de entrada (requiere normalizacion previa).
- Dominio restringido a alimentos y cantidades; no se declaran capacidades generales de razonamiento, codigo, matematicas, vision o audio.
- Capacidad multilingue limitada al aleman segun la model card.
- No dispone de cabeza de confianza en el export (el campo `confidence` es `null`).

## Casos de uso

- Registro de comidas en aplicaciones de nutricion en navegador: el usuario escribe una frase como "200 g Magerquark" y el modelo emite la llamada de busqueda de alimentos correspondiente, ejecutandose en WebAssembly sin backend.
- Asistentes de dieta en dispositivo (movil o navegador): al correr con el motor Cactus y un artefacto de 63 MB, permite entrada por voz o texto en moviles sin depender de la nube y manteniendo la privacidad de los datos.
- Prototipado de pipelines de function calling en aleman: las definiciones de herramientas en `tools.json` sirven como plantilla para entrenar adaptadores LoRA equivalentes en otros dominios.
- Integracion en aplicaciones de seguimiento calorico que necesitan normalizar cantidades: combinado con un paso previo que convierta palabras numericas a digitos y kg/l a g/ml, produce llamadas con nombre y cantidad con una tasa de acierto del 94,0 % en las filas sinteticas de test.
- Investigacion sobre sobreajuste en fine-tuning de tool calling: las cifras de evaluacion (mejora del 76,9 % al 99,7 % en herramienta correcta, pero caida del 20/20 al 10/20 en rechazo de frases fuera de dominio) sirven de caso practico para analizar el compromiso entre precisión en dominio y rechazo fuera de dominio.
- Comprobacion en entornos de desarrollo web: el motor WASM permite ejecutar el modelo en el cliente para demos interactivas de busqueda de alimentos en aleman sin infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye una evaluacion especifica de la tarea:

| Comprobacion | Base | Este modelo |
|---|---|---|
| Herramienta correcta (299 filas sinteticas de test, alimentos no vistos en entrenamiento) | 76,9 % | 99,7 % |
| Herramienta correcta, nombre de alimento y cantidad (mismas filas) | 49,8 % | 94,0 % |
| Frases cotidianas escritas a mano | 4/16 | 11/16 |
| Frases fuera de dominio no vistas rechazadas | 20/20 | 10/20 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto `needle3.cact` ocupa 63 MB en W4A8, por lo que el consumo de memoria es del orden de decenas de MB.
- GPU recomendadas: no se especifican; el objetivo declarado es ejecucion on-device mediante WebAssembly con el motor Cactus, sin GPU dedicada.
- Cabe en GPU consumer: si, en cualquier GPU actual, aunque el diseno apunta a CPU/navegador.
- Opciones de despliegue: motor Cactus (`cactus-compute` 4.4.1) con backend WebAssembly; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la fuente proporcionada. La unica comparacion disponible es frente al modelo base:

| Modelo | Contexto | Herramienta correcta (test sintetico) | Licencia | Disponibilidad |
|---|---|---|---|---|
| LLukas22/ferrisfeast-needle3 | no disponible | 99,7 % | Apache 2.0 | Hugging Face (formato `.cact` y LoRA) |
| Cactus-Compute/needle3 | no disponible | 76,9 % | no disponible | Hugging Face |
| Otros modelos de tool calling en aleman | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las frases fuera de dominio se confunden a menudo con alimentos: "Vielen Dank" activa una busqueda de alimentos. El rechazo de frases fuera de dominio cae del 20/20 del modelo base al 10/20 en este ajuste. Se recomienda confirmar los resultados con el usuario.
- Las unidades de taza, vaso y cuchara se interpretan incorrectamente con frecuencia.
- Las frases deben normalizarse antes de la inferencia: un alimento por frase, digitos en lugar de palabras numericas y conversion de kg/l a g/ml.
- El export no incluye cabeza de confianza (`confidence` es `null`), por lo que no se puede consultar la confianza de la prediccion.
- El modelo solo soporta aleman y el dominio de alimentos; no se declaran capacidades generales.
- Los datos de entrenamiento son 100 % sinteticos y derivados de la base BLS; el rendimiento en frases reales de usuarios es inferior (11/16 en frases escritas a mano).
- Licencia Apache 2.0: permite uso comercial, pero los nombres de alimentos derivados del BLS 4.0 estan bajo CC BY 4.0 y requieren atribucion al Max Rubner-Institut.
- El tamano de contexto no esta documentado, lo que limita la planificacion de conversaciones multi-turno largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LLukas22/ferrisfeast-needle3
- Modelo base: https://huggingface.co/Cactus-Compute/needle3
- Base de datos BLS 4.0 (Max Rubner-Institut): https://blsdb.de/download
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
