# mradermacher/LFM3-1.7B-Uncensored-Peymandc-V2-i1-GGUF

## Resumen

LFM3-1.7B-Uncensored-Peymandc-V2-i1-GGUF es una cuantizacion en formato GGUF del modelo Peymandc/LFM3-1.7B-Uncensored-Peymandc-V2, un ajuste fino "abliterated" o "decensored" del modelo LFM3 de 1.700 millones de parametros de Liquid AI. Lo publica mradermacher, un conocido cuantizador de la comunidad de Hugging Face, empleando el metodo i1 (imatrix) para generar variantes con perdida de calidad reducida respecto a las cuantizaciones estaticas tradicionales. El modelo base pertenece a la familia LFM3, orientada a despliegue en el borde (edge) y a uso conversacional.

El modelo resuelve el problema de disponer de un modelo pequeno, ligero y conversacional capaz de ejecutarse en hardware modesto (CPU, GPU de consumo, dispositivos empotrados) sin las restricciones de rechazo de contenido del modelo original. La variante "uncensored" elimina o atenua los mecanismos de alineacion y rechazo, lo que resulta relevante para investigadores que estudian el comportamiento de modelos sin filtros, para generacion creativa sin restricciones o para escenarios de evaluacion de robustez.

Con 1.728.801.600 parametros reales (segun los pesos en safetensors), un repositorio de 21,3 GB que contiene multiples cuantizaciones y soporte para 16 idiomas, esta ficha describe la version cuantizada. Es importante senalar que la model card del repositorio es escueta: se limita a listar las variantes GGUF generadas y no documenta arquitectura, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia LFM3 de Liquid AI; tag "liquid", "custom_code") |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-Q2_K, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M (y variantes superiores listadas en la model card) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. El modelo base pertenece a la familia LFM3 de Liquid AI, y los tags incluyen "liquid", "lfm3", "edge", "conversational" y "custom_code", lo que sugiere una arquitectura propia de Liquid AI orientada a inferencia eficiente en el borde. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

Respecto al ajuste fino, los tags "heretic", "uncensored", "decensored" y "abliterated" indican que el modelo base fue modificado para reducir o eliminar los comportamientos de rechazo. La tecnica de "abliteration" suele consistir en identificar y neutralizar la direccion de activacion asociada al rechazo en el espacio latente del modelo. No se especifican los detalles exactos del procedimiento aplicado por Peymandc. La cuantizacion i1 de mradermacher emplea un fichero imatrix (incluido en el repositorio, de 0,1 GB) para ponderar la cuantizacion segun la importancia de las activaciones.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag "conversational".
- Generacion sin los filtros de rechazo habituales (variante "uncensored"/"abliterated").
- Soporte multilingue para 16 idiomas: ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, espanol, vietnamita, tailandes, indonesio, hindi, ruso y polaco.
- Orientado a despliegue en el borde (edge), es decir, en hardware de recursos limitados.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.
- Modo "thinking": no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el modelo permite estudiar como varia el comportamiento de un modelo de 1.700 millones de parametros cuando se eliminan los mecanismos de rechazo, comparandolo con el LFM3 original en tareas controladas de evaluacion.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa donde el autor necesita que el modelo no se niegue a abordar temas sensibles, ejecutandose en local gracias a las cuantizaciones de 1-1,4 GB.
- Despliegue en dispositivos de borde: al tratarse de un modelo de 1.700 millones de parametros con cuantizaciones desde 0,6 GB, puede ejecutarse en Raspberry Pi, moviles o mini-PC con llama.cpp u Ollama para asistentes conversacionales offline.
- Prototipado rapido en CPU: las variantes i1-IQ4_XS o i1-Q4_K_M (1,1-1,2 GB) permiten iterar en un portatil sin GPU, con latencia aceptable para chat de un solo usuario.
- Asistente conversacional multilingue local: con soporte para 16 idiomas, puede emplearse en aplicaciones de traduccion o atencion al usuario en entornos sin conectividad y con requisitos de privacidad (los datos no salen del dispositivo).
- Evaluacion de robustez y red teaming: util para probar defensas y filtros externos, ya que el modelo base no incorpora rechazo, lo que permite medir la eficacia de capas de seguridad anadidas en el pipeline.
- Educacion e investigacion academica: al ser ligero y ejecutable en hardware de consumo, sirve para experimentos de ajuste fino (LoRA) o de cuantizacion en laboratorios con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun el tamano del fichero GGUF mas el overhead de contexto):
  - i1-IQ1_S / i1-IQ1_M: ~0,6 GB de pesos.
  - i1-Q2_K / i1-IQ2_M: ~0,8-0,9 GB.
  - i1-IQ3_S / i1-Q3_K_M: ~1,0 GB.
  - i1-IQ4_XS / i1-Q4_K_M: ~1,1-1,2 GB.
  - i1-Q5_K_M: ~1,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para las cuantizaciones bajas; RTX 3060/4060 o superiores permiten cargar la variante Q5_K_M con contexto amplio. Tambien es viable en CPU.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna e incluso graficas integradas con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF que soporte el modelo base (requiere el codigo "custom_code" de Liquid AI). vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano (1.700 millones de parametros), se espera un throughput alto en CPU moderna, pero no se aportan cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Uncensored-Peymandc-V2-i1-GGUF (este) | 1.728.801.600 | no disponible | lfm1.0 | GGUF (i1) | Variante abliterated, 16 idiomas |
