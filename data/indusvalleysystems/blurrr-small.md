# IndusValleySystems/blurrr-small

## Resumen

blurrr-small es un modelo experimental de redaccion (ocultacion) local de informacion personal identificable (PII), desarrollado por IndusValleySystems. El problema que aborda es la deteccion de datos sensibles en texto libre —como contrasenas, credenciales o identificadores— para enmascararlos antes de que salgan de un entorno local, sin depender de APIs en la nube. Se distribuye junto con un runner de inferencia en JavaScript que funciona en Node.js 20+ o en navegador.

El modelo es de tamano muy reducido: la model card declara **300 KB** de pesos aprendidos. El repositorio en Hugging Face ocupa 0.0 GB (probablemente por redondeo o por un contenido muy pequeno), lo que es coherente con un artefacto orientado a ejecucion en el cliente. Su ambito linguistico declarado es ingles y aleman (`en`, `de`), y la salida son rangos en UTF-16 para permitir la redaccion sobre cadenas JavaScript.

Su relevancia radica en que propone un enfoque de privacidad por diseno: la deteccion de PII ocurre en el dispositivo, sin enviar el texto a servidores externos. El autor advierte explicitamente de que es un modelo de investigacion con riesgo de falsos negativos (secretos no detectados) y falsos positivos (texto publico enmascarado), por lo que no debe considerarse una solucion de produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (la model card indica 300 KB de pesos aprendidos) |
| Parametros activos | no aplica (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) y aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (empaquetado con runner JavaScript `index.mjs`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura (transformer, SOM, hybrid o cualquier otra), el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de ajuste como RLHF o DPO. La model card solo indica que se trata de un modelo de investigacion con 300 KB de pesos aprendidos, lo que sugiere un diseno extremadamente compacto y probablemente especializado en clasificacion de tokens o etiquetado de rangos.

Un detalle tecnico relevante es que el detector devuelve **rangos en UTF-16**, lo que encaja con la manipulacion directa de cadenas en JavaScript (donde los indices de `String.prototype` son unidades UTF-16). Esto sugiere una interfaz disenada para aplicar redaccion, por ejemplo sustituyendo segmentos por mascaras, sin salir del entorno de ejecucion del navegador o de Node.js.

## Capacidades

- Deteccion de PII y secretos en texto libre, con etiqueta `pii` y `redaction` en Hugging Face.
- Devuelve rangos UTF-16, lo que facilita su integracion directa en funciones de redaccion en JavaScript.
- Ejecucion local en Node.js 20+ o en navegador, sirviendo los ficheros localmente.
- Soporte multilingue limitado a ingles y aleman.
- API de carga proporcionada por el paquete: `load()` devuelve una funcion `detect(texto)`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, uso de agentes, vision ni audio.

## Casos de uso

- Redaccion de credenciales en formularios web: el detector puede marcar fragmentos como "Password: ..." y ocultarlos antes de enviar datos a un backend o a un sistema de telemetria.
- Limpieza de logs en aplicaciones Node.js: integrar `detect()` en el pipeline de logging para enmascarar identificadores antes de escribir a disco o remitir a un colector.
- Anonimizacion previa al envio a modelos en la nube: como paso de preprocesado en el cliente para eliminar secretos antes de reenviar texto a otra API.
- Evaluacion de privacidad en preproduccion: usar el modelo como primera linea de defensa en pruebas con datos ficticios, tal y como recomienda la model card.
- Enmascarado en herramientas internas de soporte: redactar campos sensibles en transcripciones o correos con datos de clientes en entornos aleman o ingles.
- Filtrado en tiempo real en editores basados en navegador: al ser un artefacto de 300 KB con runner JS, puede embeberse en una aplicacion cliente sin infraestructura adicional.
- Educacion y experimentacion: servir como ejemplo de referencia para modelos de redaccion muy pequenos y comparar frente a aproximaciones basadas en regex o modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; con 300 KB de pesos aprendidos, la inferencia es viable en CPU y dispositivos muy modestos.
- GPU recomendadas: no se requiere GPU; no disponible el detalle de aceleracion hardware.
- Compatibilidad con GPU de consumo: si, al no requerir memoria dedicada apreciable, aunque no se documenta rendimiento en GPU.
- Entornos de despliegue: Node.js 20+ y navegador (sirviendo los ficheros localmente). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y probablemente no aplican a un artefacto de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Ejecucion local |
|---|---|---|---|---|
| blurrr-small | no disponible (300 KB de pesos) | no disponible | Apache 2.0 | Si (Node.js/navegador) |
| Modelos NER clasicos (p. ej. Presidio, spaCy) | no disponible | no disponible | Variable | Si |
| Modelos LLM genericos para redaccion | no disponible | no disponible | Variable | Requiere hardware mayor |

No hay en la informacion disponible modelos comparables publicados por el mismo autor ni benchmarks que permitan una comparacion cuantitativa. La comparacion anterior es estructural (categoria de detectores de PII) y no debe interpretarse como evidencia de rendimiento.

## Limitaciones y advertencias

- Modelo experimental: el propio autor advierte de que puede **no detectar secretos** y de que puede **enmascarar texto publico**.
- No hay benchmarks publicados, por lo que no se conocen tasas de falsos positivos ni falsos negativos.
- Cobertura linguistica limitada a ingles y aleman; el comportamiento en castellano no esta documentado.
- No se especifica la arquitectura ni el entrenamiento, lo que dificulta auditar el origen de los datos y los posibles sesgos.
- El repositorio del producto en GitHub (`alankritsharma/blurrr`) se indica como **actualmente privado**, por lo que la trazabilidad de la documentacion (MODEL-CARDS.md, NOTICE.md) debe consultarse dentro del propio paquete en Hugging Face.
- Aunque la licencia es Apache 2.0 (permite uso comercial con atribucion), el autor recomienda usar datos ficticios para evaluacion y no presentar el modelo como garantia de privacidad.
- No se recomienda su uso como unica capa de redaccion en produccion: conviene combinarlo con reglas deterministicas, validacion humana o un segundo detector.
- La salida en rangos UTF-16 requiere manejo cuidadoso si el texto se procesa en UTF-8 u otro esquema de codificacion; los errores de compensacion pueden corromper el texto redactado.

## Enlaces

- Hugging Face: https://huggingface.co/IndusValleySystems/blurrr-small
- Repositorio del producto en GitHub (indicado como privado): https://github.com/alankritsharma/blurrr
- Documentacion adicional referenciada en la model card: `MODEL-CARDS.md` y `NOTICE.md` dentro del propio repositorio de Hugging Face.
