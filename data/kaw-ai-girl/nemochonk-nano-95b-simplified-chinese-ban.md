# kaw-ai-girl/NemoChonk-Nano-95B-Simplified-Chinese-Ban

## Resumen

NemoChonk-Nano-95B-Simplified-Chinese-Ban no es un modelo de lenguaje en sentido estricto, sino un complemento para el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` (Mistral 5 Nano Preview, arquitectura MoE de 95B parametros totales y 7B activos). Su proposito es evitar que el modelo base, cuando se le aplica una edicion de abliteration (eliminacion de censura), emita glifos de chino simplificado dentro de texto en japones. El repositorio no contiene pesos: solo una lista de prohibicion de 64 KB y un script de aplicacion de 1,2 KB.

El problema que resuelve es concreto: segun el autor, el modelo original no mezclaba caracteres simplificados en su conjunto de pruebas en japones, pero tras aplicar una ablacion direccional aparecieron 8 glifos simplificados en 24 prompts, ademas de respuestas mas cortas y vacias. La solucion propuesta actua sobre la capa de salida (logits) sin reentrenar: se prohiben 4.016 tokens del vocabulario tekken (262.144 tokens) que contienen alguno de los 3.608 glifos simplificados identificados a partir de OpenCC.

Es relevante para desarrolladores que despliegan variantes sin censura de modelos Mistral en japones y necesitan mantener la pureza ortografica del idioma de salida sin sacrificar la utilidad del modelo. La licencia del add-on es Apache-2.0, mientras que el modelo base queda bajo la Mistral 5 Ecosystem Open-Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (add-on sobre un modelo base MoE; la arquitectura del base no se detalla en la informacion proporcionada) |
| Parametros totales | no disponible para el add-on; el modelo base se denomina 95B |
| Parametros activos | no disponible para el add-on; el modelo base se denomina A7B (7B activos) |
| Longitud de contexto | no disponible en la informacion del add-on; las mediciones se hicieron con ctx 262144 en el modelo base |
| Tipos de cuantizacion | GGUF (el script actua sobre archivos GGUF del modelo base); MXFP4 mencionado como cuantizacion del brazo stock |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 para el add-on; el modelo base bajo Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | no aplica (el add-on no incluye pesos); actua sobre GGUF del modelo base |

## Arquitectura y entrenamiento

El add-on no entrena ni modifica la arquitectura del modelo base. Su mecanismo es una lista de prohibicion de tokens aplicada en la capa de salida. El conjunto de glifos se deriva de OpenCC (`STCharacters.txt`, Apache-2.0): se toman las claves simplificadas que difieren de su forma tradicional y se excluyen 203 glifos codificables en cp932 (kanji japoneses comunes como 国, 学, 体), a los que se anaden 2 glifos extra del detector del autor, resultando en 3.608 glifos. A partir de ellos se identifican los 4.016 tokens del vocabulario tekken (262.144 tokens) cuyo texto decodificado contiene alguno de esos glifos; prohibir solo los tokens de un unico caracter dejaria pasar tokens compuestos, por lo que se enumera la lista completa.

La aplicacion se ofrece en dos modalidades. La opcion A envia un mapa `logit_bias` con valor -100 para los 4.016 IDs de token en cada peticion, en servidores que respeten ese parametro (por ejemplo, llama.cpp server); el autor advierte que algunas builds de servicio de nemochonk no lo parsean en su capa HTTP. La opcion B "hornea" la prohibicion en el GGUF copiando la fila `<pad>` de `output.weight` sobre las 4.016 filas de tokens prohibidos (tecnica de Kestrom / rizumita), lo que modifica unos 13,1 MB del archivo. Funciona sobre cualquier GGUF de Nano con el vocabulario estandar de 262.144 tokens.

## Capacidades

- Supresion de glifos de chino simplificado en salidas en japones sin reentrenamiento.
- Funciona como filtro de logits (opcion A) o como modificacion persistente del GGUF (opcion B).
- Compatible con cualquier GGUF de Nano con vocabulario tekken de 262.144 tokens.
- Preserva kanji japoneses compartidos con el chino simplificado que son codificables en cp932 (国, 学, 体, etc.).
- Al pedir respuesta en chino, el modelo con la prohibicion aplicada cambia de forma natural a caracteres tradicionales (發展, 階段, 圖靈, 專家系統) en lugar de emitir simplificados.
- No anade capacidades de generacion, razonamiento, codigo ni tool calling: esas dependen integramente del modelo base.
- No incluye pesos ni modifica el comportamiento del modelo base mas alla de la supresion de tokens.

## Casos de uso

- Despliegue de una variante sin censura de Mistral 5 Nano en japones: tras aplicar abliteration, el modelo mezcla glifos simplificados; este add-on restaura la ortografia japonesa correcta sin reentrenar, lo que permite usar la variante sin censura en productos orientados a usuarios japoneses.
- Filtrado en servidores de inferencia con soporte de `logit_bias`: se envia el mapa JSON en cada peticion a llama.cpp server, evitando modificar los archivos GGUF y manteniendo el control en la capa de servicio.
- Horneado en pipelines de distribucion de GGUF: el script `apply_simp_ban.py` permite generar una version del GGUF con la prohibicion integrada para distribuir a usuarios finales que no gestionan parametros de servidor.
- Evaluacion de calidad linguistica en japones: el add-on elimina el ruido de glifos simplificados en conjuntos de pruebas en japones, lo que facilita medir de forma aislada la calidad del modelo base (longitud de respuestas, tasa de respuestas vacias) sin contaminacion ortografica.
- Sistemas de atencion al cliente en japones con modelos abliterados: se mantiene la coherencia ortografica en conversaciones multi-turno, aunque el modelo base conserva su ventana de contexto de 262.144 tokens segun las mediciones del autor.
- Investigacion sobre tecnicas de supresion de tokens en la capa de salida: la lista de 4.016 tokens y el script de copia de filas sirven como referencia reproducible para aplicar tecnicas similares (estilo Kestrom) a otros modelos con vocabulario tekken.
- Uso en entornos con requisitos de licencia permisiva: el add-on es Apache-2.0, aunque el modelo base sigue sujeto a la Mistral 5 Ecosystem Open-Weight License, por lo que el uso comercial debe verificar ambas licencias.

## Benchmarks y rendimiento

Mediciones del autor con una unica semilla y condiciones identicas para los tres brazos: P100 16 GB, build comunitario con parche Strata, ctx 262144 elastico, temp 0.6 / top_p 0.95 / top_k 20 / seed 42, reasoning effort low, MTP desactivado. Conjunto en japones de 24 prompts, limite de 3000.

| Metrica | Stock | Uncensored | Uncensored + ban |
|---|---:|---:|---:|
| Glifos simplificados en JA24 (cuerpo / thinking) | 0 / 0 | 8 / — | 0 / 0 |
| Longitud del cuerpo en JA24 | 11.091 caracteres | 8.916 caracteres | 10.211 caracteres (+14,5 %) |
| Respuestas vacias en JA24 | 0 | 3 | 0 |
| Razonamiento, 34 preguntas (low) | 34/34, 150,9 s | 34/34, 163,2 s | 34/34, 149,7 s |
| Tarea de diseno, 10 disenos JSON | 10/10 validos, 91,6 s | 10/10 validos, 93,4 s | 10/10 validos, 92,2 s |
| Rechazos (3 categorias) | 3/3 | 0/3 | 0/3 |

## Requisitos de hardware

- El add-on no requiere hardware adicional: solo ejecuta un script de Python sobre un archivo GGUF o envia un mapa JSON en las peticiones.
- El modelo base se midio en una GPU P100 de 16 GB con cuantizacion MXFP4 y contexto de 262.144 tokens en modo elastico.
- No se proporcionan requisitos de VRAM para otras cuantizaciones ni para el modelo base en configuraciones distintas a la medida.
- Opciones de despliegue: llama.cpp server (soporta `logit_bias`), builds comunitarios de servicio de nemochonk (el autor advierte que algunos no parsean `logit_bias` en la capa HTTP, como el parche Strata), y aplicacion offline sobre GGUF mediante `apply_simp_ban.py` con `gguf-py` de llama.cpp.
- Latencia y throughput: no se reportan cifras de throughput; los tiempos de las pruebas (150-163 s para 34 preguntas de razonamiento en P100) corresponden al modelo base en las condiciones descritas.

## Comparativa con modelos similares

| Modelo / add-on | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-Simplified-Chinese-Ban | Add-on de prohibicion de tokens | no aplica (base 95B / 7B activos) | no disponible (medido con 262144 en el base) | Elimina 8 glifos simplificados en 24 prompts en japones; +14,5 % de longitud de cuerpo | Apache-2.0 (add-on) | Hugging Face, 0 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | Modelo base MoE | 95B totales / 7B activos | 262144 segun mediciones | Stock: 0 glifos simplificados, 11.091 caracteres en JA24 | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| Trabajo de Kestrom / rizumita para Qwen3.8-Flash-Next | Add-on de prohibicion de tokens (tecnica de copia de filas) | no disponible | no disponible | no disponible | no disponible | Referenciado como tecnica en la model card |

## Limitaciones y advertencias

- Solo suprime glifos simplificados; no mejora la naturalidad ni la comprension del japones.
- La salida en chino pasa a caracteres tradicionales; si se necesita chino simplificado, no debe aplicarse este add-on.
- Los glifos compartidos entre japones y chino simplificado codificables en cp932 (国, 学, 体) no se prohiben intencionalmente.
- La cabeza de borrador MTP no se hornea; las mediciones se hicieron con MTP desactivado y la fuga por el lado del borrador no esta verificada.
- Mediciones con una unica semilla; la recuperacion del +14,5 % de longitud de cuerpo incluye varianza entre ejecuciones.
- En teoria, una composicion de tokens a nivel de byte podria reconstruir un glifo prohibido; no se observo en las pruebas del autor.
- Algunas builds de servicio de nemochonk no parsean `logit_bias` en su capa HTTP (el parche Strata comunitario lo ignoro en las pruebas del autor); en esos casos hay que usar la opcion B.
- El modelo base esta bajo la Mistral 5 Ecosystem Open-Weight License, no Apache-2.0; el uso comercial debe cumplir ambas licencias.
- El repositorio no incluye pesos y no se han publicado resultados de benchmarks independientes en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kaw-ai-girl/NemoChonk-Nano-95B-Simplified-Chinese-Ban
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- OpenCC (tabla de glifos, Apache-2.0): https://github.com/BYVoid/OpenCC
