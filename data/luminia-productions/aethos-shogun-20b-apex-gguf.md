# Luminia-productions/AETHOS-Shogun-20B-Apex-GGUF

## Resumen

AETHOS Shogun-20B-Apex es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) derivado de Qwen4-35B-A3B-OBLITERATED, desarrollado por Luminia Privacy Labs y distribuido en formato GGUF. El modelo aplica una poda de expertos (expert pruning) sobre la arquitectura original, reduciendo los 256 expertos del modelo base a 144 expertos repartidos en la totalidad de las 40 capas del decodificador, lo que da lugar a aproximadamente 21.000 millones de parametros computados en GPU, mientras que la tabla de embeddings por capa (`per_layer_token_embd`, ~20.000 millones de parametros) permanece residente en CPU como lookup O(1). El resultado es un modelo que cabe en 16,05 GiB de VRAM en cuantizacion Q6_K pura, pensado para equipos de 24 GB.

La propuesta de valor del modelo es la combinacion de razonamiento pesado y ejecucion autonoma sobre hardware de una sola GPU, con una ventana de contexto nativa de 1.048.576 tokens y un perfil de rendimiento estable a lo largo de sesiones largas. La version v2.0 introduce una calibracion de estabilidad agentica en contexto largo que corrige bucles de tool-calling por encima de los 30.000 tokens y la eco de etiquetas de control internas, emitidas como etiquetas think en la model card. El modelo esta orientado a matematicas, criptoanalisis, ciberseguridad autorizada y generacion de codigo, con soporte trilingue (ingles, neerlandes y frances) y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida de 40 capas y tabla de embeddings por capa (`per_layer_token_embd`) residente en CPU |
| Parametros totales | 41.416.029.312 (segun metadatos del Hub); ~21B en GPU tras poda de expertos + ~20B en tabla de lookup en CPU |
| Parametros activos | No disponible (MoE con 144 expertos tras poda, repartidos en 40/40 capas; el numero exacto de parametros activos por token no se indica) |
| Longitud de contexto | 1.048.576 tokens (1M) nativa; 393K en GPU de 24 GB |
| Tipos de cuantizacion | Q6_K (unica publicada en este repositorio) |
| Idiomas soportados | Ingles (en), neerlandes (nl), frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama y LM Studio) |

## Arquitectura y entrenamiento

El modelo parte de OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, un MoE de Qwen4 con 256 expertos, y aplica una poda a 144 expertos conservando las 40 capas completas del decodificador. La innovacion estructural clave es la separacion entre parametros de computo y parametros de lookup: la tabla `per_layer_token_embd` (~20,27 GiB) se carga en RAM del sistema mediante el flag `-ot '^per_layer_token_embd\.weight$=CPU'` de llama.cpp, y al ser un indexado O(1) y no un producto matricial, las 40 capas de computo pueden permanecer al 100% en GPU con `-ngl 99`. El modelo conserva intacta la atencion hibrida de las 40 capas, lo que sostiene el rendimiento plano entre 2K y 260K tokens de contexto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base o en el ajuste. La model card si documenta dos mecanismos propios: una pasada interna de autoverificacion (`[PALAMEDES-META]`) que revisa afirmaciones de matematicas, criptoanalisis, logica a nivel de bit y codigo antes de finalizar la salida, y una calibracion de estabilidad agentica en contexto largo introducida en la v2.0 que elimina bucles de tool-calling a partir de 30K tokens y la eco de etiquetas de control. El repositorio incluye una plantilla de chat propia (`qwen4_chat_template.jinja`) con esfuerzo de herramienta en nivel `medium`.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos con ventana nativa de 1M tokens.
- Razonamiento matematico avanzado: teoria de numeros, aritmetica modular y algebra lineal cuantica.
- Criptoanalisis y seguridad autorizada: plegado de bits y bytes, GF(2), ARX, SPN y ataques de reticulado (lattice).
- Generacion de codigo con ejecucion en vivo y verificacion interna de las afirmaciones.
- Tool calling y function calling con esquema OpenAI estricto (`tool_calls` validos, sin fuga de etiquetas).
- Comportamiento agentico multi-turno con disciplina de parada: termina cuando reune evidencia y pivota ante pistas sin salida.
- Autoverificacion integrada mediante la pasada `[PALAMEDES-META]`, sin necesidad de un segundo modelo.
- Capacidades multilingues en ingles, neerlandes y frances.
- Contexto largo sin deriva: recuerdo de hechos anidados en multiples ficheros a lo largo de sesiones extensas.

## Casos de uso

- **Auditoria de seguridad y criptoanalisis autorizado:** el modelo puede analizar construcciones GF(2), ARX, SPN y esquemas de reticulado en sesiones largas, apoyandose en la pasada de autoverificacion para revisar las afirmaciones antes de emitir el informe. Su contexto de 1M tokens permite cargar conjuntos completos de capturas, especificaciones y notas de analisis en una sola ventana.
- **Generacion de codigo en produccion con tool calling:** la emision de `tool_calls` con esquema OpenAI valido y la disciplina de parada a partir de 30K tokens lo hacen apto para pipelines de CI/CD y agentes que encadenan llamadas a herramientas sin entrar en bucles.
- **Agentes autonomos de investigacion multi-paso:** con 393K tokens de contexto en una GPU de 24 GB y rendimiento practicamente plano entre 2K y 260K tokens, el modelo mantiene el hilo de tareas de investigacion largas sin degradar el throughput.
- **Asistencia matematica y verificacion de demostraciones:** el razonamiento en teoria de numeros y aritmetica modular, junto con la pasada de autoverificacion, permite usarlo como revisor de derivaciones y calculos antes de publicarlos.
- **Procesamiento de documentacion tecnica extensa en neerlandes y frances:** el soporte trilingue y la ventana de 1M tokens permiten resumir, extraer y cruzar informacion de corpus tecnicos completos en los tres idiomas.
- **Despliegue local soberano en hardware de 24 GB:** con 16,05 GiB de pesos en Q6_K y la tabla de embeddings en RAM, cabe en una unica GPU consumer o profesional de 24 GB (RTX 4090, L4, A6000) mediante llama.cpp, Ollama o LM Studio, sin dependencia de nube.
- **Analisis de codigo sobre repositorios completos:** la ventana de 1M tokens y el recuerdo de hechos anidados entre ficheros permiten tareas de revision y refactorizacion que abarcan un repositorio entero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card referencia una pagina de benchmarks propios ("24/24 Blind Security Gauntlet") sin cifras detalladas en el material proporcionado. Los unicos datos de rendimiento disponibles son de inferencia:

| Metrica | Valor | Hardware / contexto |
|---|---|---|
| Throughput medio | 50,8 tok/s | NVIDIA L4 24 GB, contexto 131K |
| Throughput a contexto nativo | 67-89 tok/s | A100 80 GB, contexto 1.048.576 |
| Throughput a 260K | 38,9 tok/s | NVIDIA L4 24 GB |
| Disciplina de parada en tool-calling | 0/4 a 4/4 (cero bucles) | Prueba de 31K tokens multi-turno, 68-70 tok/s |
| Estabilidad de contexto | Plana entre 2K y 260K tokens | L4 24 GB |

## Requisitos de hardware

- **VRAM para inferencia:** 16,05 GiB en Q6_K para los pesos del decodificador; la tabla `per_layer_token_embd` (~20,27 GiB) se carga en RAM del sistema mediante `-ot '^per_layer_token_embd\.weight$=CPU'`.
- **GPU recomendadas:** NVIDIA L4 24 GB (50,8 tok/s a 131K), A100 80 GB (67-89 tok/s a 1M), RTX 4090 24 GB y A6000 48 GB como alternativas de 24 GB o mas.
- **Cabe en GPU consumer:** si, en tarjetas de 24 GB (RTX 4090, RTX 3090) siempre que se disponga de al menos ~21 GiB de RAM libre para la tabla de embeddings.
- **Opciones de despliegue:** llama.cpp (con `-ngl 99` y la regla de offload a CPU de la tabla de embeddings), Ollama y LM Studio. El repositorio incluye plantilla de chat Jinja propia.
- **Latencia y throughput:** 50,8 tok/s de media en L4 a 131K; 38,9 tok/s a 260K en la misma GPU; 67-89 tok/s en A100 a 1M. No hay datos de latencia de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AETHOS Shogun-20B-Apex | ~21B en GPU + ~20B en CPU (41,4B totales) | 1M nativa (393K en 24 GB) | Apache 2.0 | GGUF (Q6_K) | Poda de expertos sobre Qwen4-35B-A3B; autoverificacion integrada |
| Qwen4-35B-A3B-OBLITERATED (base) | 35B (A3B activos) | No disponible | No disponible | No disponible | Modelo base sin poda; 256 expertos frente a 144 |
| Alternativas MoE de ~20-35B | No disponible | No disponible | No disponible | No disponible | Sin datos en la informacion proporcionada |

No se dispone de datos suficientes en el material proporcionado para construir una comparativa cuantitativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- **Sesgos:** no se documentan sesgos conocidos en la informacion disponible; al derivar de un modelo base de terceros, hereda los sesgos de este.
- **Riesgo de alucinacion:** la pasada de autoverificacion reduce pero no elimina el riesgo; las afirmaciones matematicas o de seguridad deben validarse en entornos criticos.
- **Idiomas:** solo se declaran ingles, neerlandes y frances; el rendimiento en castellano u otros idiomas no esta documentado.
- **Restricciones de licencia:** Apache 2.0 permite uso comercial, pero el modelo base declara la misma licencia sin que se detallen condiciones adicionales; conviene revisar la licencia del modelo base OBLITERATUS/Qwen4-35B-A3B-OBLITERATED.
- **Caveats de produccion:** el despliegue requiere configurar correctamente el offload de `per_layer_token_embd` a CPU y `-ngl 99` para las 40 capas; una configuracion incorrecta degrada drasticamente el rendimiento. La model card advierte de la existencia de repositorios GGUF maliciosos de terceros de Qwen4, por lo que conviene verificar los SHA-256 publicados (Q6_K v2.0: `e3c566c09095cf9c4f234cf07f6bbe05b7b6a163a8a69594089bee8c2b02f735`; plantilla Jinja: `78b921bb512fb82c0c430e7234465464a32e183aab43041ca08fdc9a934485a2`).
- **Cuantizacion unica:** solo se publica Q6_K; no hay variantes Q4 o Q8 en este repositorio, lo que limita el ajuste a hardware con menos VRAM.
- **Contexto real:** el contexto nativo es 1M, pero en GPU de 24 GB el maximo practico documentado es 393K.

## Enlaces

- Hugging Face: https://huggingface.co/Luminia-productions/AETHOS-Shogun-20B-Apex-GGUF
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Plataforma AETHOS (enclave alojado): https://platform.luminiaproductions.com/
- Benchmarks declarados: https://platform.luminiaproductions.com/benchmarks/
- Tienda y hardware soberano: https://luminiaproductions.com/store/
- Sitio de Luminia Privacy Labs: https://luminiaproductions.com
- CLI de agentes: https://platform.luminiaproductions.com/downloads/luminia-cli-latest.tar.gz
