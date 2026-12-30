# mateobivol/startup-posting-twitter

## Resumen

`mateobivol/startup-posting-twitter` es un adaptador LoRA (PEFT) entrenado por el usuario de Hugging Face mateobivol sobre el modelo base `unsloth/Mistral-Small-3.2-24B-Instruct-2506-unsloth-bnb-4bit`, una version cuantizada en 4 bits del Mistral Small 3.2 de 24B parametros. El adaptador se especializa en generar publicaciones para Twitter (X) con el estilo de fundadores y empleados de startups, a partir de una seleccion curada de contenido viral y sin patrones considerados "AI-slop". El entrenamiento se realizo con Unsloth en modo QLoRA de 4 bits sobre un conjunto de 724 ejemplos de entrenamiento y 128 de validacion.

Su relevancia practica reside en que permite disponer de un generador de copy orientado a marketing de startups sin reentrenar el modelo completo: el adaptador ocupa 0,4 GB y puede intercambiarse en caliente junto a adaptadores hermanos para LinkedIn e Instagram compartiendo la misma instancia del modelo base. Esta disenado como una pieza de un flujo multi-plataforma, no como un modelo generalista. La licencia declarada es Apache 2.0 y la libreria indicada es `peft`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Mistral Small 3.2 (modelo base cuantizado en 4 bits) |
| Parametros totales | No disponible para el adaptador; el modelo base Mistral Small 3.2 tiene 24B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | El modelo base esta cuantizado en 4 bits (bnb-4bit); el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | LoRA en safetensors (libreria `peft`) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Mistral Small 3.2 24B Instruct, un transformer decoder-only de tipo denso. La adaptacion se realiza mediante LoRA con rango `r=16` y `alpha=32`, entrenada en 4 bits con la libreria Unsloth (QLoRA). Los hiperparametros indicados son `lr=0.0001`, 2 epocas, `neftune=5.0` y enmascaramiento de perdida solo en la respuesta (response-only loss masking). El conjunto de datos consta de 724 ejemplos de entrenamiento y 128 de validacion, curados para evitar patrones de texto generado reconocibles como "AI-slop". No se especifica numero de tokens totales ni composicion detallada del dataset.

Las metricas reportadas son `train_loss=1.5907` y `eval_loss=1.9299`, con un pico de VRAM de 36,84 GB durante el entrenamiento sobre una NVIDIA A100-SXM4-80GB. El adaptador esta pensado para convivir con otros adaptadores hermanos (`startup-posting-linkedin`, `startup-posting-instagram`) sobre el mismo modelo base, lo que permite cambiar de plataforma destino sin recargar el modelo. No se documenta uso de RLHF, DPO ni otras tecnicas de alineacion adicional.

## Capacidades

- Generacion de texto orientada a publicaciones de Twitter (X) con el tono de fundadores y empleados de startups.
- Produccion de copy de marketing y contenido considerado "viral" para redes sociales.
- Adaptacion de estilo a partir de contenido curado, evitando patrones reconocibles de "AI-slop".
- Soporte potencial de tool calling y razonamiento multi-paso: heredado del modelo base Mistral Small 3.2 Instruct, no documentado especificamente para el adaptador.
- Capacidades multilingues: no disponibles en la informacion proporcionada; dependen del modelo base.
- Capacidad especial: intercambio en caliente junto a adaptadores hermanos para otras plataformas (LinkedIn, Instagram) sobre el mismo base.

## Casos de uso

- Creacion de contenido para cuentas de startups en Twitter (X): el adaptador genera publicaciones con un estilo curado de fundadores y empleados, evitando cliches de texto generado, lo que reduce la edicion manual en equipos de marketing.
- Gestion de calendarios editoriales multi-plataforma: al compartir base con adaptadores de LinkedIn e Instagram, un mismo pipeline puede generar variantes por red social cambiando el adaptador activo sin recargar el modelo completo.
- Generacion de hilos y anuncios de producto: a partir de un brief se pueden producir publicaciones de lanzamiento, cambios de version o hitos de financiacion con el registro de la comunidad de startups.
- Automatizacion de newsletters y resumenes sociales: convertir actualizaciones internas (releases, metricas, aprendizajes) en posts listos para publicar, con revision humana previa.
- Analisis de estilo y copywriting asistido: usar el adaptador para proponer modificaciones a publicaciones existentes manteniendo el tono de la marca personal del fundador.
- Prototipado rapido de campanas: generar un conjunto de borradores A/B para testear formatos de tweet (ganchos, listas, hilos, threads de analogias) antes de invertir en produccion.
- Integracion en agentes de social media: combinado con tool calling del modelo base para que un agente publique, programe o responda menciones en X siguiendo el estilo entrenado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento reportados son las perdidas de entrenamiento y validacion: `train_loss=1.5907`, `eval_loss=1.9299`, con un pico de VRAM de 36,84 GB sobre NVIDIA A100-SXM4-80GB.

