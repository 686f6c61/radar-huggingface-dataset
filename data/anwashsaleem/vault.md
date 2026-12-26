# anwashsaleem/vault

## Resumen

Vault es un modelo de clasificacion de tokens (span tagging) disenado para detectar informacion personal (PII) en prompts de chat antes de enviarlos a un modelo en la nube. Lo desarrolla Anwaar Saleem (`anwashsaleem`) como pieza central de su capa de privacidad Vault, cuyo codigo esta en un repositorio de GitHub. El modelo etiqueta fragmentos de texto en ingles y roman urdu (urdu escrito con alfabeto latino) y esta pensado para ejecutarse en CPU de portatil, con una latencia declarada de 25 a 30 ms por mensaje.

Tecnicamente es un fine-tuning para token classification de `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` (12 capas), exportado a ONNX y cuantizado a INT8, con un peso de unos 118 MB en la version v2.0 y 0.3 GB de tamano total de repositorio. La ultima version detecta 11 etiquetas: 7 de situacion sensible (salud, finanzas, familia, legal, entorno laboral, relaciones, educacion) y 4 de entidad privada (persona, organizacion, ubicacion y cantidad monetaria). Es relevante porque aborda un problema practico de despliegue: filtrar PII localmente, sin GPU, antes de llamar a APIs de terceros, y con soporte explicito para roman urdu, una variante poco cubierta por los detectores de PII habituales.

El modelo se distribuye con licencia Apache 2.0 y publicacion por revisiones etiquetadas (`v1.0`, `v2.0`, `main`), de modo que cada version es reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de 12 capas fine-tuneado para token classification (base: `paraphrase-multilingual-MiniLM-L12-v2`), exportado a ONNX + INT8 |
| Parametros totales | No disponible (el autor no declara el recuento exacto del checkpoint; la base MiniLM-L12 tiene ~118 M, pero no se confirma) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | Ingles (en) y roman urdu (ur) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`span_tagger_int8.onnx`), mas `span_metadata.json`, `tokenizer.json` y `tokenizer_config.json` |

## Arquitectura y entrenamiento

Vault parte del encoder multilingue `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` de 12 capas y lo ajusta para etiquetado BIO de tokens: una etiqueta `B-` y una `I-` por cada clase, mas `O`. En la version v2.0 hay 11 etiquetas, por lo que el cabezal produce 23 etiquetas BIO. El modelo se entreno en una GPU de Colab con datos sinteticos y escritos a mano del dataset `anwashsaleem/vault-prompt-privacy`: 6.749 filas de entrenamiento y 600 de validacion para v2.0, con dos pasadas (una prueba corta y 8 epocas adicionales) y un mejor F1 de desarrollo de 0.522. La version v1.0 tenia 7 etiquetas, 4.000 filas de entrenamiento y mejor F1 de desarrollo de 0.496.

La inferencia se realiza con ONNX Runtime y el tokenizer incluido, aplicando un umbral de confianza (0.6 por defecto en la aplicacion Vault) y fusionando las etiquetas en spans respetando fronteras de palabra. El modelo no es autonomo para anonimizar: forma parte de un pipeline junto con reglas regex para correos, telefonos e identificadores y con reglas de decision. En un conjunto separado de 150 mensajes, el pipeline completo alcanzo F1 0.604 frente a 0.505 de las regex solas.

## Capacidades

- Deteccion de spans de PII con etiquetado BIO y umbral configurable de confianza.
- 7 etiquetas de situacion sensitiva: `health`, `financial`, `family`, `legal`, `workplace`, `relationship`, `education`.
- 4 etiquetas de entidad privada (solo en v2.0): `private_person`, `private_org`, `private_location`, `amount`.
- Separacion deliberada entre entidades privadas y publicas: no etiqueta personas, empresas, ciudades o paises de caracter publico, ni noticias, ficcion o hechos generales.
- Bilinguismo limitado a ingles y roman urdu, incluido tratamiento de boundaries a nivel de palabra.
- Ejecucion on-device: ONNX INT8 en CPU de portatil, aproximadamente 25-30 ms por mensaje.
- Empaquetado reproducible por revisiones (`v1.0`, `v2.0`, `main`) con metadatos de etiquetas en JSON.
- No ofrece generacion de texto, tool calling, vision ni agentes; es exclusivamente un componente de clasificacion.

## Casos de uso

- Proxy de privacidad para chatbots: el modelo se invoca antes de reenviar el prompt a una API propietaria y enmascara o sustituye los spans marcados como `private_person`, `private_org`, `private_location` o `amount`. Su latencia de 25-30 ms por mensaje en CPU permite intercalarlo en el flujo sin anadir retardos perceptibles.
- Despliegue en portatil o escritorio sin GPU: al estar cuantizado a INT8 ONNX con unos 118 MB, cabe en aplicaciones de escritorio y entornos de desarrollador donde no hay acelerador disponible.
- Filtrado de mensajes antes de sistemas de logging o analitica: permite eliminar o etiquetar informacion personal en prompts registrados para depuracion, reduciendo la exposicion de datos en los logs.
- Deteccion combinada con reglas: el modelo complementa regex que detectan correos, telefonos e identificadores, y juntos alcanzan F1 0.604 en el pipeline Vault frente a 0.505 solo con reglas.
- Soporte a usuarios de roman urdu: es una de las pocas opciones publicadas que etiqueta PII en roman urdu (F1 estricto 0.453 frente a 0.529 en ingles), util en productos orientados a usuarios de Pakistan y la diaspora.
- Modulo de evaluacion o investigacion sobre PII en prompts: el dataset `vault-prompt-privacy` y las revisiones etiquetadas permiten reproducir experimentos de span tagging con una licencia permisiva.
- Clasificacion de contextos sensibles: las etiquetas de situacion (salud, legal, financiera, familiar) permiten enrutar conversaciones a politicas o fluxos distintos, aunque con calidad sustancialmente inferior a las etiquetas de entidad.
- Base para fine-tuning adicional: al ser un MiniLM-L12 con cabezal BIO y licencia Apache 2.0, puede servir como punto de partida para dominios o idiomas adicionales.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split `test` de `anwashsaleem/vault-prompt-privacy` (revision v2), 400 filas retenidas (275 generadas y 125 escritas a mano). Los tres valores marcados tienen `verified: false`, es decir, no han sido verificados de forma independiente.