| Peymandc/LFM3-1.7B-Uncensored-Peymandc-V2 | 1.728.801.600 | no disponible | lfm1.0 | safetensors | Modelo base de este GGUF |
| mradermacher/LFM3-1.7B-Uncensored-Peymandc-V2-GGUF | 1.728.801.600 | no disponible | lfm1.0 | GGUF (estatico) | Cuantizaciones estaticas del mismo modelo |
| LFM3 original de Liquid AI | 1.7B (familia) | no disponible | lfm1.0 | safetensors | Modelo alineado, con rechazo |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer diferencias de calidad entre estas variantes.

## Limitaciones y advertencias

- Modelo "uncensored"/"abliterated": no incorpora los mecanismos de rechazo del modelo original, por lo que puede generar contenido sensible, ofensivo o inapropiado. No es apto para aplicaciones de cara al publico sin capas de moderacion externas.
- Riesgo de alucinacion: como todo modelo de lenguaje de 1.700 millones de parametros, la tasa de alucinacion es previsiblemente alta; no se aportan datos de evaluacion.
- Limitaciones de contexto: no se especifica la longitud de contexto soportada; conviene verificar en el modelo base antes de usarlo en tareas de contexto largo.
- Licencia lfm1.0: es una licencia "other" que puede imponer restricciones al uso comercial; es necesario revisar el fichero LICENSE del modelo base antes de desplegarlo en produccion. El ajuste fino y la cuantizacion no eliminan las obligaciones de la licencia original.
- Idiomas: aunque se listan 16 idiomas, no hay evaluacion publicada de la calidad por idioma; el rendimiento en idiomas distintos del ingles puede degradarse.
- Cuantizaciones extremas: las variantes IQ1 e IQ2 (0,6-0,8 GB) degradan notablemente la calidad; la model card las etiqueta como "for the desperate" o "mostly desperate".
- Requiere codigo personalizado: el tag "custom_code" indica que la carga en transformers puede necesitar `trust_remote_code=True` y el codigo especifico de Liquid AI.
- Sin benchmarks: no hay datos publicados que permitan estimar su calidad frente a alternativas, lo que dificulta justificar su eleccion en produccion.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/LFM3-1.7B-Uncensored-Peymandc-V2-i1-GGUF
- Modelo base: https://huggingface.co/Peymandc/LFM3-1.7B-Uncensored-Peymandc-V2
- Cuantizaciones estaticas del mismo modelo: https://huggingface.co/mradermacher/LFM3-1.7B-Uncensored-Peymandc-V2-GGUF
- Pagina de descargas de mradermacher para este modelo: https://hf.tst.eu/model#LFM3-1.7B-Uncensored-Peymandc-V2-i1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
