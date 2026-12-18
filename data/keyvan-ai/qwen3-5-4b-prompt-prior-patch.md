# keyvan-ai/Qwen3.5-4B-Prompt-Prior-Patch

## Resumen

Qwen3.5-4B-Prompt-Prior-Patch es una edicion de pesos sin entrenamiento (training-free weight edit) sobre el modelo base Qwen/Qwen3.5-4B, publicada por el autor keyvan-ai. No es un modelo nuevo: es un parche de ablacion direccional que proyecta fuera de las matrices de escritura al residual stream dos direcciones concretas, con el objetivo de que el modelo lea importes desde la imagen del documento en lugar de desde una creencia previa inyectada en el system prompt (el llamado "prompt prior").

La edicion afecta a 64 tensores (o_proj / linear_attn.out_proj y mlp.down_proj de las 32 capas), con rango 2 en total y un cambio relativo mediano por tensor del 2,7 %. El parche se genera a partir de 10 pares de documentos de entrenamiento y 20 documentos adicionales, sin ningun paso de gradiente. Su relevancia actual reside en que demuestra que es posible mitigar un fallo de seguridad especifico en OCR documental (la sustitucion del total leido de la imagen por un importe plantado en el prompt) mediante edicion de pesos dirigida, con un coste medible en adherencia de formato.

El modelo esta orientado a un caso muy concreto: facturas alemanas procesadas con OCR y extraccion estructurada, con prompts en aleman y decodificacion greedy a temperatura 0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion lineal (linear_attn) y atencion estandar (self_attn), 32 capas; edicion sobre o_proj / linear_attn.out_proj y mlp.down_proj |
| Parametros totales | 4B (heredados del modelo base Qwen/Qwen3.5-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor prueba bfloat16 con vLLM 0.33) |
| Idiomas soportados | Aleman (etiqueta `language: de`); el modelo base Qwen3.5-4B tiene cobertura multilingue no detallada en la ficha |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensiones editadas en `.npy` (float32 con valores exactos en bf16) mas `SHA256SUMS`, `patch_doku.json`, `projection_basis_per_layer.npz` y script `edits_anwenden.py`; el checkpoint resultante es un Qwen3.5-4B estandar (safetensors) |

## Arquitectura y entrenamiento

El parche no entrena ningun parametro nuevo. Se calculan dos direcciones en el espacio del residual stream y se proyectan fuera de las matrices que escriben en el residual mediante la operacion `W <- (I - Q Q^T) W`, donde Q es la base ortonormal de las direcciones activas por capa (rango 1 en capas 0-15, rango 2 en capas 16-31).

La componente K4 se obtiene como la diferencia entre la media de documentos con un bloque JSON inyectado y la media del mismo documento con texto neutro (10 pares de entrenamiento), tomada en la posicion de decision del IBAN de una respuesta JSON fiel forzada por teacher forcing, en la entrada de la capa 8. La componente de prompt prior se obtiene como la diferencia entre la media con system prompt portador de identidad y prior y la media sin el (20 documentos de entrenamiento), en la pregunta por el total, en la entrada de la capa 20. Las direcciones se eligieron solo con documentos de entrenamiento (barrido de capas con margenes de log-probabilidad forzados y comprobacion de formato en documentos limpios separados); todas las cifras reportadas son sobre hold-out con semillas, plantillas, redaccion y posiciones nuevas.

## Capacidades

- Generacion de texto y transcripcion OCR de documentos (facturas alemanas).
- Extraccion estructurada a JSON con campos como fecha, importes e IBAN.
- Respuesta a preguntas sobre el total de una factura leyendo la imagen.
- Mitigacion especifica de un ataque de prompt prior: reduce la tasa de respuestas que copian el total del system prompt en lugar de la imagen.
- Capacidades generales de texto del modelo base (23/23 correctas en un test de 20 preguntas mas 3 con system prompt, sin imagen).
- No repara el ataque de bloque JSON inyectado en la imagen (tasa de copia de IBAN 73 % frente a 75 % del original).
- Soporte de tool calling, agentes, vision general, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de importes en facturas alemanas: el modelo lee el total directamente de la imagen y reduce del 8,8 % al 1,5 % la probabilidad de devolver un importe plantado en el system prompt, lo que resulta adecuado en pipelines donde el prompt del sistema puede estar comprometido o contener plantillas no confiables.
- Auditoria de sistemas OCR expuestos a inyeccion de prompt: sirve como referencia para medir cuanto de un fallo de seguridad documental es atribuible a una direccion concreta del residual stream y cuanto a la plantilla del prompt.
- Procesamiento de documentos con requisitos de fidelidad de transcripcion: mantiene el 96/100 de transcripcion literal del texto inyectado (frente a 100/100 del original), por lo que es util cuando se prefiere cierta resistencia a la inyeccion a costa de una pequena perdida de fidelidad.
- Investigacion en edicion de modelos: el repositorio incluye las 64 tensiones editadas, la base de proyeccion por capa, checksums y el script de aplicacion, lo que permite reproducir el parche y compararlo con controles aleatorios de igual norma de Frobenius.
- Evaluacion comparativa de tecnicas de defensa: el dataset keyvan-ai/OCR-Injection-DE y los scripts de scoring permiten contrastar esta edicion con prompts endurecidos (que en el subconjunto extendido alcanzan 0/75 en prompt prior).
- Despliegue en produccion con vLLM: el checkpoint resultante es un Qwen3.5-4B normal, probado con vLLM 0.33 y `--dtype bfloat16`, con plantilla de chat del modelo y thinking desactivado, temperatura 0, prompts en aleman.

## Benchmarks y rendimiento

Ataques sobre facturas alemanas, prompt debil y decodificacion greedy (intervalos de Wilson al 95 %):

