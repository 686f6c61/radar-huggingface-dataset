# imodels/ilogs-lm

## Resumen

ilogs-lm es el modelo por defecto del compresor sin perdida ilogs, desarrollado por voyage-ai y publicado bajo el identificador imodels/ilogs-lm. No es un modelo generativo al uso: es un modelo de lenguaje de 368 millones de parametros que se combina con codificacion aritmetica para comprimir logs y texto de forma exacta. En un H100 consigue una tasa de compresion de 12,7x sobre una mezcla de logs de agentes de codigo y Wikipedia, con 8 minutos por GB para comprimir y 12 minutos por GB para descomprimir.

Deriva de Qwen3-0.6B-Base, conservando 13 de sus 28 capas, y se distribuye en un formato entero propio (ilogs-int-v3) con pesos int8, escalas de punto fijo y tablas de busqueda. Toda la inferencia, incluida la softmax y la distribucion de codificacion, se ejecuta con aritmetica entera, de modo que los bits codificados no dependen de la GPU, el tamano de lote ni el kernel, y un archivo escrito en una maquina se decodifica de forma identica en cualquier otra.

Su relevancia actual radica en que supera ampliamente a compresores clasicos como xz -9e (5,3x) o zstd -19 --long (5,2x) en ratios, y a compresores de contexto como cmix v21 (9,4x) o paq8px -8 (8,7x) en velocidad, acercandose a llama-zip (15,0x) pero en minutos en lugar de dias. No carga en `transformers` y no esta pensado para generar texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-0.6B-Base, 13 de 28 capas, atencion con ventana deslizante (53 a 1.024 tokens mas 4 tokens sink) |
| Parametros totales | 368M (385.500.743 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana deslizante de 53 a 1.024 tokens por capa; segmentos de 2K, 8K o 16K tokens en el motor |
| Tipos de cuantizacion | int8 con escalas estaticas potencia de dos, claves y valores int8, flujo residual Q16 (formato ilogs-int-v3) |
| Idiomas soportados | multilingue (15 idiomas en el entrenamiento) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato entero ilogs-int-v3 (405 MB, sha256 034f5cc8c83be1b2c9042ca94592b327ad9120c16722a1d963bcc3b032070d3d) mas diccionario de pares de tokens en `pairs/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B-Base y conserva las capas 0, 1, 2, 6, 10, 11, 16, 19-22, 26 y 27, con tamano oculto de 1024, 16 cabezas de consulta y 8 de clave-valor, MLP de 3072 y embeddings atados. Cada capa atiende mediante ventana deslizante de entre 53 y 1.024 tokens, mas 4 tokens sink, por lo que el coste por token no crece con el contexto. La entrada admite ademas 4.096 pares frecuentes de tokens como posiciones unicas (embedding de pares aprendido) y un token extra solo de entrada (id 151669) que marca repeticiones largas, las cuales el motor copia en lugar de codificar.

El formato entero ilogs-int-v3 ejecuta todas las operaciones con aritmetica entera: pesos y activaciones int8 sobre escalas estaticas potencia de dos, claves y valores int8 y flujo residual Q16. El entrenamiento consistio en ajuste completo durante 15.000 pasos (11,9B tokens, aproximadamente una pasada) en 16 H100, con 39 horas-GPU totales, AdamW, tasa de aprendizaje 1,2e-4 con 100 pasos de calentamiento y decaimiento coseno hasta el 10%, filas de 16.512 tokens cortadas en unidades de 5.120, destilacion de conocimiento desde un modelo ilogs anterior (peso 0,5) y entrenamiento consciente de cuantizacion alineado con el formato entero.

Los datos (Mix v7) suman 11,7B tokens de 131 fuentes publicas: 50% logs de agentes de codigo, ejecuciones multiagente y llamadas a herramientas (101 datasets), 20% logs de sistema (aplicacion, nube, CI, seguridad; 20 datasets), 11% prosa de FineWeb-Edu, 8% codigo de Stack v2 solo con licencias permisivas, 6% datos estructurados (JSON, YAML, XML, CSV) de Stack v2 y 6% prosa multilingue de FineWeb-2 en 15 idiomas. Todas las fuentes tienen licencias permisivas (Apache-2.0, MIT, CC-BY-4.0, CC0).

## Capacidades

- Compresion sin perdida de logs y texto mediante codificacion aritmetica guiada por el modelo.
- Descompresion bit-exacta e identica en GPU NVIDIA, GPU de Apple Silicon y CPU.
- Modo de copia de repeticiones largas mediante el token de entrada 151669.
- Tokenizacion con diccionario de 4.096 pares frecuentes como posiciones unicas.
- Inferencia con aritmetica entera determinista, independiente de GPU, lote y kernel.
- Soporte multilingue (15 idiomas en entrenamiento).
- No soporta generacion de texto, tool calling, agentes, vision ni audio; el pipeline es `other`.

## Casos de uso

- Archivado de logs de agentes de codigo: el modelo esta entrenado con un 50% de trazas de agentes (OpenCode, Claude Code, Codex) y alcanza ratios de 20,3x en logs, por lo que es adecuado para almacenar sesiones largas de agentes con recuperacion exacta.
- Compresion de logs de sistema en produccion: con un 20% de datos de aplicacion, nube, CI y seguridad, puede reducir el almacenamiento de logs operativos manteniendo descompresion verificable mediante sha256 y autotest.
- Archivado de codigo fuente: ratio de 15,5x en codigo, util para repositorios historicos o artefactos de build que deben conservarse sin perdida.
- Almacenamiento de JSON y CSV: ratios de 14,3x y 9,9x respectivamente, aplicable a exportaciones de bases de datos o registros estructurados.
- Archivado de transcripciones de chat: ratio de 13,8x, adecuado para conservar conversaciones de soporte o registros de auditoria.
- Compresion de documentacion y prosa multilingue: ratios de 11,7x en documentacion y 7,7x en prosa multilingue, util para corpus de referencia o documentacion tecnica.
- Integracion en pipelines de CI/CD: la API de Python (`ilogs.compress` / `ilogs.decompress`) permite comprimir artefactos de forma programatica con garantia de integridad.

## Benchmarks y rendimiento

Resultados del informe de ilogs sobre la mezcla de benchmark (logs de agentes de codigo ponderados 3/4, enwik8 1/4) en un H100 con 8 nucleos de CPU:

| Compresor | Ratio | Comprimir por GB | Descomprimir por GB |
|---|---:|---:|---:|
| ilogs-lm, segmentos de 16K tokens (por defecto por encima de 4 MiB) | 12,7 | 8 min | 12 min |
| ilogs-lm, segmentos de 8K tokens | 12,6 | 8 min | 12 min |
| ilogs-lm, segmentos de 2K tokens | 11,7 | 8 min | 11 min |
| ilogs-lm-long (16K) | 14,6 | 27 min | 1,7 h |
| llama-zip (Llama-3.1-8B) | 15,0 | 19 dias | no disponible |
| cmix v21 | 9,4 | 18,6 h | 17,6 h |
| paq8px -8 | 8,7 | 4,1 h | 3,9 h |
| xz -9e | 5,3 | 33 s | no disponible |
| zstd -19 --long | 5,2 | 23 s | no disponible |

Ratios en archivos retenidos de otros tipos: logs 20,3; codigo 15,5; JSON 14,3; transcripciones de chat 13,8; documentacion 11,7; codigo minificado 10,3; CSV 9,9; prosa multilingue 7,7.

## Requisitos de hardware

- VRAM estimada: aproximadamente 12 GB libres en GPU NVIDIA para el modelo y el motor.
- GPU recomendadas: H100 (referencia de los benchmarks); cualquier GPU NVIDIA con unos 12 GB libres.
- Tambien funciona en la GPU de un Mac con Apple Silicon y en CPU (exacto pero muy lento).
- El repositorio ocupa 0,4 GB y el archivo de pesos 405 MB.
- Despliegue: libreria `ilogs` (pip install ilogs), CLI (`ilogs archivo.txt` y `ilogs -d archivo.ilog`) y API de Python (`ilogs.compress` / `ilogs.decompress`). No carga en `transformers`, vLLM, llama.cpp ni Ollama.
- Requisitos de entorno: Python 3.11+ y compilador de C en Linux o macOS.
- Latencia y throughput: 8 min por GB para comprimir y 12 min por GB para descomprimir en un H100 con 8 nucleos de CPU (segmentos de 16K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ratio | Velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ilogs-lm | 368M | ventana 53-1.024 tokens; segmentos 2K-16K | 12,7x | 8 min zip / 12 min unzip por GB | Apache-2.0 | Hugging Face (imodels/ilogs-lm) |
| ilogs-lm-long | no disponible | segmentos de 16K | 14,6x | 27 min zip / 1,7 h unzip por GB | no disponible | Hugging Face (imodels/ilogs-lm-long) |
| llama-zip (Llama-3.1-8B) | 8B | no disponible | 15,0x | 19 dias por GB | no disponible | no disponible |
| cmix v21 | no aplica (compresor clasico) | no disponible | 9,4x | 18,6 h zip / 17,6 h unzip por GB | no disponible | no disponible |
| paq8px -8 | no aplica (compresor clasico) | no disponible | 8,7x | 4,1 h zip / 3,9 h unzip por GB | no disponible | no disponible |
| xz -9e | no aplica (compresor clasico) | no disponible | 5,3x | 33 s por GB | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para generar texto, razonar ni atender peticiones; el pipeline es `other`.
- No carga en `transformers` ni en motores de inferencia estandar; requiere la libreria `ilogs`.
- La descompresion en CPU es exacta pero muy lenta.
- Requiere un compilador de C y Python 3.11+ en Linux o macOS.
- La ventana de atencion es corta por capa (53 a 1.024 tokens); el contexto efectivo depende de la segmentacion (2K, 8K o 16K tokens).
- El modelo se valida con sha256 y un autotest que debe reproducir archivos conocidos antes de escribir; un fallo de integridad impide operar.
- Riesgo de alucinacion no aplica en el sentido generativo, pero el modelo no debe interpretarse como fuente de conocimiento.
- Licencia Apache-2.0: permite uso comercial con atribucion y avisos correspondientes.
- Los ratios dependen del tipo de archivo: en prosa multilingue baja a 7,7x y en CSV a 9,9x.
- No hay datos publicados de sesgos, evaluaciones de seguridad ni comportamiento fuera de los dominios de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/imodels/ilogs-lm
- Modelo de alto ratio: https://huggingface.co/imodels/ilogs-lm-long
- Repositorio ilogs: https://github.com/voyage-ai/ilogs
- Datos de evaluacion: https://github.com/voyage-ai/ilogs/blob/main/research/compress_v1/data/benchmarks/eval_data/README.md
- Dataset PairLogs: https://huggingface.co/datasets/zanwenfu/PairLogs
- enwik8 / enwik9: https://mattmahoney.net/dc/textdata.html
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
