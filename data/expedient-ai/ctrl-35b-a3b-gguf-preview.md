# expedient-ai/CTRL-35B-A3B-GGUF-Preview

## Resumen

CTRL-35B-A3B es un modelo de lenguaje y visión de tipo mezcla de expertos (MoE) desarrollado por expedient-ai, derivado mediante post-entrenamiento de Qwen4-35B-A3B. Su propósito declarado es responder preguntas sobre historia documentada a partir del registro fechado, es decir, está especializado en el razonamiento sobre hechos históricos con respaldo documental. La variante que nos ocupa, CTRL-35B-A3B-GGUF-Preview, es la versión cuantizada en formato GGUF del checkpoint de previsualización de la época 1, pensada para su uso con llama.cpp, Ollama, LM Studio y terrabeam.

El modelo combina una arquitectura MoE con aproximadamente 3.000 millones de parámetros activos por token, una ventana de contexto de hasta 1 millón de tokens y capacidad de entrada de imagen (pipeline image-text-to-text). El repositorio de pesos safetensors declara 56.376.690.560 parámetros totales, un dato que conviene contrastar con la nomenclatura comercial "35B-A3B" del autor. La licencia es Apache 2.0.

Esta ficha corresponde a una previsualización (época 1) conservada como referencia; el autor anuncia que la versión de publicación se distribuirá bajo el identificador expedient-ai/CTRL-35B-A3B. El repositorio GGUF ocupa 518,7 GB e incluye múltiples niveles de cuantización, desde BF16 hasta 1 bit.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer con torre de visión; base Qwen4-35B-A3B |
| Parámetros totales | 56.376.690.560 (dato de safetensors); nomenclatura del autor 35B |
| Parámetros activos | 3B por token (según el autor) |
| Longitud de contexto | Hasta 1.000.000 tokens (1M) |
| Tipos de cuantización | BF16, Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, IQ4_XS, Q3_K_XL, IQ3_XXS, Q2_K_XL, IQ2_M, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también existen pesos BF16 completos en el repo base) |

## Arquitectura y entrenamiento

CTRL-35B-A3B es un modelo MoE derivado de Qwen4-35B-A3B mediante post-entrenamiento. La arquitectura incorpora una torre de visión que, según el autor, permanece intacta tras el merge, de modo que el proyector multimodal es el del modelo base convertido a F16. El modelo incluye además una tabla n-gram de 20.000 millones de parámetros (denominada "engram"), que en los ficheros GGUF se mantiene a 4,5 bits o más y puede mantenerse en RAM de sistema mediante `-ot per_layer_token_embd=CPU`, liberando VRAM de GPU.

Los detalles sobre volumen de tokens de entrenamiento, composición del dataset y uso de RLHF o DPO no están disponibles en la información proporcionada. El autor indica que el método y los datos de entrenamiento se documentan en la model card del modelo base. Las cuantizaciones se generaron con `llama-quantize` estándar sobre los layouts por tensor publicados por Unsloth para Qwen4-35B-A3B, con una importance matrix calculada sobre 128 × 2.048 tokens de texto mixto. El autor advierte que sus ficheros tienden a quedar ligeramente por detrás de los de Unsloth en divergencia KL (por ejemplo, IQ2_XXS: 0,43 frente a 0,53 en texto mixto).

## Capacidades

- Generación de texto conversacional y razonamiento sobre documentación histórica fechada.
- Entrada de imagen (image-text-to-text) mediante el proyector multimodal `mmproj-CTRL-35B-A3B-F16.gguf`.
- Contexto largo de hasta 1M tokens, adecuado para corpus documentales extensos.
- Modo de razonamiento ("thinking") con parámetros de muestreo diferenciados: 0,7/0,8/20 con penalización de presencia 1,5 en modo desactivado; 1,0/0,95/20 en modo activado.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Consulta sobre historia documentada: el modelo está post-entrenado específicamente para responder preguntas a partir del registro fechado, por lo que resulta adecuado para asistentes de investigación histórica que citan fuentes datadas.
- Análisis de corpus documentales extensos: con 1M de tokens de contexto puede procesar archivos completos, colecciones de documentos o transcripciones sin truncar.
- Digitalización y descripción de archivos con imagen: la entrada multimodal permite procesar facsímiles, fotografías de documentos o material gráfico junto con texto.
- Despliegue en estación de trabajo con una sola GPU: gracias a la separación del engram a RAM de sistema (`-ot per_layer_token_embd=CPU`), el resto de pesos cabe en una GPU consumer o profesional de gama alta.
- Experimentación con cuantizaciones extremas: la disponibilidad de ficheros desde BF16 hasta IQ1_S permite evaluar el equilibrio entre tamaño (21,3 GB en el mínimo) y fidelidad (KL divergence 0,478 en texto mixto para IQ1_S).
- Entornos locales sin conexión: al distribuirse en GGUF para llama.cpp, Ollama y LM Studio, puede ejecutarse en infraestructura propia sin dependencia de API externa.
- Evaluación comparativa de cuantizaciones: los datos de KL divergence y coincidencia de top token por fichero facilitan la selección de la cuantización adecuada según el presupuesto de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente proporciona métricas de fidelidad de cuantización respecto al BF16 de referencia:

| Fichero | Tamaño | KL div. (mixto) | KL div. (WikiText) | Mismo top token (mixto / WikiText) |
|---|---:|---:|---:|:---:|
| BF16 (3 partes) | 112,8 GB | referencia | referencia | 100% / 100% |
| Q8_0 (2 partes) | 60,0 GB | 0,064 | 0,004 | 96,4% / 96,9% |
| LB-Q6_K_XL (2 partes) | 52,2 GB | 0,069 | 0,005 | 96,3% / 96,6% |
| LB-Q5_K_XL | 43,2 GB | 0,075 | 0,006 | 96,2% / 96,3% |
| LB-Q4_K_XL | 36,2 GB | 0,088 | 0,010 | 95,5% / 95,1% |
| LB-IQ4_XS | 32,0 GB | 0,108 | 0,018 | 94,3% / 93,7% |
| LB-Q3_K_XL | 30,9 GB | 0,117 | 0,019 | 94,0% / 93,6% |
| LB-IQ3_XXS | 28,7 GB | 0,133 | 0,029 | 93,3% / 92,3% |
| LB-Q2_K_XL | 27,7 GB | 0,142 | 0,039 | 93,1% / 91,2% |
| LB-IQ2_M | 26,6 GB | 0,152 | 0,048 | 92,3% / 90,2% |
| LB-IQ2_XXS | 23,4 GB | 0,252 | 0,111 | 89,4% / 85,3% |
| LB-IQ1_M | 22,4 GB | 0,311 | 0,157 | 87,9% / 82,7% |
| LB-IQ1_S | 21,3 GB | 0,478 | 0,230 | 85,0% / 79,6% |

## Requisitos de hardware

- VRAM estimada: desde unos 21,3 GB (IQ1_S) hasta 112,8 GB (BF16). Con la técnica de mantener el engram en RAM de sistema, el grueso de los pesos restantes puede alojarse en una sola GPU.
- GPU recomendadas: una RTX 4090 (24 GB) permite ejecutar las cuantizaciones IQ1_S e IQ2_XXS con el engram en CPU; para Q4_K_XL (36,2 GB) o superiores conviene una A100, H100 o configuraciones multi-GPU.
- Cabe en GPU consumer: sí, en las cuantizaciones más agresivas (IQ1_S, IQ2_XXS, IQ2_M) con el engram desplazado a RAM.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, LM Studio y terrabeam.
- Comando de referencia: `llama-server -m CTRL-35B-A3B-LB-Q4_K_XL.gguf --mmproj mmproj-CTRL-35B-A3B-F16.gguf -c 262144 -ngl 99 -ot per_layer_token_embd=CPU --temp 0.7 --top-p 0.8 --top-k 20 --presence-penalty 1.5`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CTRL-35B-A3B (este) | 56,4B (safetensors) | 3B | 1M | Apache 2.0 | GGUF y BF16 |
| Qwen4-35B-A3B (base) | no disponible | 3B | no disponible | no disponible | GGUF (Unsloth) y pesos base |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre CTRL-35B-A3B y Qwen4-35B-A3B ni con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Se trata de una previsualización (época 1) conservada solo como referencia; el autor sustituirá estos ficheros por el checkpoint final, por lo que no es recomendable para producción estable.
- El modelo está especializado en historia documentada; su comportamiento fuera de ese dominio no está documentado.
- No hay información sobre idiomas soportados, sesgos conocidos ni tasas de alucinación.
- El tamaño total declarado en safetensors (56,4B) no coincide con la nomenclatura comercial "35B"; conviene verificar el conteo real de parámetros antes de dimensionar infraestructura.
- Las cuantizaciones por debajo de Q4 muestran una degradación notable de fidelidad (IQ1_S alcanza KL 0,478 y solo 85% de coincidencia de top token en texto mixto).
- El autor reconoce que sus ficheros quedan ligeramente por detrás de los de Unsloth en divergencia KL a igualdad de layout y tamaño.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen4-35B-A3B, no indicada en la información disponible.
- Los ficheros de más de 45 GB están divididos en partes; es necesario apuntar llama.cpp a la primera parte.

## Enlaces

- Repositorio GGUF: https://huggingface.co/expedient-ai/CTRL-35B-A3B-GGUF-Preview
- Árbol de ficheros: https://huggingface.co/expedient-ai/CTRL-35B-A3B-GGUF-Preview/tree/main
- Modelo base (BF16): https://huggingface.co/expedient-ai/CTRL-35B-A3B-Preview
- Versión de publicación anunciada: https://huggingface.co/expedient-ai/CTRL-35B-A3B
- Colección CTRL: https://huggingface.co/expedient-ai
- Layouts de cuantización de Unsloth para Qwen4-35B-A3B: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
