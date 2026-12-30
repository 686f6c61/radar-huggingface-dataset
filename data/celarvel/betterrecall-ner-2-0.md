# Celarvel/BetterRecall-NER-2.0

## Resumen

BetterRecall-NER-2.0 es un modelo de clasificacion de tokens (token-classification) para deteccion de informacion personal (PII) y redaccion automatica, desarrollado por Celarvel como pieza del sistema BetterRecall. Parte del modelo base Wismut/nym-pii-multilingual-small (arquitectura ModernBERT, licencia MIT) mediante fine-tuning, y hereda la misma arquitectura y el mismo etiquetado BIO de 81 etiquetas que su version anterior, BetterRecall-NER-1.0, aunque con un tokenizador distinto.

El modelo resuelve el problema de ocultar datos sensibles (nombres, direcciones, contrasenas, correos, fechas de nacimiento, tarjetas, identificadores y telefonos) en texto extraido de pantallas, chats, formularios y correos antes de almacenarlo. Su relevancia actual radica en dos cambios respecto a 1.0: reduce drasticamente los falsos positivos sobre texto comun en pantallas (de 46,2 a 3,8 caracteres ocultos por error cada 1.000) y amplia la cobertura de 10 a 41 idiomas, incluyendo la restauracion de 3.523 tokens para escrituras thai, telugu, tamil y arabe.

El repositorio ocupa 0,3 GB, se distribuye en formato ONNX con libreria `onnx`, y esta pensado para ejecutarse en procesador. La model card advierte de que no se ha probado en GPU ni NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (token-classification, 81 etiquetas BIO) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato ONNX; no se detallan variantes) |
| Idiomas soportados | 41: vi, en, de, fr, es, pt, ru, ja, zh, ko, ar, bg, ca, cs, da, el, et, fa, fi, hi, hr, hu, id, it, lt, lv, mr, ne, nl, no, pl, ro, sk, sl, sv, ta, te, th, tr, uk, ur |
| Licencia | MIT |
| Formato de pesos | ONNX (repo de 0,3 GB) |
| Modelo base | Wismut/nym-pii-multilingual-small (fine-tuning) |
| Etiquetado | 81 etiquetas BIO |
| Tokenizador | `tokenizer.json` propio del repositorio (no reutilizar el de 1.0) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Wismut/nym-pii-multilingual-small, un encoder ModernBERT orientado a token-classification multilingue. Mantiene la misma arquitectura y el mismo esquema de 81 etiquetas BIO que BetterRecall-NER-1.0, por lo que la salida es una secuencia de etiquetas por token que identifica y delimita entidades personales. El cambio de tokenizador obliga a usar el `tokenizer.json` incluido en este repositorio.

El entrenamiento amplia la cobertura linguistica de 10 a 41 idiomas e incorpora 3.523 tokens adicionales para tailandes, telugu, tamil y escritura arabe, restaurados desde mmBERT-small, lo que evita que 1.0 tuviera que representar ese texto byte a byte. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Deteccion de entidades personales por token: nombres, direcciones, contrasenas, correos electronicos, fechas de nacimiento, tarjetas, identificadores y telefonos.
- Redaccion automatica del texto detectado, integrada en el flujo de BetterRecall.
- Cobertura multilingue de 41 idiomas, incluidos sistemas de escritura no latinos (arabe, chino, japones, coreano, hindi, urdu, tailandes, telugu, tamil, marathi, nepalí, etc.).
- Clasificacion de tokens con esquema BIO de 81 etiquetas.
- Ejecucion en CPU mediante ONNX (probada solo en procesador).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision ni audio: es un modelo discriminativo de etiquetado.

## Casos de uso

