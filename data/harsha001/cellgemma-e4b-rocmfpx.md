# Harsha001/cellgemma-e4b-ROCmFPX

## Resumen

CellGemma E4B es un modelo de Google DeepMind especializado en biología computacional: predice cómo cambia la expresión génica de una célula individual tras una perturbación (un fármaco, un knockdown génico o una citocina). No es un modelo conversacional; el prompt describe la perturbación y enumera los genes de la célula, y el modelo responde con una lista ordenada de genes que suben (`+GENE`) o bajan (`-GENE`). Se basa en la familia Gemma 4 y cuenta con 7.730.531.883 parámetros en sus pesos completos.

La ficha corresponde a una cuantización GGUF comunitaria en formato ROCmFPX (Q8_0), orientada a hardware AMD Strix Halo, publicada por el usuario Harsha001. No es una versión oficial de Google: el autor ha corregido dos problemas críticos del proceso de conversión estándar (tokenización de símbolos génicos y desbordamiento de activaciones en la capa 1) que impedían usar el modelo en llama.cpp.

Su relevancia radica en que permite ejecutar localmente un modelo de transcriptómica de un solo célula con calidad casi idéntica a la referencia F32 (KL de 0,0007 y 97,8 % de coincidencia en el token más probable), algo útil para investigadores que necesitan inferencia privada o sin GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Gemma 4) |
| Parametros totales | 7.730.531.883 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los prompts de ejemplo rondan 4.100 tokens; la ejecución recomendada usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0 en formato ROCmFPX (con `blk.1.ffn_down.weight` en F32) |
| Idiomas soportados | no disponible (el modelo no está entrenado para texto general) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (ROCmFPX) |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura ni del proceso de entrenamiento en la información proporcionada. El modelo base, `google/cellgemma-e4b`, es un modelo de Gemma 4 adaptado a datos de transcriptómica de célula única; el autor de la cuantización indica que fue entrenado únicamente con prompts de genes y que ni siquiera la referencia F32 produce probabilidades coherentes sobre texto en inglés ordinario.

La cuantización emplea una matriz de importancia (imatrix) calculada con 42 prompts adicionales en el mismo formato que los 28 prompts de evaluación, usando el GGUF F32 como referencia. Se documentan dos correcciones técnicas relevantes: los 20.256 símbolos génicos añadidos al vocabulario de Gemma 4 se marcan como tokens definidos por el usuario para que llama.cpp los empareje completos (sin esta corrección, un prompt de 4.138 tokens se fragmentaba en 6.834), y `blk.1.ffn_down.weight` se mantiene en F32 porque las activaciones de la capa 1 superan los 8 millones y desbordan el escalar float16 de Q8_0, produciendo NaN.

## Capacidades

- Predicción de cambios de expresión génica en células individuales ante perturbaciones (fármacos, knockdowns génicos, citocinas).
- Generación de listas ordenadas de genes regulados al alza (`+GENE`) o a la baja (`-GENE`).
- Manejo de prompts largos con listas de hasta 1.000 genes por lista (aproximadamente 4.100 tokens).
- Tokenización exacta de símbolos génicos del vocabulario ampliado de CellGemma (verificada con identificadores idénticos en 70 prompts).
- No es un modelo de chat: no soporta conversación multi-turno, tool calling, agentes ni capacidades multilingües de texto general.

## Casos de uso

- Detección de fármacos candidatos: dado un perfil de expresión basal de una línea celular y un compuesto, el modelo devuelve los genes que se alteran, lo que permite priorizar mecanismos de acción antes de validación experimental.
- Análisis de knockdowns génicos: simular el efecto de silenciar genes como MYC, TP53, GATA1 o CEBPA sobre el transcriptoma para generar hipótesis de redes regulatorias.
- Inferencia local en laboratorio: al ejecutarse con llama.cpp y ROCmFPX en hardware AMD Strix Halo, permite procesar datos de expresión sin enviarlos a servicios en la nube, algo relevante para datos clínicos o no publicados.
- Filtrado previo de experimentos: usar las predicciones como cribado in silico para descartar perturbaciones con perfil de expresión poco informativo antes de costosos experimentos de secuenciación.
- Integración en pipelines bioinformáticos: el formato GGUF y la interfaz de `llama-completion` permiten invocar el modelo desde scripts que construyan prompts a partir de matrices de expresión y decodificadores del repositorio base.
- Validación de cuantizaciones: los scripts y métricas publicados (KL, genes compartidos en top-50) sirven como referencia para evaluar otras cuantizaciones del mismo modelo en distintos backends.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente al GGUF F32 de referencia (28 prompts, 24 chunks de 2.048 tokens):

