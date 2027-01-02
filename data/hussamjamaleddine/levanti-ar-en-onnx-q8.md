# Hussamjamaleddine/levanti-ar-en-onnx-q8

## Resumen

Levanti ar-en ONNX q8 es una conversion cuantizada a 8 bits en formato ONNX del modelo de traduccion guymorlan/levanti_translate_ar_en, especializado en traducir arabe levantino a ingles. Lo publica el usuario Hussamjamaleddine y esta pensado para ejecutarse en navegador o en telefono mediante Transformers.js, sin necesidad de servidor ni GPU dedicada. El modelo original fue desarrollado por Guy Mor-Lan.

La relevancia de esta version radica en la reduccion de tamano: pasa de 305 MB a 143 MB gracias a la cuantizacion de 8 bits, manteniendo la misma arquitectura Marian y sin reentrenamiento adicional. Esto lo hace adecuado para aplicaciones web ligeras, extensiones de navegador y escenarios de traduccion de dialecto arabe levantino en dispositivos con recursos limitados.

Se distribuye bajo licencia CC BY-SA 4.0, la misma que el modelo base, y soporta unicamente el par de idiomas arabe-ingles. Su publicacion es muy reciente (1 de enero de 2027) y no cuenta con descargas ni valoraciones registradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (ONNX) |
| Idiomas soportados | arabe, ingles |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (cuantizado a 8 bits) |

Tamano del repositorio: 0,1 GB (143 MB segun la model card, frente a 305 MB del modelo original).

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Marian, una familia de transformers encoder-decoder originalmente desarrollada por la Universidad de Helsinki para traduccion automatica neuronal. La tarea es text2text-generation orientada a traduccion de arabe levantino a ingles.

Esta version concreta no ha sido reentrenada: se trata exclusivamente de una conversion del modelo base guymorlan/levanti_translate_ar_en a formato ONNX con pesos almacenados en 8 bits. No se dispone de informacion sobre el volumen de datos de entrenamiento del modelo original, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la conversion y cuantizacion para su uso con Transformers.js.

## Capacidades

- Traduccion de texto de arabe levantino a ingles.
- Generacion de texto secuencia a secuencia (pipeline translation / text2text-generation).
- Ejecucion en navegador y en dispositivos moviles mediante Transformers.js.
- Inferencia en formato ONNX cuantizado a 8 bits, con menor huella de memoria.
- Soporte de dos idiomas: arabe y ingles.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion en navegador sin backend: el modelo puede cargarse con Transformers.js directamente en una pagina web para traducir texto de arabe levantino a ingles de forma local, evitando el envio de datos a servidores externos.
- Aplicaciones moviles offline: con 143 MB de pesos ONNX cuantizados, es viable integrarlo en apps de telefono que necesiten traduccion puntual sin conexion.
- Extensiones de navegador para lectura: puede asistir a usuarios que consultan contenido en arabe levantino (redes sociales, foros, mensajes) traduciendolo al vuelo en ingles.
- Atencion al cliente en regiones levantinas: como componente de traduccion en herramientas internas que procesen mensajes de usuarios en dialecto levantino y los conviertan a ingles para agentes o sistemas posteriores.
- Procesamiento de corpus dialectales: util para investigadores que necesiten normalizar o traducir muestras de arabe levantino a ingles en pipelines ligeros de analisis.
- Prototipado rapido en demos web: al ser un modelo pequeno y compatible con Transformers.js, permite construir demos de traduccion dialectal sin infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 143 MB en pesos ONNX de 8 bits, por lo que la huella en memoria es reducida.
- GPU recomendadas: no se especifican; el modelo esta orientado a ejecucion en CPU, navegador y dispositivos moviles.
- Cabe en GPU consumer: si, aunque no es su escenario principal; su diseno apunta a ejecucion en navegador y telefono.
- Opciones de despliegue: Transformers.js (libreria declarada), runtime ONNX en navegador o entornos con soporte ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Hussamjamaleddine/levanti-ar-en-onnx-q8 | no disponible | no disponible | ar, en | CC BY-SA 4.0 | ONNX 8 bits | Hugging Face, Transformers.js |
| guymorlan/levanti_translate_ar_en (modelo base) | no disponible | no disponible | ar, en | CC BY-SA 4.0 | safetensors/Transformers (segun modelo base) | Hugging Face |
| Otros modelos Marian de traduccion ar-en | no disponible | no disponible | ar, en | variable | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre el par arabe levantino-ingles; no soporta otros pares de idiomas ni direccion inversa ingles-arabe.
- No se documentan sesgos conocidos, pero al ser un modelo de traduccion dialectal puede presentar variaciones segun la region o el registro del arabe levantino.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que permitan evaluar la fidelidad de la traduccion.
- La cuantizacion a 8 bits puede introducir perdida de calidad respecto al modelo original de 305 MB, aunque no se documenta el impacto.
- La licencia CC BY-SA 4.0 exige atribucion y compartir bajo la misma licencia las obras derivadas, lo que condiciona el uso comercial y la redistribucion.
- Esta copia no cuenta con el aval del autor original, tal y como indica la propia model card.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que limita la traduccion de documentos largos sin fragmentacion previa.
- Modelo sin descargas ni valoraciones registradas; su madurez y validacion en produccion son desconocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hussamjamaleddine/levanti-ar-en-onnx-q8
- Modelo base: https://huggingface.co/guymorlan/levanti_translate_ar_en
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
