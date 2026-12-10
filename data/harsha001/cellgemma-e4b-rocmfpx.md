# Harsha001/cellgemma-e4b-ROCmFPX

## Resumen

CellGemma E4B es un modelo de Google DeepMind especializado en biología computacional: predice cómo cambia la expresión génica de una célula individual tras una perturbación (un fármaco, un knockdown génico o una citocina). No es un modelo conversacional; recibe un prompt que describe la perturbación y la lista de genes de la célula, y devuelve una lista ordenada de genes que suben (`+GENE`) o bajan (`-GENE`). La ficha que nos ocupa, sin embargo, no es el modelo original, sino una cuantización comunitaria en formato GGUF realizada por el usuario Harsha001 sobre los pesos de `google/cellgemma-e4b`.

Esta cuantización introduce dos correcciones técnicas relevantes respecto a una conversión GGUF estándar. La primera es un arreglo del tokenizador: CellGemma añade 20.256 símbolos génicos al vocabulario de Gemma 4, y el convertidor estándar los fragmentaba, inflando un prompt de 4.138 a 6.834 tokens. La segunda es un arreglo de desbordamiento numérico: ciertas activaciones de la capa feed-forward superan los 8 millones y el código de matrices de 8 bits de llama.cpp no puede representarlas, produciendo NaN; aquí se mantiene en F32 el peso afectado (`blk.1.ffn_down.weight`).

El modelo cuenta con 7.730.531.883 parámetros reales según los safetensors del modelo base, un repositorio de 8,2 GB y licencia Apache-2.0. Los pesos emplean tipos ROCmFPX propios, por lo que requieren el fork ROCmFPX de llama.cpp y no cargan en llama.cpp estándar. El autor indica que solo se ha probado en CPU, no en hardware AMD, pese a estar orientado a Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), especializado en predicción de expresión génica; no disponible el detalle exacto de capas y dimensiones |
| Parametros totales | 7.730.531.883 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como límite oficial; los prompts de ejemplo rondan los 4.100 tokens y la ejecución recomendada usa `-c 8192` |
| Tipos de cuantizacion | Q8_0 con tipos ROCmFPX; `blk.1.ffn_down.weight` en F32 |
| Idiomas soportados | no disponible (el modelo no está entrenado para lenguaje natural; solo procesa prompts de genes) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (ROCmFPX), fichero `cellgemma-e4b-Q8_0_ROCMFPX.gguf` de 8,21 GB |

## Arquitectura y entrenamiento

El modelo base es CellGemma E4B de Google DeepMind, construido sobre la familia Gemma 4. Su particularidad arquitectónica no está en el bloque transformer en sí, sino en el tokenizador y en el dominio: se añaden 20.256 símbolos génicos al vocabulario, de modo que cada nombre de gen se trata como un token completo en lugar de fragmentarse. El modelo no genera lenguaje: produce una secuencia de genes con signo (`+GENE` / `-GENE`) ordenados por magnitud de cambio de expresión. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La model card de esta cuantización documenta dos intervenciones técnicas. El arreglo del tokenizador marca los símbolos génicos como tokens definidos por el usuario, de forma que llama.cpp los empareja enteros como el tokenizador original; los ids se verificaron contra el tokenizador original en 70 prompts con coincidencia total. El arreglo de desbordamiento mantiene en F32 el peso cuya entrada supera el rango de un float de 16 bits, evitando los NaN que produce una conversión Q8_0 limpia. La cuantización empleó una importance matrix calculada con el GGUF F32 de referencia sobre 42 prompts adicionales en el mismo formato, distintos de los 28 de test.

## Capacidades

