# canbingol/Qwen3.5-0.8B-tr-qa-morph30-tokenizer

## Resumen

`canbingol/Qwen3.5-0.8B-tr-qa-morph30-tokenizer` es un tokenizer derivado del tokenizer original de `Qwen/Qwen3.5-0.8B`, publicado por el usuario canbingol. No es un modelo de lenguaje completo, sino un artefacto de tokenizacion: un tokenizer BPE al que se le han anadido 30 objetivos morfologicos del turco (raices y sufijos seleccionados mediante el analizador Zemberek) orientados al dominio de pregunta-respuesta, junto con pasos intermedios hasta un total de 54 identificadores nuevos.

El problema que aborda es el coste de tokenizacion del turco, una lengua aglutinante en la que las palabras se forman por concatenacion de morfemas y que los tokenizers entrenados predominantemente en ingles fragmentan de forma ineficiente. El autor reporta una reduccion del 1,78 % en tokens por cada 1000 caracteres en turco QA (de 315,14 a 309,55), manteniendo sin cambios la tokenizacion del ingles, del codigo y del JSON en las pruebas presentadas.

La relevancia es acotada: se trata de un experimento de investigacion sobre morfologia turca aplicada a tokenizers, con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y sin modelo entrenado asociado. Resulta util como referencia metodologica para quien trabaje en eficiencia de tokenizacion de lenguas aglutinantes, pero no constituye por si mismo un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer BPE (Byte Pair Encoding) derivado de Qwen3.5-0.8B |
| Parametros totales | no disponible (artefacto de tokenizacion, sin pesos de modelo) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (heredada del modelo base, no declarada) |
| Tipos de cuantizacion | no aplica (tokenizer, no modelo) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | no disponible (tokenizer; no se especifica el formato de los ficheros) |

## Arquitectura y entrenamiento

El artefacto es un tokenizer BPE construido sobre el vocabulario del tokenizer de `Qwen/Qwen3.5-0.8B`. El autor aplica un metodo de merge BPE controlado con minimo desplazamiento sobre 30 objetivos morfologicos (raices y sufijos turcos) seleccionados por su ganancia real de tokens en el dominio de pregunta-respuesta, usando el analizador morfologico Zemberek como fuente de candidatos. Los 30 objetivos generan 54 identificadores nuevos en total al incluir pasos intermedios de merge.

El identificador maximo resultante es 248.130, que queda por debajo de las 248.320 filas de embedding por defecto del modelo base, de modo que el autor afirma que no es necesario redimensionar la matriz de embeddings. Los tokens especiales y la plantilla de chat originales de Qwen se conservan sin modificacion. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del corpus utilizado para estimar las ganancias ni la existencia de fases de ajuste posteriores (RLHF, DPO u otras).

## Capacidades

- Tokenizacion de texto en turco e ingles con un vocabulario BPE adaptado a morfologia turca.
- Reduccion de la longitud de secuencia en turco QA: 309,55 tokens por 1000 caracteres frente a 315,14 del tokenizer original (-1,78 %).
- Preservacion de la tokenizacion del ingles: 60/60 fragmentos identicos en la prueba presentada.
- Preservacion de la tokenizacion de codigo y JSON: 2/2 fragmentos identicos en la prueba presentada.
- Round-trip correcto: 100/100 casos en la prueba de ida y vuelta.
- Compatibilidad con los tokens especiales y la plantilla de chat de Qwen3.5-0.8B.
- No incluye capacidades de generacion, razonamiento, vision, tool calling ni agentes: es exclusivamente un tokenizer.

## Casos de uso

- Investigacion en tokenizacion de lenguas aglutinantes: sirve como punto de partida reproducible para medir el impacto de anadir morfemas turcos seleccionados por frecuencia y ganancia real en un tokenizer BPE existente.
- Preprocesado de corpus turcos de pregunta-respuesta: reduce marginalmente el numero de tokens por documento, lo que se traduce en un ahorro proporcional de contexto y de coste de inferencia al emparejarlo con el modelo base.
- Evaluacion de eficiencia de tokenizers: la tabla comparativa del autor (tokens por 1000 caracteres, preservacion en ingles, codigo y JSON, round-trip) sirve como plantilla de evaluacion para otros experimentos similares.
- Sustitucion controlada en pipelines existentes de Qwen3.5-0.8B: al no requerir redimensionar embeddings y conservar tokens especiales y plantilla de chat, puede probarse como reemplazo directo del tokenizer original en entornos de experimentacion.
- Analisis de morfologia computacional del turco: los 30 objetivos y los 54 identificadores nuevos documentados en `eklenen.json` permiten estudiar que morfemas aportan mas valor de compresion.
- Docencia y formacion: ejemplo compacto de como modificar un tokenizer sin reentrenar el modelo y de como medir el efecto con metricas acotadas.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de tokenizacion del autor (FVT previo), no benchmarks de calidad de modelo.

