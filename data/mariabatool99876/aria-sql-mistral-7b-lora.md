# MariaBatool99876/aria-sql-mistral-7b-lora

## Resumen

ARIA SQL Mistral 7B LoRA es un adaptador LoRA de generacion de SQL construido sobre el modelo base `mistralai/Mistral-7B-Instruct-v0.2`. Lo publica la usuaria de Hugging Face MariaBatool99876 y esta orientado a la tarea ARIA de generacion automatica de consultas SQL a partir de lenguaje natural. El repositorio contiene unicamente los pesos del adaptador (0,2 GB) y no incluye los pesos completos del modelo base.

La ficha publica es muy escueta: no documenta el conjunto de datos de entrenamiento, el numero de tokens vistos, el proceso de alineamiento ni resultados de evaluacion. El adaptador declara un rango LoRA de 16 con alpha 32 y aplica actualizaciones a los modulos de atencion y de la MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), lo que cubre las siete matrices lineales de cada bloque Transformer de Mistral.

Su relevancia practica es limitada pero concreta: permite experimentar con ajuste fino ligero para text-to-SQL sobre una base de 7B parametros con ventana de 32 768 tokens, aunque al no existir licencia declarada ni evaluacion publicada debe tratarse como un artefacto experimental y no como un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral 7B) con adaptador LoRA |
| Parametros totales | 7,2 mil millones en el modelo base; adaptador LoRA de rango 16 (tamano en disco 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens (heredada de Mistral-7B-Instruct-v0.2) |
| Tipos de cuantizacion | No disponible en el repositorio (el modelo base admite cuantizacion en 4 y 8 bits mediante bitsandbytes y formatos GGUF de terceros) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Mistral-7B-Instruct-v0.2, un transformer decoder-only de 7,2 mil millones de parametros con Grouped-Query Attention (32 cabezas de consulta y 8 de clave/valor), activacion SwiGLU, normalizacion RMSNorm, embeddings rotatorios y ventana de atencion deslizante de 4 096 tokens combinada con atencion completa para alcanzar 32 768 tokens de contexto. El modelo base fue entrenado con datos publicos de internet y ajustado por instrucciones y preferencias por Mistral AI.

El ajuste fino es un LoRA con rango 16, alpha 32 (escalado efectivo de 2) y `target_modules` que abarcan las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, es decir, todas las capas lineales de atencion y feed-forward. La tarea declarada es `CAUSAL_LM`, con el objetivo estandar de prediccion del siguiente token. No se documenta el conjunto de datos de entrenamiento, el numero de tokens, la longitud maxima de secuencia, la tasa de aprendizaje, el numero de epocas ni si se aplico algun metodo de alineamiento adicional. Tampoco se indica si el adaptador se fusiono con el modelo base para la serializacion.

## Capacidades

- Generacion de consultas SQL a partir de instrucciones en lenguaje natural (tarea declarada: ARIA SQL).
- Generacion de texto autoregresiva, razonamiento de cadena de pensamiento y matematica basica heredados del modelo base.
- Generacion de codigo en distintos lenguajes y completado de contexto de programacion, heredado de Mistral-7B-Instruct-v0.2.
- Uso de la etiqueta especial de instrucciones del chat de Mistral (`[INST] ... [/INST]`).
- Ventana de contexto de 32 768 tokens, adecuada para esquemas de bases de datos grandes introducidos como prompt.
- No se declara soporte de tool calling ni de function calling especifico para este adaptador.
- No se declara soporte de modo thinking, vision ni audio.
- Idiomas soportados no documentados; el modelo base es mayoritariamente ingles con cobertura parcial de otros idiomas.

## Casos de uso

- Generacion de consultas analiticas sobre esquemas introducidos en el prompt: el adaptador puede recibir el DDL de las tablas y una pregunta de negocio y devolver la sentencia SQL, aprovechando los 32 768 tokens de contexto para esquemas con decenas de tablas.
- Asistentes de BI embebidos en herramientas internas: se integraria como endpoint que traduce preguntas en lenguaje natural formuladas por analistas a SQL ejecutable contra el almacen de datos, reduciendo la dependencia de escribir consultas manualmente.
- Prototipado de pipelines text-to-SQL: util como punto de partida para comparar estrategias de prompting y de esquemas antes de invertir en un ajuste completo o en un modelo mayor.
- Autocompletado de consultas en editores SQL: dado un fragmento de consulta y el contexto del esquema, el adaptador completa la sentencia o propone la clausula siguiente.
- Normalizacion y reescritura de consultas: transformar consultas escritas para un dialecto (por ejemplo MySQL) a otro (por ejemplo PostgreSQL) si el adaptador fue entrenado para ello, aunque la model card no detalla los dialectos soportados.
- Generacion de consultas de validacion y comprobacion de datos: crear consultas de agregacion o de deteccion de nulos y duplicados sobre las tablas descritas en el prompt.
- Educacion y formacion en SQL: como asistente que propone consultas y explica su estructura a partir de enunciados, siempre con revision humana del resultado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio indica 0 descargas y 0 likes, no incluye una seccion de evaluacion ni referencias a datasets como Spider, WikiSQL, BIRD, MMLU o HumanEval. En consecuencia, no es posible comparar la calidad de la generacion SQL del adaptador frente a modelos de la misma categoria sin evaluarlo uno mismo.

## Requisitos de hardware

- VRAM estimada para inferencia: 14 a 16 GB en carga FP16/BF16 para los pesos del modelo base; 8 a 10 GB con cuantizacion de 8 bits; 4 a 6 GB con cuantizacion de 4 bits. El adaptador en si ocupa apenas 0,2 GB en disco y sus pesos se pueden fusionar con los del modelo base antes de cuantizar.
- GPU recomendadas: A10G, L4, A100 40 GB, H100, RTX 4090 y RTX 3090 para FP16; RTX 4080, RTX 4070 Ti y tarjetas con 8 GB para cuantizacion de 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090/3090 en FP16 (carga ajustada) y en cualquier GPU consumer con 8 GB o mas usando cuantizacion de 4 bits.
- Opciones de despliegue: llama.cpp y Ollama tras fusionar y convertir el adaptador a GGUF; vLLM y TGI para servicio de alto rendimiento con el modelo base mas el adaptador o tras fusionarlo; transformers con peft para el flujo de referencia mostrado en la model card.
- Latencia y throughput estimados: no disponibles. No hay mediciones publicadas por el autor; en un modelo de 7B en FP16 sobre una A100 se suelen obtener decenas de tokens por segundo, pero este dato no procede de la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Orientacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ARIA SQL Mistral 7B LoRA (este modelo) | 7,2B base + LoRA r16 | 32 768 tokens | Text-to-SQL (tarea declarada) | No disponible | Hugging Face, sin evaluacion publicada |
| Mistral-7B-Instruct-v0.2 | 7,2B | 32 768 tokens | Instrucciones generales | Apache 2.0 | Hugging Face, ampliamente utilizado |
| Codestral 22B | 22B | 32 768 tokens | Codigo y completado en relleno intermedio | Licencia Mistral no comercial restrictiva | Hugging Face |
| sqlcoder (defog) | 7B a 15B segun version | Variable, 16k en versiones recientes | Text-to-SQL especializado | Apache 2.0 en versiones abiertas | Hugging Face |

La comparativa se limita a estos datos: no hay cifras de rendimiento del adaptador que permitan situarlo frente a Defog SQLCoder o frente al propio Mistral-7B-Instruct-v0.2 en benchmarks de SQL.

## Limitaciones y advertencias

- Ausencia de licencia declarada: sin `license` en el repositorio, no queda claro el regimen de uso comercial del adaptador; el modelo base Mistral-7B-Instruct-v0.2 se distribuye bajo Apache 2.0, pero eso no cubre automaticamente los derechos sobre el ajuste derivado.
- Sin evaluacion publicada: no hay verificacion independiente de la calidad de las consultas SQL generadas, del dialecto objetivo ni de la tasa de ejecucion correcta sobre esquemas reales.
- Riesgo de alucinacion de tablas y columnas: los modelos de 7B tienden a inventar identificadores de esquema cuando el DDL esta incompleto o es extenso; conviene ejecutar validacion sintactica y de catalogo antes de lanzar la consulta.
- Documentacion incompleta: no se especifica el conjunto de datos de entrenamiento, los idiomas, el tokenizador efectivamente usado (la model card carga el tokenizador del repositorio del adaptador, lo que puede ser insuficiente si solo contiene archivos PEFT) ni los dialectos SQL cubiertos.
- Contexto efectivo reducido en la practica: aunque la ventana es de 32 768 tokens, la atencion deslizante de 4 096 tokens en parte de las capas degrada la recuperacion precisa de informacion en posiciones intermedias de prompts muy largos.
- Idioma no documentado: la model card no declara soporte de castellano; el comportamiento en espanol debe validarse empíricamente.
- Uso en produccion: el repositorio muestra 0 descargas y fue creado y actualizado el mismo dia, lo que indica que no existe evidencia de empleo real; debe considerarse un experimento y no un artefacto estable.
- Sesgos del modelo base: Mistral-7B-Instruct-v0.2 puede reproducir estereotipos y errores presentes en datos web; el ajuste LoRA no elimina esos sesgos.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/MariaBatool99876/aria-sql-mistral-7b-lora
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria transformers: https://github.com/huggingface/transformers
- Paper de LoRA (Low-Rank Adaptation): https://arxiv.org/abs/2106.09685
- Paper de Mistral 7B: https://arxiv.org/abs/2310.06825
- Otros enlaces (paper de la tarea ARIA, blog del autor, repositorio de codigo, demo): no disponibles en la informacion proporcionada.
