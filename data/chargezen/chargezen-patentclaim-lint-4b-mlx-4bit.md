# Chargezen/Chargezen-PatentClaim-Lint-4B-MLX-4bit

## Resumen

Chargezen-PatentClaim-Lint-4B-MLX-4bit es un modelo de lenguaje especializado en el linting formal de reivindicaciones de patentes estadounidenses, derivado de Qwen/Qwen3.5-4B y ajustado mediante LoRA sobre un corpus de reivindicaciones de USPTO y BIGPATENT. Lo desarrolla Chargezen y se distribuye en formato MLX cuantizado a 4 bits (group_size = 64) para ejecucion nativa en Apple Silicon, con un peso en disco de aproximadamente 2,4 GB y un consumo estimado de unos 2,5 GB de memoria unificada.

El modelo resuelve un problema concreto de confidencialidad en el ambito de la propiedad intelectual: los abogados de patentes e inventores necesitan validar reivindicaciones antes de presentarlas, pero no pueden enviar invenciones no publicadas a servicios en la nube. Al ejecutarse integramente en local con `mlx_lm`, permite auditar arboles completos de reivindicaciones independientes y dependientes sin salida de datos a la red.

Su relevancia tecnica radica en el pipeline de cuantizacion: la LoRA se fusiona con `--dequantize` en `mlx_lm` antes de cuantizar, preservando la convencion nativa `+1.0` de RMSNorm de MLX y evitando discrepancias que aparecen al aplicar la des-saneizacion de Hugging Face antes de cuantizar. El autor reporta un 98,33 % de exactitud estricta en cuatro campos sobre el conjunto PatentClaimLintBench-2027, frente al 10,00 % del Qwen3.5-4B sin adaptar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-4B), pesos cuantizados en MLX |
| Parametros totales | 4B (segun nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit con group_size = 64 (formato MLX nativo) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (libreria mlx-lm) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de 4B parametros, y le aplica un adaptador LoRA denominado Chargezen/Chargezen-PatentClaim-Lint-4B-LoRA. El proceso de fusion se realizo en `mlx_lm` con `--dequantize`, de modo que la cuantizacion a 4 bits se aplica inmediatamente despues, conservando la convencion nativa `+1.0` de RMSNorm de MLX. El autor advierte que hacer la des-saneizacion de Hugging Face antes de cuantizar introduciria desajustes sutiles en RMSNorm.

Los datos de entrenamiento provienen de dos corpus: el USPTO Public Domain Corpus (baber/USPTO, 1549 filas, CC0-1.0) y BIGPATENT (NortheasternUniversity/big_patent, 262 filas, CC-BY-4.0, Sharma et al., ACL 2019). Se derivaron candidatos de reivindicacion formal de una sola frase y variantes de auditoria agrupadas estrictamente por identificador de registro de patente para evitar fuga entre particiones. La evaluacion se realizo sobre el benchmark Chargezen/PatentClaimLintBench-2027 con protocolo hold-out de 60 reivindicaciones disjuntas por patente y temperatura 0.0.

El modelo se disena para funcionar emparejado con una estructura `[COMPUTED_USPTO_112_FORMAL_FACTS]` que inyecta hechos formales calculados por separdado (el componente Chargezen-ClaimScope-12M-ONNX), de forma que el LLM se concentra en la tarea de linting y no en detectar hechos estructurales.

## Capacidades

- Generacion de texto en ingles con salida estructurada en JSON, con un 100,00 % de validez de esquema JSON reportada en el hold-out.
- Auditoria de las cuatro reglas formales evaluadas: 35 U.S.C. §112(b), §112(d), MPEP §608.01(m) y solapamiento lexico de §102.
- Consumo de un bloque de hechos formales precalculados (`[COMPUTED_USPTO_112_FORMAL_FACTS]`) como entrada.
- Funcionamiento de modo conversacional (`text-generation`, `conversational` en los tags).
- Ejecucion completamente local y sin salida de red en Apple Silicon mediante `mlx_lm`.
- No dispone de capacidades de vision, audio, tool calling ni agentes segun la informacion disponible.

## Casos de uso

- Cumplimiento de la regla de cero salida de red: bufetes y departamentos de I+D pueden ejecutar el linting de reivindicaciones en MacBooks con `mlx_lm` sin que las invenciones no publicadas salgan de la maquina, requisito habitual en entornos con obligaciones de confidencialidad.
- Revision previa a la presentacion de reivindicaciones: se pasan las reivindicaciones a traves del modelo para obtener un veredicto JSON sobre §112(b), §112(d), MPEP §608.01(m) y solapamiento lexico de §102 antes de que un agente revise el borrador.
- Generacion de respuestas a Office Actions: el modelo identifica los defectos formales que el expediente suele senalar y facilita al agente redactar las enmiendas conforme a las reglas indicadas.
- Formacion y control de calidad en despachos: los patent agents en formacion pueden comprobar sistematicamente sus borradores contra las reglas formales antes del revisado por el socio.
- Automatizacion de pipelines de linting: el componente JSON permite encadenar el modelo con scripts que validen el esquema de salida y generen informes de patentes a granel.
- Inventores que trabajan en local con herramientas CAD/IDE: el uso de unos 2,5 GB de memoria unificada deja margen para ejecutar el modelo junto al resto del stack en un MacBook (Apple Silicon), sin necesitar GPU dedicada.
- Auditoria de carteras de patentes en proceso de compraventa: evaluar rapidamente cientos de reivindicaciones de un portfolio en busca de defectos formales antes de una due diligence tecnica.

## Benchmarks y rendimiento

Ablacion de tres brazos sobre `n = 60` reivindicaciones disjuntas por patente, temperatura 0.0, segun la model card:

| Brazo | Validez de esquema JSON | Exactitud conjunta de 4 campos | Mejora frente al brazo A (IC 95 % bootstrap) | McNemar exacto p |
| --- | ---: | ---: | ---: | ---: |
| Arm A: Qwen3.5-4B sin adaptar (reivindicacion cruda, sin hechos formales) | 100,00 % | 10,00 % | — | — |
| Arm B: Qwen3.5-4B sin adaptar + `[COMPUTED_USPTO_112_FORMAL_FACTS]` | 100,00 % | 95,00 % | +85,00 pp | — |
| Arm C: Chargezen-PatentClaim-Lint-4B LoRA + `[COMPUTED_USPTO_112_FORMAL_FACTS]` | 100,00 % | 98,33 % | +88,33 pp (IC [+80,00 %, +96,67 %]) | 2,220e-16 |

La mejora de LoRA sobre los hechos formales del brazo B es de +3,33 puntos porcentuales (IC 95 %: [-3,33 %, +10,00 %], McNemar exacto p = 6,250e-01), diferencia no estadisticamente significativa en esta muestra. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El autor indica que el modelo ocupa aproximadamente 2,5 GB de memoria unificada en Apple Silicon, con un repo de 2,4 GB.
- No hay datos de VRAM para GPU dedicadas (CUDA) ni de despliegue en ellas; el formato de pesos es MLX safetensors, especifico de Apple Silicon.
- Adecuado para cualquier Mac con chip Apple Silicon (M1/M2/M3/M4 o equivalentes) con al menos 8 GB de memoria unificada segun los 2,5 GB reportados; el margen recomendado por compatibilidad general es mayor.
- Despliegue: `mlx_lm` (comando de arranque: `python -m mlx_lm generate --model Chargezen/Chargezen-PatentClaim-Lint-4B-MLX-4bit --prompt "..."`).
- Existe una variante GGUF en Chargezen/Chargezen-PatentClaim-Lint-4B-GGUF para despliegue en llama.cpp/Ollama; no se han publicado cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
| --- | ---: | ---: | --- | --- | --- |
| Chargezen-PatentClaim-Lint-4B-MLX-4bit | 4B (4-bit) | No disponible | 98,33 % en subconjunto de 4 campos; 100 % de esquema JSON | Apache-2.0 | MLX safetensors, HF; variante GGUF; LoRA separada |
| Qwen/Qwen3.5-4B (base sin adaptar) | 4B | No disponible | 10,00 % sin hechos formales; 95,00 % con hechos formales | No disponible | HF |
| Chargezen/Chargezen-PatentClaim-Lint-4B-LoRA | Adaptador sobre 4B | No disponible | 98,33 % con hechos formales (segun model card) | No disponible | HF (adaptador PEFT) |
| Chargezen-ClaimScope-12M-ONNX | 12M | No disponible | Componente parser que genera `[COMPUTED_USPTO_112_FORMAL_FACTS]`; no comparable en tarea de linting | No disponible | ONNX |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es asesoramiento legal: los resultados son ayudas de redaccion tecnica y no constituyen opiniones de patentabilidad, libertad de operacion ni establecen relacion abogado-cliente, tal como avisa la model card.
- La evaluacion de §112 en el modelo es formal y estructural (formas, antecedentes, soporte); no comprueba el requisito de suficiencia habilitante sobre la especificacion completa.
- La deteccion de §102 se limita al solapamiento lexico; no evalua la sustantividad tecnica de una anticipacion.
- Mucho del rendimiento observado en el brazo C se apoya en el bloque `[COMPUTED_USPTO_112_FORMAL_FACTS]` generado por un modelo auxiliar; sin ese componente, el modelo sin adaptar cae al 10 %, y no hay datos del LoRA sin hechos formales.
- El brazo B (base + hechos formales) alcanza 95,00 % frente a 98,33 % del LoRA, con diferencia no significativa (p = 6,25e-01) en una muestra de solo 60 casos; el beneficio marginal del LoRA no esta estadisticamente demostrado.
- Solo ingles; no se reportan capacidades multilingues.
- Puede alucinar sobre citas de MPEP o numeros de patente; el uso previsto es la asistencia de revision por un agente registrado, nunca la decision automatica.
- La informacion no incluye datos de contexto maximo, sesgos conocidos ni caracteristicas de entrenamiento como RLHF/DPO; el modelo se entrenó con LoRA sobre un benchmark propio, con riesgo de sobreajuste al conjunto de datos del autor.
- No hay evidencia de que el modelo se comporte correctamente fuera del dominio de patentes; el uso fuera de la tarea no esta evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chargezen/Chargezen-PatentClaim-Lint-4B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaptador LoRA: https://huggingface.co/Chargezen/Chargezen-PatentClaim-Lint-4B-LoRA
- Variante GGUF: https://huggingface.co/Chargezen/Chargezen-PatentClaim-Lint-4B-GGUF
- Parser ONNX: https://huggingface.co/Chargezen/Chargezen-ClaimScope-12M-ONNX
- Benchmark: https://huggingface.co/datasets/Chargezen/PatentClaimLintBench-2027
- Corpus USPTO: https://huggingface.co/datasets/baber/USPTO
- Corpus BIGPATENT: https://huggingface.co/datasets/NortheasternUniversity/big_patent
- Articulo BIGPATENT (Sharma, Li y Wang, ACL 2019): referencia citada en la model card (sin URL en la informacion disponible)
- Blog tecnico: https://chargezen.com/blog/uspto-patent-claim-112-linter-macbook-mlx
- Espacio de trabajo del autor: https://chargezen.com/one