| Metrica | Qwen3.5-0.8B original | Este tokenizer (+30) | Diferencia |
|---|---:|---:|---:|
| Turco QA, tokens / 1000 caracteres | 315,14 | 309,55 | -1,78 % |
| Ingles, fragmentos identicos | 60/60 | 60/60 | 0 |
| Codigo / JSON identicos | 2/2 | 2/2 | 0 |
| Round-trip correcto | 100/100 | 100/100 | OK |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El artefacto en si no requiere GPU: es un tokenizer y su repositorio ocupa 0,0 GB segun la informacion disponible.
- Para usar el tokenizer junto al modelo base Qwen3.5-0.8B, los requisitos de VRAM son los del modelo base, no declarados en esta ficha.
- GPU recomendadas: no disponible para el tokenizer; dependen del modelo base con el que se empareje.
- Ajuste en GPU de consumo: no aplica al tokenizer; depende del modelo base.
- Opciones de despliegue: cualquier runtime compatible con tokenizers de Hugging Face (transformers, vLLM, TGI, llama.cpp con conversion previa); no se documentan integraciones especificas.
- Latencia y throughput: no disponibles; el efecto medido es una reduccion del 1,78 % en tokens de entrada en turco QA.

## Comparativa con modelos similares

| Artefacto | Base | Idiomas | Ganancia en turco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este tokenizer (+30) | Qwen3.5-0.8B | tr, en | -1,78 % tokens / 1000 caracteres en QA | no disponible | publico en HF, 0 descargas |
| Tokenizer original Qwen3.5-0.8B | Qwen3.5-0.8B | multilingue | referencia (315,14 tok / 1000 car) | la del modelo base | publico en HF |
| Tokenizers con vocabulario turco especifico (p. ej. familia Turkish BPE) | variable | tr | no disponible en esta busqueda | variable | no disponible |
| Tokenizers de modelos multilingues grandes (p. ej. familia Qwen o Llama) | variable | multilingue | no disponible en esta busqueda | variable | publico en HF |

No se dispone de datos verificados de otros tokenizers comparables en la informacion proporcionada; las filas marcadas como no disponibles reflejan esa ausencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni resuelve tareas; solo tokeniza.
- La ganancia medida es muy pequena (-1,78 % en turco QA) y procede de una unica evaluacion del autor, sin validacion externa.
- Las pruebas de preservacion en ingles, codigo y JSON son de tamano reducido (60 y 2 fragmentos), insuficientes para garantizar ausencia de regresiones.
- No se declara licencia, lo que impide determinar si el uso comercial es posible; hay que contactar con el autor o asumir los terminos del modelo base.
- El repositorio tiene 0 descargas y 0 likes, sin senales de uso o validacion por parte de la comunidad.
- El autor menciona una evaluacion "FVT oncesi" (antes de FVT), lo que sugiere que las cifras podrian cambiar en una version posterior.
- No se documentan sesgos, tasas de alucinacion ni comportamiento multilingue mas alla de tr y en, porque el artefacto no genera contenido.
- La fecha de creacion indicada (2026-12-10) es posterior a la fecha habitual de publicacion de modelos Qwen3.5; conviene verificar la procedencia y vigencia del repositorio antes de integrarlo.
- Cualquier uso en produccion exige validar el tokenizer contra el modelo base concreto y comprobar que los identificadores nuevos no colisionan con tokens reservados en futuras versiones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/canbingol/Qwen3.5-0.8B-tr-qa-morph30-tokenizer
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Fichero de objetivos anadidos (`eklenen.json`): referenciado en la model card, disponible en el repositorio anterior
- Analizador morfologico Zemberek: no se proporciona enlace en la informacion disponible
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
