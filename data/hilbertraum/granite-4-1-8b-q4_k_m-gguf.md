# HilbertRaum/granite-4.1-8b-Q4_K_M-GGUF

## Resumen

Granite 4.1 8B es un modelo de lenguaje de 8.790 millones de parametros desarrollado por IBM, publicado bajo licencia Apache 2.0. Esta ficha describe la version cuantizada Q4_K_M en formato GGUF distribuida por el usuario HilbertRaum, que es una copia sin modificar del archivo oficial publicado por IBM en `ibm-granite/granite-4.1-8b-GGUF`. El modelo base pertenece a la familia Granite de IBM, orientada a tareas empresariales de generacion de texto, razonamiento y generacion de codigo.

La relevancia de esta variante concreta es practica: al estar cuantizada a 4 bits en formato GGUF, permite ejecutar un modelo de casi 9.000 millones de parametros en hardware de consumo, con un requisito de 12 GB de RAM minima (16 GB recomendados) o 9 GB de VRAM para ejecucion completa en GPU. Esto la convierte en una opcion viable para despliegues locales y offline mediante llama.cpp u Ollama.

El repositorio no aporta informacion propia sobre arquitectura, datos de entrenamiento ni capacidades del modelo base; solo documenta el proceso de cuantizacion, el checksum SHA-256 del archivo y los resultados de un benchmark interno de calidad. Por tanto, los detalles tecnicos del modelo original se marcan como no disponibles cuando no constan en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer de IBM; no detallado en la informacion) |
| Parametros totales | 8.791.592.960 |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible en la informacion (el ejemplo de uso de llama.cpp emplea `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (unica variante en este repo) |
| Idiomas soportados | no disponible (el benchmark interno evalua aleman e ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base `ibm-granite/granite-4.1-8b` en los datos proporcionados. El unico dato estructural verificable es el numero total de parametros (8.791.592.960) y que se trata de un modelo de generacion de texto conversacional. No consta si emplea attention lineal, decodificacion especulativa, mezcla de expertos ni ninguna otra innovacion arquitectonica.

Respecto al entrenamiento, el repositorio no documenta el numero de tokens, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se indica el proceso de cuantizacion mas alla de que el archivo es una copia sin modificar del original de IBM, identificado por la revision `865b82c2e7` y verificado mediante SHA-256 (`ed902ac9eb6adce5a90c6a08c8ea201b50e23fdc5976d1cd0362006afac5309e`).

## Capacidades

- Generacion de texto conversacional en formato multi-turno (etiqueta `conversational`).
- Generacion de texto general mediante pipeline `text-generation`.
- Ejecucion local y offline a traves de llama.cpp, con soporte de plantillas de chat mediante `--jinja`.
- Evaluado en tareas de aleman e ingles en el benchmark interno de HilbertRaum (siete tareas, 5.700 peticiones por modelo).
- Compatibilidad declarada con endpoints (`endpoints_compatible`).
- No consta soporte explicito de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno ejecutandose integramente en el equipo del usuario, sin conexion a internet, gracias al formato GGUF y a llama.cpp con plantilla de chat activada.
- Procesamiento de texto en entornos con requisitos de privacidad: al ejecutarse offline, permite resumir, reescribir o clasificar documentos sensibles sin enviar datos a servicios externos.
- Prototipado rapido de aplicaciones de IA generativa: con 12 GB de RAM minima y 9 GB de VRAM, es adecuado para equipos de desarrollo con GPU de gama media-alta que necesitan un modelo de ~8B parametros para iterar.
- Generacion de texto en aleman e ingles: el benchmark interno reporta puntuaciones de 79,3 y 82,8 respectivamente, lo que lo hace util para tareas de redaccion en esos idiomas.
- Despliegue en aplicaciones de escritorio: la app HilbertRaum lo integra como opcion seleccionable, verificando el archivo por SHA-256, lo que simplifica su distribucion a usuarios finales.
- Evaluacion comparativa de modelos: sirve como referencia cuantizada de la familia Granite 4.1 para comparar calidad frente a otros modelos de tamano similar en pruebas locales.

## Benchmarks y rendimiento

Los unicos datos disponibles proceden del benchmark interno de HilbertRaum, que evalua calidad de respuesta (no velocidad) sobre siete tareas en aleman e ingles con 5.700 peticiones por modelo y llama.cpp como motor de inferencia.

| Metrica | Resultado |
|---|---|
| Calidad global (0 a 100) | 79,0 |
| Aleman | 79,3 |
| Ingles | 82,8 |
| Posicion entre 29 archivos de modelo | 20 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El propio autor advierte que hay una sola ejecucion por modelo y que diferencias de uno o dos puntos no constituyen un ranking fiable.

## Requisitos de hardware

- RAM minima: 12 GB.
- RAM recomendada: 16 GB.
- VRAM para ejecucion completa en GPU: 9 GB (con los ajustes de inicio de la app HilbertRaum).
- GPU consumer compatibles: tarjetas con 9 GB o mas de VRAM, como RTX 3080 de 10 GB, RTX 4070 de 12 GB, RTX 4080, RTX 4090 o AMD con VRAM equivalente. No consta soporte verificado para GPUs de 8 GB.
- GPU profesionales: A100, H100 y similares no son necesarias para este tamano, pero son compatibles.
- Opciones de despliegue: llama.cpp (`llama-server -m granite-4.1-8b-Q4_K_M.gguf --jinja -c 8192`), Ollama y la propia app HilbertRaum. No consta soporte verificado de vLLM o TGI para este archivo GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos alternativos en la informacion proporcionada, por lo que la comparacion se limita a caracteristicas estructurales conocidas.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Granite 4.1 8B Q4_K_M (este) | 8.791 M | no disponible | Apache 2.0 | GGUF |
| Modelos comparables de ~8B | no disponible | no disponible | no disponible | no disponible |

No es posible establecer una comparativa cuantitativa con alternativas sin datos de benchmarks publicados en la informacion disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; se desconoce su comportamiento en dominios sensibles.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano; no se aportan datos de evaluacion de factualidad.
- El benchmark interno solo cubre aleman e ingles, por lo que el rendimiento en castellano u otros idiomas no esta verificado.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo original en safetensors; puede degradar tareas de razonamiento complejo o generacion de codigo.
- La longitud de contexto no esta documentada; el ejemplo oficial usa 8.192 tokens, valor que no debe asumirse como maximo del modelo.
- Licencia Apache 2.0: permite uso comercial, pero el credito del modelo corresponde a IBM y el repositorio es una redistribucion sin modificaciones.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta; es una copia de respaldo, no la fuente oficial.
- No consta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Repositorio de esta cuantizacion: https://huggingface.co/HilbertRaum/granite-4.1-8b-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b
- GGUF oficial de IBM: https://huggingface.co/ibm-granite/granite-4.1-8b-GGUF
- App HilbertRaum: https://hilbertraum.ai
- Metodologia del benchmark: https://hilbertraum.ai/en/benchmark/
