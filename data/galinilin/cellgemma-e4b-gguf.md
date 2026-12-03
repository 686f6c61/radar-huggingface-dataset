# galinilin/cellgemma-e4b-GGUF

## Resumen

CellGemma E4B es un modelo de lenguaje especializado en biología computacional desarrollado por Google DeepMind, orientado a la predicción de respuestas transcripcionales frente a perturbaciones génicas en células individuales. Esta ficha cubre la conversión a formato GGUF realizada por el usuario galinilin, que permite ejecutar el modelo en llama.cpp preservando la tokenización correcta de los símbolos de genes humanos. El modelo base incorpora 20.256 símbolos de genes humanos como tokens añadidos al vocabulario de Gemma 4, una decisión de diseño crítica que la conversión estándar de llama.cpp no respeta.

El modelo resuelve un problema concreto: dado un contexto de célula (perfil de expresión, tipo celular, cepa) y una perturbación (knockdown CRISPR o tratamiento farmacológico), genera una lista ordenada de genes con expresión diferencial residual (`+GENE`/`-GENE`). No es un modelo conversacional; su uso requiere construir prompts con una estructura específica (preámbulo, perturbación, `Source:`, `Mean Global prediction:`, `Target:`) y decodificar la salida mediante decodificadores específicos de cada dataset.

La relevancia de esta conversión radica en que la conversión estándar de `convert_hf_to_gguf.py` rompe la tokenización: en un prompt real de CellGemma, la conversión estándar produce 7.272 tokens frente a los 4.484 de Hugging Face, lo que hace que el modelo lea una entrada distinta a la que vio en entrenamiento. Esta versión marca los tokens no especiales como `USER_DEFINED` para que llama.cpp los separe antes de BPE, igual que Hugging Face, y valida la equivalencia en 253 de 253 textos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), especializado en biología de célula única |
| Parametros totales | 7.730.531.626 (7,73 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (ejemplo de uso con `-c 8192`) |
| Tipos de cuantizacion | BF16 (15,5 GB), Q8_0 (8,6 GB), Q6_K (6,8 GB) |
| Idiomas soportados | no disponible (modelo no conversacional, orientado a biología) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es CellGemma E4B de Google DeepMind, construido sobre la arquitectura Gemma 4 y especializado en predicción de respuestas transcripcionales. La innovación técnica principal es la incorporación de 20.256 símbolos de genes humanos al vocabulario como tokens añadidos; de ellos, 20.096 no son alcanzables por ninguna fusión BPE, ya que el tokenizador de Hugging Face los extrae del texto antes de aplicar BPE. El modelo no es conversacional: recibe un prompt estructurado que describe una célula y una perturbación, y devuelve una lista de genes con expresión diferencial residual.

La conversión a GGUF de galinilin modifica el tratamiento de esos tokens: los marca como `USER_DEFINED` para que llama.cpp los separe primero, replicando el comportamiento de Hugging Face. Además, 15 tensores se mantienen en BF16 en todos los ficheros cuantizados (las entradas a las proyecciones MLP tempranas de las capas 0-13 y dos proyecciones por capa: `blk.{0-9,11,12,13}.ffn_down` y `blk.{16,23}.proj`), porque sus valores alcanzan 3 x 10^7, muy por encima de fp16, y una cuantización plana produce NaN. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Predicción de expresión génica diferencial ante perturbaciones: genera listas ordenadas de genes con signo (`+GENE`/`-GENE`) que representan expresión residual.
- Modelado de perturbaciones CRISPR (knockdown) en líneas celulares como K562.
- Modelado de perturbaciones farmacológicas (tratamientos con fármacos) en líneas como A549, partiendo de controles del dataset Tahoe.
- Manejo nativo de vocabulario de genes humanos: 20.256 símbolos de genes como tokens atómicos, lo que evita la fragmentación en subpalabras.
- Generación de listas de genes en estilo de salida específico (hasta 1.024 tokens de salida, típicamente listas completas de genes).
- No soporta tool calling ni function calling (no documentado; modelo no conversacional).
- No soporta agentes ni razonamiento multi-paso en el sentido de un LLM general (no documentado).
- Capacidades multilingües no disponibles (modelo orientado a biología, no a texto general).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Predicción de respuesta a knockdown CRISPR: dado un perfil de célula K562 y una perturbación génica, el modelo genera una lista de genes con expresión diferencial que puede convertirse en vectores de expresión y log-fold-change mediante los ExpressionDecoders de K562 incluidos en el modelo original. Es adecuado porque fue entrenado específicamente sobre este tipo de datos.
- Predicción de respuesta a fármacos: partiendo de células control del dataset Tahoe (A549), se introduce el fármaco como perturbación (por ejemplo, en formato SMILES) y el modelo devuelve los genes cuya expresión cambia, útil para priorizar hipótesis en estudios de farmacogenómica.
- Generación de hipótesis biológicas: el modelo produce listas de genes con signo que investigadores pueden contrastar experimentalmente; por ejemplo, en un knockdown de MYC en K562 genera `+GYPB -VIM +BLVRB -WDR43 +HBZ -RRP1B +SLC25A37 -TSR1 +ALAS2`, coherente con activación eritroide y represión de biogénesis ribosomal.
- Análisis de datos de célula única en pipelines de investigación: integrado vía llama.cpp en un servidor local, permite procesar lotes de perturbaciones y comparar predicciones con mediciones reales de scRNA-seq.
- Validación de dianas terapéuticas: al predecir qué genes responden a una perturbación, el modelo ayuda a identificar efectos secundarios transcripcionales antes de validación en laboratorio.
- Docencia y formación en biología computacional: al ejecutarse en una GPU consumer (T4) con llama.cpp, permite experimentar con modelos de lenguaje especializados en biología sin infraestructura de gran escala.
- Exploración de conocimiento génico: las 150 frases de knowledge-graph y las 30 listas de genes de estilo de salida validadas en la tokenización permiten usar el modelo para tareas de recuperación y generación de relaciones gen-gen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye métricas de validación de la conversión, no de rendimiento biológico frente a referencias:

| Metrica | Resultado |
|---|---|
| Equivalencia de tokenización (253 textos) | 253/253 identicos a Hugging Face |
| Equivalencia de tokenización con conversion estandar | 0/6 textos probados |
| Acuerdo top-1 con transformers bf16 (12 prompts, 256 tokens) | 92 % (100 % en posiciones con top-1 logit >= 1 sobre top-2) |
| Salidas bien formadas (36 prompts, greedy, hasta 1.024 tokens) | 17.555 palabras, todas `+GENE`/`-GENE`; 17.554 genes en vocabulario |
| Pearson residual Q8_0 vs BF16 (muestreado) | 0,527 [0,451; 0,606]; -0,016 [-0,044; +0,013] frente al ruido propio de BF16 |
| Pearson residual Q6_K vs BF16 (muestreado) | 0,528 [0,453; 0,606]; -0,015 [-0,041; +0,012] frente al ruido propio de BF16 |
| Greedy Q8_0 vs BF16 greedy | 0,80 [0,75; 0,84] |
| Greedy Q6_K vs BF16 greedy | 0,77 [0,72; 0,82] |
| Q4_K_M (no incluido) vs BF16 | -0,055 [-0,088; -0,023] |

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 requiere aproximadamente 15,5 GB; Q8_0 aproximadamente 8,6 GB; Q6_K aproximadamente 6,8 GB (más overhead de contexto y KV cache).
- GPU recomendadas: Google Colab T4 (16 GB) validada para todas las cuantizaciones; A100 y H100 para mayor throughput; RTX 4090 (24 GB) cabe en BF16 y en todas las cuantizaciones.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) incluso en BF16; en GPUs de 8-12 GB solo Q6_K o Q8_0 con contexto reducido.
- Opciones de despliegue: llama.cpp (`llama-server`, probado con el commit `b9073e5`), con endpoint `/completion` (no usar el endpoint de chat).
- Latencia y throughput estimados en T4: aproximadamente 23 tokens/s con una petición; 7 tokens/s por petición con 4 peticiones en paralelo; procesamiento de prompt de 240-370 tokens/s. Las salidas suelen alcanzar los 1.024 tokens, por lo que cada predicción puede tardar minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| CellGemma E4B (este GGUF) | 7,73 mil millones | no disponible | Prediccion de respuesta transcripcional a perturbaciones | Apache-2.0 | GGUF |
| google/cellgemma-e4b (original) | 7,73 mil millones | no disponible | Igual, en transformers | Apache-2.0 | safetensors |
| Conversion estandar GGUF de llama.cpp | 7,73 mil millones | no disponible | Misma arquitectura, tokenizacion incorrecta de genes | Apache-2.0 | GGUF |