| Metrica | Valor |
|---|---|
| KL divergencia (vs F32) | 0,0007 |
| Coincidencia en token más probable | 97,8 % |
| Genes compartidos en top-50 | 92,4 % (peor caso 70 %) |
| Primeros genes idénticos (en orden) | 27,4 |

No se han publicado resultados de benchmarks de tareas biológicas (por ejemplo, correlación con datos experimentales reales) en la información disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 8,2 GB para el archivo Q8_0; con overhead de contexto (8.192 tokens) se recomienda al menos 10-12 GB.
- GPU recomendadas: hardware AMD con soporte ROCmFPX (el autor apunta a Strix Halo); no se ha probado en GPUs NVIDIA ni en otras AMD.
- Cabe en GPUs de consumo con 12 GB o más de memoria unificada o dedicada, siempre que el backend ROCmFPX esté compilado.
- Opciones de despliegue: exclusivamente llama.cpp compilado con ROCmFPX (`llama-completion`); no es compatible con llama.cpp estándar, vLLM, TGI ni Ollama sin conversión adicional.
- Latencia y throughput: no disponibles; el autor indica que solo se ha probado en CPU y solicita reportes de velocidad en hardware AMD.
- El modelo requiere además los decodificadores, muestras de control y frases del grafo de conocimiento del repositorio `google/cellgemma-e4b` para convertir la lista de genes en valores de expresión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Harsha001/cellgemma-e4b-ROCmFPX (esta ficha) | 7,73 B | no disponible | Apache-2.0 | GGUF ROCmFPX, solo llama.cpp+ROCmFPX |
| google/cellgemma-e4b | 7,73 B (pesos completos) | no disponible | Apache-2.0 | Pesos originales BF16, transformers |
| Otras cuantizaciones GGUF de CellGemma | no disponible | no disponible | Apache-2.0 | no disponible |

La comparativa con modelos de propósito general (Llama, Qwen, Mistral) no resulta aplicable porque CellGemma está entrenado exclusivamente para predicción de expresión génica y no para texto general.

## Limitaciones y advertencias

- El modelo no es conversacional ni multilingüe: solo responde a prompts en el formato específico de CellGemma y produce salidas sin sentido sobre texto ordinario.
- Requiere ROCmFPX; llama.cpp estándar no carga estos pesos. Solo se ha probado en CPU, no en hardware AMD.
- Riesgo de alucinación en el sentido de genes plausibles pero incorrectos: la métrica de genes compartidos en top-50 es del 92,4 % de media, con un peor caso del 70 %, y solo 27,4 genes iniciales coinciden de media con la referencia.
- La evaluación se limita a 28 prompts de dos conjuntos (Tahoe y K562), por lo que la generalización a otras líneas celulares o perturbaciones no está verificada.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base es de Google DeepMind y el autor de la cuantización declara que no es una versión oficial.
- Los decodificadores y datos auxiliares necesarios para interpretar la salida no están en este repositorio y deben obtenerse de `google/cellgemma-e4b`.
- El prompt debe terminar con una línea nueva tras `<|turn>model`; con `llama-completion -f` hay que añadir una línea vacía extra para compensar el recorte del salto de línea final.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/cellgemma-e4b-ROCmFPX
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Backend ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- Licencia: https://ai.google.dev/gemma/apache_2
- Modelo relacionado del mismo autor (no probado): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