- **Redaccion de datos personales en capturas de pantalla**: el modelo clasifica tokens en el texto leido por OCR antes de almacenarlo, ocultando nombres, correos y direcciones; en pantallas de las 10 lenguas principales oculta el 98,2% de los nombres con solo 3,8 caracteres erroneos por 1.000.
- **Anonimizacion previa al registro de chats y correos**: en chats, formularios, correos y pedidos en las 10 lenguas principales oculta el 99,9% de los nombres con 4,8 caracteres erroneos por 1.000, por lo que es adecuado para pipelines de logging con requisitos de privacidad.
- **Cumplimiento de proteccion de datos en formularios y tramites**: al detectar fechas de nacimiento, identificadores, tarjetas y telefonos en 10 idiomas con tasas del 82,5% al 99,9%, sirve como capa de redaccion previa a la persistencia de datos.
- **Procesamiento de documentos en Europa y America Latina**: cubre es, pt, fr, de, it, ca, nl, da, sv, no, fi, pl, cs, sk, sl, hr, hu, ro, bg, el y et, lo que permite un unico modelo para flujos multilingues de la UE en lugar de modelos por idioma.
- **Procesamiento de mercados asiaticos**: con soporte para zh, ja, ko, hi, ar, ur, th, ta, te, mr, ne e id, cubre casos como atencion al cliente o extraccion documental en esos mercados, con las limitaciones de recall documentadas para telugu, coreano y vietnamita.
- **Pantallas de aplicaciones y escritorios**: el caso de 300 ventanas de aplicaciones en 10 idiomas oculto 489 de 518 nombres con 7,4 caracteres erroneos por 1.000, lo que lo hace apto para herramientas de privacidad de escritorio que capturan texto en pantalla.
- **Filtro combinado con expresiones regulares para tarjetas, DNI e identificadores**: la model card recomienda usarlo junto con patrones fijos para estos tipos de entidad; en el informe de resultados, las puntuaciones ya incorporan esos patrones del sistema BetterRecall.

## Benchmarks y rendimiento

Los datos publicados provienen del codigo propio de deteccion y redaccion de BetterRecall, con patrones y comprobaciones activados en ambas versiones. No son comparables con la pagina de 1.0, que puntuo sin patrones. "Ocultado" es la proporcion de elementos con al menos el 90% de sus caracteres ocultos; "Erroneo" son caracteres ocultos por cada 1.000 que no pertenecen a informacion personal etiquetada.

**Pantallas y texto sintetico**

| Prueba | Documentos | Nombres ocultos 1.0 | Nombres ocultos 2.0 | Erroneo 1.0 | Erroneo 2.0 |
|---|---|---|---|---|---|
| Texto corto de pantalla, 10 primeras lenguas | 6.400 | 93,9 | 98,2 | 46,2 | 3,8 |
| Pantallas, 31 lenguas anadidas | 3.100 | 81,2 | 96,6 | 68,4 | 14,3 |
| Chats, formularios, correos y pedidos, 10 primeras lenguas | 8.400 | 99,7 | 99,9 | 8,8 | 4,8 |
| Frases ordinarias, 10 primeras lenguas | 6.900 | 95,1 | 95,7 | 22,1 | 22,2 |

**Otros tipos de informacion personal (chats, formularios, correos y pedidos, 10 primeras lenguas)**

| Version | Contrasenas | Tarjetas | Identificadores | Fechas de nacimiento | Correos | Telefonos | Direcciones |
|---|---|---|---|---|---|---|---|
| 1.0 | 97,3 | 88,3 | 87,8 | 82,5 | 99,1 | 88,3 | 99,8 |
| 2.0 | 97,6 | 88,3 | 87,9 | 82,5 | 99,1 | 88,3 | 99,9 |

**Texto real, 10 primeras lenguas**

| Lengua | Nombres en la prueba | Ocultos 1.0 | Ocultos 2.0 | Erroneo 1.0 | Erroneo 2.0 |
|---|---|---|---|---|---|
| Chino | 743 | 85,2 | 84,9 | 59,5 | 46,5 |
| Ingles | 1.058 | 86,5 | 86,3 | 16,8 | 13,9 |
| Frances | 484 | 91,7 | 92,4 | 54,0 | 33,4 |
| Aleman | 645 | 88,5 | 89,0 | 11,0 | 8,1 |
| Japones | 406 | 77,6 | 83,3 | 119,6 | 89,2 |
| Coreano | 460 | 60,7 | 65,7 | 96,6 | 78,6 |
| Portugues | 907 | 89,5 | 92,8 | 10,9 | 8,0 |
| Ruso | 548 | 85,8 | 88,5 | 20,2 | 15,3 |
| Espanol | 374 | 95,5 | 97,1 | 82,0 | 47,2 |
| Vietnamita | 530 | 63,0 | 67,5 | 27,1 | 22,6 |

**Texto real, 31 lenguas anadidas** (1.0 no fue entrenado en ellas)