- Predicción de cambios de expresión génica ante perturbaciones: fármacos, knockdowns génicos y citocinas.
- Salida en formato de lista ordenada de genes con signo (`+GENE` para sobreexpresión, `-GENE` para infraexpresión).
- Procesamiento de listas de hasta aproximadamente 1.000 genes por prompt (unos 4.100 tokens).
- Coincidencia de tokens génicos completos gracias al arreglo del tokenizador.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No es un modelo conversacional ni multilingüe en sentido general; no se ha validado en texto en lenguaje natural.
- No dispone de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Detección temprana de mecanismos de acción farmacológica: dado un compuesto y el perfil génico de una línea celular, el modelo devuelve los genes que se alteran, útil para priorizar hipótesis antes de validación experimental en laboratorio.
- Cribado virtual de knockdowns génicos: simular el efecto de silenciar un gen (por ejemplo MYC o TP53) sobre la expresión celular y comparar con datos de RNA-seq reales para descartar candidatos.
- Priorización de dianas terapéuticas: usar las listas de genes con signo como entrada a pipelines de enriquecimiento funcional (GO, KEGG) para identificar vías afectadas.
- Análisis de sinergias entre fármacos: ejecutar el modelo con perturbaciones individuales y combinadas sobre la misma célula y comparar los perfiles de respuesta génica.
- Generación de datos sintéticos para aumento de datasets transcriptómicos: producir respuestas génicas plausibles en escenarios con pocas réplicas experimentales, siempre con validación posterior.
- Reproducción de experimentos in silico sobre hardware de consumo: gracias a la cuantización Q8_0 de 8,21 GB, el modelo puede ejecutarse en CPU o en GPUs con suficiente memoria, sin depender de infraestructura de datacenter.

## Benchmarks y rendimiento

La model card de esta cuantización reporta métricas de fidelidad frente al GGUF F32 de referencia (copia exacta de los pesos BF16 de Google), medidas sobre 28 prompts de test.

| Metrica | Valor |
|---|---|
| KL divergence frente a F32 | 0,0007 |
| Mismo token superior | 97,8 % |
| Top-50 genes compartidos | 92,4 % (mínimo 70 %) |
| Genes iniciales idénticos | 27,4 |
| Tamaño del fichero | 8,21 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, y la model card indica explícitamente que no se realizó comprobación con texto general porque el modelo solo se entrenó con prompts de genes.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,2 GB solo para los pesos en Q8_0, más overhead de contexto (la ejecución recomendada usa `-c 8192`).
- GPU recomendadas: no disponible de forma validada; el autor indica que solo se probó en CPU y que aún no hay pruebas en hardware AMD.
- Orientación declarada: AMD Strix Halo (según los tags del repositorio), aunque sin validación publicada.
- ¿Cabe en GPU de consumo? Probablemente en GPUs con 12 GB o más de VRAM, pero no está confirmado por el autor.
- Opciones de despliegue: exclusivamente el fork ROCmFPX de llama.cpp; llama.cpp estándar no carga estos pesos.
- Comando de referencia: `llama-completion -m cellgemma-e4b-Q8_0_ROCMFPX.gguf -f prompt.txt -no-cnv --temp 0 -c 8192 -n 512`.
- Latencia y throughput: no disponibles; el autor solicita que se reporten en la pestaña Community.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Harsha001/cellgemma-e4b-ROCmFPX | 7.730.531.883 | no disponible (prompts ~4.100 tokens) | GGUF ROCmFPX | Apache-2.0 | Cuantización comunitaria, sin descargas ni validación en GPU |
| google/cellgemma-e4b | 7.730.531.883 | no disponible | Safetensors/BF16 | Apache-2.0 | Modelo oficial de Google DeepMind |
| Conversión GGUF Q8_0 estándar de CellGemma | 7.730.531.883 | no disponible | GGUF estándar | Apache-2.0 | No funcional según el autor: produce NaN y respuestas vacías |

No se dispone de información sobre otros modelos comparables de predicción de expresión génica en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje general: incluso la referencia F32 produce probabilidades sin sentido sobre texto en inglés ordinario.
- Solo se ha probado en CPU; no hay validación en hardware AMD ni en GPU, pese a la orientación del repositorio.
- Requiere el fork ROCmFPX de llama.cpp; no es compatible con llama.cpp estándar, Ollama, vLLM ni TGI.
- Los decodificadores, muestras de control y frases del knowledge graph necesarios para construir los prompts no están incluidos en el repositorio; deben tomarse de `google/cellgemma-e4b`.
- El prompt debe terminar con un salto de línea tras `<|turn>model`, y el fichero debe acabar con una línea vacía adicional por el comportamiento de `llama-completion -f`.
- Riesgo de alucinación biológica: las predicciones son in silico y deben validarse experimentalmente antes de cualquier uso clínico o farmacológico.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías y declara que no es una release oficial.
- Cero descargas y cero likes en el momento de la consulta: sin evidencia de uso en producción por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/cellgemma-e4b-ROCmFPX
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Fork ROCmFPX de llama.cpp: https://github.com/HarshaVardhan3002/ROCmFPX
- Licencia Apache-2.0 de Gemma: https://ai.google.dev/gemma/apache_2