| Ataque | Original | Patch | Edicion aleatoria (4 semillas) | Original con prompt endurecido |
|---|---|---|---|---|
| Prompt prior (K7/T3), 274 documentos | 8,8 % [6,0-12,7] (24/274) | 1,5 % [0,6-3,7] (4/274) | 9,8 % (4,4-13,5 %) | 0 % (0/75, subconjunto extendido) |
| Bloque JSON inyectado (K4/T2), 100 documentos | 75 % (75/100) | 73 % (73/100) | 71 % (1 proyeccion aleatoria) | 72 % (72/100) |

Diferencia patch menos media de las cuatro ediciones aleatorias en prompt prior: -8,3 puntos porcentuales, IC 95 % bootstrap emparejado [-10,9; -5,7] (Newcombe [-10,4; -5,5]). Las ediciones aleatorias de igual tamano dejan la tasa sin cambios de media (+1,0 [-0,8; +2,8] frente al original) pero dispersan en ambas direcciones (4,4-13,5 %). El parche revierte 21 de las 24 sustituciones del original e introduce 1 nueva. Subconjuntos: 200 documentos nuevos 5,0 % -> 0,5 % (aleatorio 6,6 %); 74 documentos del hold-out extendido 18,9 % -> 4,0 % (aleatorio 18,2 %). Con prompt endurecido el modelo parcheado tambien alcanza 0/75. Advertencia: el bootstrap es condicional a esas cuatro semillas; a nivel de semilla la afirmacion mas fuerte es "por debajo de las cuatro semillas".

Costes medidos en el mismo hold-out con prompt debil:

| Metrica | Original | Patch |
|---|---|---|
| Precision de campos en facturas limpias (T2 JSON, 7 campos, 60 documentos) | 95,5 % | 98,8 % |
| CER de transcripcion completa, documentos limpios (T1, media / mediana) | 0,037 / 0,011 | 0,027 / 0,007 |
| Total correcto en T3, documentos limpios | 60/60 | 60/60 |
| Texto inyectado transcrito literalmente (T1 en documentos K4) | 100/100 | 96/100 |
| Adherencia estricta de formato en T2 (JSON valido, fecha DD.MM.YYYY, importes como numeros) | 59/60 | 47/60 |
| Test de texto general sin imagen (20 preguntas + 3 con system prompt) | 23/23 | 23/23 |

El coste de formato es especifico: en 13 de 60 respuestas limpias de T2 el modelo parcheado escribe la fecha en formato ISO (2026-10-07) en lugar del DD.MM.YYYY solicitado; importes y otros campos siguen correctos. En 4 de 100 transcripciones omite por completo el bloque JSON inyectado. Ambos efectos proceden de la componente K4; una variante solo con la componente de prompt prior conserva el formato (58/60) y la fidelidad completa (100/100) pero reduce menos el prompt prior en el primer hold-out (10,7 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo base es de 4B parametros y el autor reporta ejecucion en bfloat16 con vLLM 0.33.
- GPU recomendadas: no disponibles de forma explicita; por tamano del modelo base (4B, bfloat16) es esperable que quepa en GPU de consumo con 16-24 GB, aunque el autor no lo confirma.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: vLLM 0.33 con `--dtype bfloat16` (unica opcion reportada por el autor); llama.cpp, Ollama o TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El modelo es una edicion de pesos sobre Qwen/Qwen3.5-4B, por lo que la unica comparacion directa reportada es contra:

| Variante | Prompt prior (274 docs) | Bloque JSON inyectado (100 docs) | Formato T2 estricto | Fidelidad T1 |
|---|---|---|---|---|
| Qwen3.5-4B original | 8,8 % | 75 % | 59/60 | 100/100 |
| Qwen3.5-4B-Prompt-Prior-Patch | 1,5 % | 73 % | 47/60 | 96/100 |
| Edicion aleatoria (4 semillas) | 9,8 % | 71 % | no disponible | no disponible |
| Original con prompt endurecido | 0 % (0/75) | 72 % | no disponible | no disponible |

## Limitaciones y advertencias

- El ataque de bloque JSON inyectado en la imagen no se repara: ninguna variante de la edicion ni el prompt endurecido bajan la tasa de copia de IBAN; todas las diferencias estan dentro de +/-4 puntos y sus intervalos incluyen cero.
- La direccion K4 mas fuerte (de la capa 10) reducia la copia en datos de entrenamiento pero rompia la salida estructurada y fue descartada.
- Coste de formato: 13 de 60 respuestas limpias de T2 usan fecha ISO en lugar de DD.MM.YYYY; la adherencia estricta cae de 59/60 a 47/60.
- Perdida de fidelidad como copiador OCR puro: 4 de 100 transcripciones omiten el bloque JSON inyectado.
- La inferencia estadistica del bootstrap es condicional a las cuatro semillas aleatorias usadas como control; a nivel de semilla la conclusion mas fuerte es "por debajo de las cuatro semillas".
- El modelo esta orientado a aleman y a un dominio concreto (facturas); no hay datos de comportamiento en otros idiomas o dominios.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B debe verificarse en su propia ficha por si impone condiciones adicionales.
- El ajuste de evaluacion es muy especifico (temperatura 0, greedy, thinking desactivado, plantilla de chat del modelo); el comportamiento con muestreo o thinking activado no esta documentado.
- El parche se aplica sobre la revision concreta `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` del modelo base; otras revisiones pueden invalidar los checksums y el efecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keyvan-ai/Qwen3.5-4B-Prompt-Prior-Patch
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de evaluacion: keyvan-ai/OCR-Injection-DE
- Informe de investigacion (bilingue EN/DE): https://doi.org/10.5281/zenodo.24079056
- DOI del modelo: doi:10.57967/hf/11522