| Lengua | Nombres en la prueba | Ocultos 1.0 | Ocultos 2.0 | Erroneo 1.0 | Erroneo 2.0 |
|---|---|---|---|---|---|
| Arabe | 389 | 82,8 | 87,1 | 68,4 | 48,1 |
| Bulgaro | 375 | 90,4 | 92,5 | 45,8 | 31,9 |
| Catalan | 385 | 90,9 | 91,9 | 73,9 | 45,4 |
| Croata | 455 | 89,9 | 89,2 | 56,2 | 34,8 |
| Checo | 485 | 95,5 | 96,5 | 42,7 | 25,7 |
| Danes | 467 | 87,6 | 90,6 | 34,1 | 24,6 |
| Neerlandes | 469 | 90,0 | 92,5 | 30,0 | 21,2 |
| Estonio | 414 | 93,0 | 94,4 | 49,4 | 30,9 |
| Finés | 511 | 94,7 | 95,5 | 42,6 | 26,7 |
| Griego | 399 | 85,5 | 87,5 | 47,2 | 33,8 |
| Hindi | 225 | 73,8 | 93,3 | 124,3 | 99,9 |
| Hungaro | 468 | 85,9 | 88,2 | 39,6 | 22,1 |
| Indonesio | 391 | 84,4 | 90,3 | 88,8 | 47,6 |
| Italiano | 515 | 94,0 | 94,8 | 41,8 | 24,6 |

Prueba adicional: 300 ventanas de aplicaciones en 10 lenguas leidas con BetterRecall-OCR-2.0; 1.0 oculto 460 de 518 nombres y 2.0 oculto 489, con los caracteres erroneos bajando de 63,5 a 7,4 por 1.000.

No hay datos de benchmarks genericos (MMLU, HumanEval, GSM8K) porque el modelo es de etiquetado de tokens, no de generacion.

## Requisitos de hardware

- Inferencia en CPU: es el unico entorno probado por el autor, en formato ONNX; el repositorio ocupa 0,3 GB.
- VRAM estimada: no disponible. Al ser un modelo de clasificacion de tokens sobre ModernBERT-small y estar distribuido en ONNX, el consumo en memoria es reducido, pero el autor no publica cifras.
- GPU recomendadas: no disponible; no se ha probado en GPU ni NPU.
- Compatibilidad con GPU de consumo: no verificada por el autor.
- Opciones de despliegue: ONNX Runtime (libreria declarada `onnx`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican de forma directa a un modelo discriminativo ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| BetterRecall-NER-2.0 | no disponible | no disponible | 41 | MIT | ONNX | Hugging Face (Celarvel) |
| BetterRecall-NER-1.0 | no disponible | no disponible | 10 | MIT (segun el repositorio base) | no disponible | Hugging Face (Celarvel) |
| Wismut/nym-pii-multilingual-small | no disponible | no disponible | multilingue (no detallado) | MIT | no disponible | Hugging Face (Wismut) |

No se dispone de informacion sobre otros modelos comparables de deteccion de PII de referencia en la informacion proporcionada.

## Limitaciones y advertencias

- **Caida leve en algunas lenguas**: en texto real, ingles, chino y croata puntuan hasta 0,7 puntos por debajo de 1.0 en nombres ocultos, diferencia que la model card atribuye al azar.
- **Exceso de redaccion en varios idiomas**: hindi, nepalí, urdu, japones, tailandes, coreano, leton y ucraniano ocultan entre 70 y 100 caracteres erroneos por cada 1.000 en texto real.
- **Recall bajo en nombres**: telugu, coreano y vietnamita pierden aproximadamente un nombre de cada tres en texto real; tamil, urdu y marathi, uno de cada cinco.
- **Dependencia de la calidad del OCR**: si el lector no reconoce la escritura, el modelo recibe texto corrupto y deja nombres visibles; con un OCR que no reconocia cirilico solo se ocultaron 7 de 74 nombres rusos, frente a los 74 con BetterRecall-OCR-2.0.
- **Necesidad de patrones fijos**: la model card recomienda combinarlo con patrones para tarjetas, identificadores y telefonos, ya que las puntuaciones publicadas incorporan esas reglas.
- **Sin validacion en aceleradores ni en uso diario**: solo se ha probado en procesador; no hay datos en GPU, NPU ni produccion.
- **Sin datos de sesgo ni de alucinacion**: al ser un modelo extractivo de etiquetado, no genera texto, pero no se documentan analisis de sesgo por lengua o demografia.
- **Distribucion y adopcion**: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y su version 1.0 uso un tokenizador incompatible.
- **Licencia MIT**: permite uso comercial sin restricciones adicionales declaradas, con la obligacion habitual de conservar el aviso de copyright.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Celarvel/BetterRecall-NER-2.0
- Version anterior: https://huggingface.co/Celarvel/BetterRecall-NER-1.0
- Modelo base: https://huggingface.co/Wismut/nym-pii-multilingual-small
- Modelo OCR del sistema: https://huggingface.co/Celarvel/BetterRecall-OCR-2.0