No se dispone de información sobre otros modelos comparables de la misma categoría (predicción de perturbaciones en célula única) en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo conversacional: no debe usarse con el endpoint de chat ni con prompts de estilo instructivo general; requiere la estructura exacta de prompt del modelo original.
- No debe usarse para diagnóstico clínico, atención al paciente ni decisiones médicas; las predicciones requieren validación experimental en laboratorio.
- La cuantización Q4_K_M no se incluye porque degrada la calidad de forma medible (-0,055 de Pearson residual frente a BF16); no se recomienda cuantizar por cuenta propia sin mantener los 15 tensores en BF16, ya que una cuantización plana produce NaN.
- Riesgo de alucinación: el modelo genera listas de genes que pueden no ser biológicamente válidas; la model card reporta 17.554 de 17.555 palabras como genes del vocabulario, pero la validez biológica de la lista completa no está garantizada.
- Sesgos conocidos: no documentados en la información disponible; el modelo se limita a las líneas celulares y datasets de entrenamiento (K562, A549, Tahoe), por lo que su generalización a otros tejidos o especies no está validada.
- Limitaciones de idioma: no disponible; el modelo está orientado a vocabulario de genes humanos y no a texto general.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el uso previsto es investigación; el uso clínico queda explícitamente excluido.
- El contexto máximo no está documentado; el ejemplo de uso emplea `-c 8192`, pero no se confirma como límite del modelo.
- La conversión está validada contra llama.cpp en el commit `b9073e5`; versiones distintas pueden comportarse de forma diferente.

## Enlaces

- Hugging Face (este GGUF): https://huggingface.co/galinilin/cellgemma-e4b-GGUF
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Licencia Apache-2.0 de Google: https://ai.google.dev/gemma/apache_2
- llama.cpp: https://github.com/ggml-org/llama.cpp