## Requisitos de hardware

- El adaptador pesa aproximadamente 0,4 GB en disco; la VRAM necesaria viene determinada por el modelo base cuantizado en 4 bits (Mistral Small 3.2 24B en bnb-4bit).
- El entrenamiento reportado alcanzo un pico de 36,84 GB de VRAM sobre una NVIDIA A100-SXM4-80GB.
- En inferencia con el modelo base en 4 bits, el consumo se situa en el rango aproximado de 14-18 GB de VRAM, aunque no se han publicado cifras exactas para este adaptador.
- GPU recomendadas: NVIDIA A100 80GB (usada en el entrenamiento) y GPU de 24 GB o superiores para inferencia comoda (RTX 4090, L40S, A10, L4). No cabe con holgura en GPU consumer de 8-12 GB sin cuantizacion adicional del base.
- Opciones de despliegue: compatible con `peft` para cargar el adaptador sobre el base; puede servirse con vLLM o TGI usando el modelo base y el adaptador, o con llama.cpp/Ollama si se fusiona el adaptador y se convierte a GGUF (no documentado por el autor).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mateobivol/startup-posting-twitter` | Adaptador LoRA sobre Mistral Small 3.2 24B | Adaptador ~0,4 GB; base 24B | No disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| `mateobivol/startup-posting-linkedin` | Adaptador LoRA hermano sobre el mismo base | Adaptador; base 24B | No disponible | No disponible | Hugging Face |
| `mateobivol/startup-posting-instagram` | Adaptador LoRA hermano sobre el mismo base | Adaptador; base 24B | No disponible | No disponible | Hugging Face |
| `unsloth/Mistral-Small-3.2-24B-Instruct-2506-unsloth-bnb-4bit` | Modelo base instruido cuantizado 4-bit | 24B | No disponible | Apache 2.0 | Hugging Face |

Los adaptadores hermanos comparten modelo base y estan disenados para hot-swap, por lo que la diferencia principal entre ellos es la plataforma destino y los datos de entrenamiento especificos. No se han encontrado modelos comparables con datos de benchmarks publicados en la informacion disponible.

## Limitaciones y advertencias

- Modelo muy especializado: orientado exclusivamente a copy de startups para Twitter; su uso fuera de ese dominio previsiblemente degrada respecto al modelo base.
- Dataset pequeno (724 ejemplos de entrenamiento), lo que incrementa el riesgo de sobreajuste al estilo de los autores curados; el `eval_loss` (1,9299) es superior al `train_loss` (1,5907).
- Riesgo de alucinacion: como todo modelo generativo de lenguaje, especialmente al inventar metricas, hitos o citas para publicaciones.
- Sesgos conocidos: no documentados por el autor; dependen del dataset curado y del modelo base Mistral Small 3.2.
- Idiomas soportados: no disponibles; el dataset de entrenamiento parece centrado en ingles, por lo que la calidad en castellano no esta garantizada.
- Longitud de contexto efectiva: no disponible; depende del modelo base, pero el adaptador no documenta comportamiento a contextos largos.
- Licencia Apache 2.0 declarada, compatible con uso comercial; verificar igualmente las condiciones del modelo base y de la cuantizacion Unsloth.
- Uso en produccion: conviene revision humana antes de publicar, dado el riesgo de alucinacion y de estilo inadecuado en contextos sensibles; el autor no publica guia de despliegue ni limites de uso.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion externa; validar el comportamiento en el caso de uso concreto antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/mateobivol/startup-posting-twitter
- Modelo base: https://huggingface.co/unsloth/Mistral-Small-3.2-24B-Instruct-2506-unsloth-bnb-4bit
- Adaptador hermano LinkedIn: https://huggingface.co/mateobivol/startup-posting-linkedin
- Adaptador hermano Instagram: https://huggingface.co/mateobivol/startup-posting-instagram
- Libreria PEFT: https://huggingface.co/docs/peft
- Unsloth: https://huggingface.co/unsloth