| Metrica | v1.0 | v2.0 |
|---|---|---|
| Strict micro F1 (coincidencia exacta de span) | 0.123 | 0.510 |
| Relaxed micro F1 (misma etiqueta, 50 % de solapamiento) | 0.293 | 0.692 |
| Message-level micro F1 (presencia de la etiqueta) | 0.489 | 0.881 |
| Strict micro F1, solo las 7 etiquetas originales | 0.149 | 0.299 |

F1 estricto por etiqueta en v2.0:

| Etiqueta | F1 estricto |
|---|---|
| amount | 0.875 |
| private_org | 0.875 |
| private_person | 0.811 |
| private_location | 0.675 |
| education | 0.427 |
| health | 0.397 |
| financial | 0.286 |
| workplace | 0.266 |
| legal | 0.205 |
| relationship | 0.200 |
| family | 0.188 |

Rendimiento del pipeline Vault completo (regex + modelo + reglas de decision) sobre un conjunto separado de 150 mensajes: F1 0.604, frente a 0.505 con solo regex. Mejor F1 de desarrollo durante el entrenamiento de v2.0: 0.522.

## Requisitos de hardware

- VRAM: ninguno; el checkpoint INT8 ONNX mide unos 118 MB y la inferencia se ejecuta en CPU.
- GPU recomendadas: no se requieren; el autor indica ejecucion en CPU de portatil con 25-30 ms por mensaje. GPUs como A100, H100 o RTX 4090 son innecesarias para este modelo.
- Compatibilidad con GPU de consumo: si, irrelevante en la practica; cabe en cualquier equipo gracias a su tamano y a la cuantizacion INT8.
- Opciones de despliegue: ONNX Runtime como via principal (la implementacion de referencia esta en `app/vault_v2.py` del repositorio de GitHub). No se mencionan vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: aproximadamente 25-30 ms por mensaje en CPU de portatil, segun el autor. No se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Rendimiento PII | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Vault (anwashsaleem) | Span tagging de PII en prompts, EN + roman urdu | No disponible (base MiniLM-L12, ONNX INT8 ~118 MB) | No disponible | Strict micro F1 0.510; relaxed 0.692 | Apache 2.0 | Hugging Face, revisiones v1.0/v2.0 |
| Modelos NER genericos basados en bert-base-multilingual-cased | NER multilingue de entidades nombradas | ~178 M | 512 tokens tipicos | No disponible en esta ficha | Apache 2.0 / MIT segun variante | Hugging Face |
| Deteccion basada solo en regex (pipeline Vault sin modelo) | Reglas para correos, telefonos e identificadores | N/A | N/A | F1 0.505 en el conjunto de 150 mensajes del autor | Segun implementacion | Repositorio `anwashsaleem/fyp` |

No hay datos publicados para comparar Vault con otras librerias especificas de deteccion de PII (por ejemplo, Presidio) dentro de la informacion disponible; cualquier comparacion numerica adicional no estaria respaldada.

## Limitaciones y advertencias

- Entrenado sobre texto generado por LLM y escrito a mano; el fraseo real de usuarios puede diferir y degradar los resultados.
- Las etiquetas de situacion (especialmente `family`, `relationship`, `legal` y `financial`) son mucho mas debiles que las de entidad; los limites exactos suelen fallar por unas palabras, lo que penaliza las metricas estrictas.
- Falsos positivos conocidos: palabras de relacion cotidianas ("mom", "brother") y algunos terminos de uso diario se etiquetan de forma indebida.
- Los nombres de empleador a veces no se detectan.
- Algunas etiquetas tienen pocas muestras en test (`family` 29, `relationship` 30, `private_location` 39 spans), por lo que sus puntuaciones son ruidosas.
- Solo ingles y roman urdu, con rendimiento inferior en roman urdu (strict F1 0.453 frente a 0.529 en ingles).
- No es una garantia de anonimizacion ni debe ser la unica proteccion para datos sensibles.
- No esta disenado para documentos, otros idiomas ni usos legales o de compliance.
- El diseno excluye deliberadamente entidades publicas, lo que puede dejar pasar informacion que en un contexto concreto si fuese sensible.
- Licencia Apache 2.0, sin restricciones declaradas para uso comercial, pero sin garantia funcional para production de privacidad.

## Enlaces

- Hugging Face: https://huggingface.co/anwashsaleem/vault
- Dataset: https://huggingface.co/datasets/anwashsaleem/vault-prompt-privacy
- Repositorio GitHub (aplicacion Vault): https://github.com/anwashsaleem/fyp
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Descarga por revision: `hf download anwashsaleem/vault --revision v2.0 --local-dir models/vault-v2`
