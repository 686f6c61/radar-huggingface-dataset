# Harsha001/cellgemma-e4b-ROCmFPX

## Resumen

CellGemma E4B es un modelo de Google DeepMind especializado en predicción de cambios de expresión génica en células individuales tras una perturbación (fármaco, knockdown génico o citocina). No es un modelo conversacional: recibe un prompt con la perturbación y la lista de genes de la célula, y devuelve una lista ordenada de genes que suben (`+GENE`) o bajan (`-GENE`). Pertenece a la familia Gemma 4 y cuenta con 7.730.531.883 parámetros totales en pesos completos según los metadatos del Hub.

Esta ficha corresponde a una cuantización GGUF comunitaria publicada por Harsha001, no a un lanzamiento oficial. Los pesos emplean tipos ROCmFPX, por lo que requieren el fork HV3002/ROCmFPX de llama.cpp en lugar del llama.cpp estándar. El autor ha corregido dos problemas críticos de la conversión: la tokenización de los 20.256 símbolos génicos añadidos al vocabulario de Gemma 4 y el desbordamiento de activaciones en la capa 1 que producía NaN con una conversión Q8_0 convencional.

La relevancia práctica radica en que permite ejecutar un modelo de biología computacional en hardware de consumo (el autor lo probó en CPU, orientado a AMD Strix Halo) con una fidelidad declarada de KL 0.0007 respecto a la referencia F32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, no se detalla variante concreta) |
| Parametros totales | 7.730.531.883 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0 con tipos ROCmFPX; `blk.1.ffn_down.weight` en F32 |
| Idiomas soportados | no disponible (modelo de dominio biológico, no multilingüe) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (ROCmFPX) |

## Arquitectura y entrenamiento

El modelo base es google/cellgemma-e4b de Google DeepMind, construido sobre la arquitectura Gemma 4 con un vocabulario ampliado en 20.256 símbolos génicos. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo está entrenado exclusivamente con prompts de tipo génico: incluso la referencia F32 produce probabilidades sin sentido sobre texto inglés ordinario.

La cuantización comunitaria incorpora dos ajustes técnicos documentados. Primero, los símbolos génicos se marcan como tokens definidos por el usuario para que llama.cpp los empareje completos, como hace el tokenizador original; los IDs se verificaron idénticos en 70 prompts. Segundo, se detectó que algunas activaciones feed-forward superan los 8 millones en la capa 1, lo que desborda el float de 16 bits usado por llama.cpp para las escalas de bloque y provoca NaN; por ello `blk.1.ffn_down.weight` se mantiene en F32. La cuantización empleó una importance matrix calculada con 42 prompts adicionales en formato génico.

## Capacidades

- Predicción de expresión génica diferencial: dado un prompt con perturbación y lista de genes, devuelve genes regulados al alza (`+GENE`) o a la baja (`-GENE`).
- Manejo de perturbaciones de tres tipos: fármacos, knockdowns génicos y citocinas.
- Vocabulario especializado con 20.256 símbolos génicos integrados como tokens completos.
- Salida en formato de lista ordenada de genes firmados.
- No es un modelo conversacional ni soporta tool calling, agentes o razonamiento multi-paso.
- No dispone de capacidades multimodales, de visión ni de audio documentadas.
- No se documentan capacidades multilingües.

## Casos de uso

- Predicción de respuesta a fármacos en líneas celulares: introducir la perturbación (por ejemplo, Panobinostat o Imatinib) y la lista de genes de una célula concreta para obtener los genes que cambian de expresión, útil en cribados in silico previos a validación experimental.
- Análisis de knockdowns génicos: simular el efecto de silenciar genes como MYC, TP53, GATA1 o CEBPA sobre el transcriptoma y priorizar hipótesis para experimentos de laboratorio.
- Selección de dianas terapéuticas: comparar las listas de genes regulados entre distintas perturbaciones para identificar vías comunes y candidatos a diana.
- Integración en pipelines bioinformáticos: el modelo consume prompts en el formato de la model card original y produce listas parseables, por lo que puede encadenarse con los decodificadores y controles del repositorio google/cellgemma-e4b para convertir genes en valores de expresión.
- Ejecución local en estaciones de trabajo con GPU AMD: gracias a la cuantización Q8_0 ROCmFPX y a los parches de tokenizador y overflow, es viable en equipos con Strix Halo sin depender de infraestructura en la nube.
- Reproducibilidad de experimentos: el formato determinista (`--temp 0`) y la fidelidad medida (KL 0.0007, 97.8% de coincidencia en el siguiente token) permiten usar esta cuantización como aproximación práctica de la referencia F32 en estudios exploratorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor reporta métricas de fidelidad de la cuantización frente a la referencia F32:

| Metrica | Valor |
|---|---|
| KL divergence | 0.0007 |
| Same top token | 97.8% |
| Top-50 genes shared | 92.4% (mínimo 70%) |
| Identical first genes | 27.4 |

Estas métricas se midieron sobre 28 prompts en formato génico (4 células del conjunto Tahoe con 3 fármacos y 4 células del conjunto K562 con 4 knockdowns), con respuestas greedy de 512 tokens y chunks de 2.048 tokens.

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 ROCmFPX ocupa 8,21 GB; se requiere al menos esa cantidad de memoria más overhead del contexto (el ejemplo usa 8.192 tokens).
- GPU recomendadas: el autor apunta a AMD Strix Halo (APUs con memoria unificada) mediante ROCmFPX; no se han probado GPUs AMD dedicadas ni NVIDIA.
- Cabe en hardware de consumo con 16 GB o más de memoria unificada o VRAM; en GPUs consumer convencionales requeriría compilar ROCmFPX para el backend correspondiente, algo no verificado.
- Opciones de despliegue: exclusivamente llama.cpp con el fork HV3002/ROCmFPX (llama-completion con `-no-cnv --temp 0 -c 8192 -n 512`). No es compatible con llama.cpp estándar, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo probó en CPU y solicita a la comunidad que reporte velocidad en hardware AMD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CellGemma E4B ROCmFPX (esta ficha) | 7.730.531.883 | no disponible (ejemplo con 8.192) | GGUF ROCmFPX | Apache-2.0 | Hugging Face, requiere fork ROCmFPX |
| google/cellgemma-e4b (original) | no disponible | no disponible | pesos originales (BF16) | Apache-2.0 | Hugging Face, oficial |
| Modelos GGUF estándar de Gemma 4 | no disponible | no disponible | GGUF estándar | Apache-2.0 | llama.cpp estándar, sin vocabulario génico ampliado |

La diferencia clave frente al original es la cuantización Q8_0 para ejecución local, con los parches de tokenizador y overflow que el original no necesita. Frente a cuantizaciones GGUF estándar, esta versión conserva los símbolos génicos como tokens completos y evita los NaN.

## Limitaciones y advertencias

- Modelo de dominio restringido: no es un modelo conversacional; no debe usarse para generación de texto general ni como asistente.
- Riesgo de alucinación en el sentido de genes plausibles pero no reales: la salida es una lista ordenada de genes, y su validez debe contrastarse con datos experimentales.
- La cuantización solo se ha probado en CPU; el rendimiento y la calidad en GPU AMD no están verificados.
- Requiere un fork específico de llama.cpp (HV3002/ROCmFPX); no funciona con llama.cpp estándar ni con otros motores.
- Los decodificadores, controles y frases de knowledge graph necesarios para interpretar la salida no están en este repositorio; deben tomarse de google/cellgemma-e4b.
- Es una publicación comunitaria no oficial; el autor declara que todo el crédito del modelo corresponde a Google DeepMind.
- Licencia Apache-2.0 con enlace a los términos de Google (ai.google.dev/gemma/apache_2); conviene revisar las condiciones de uso comercial del modelo base.
- El formato del prompt es estricto (debe terminar en salto de línea tras `<|turn>model`), y `llama-completion -f` elimina un salto de línea final, lo que exige añadir una línea vacía extra.
- Idiomas y sesgos no documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/cellgemma-e4b-ROCmFPX
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Fork ROCmFPX: https://github.com/HV3002/ROCmFPX
- Licencia: https://ai.google.dev/gemma/apache_2
- Modelo relacionado mencionado por el autor: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
