# Drop-by-Drop/Qwen2.5-14B-Instruct-DbyD-234W-2to4-FT

## Resumen

Qwen2.5-14B-Instruct-DbyD-234W-2to4-FT es un checkpoint cuantizado del modelo Qwen2.5-14B-Instruct (desarrollado originalmente por Alibaba Qwen) publicado por el equipo Drop-by-Drop (DbyD). Su particularidad es que implementa una cuantizacion aditiva de precision variable ("any-precision"): un unico conjunto de pesos puede ejecutarse a 2, 3 o 4 bits por peso, y las precisiones inferiores son prefijos de las superiores, de modo que se puede cambiar de bitwidth en tiempo de ejecucion sin recuantizar ni recargar el modelo.

El checkpoint incorpora 8.171.058.176 parametros en formato safetensors (9,7 GB en el repositorio) y se distribuye bajo licencia Apache 2.0, la misma que el modelo base. Acompana al articulo "Multi-Bitwidth Quantization for LLMs Using Additive Codebooks", aceptado en ICLR 2027 (arXiv:2606.12876), lo que lo convierte en una referencia practica para evaluar tecnicas de cuantizacion multi-bitwidth en transformers.

Su relevancia actual radica en que permite desplegar un modelo de 14B en GPUs con presupuesto de memoria muy ajustado, ajustando dinamicamente la precision (y por tanto el consumo de VRAM y la calidad) segun la carga de trabajo, sin necesidad de mantener varios checkpoints cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), cuantizacion aditiva DbyD |
| Parametros totales | 8.171.058.176 (pesos cuantizados; modelo base de 14B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (contexto evaluado en la model card); contexto nativo del base Qwen2.5-14B-Instruct: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 2, 3 y 4 bits por peso (any-precision, conmutables sin recargar); codigos de 8 bits, 4 codebooks aditivos, grupos de 8 pesos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, con modulo `dbyd_hf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-14B-Instruct, un transformer decoder-only de la familia Qwen2.5. Sobre el se aplica el metodo Drop-by-Drop (DbyD): cuantizacion aditiva con 4 codebooks de codigos de 8 bits y grupos de 8 pesos, combinada con una rotacion Block-Hadamard (bloque de 256, signos aleatorios) para reducir valores atipicos. El checkpoint se calibro sobre el conjunto de entrenamiento de WikiText-2 (1024 secuencias de 4096 tokens) y posteriormente se sometio a un ajuste fino con objetivo Matryoshka KL en 2, 3 y 4 bits, tras una calibracion capa por capa.

La innovacion clave es la estructura de prefijos: los bits de menor precision son un subconjunto de los de mayor precision, lo que permite conmutar entre 2, 3 y 4 bits en tiempo de ejecucion mediante `model.set_bits(n)` sin recargar pesos. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre el uso de RLHF/DPO en el base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento, codigo y matematicas heredados del modelo base Qwen2.5-14B-Instruct (capacidades del base no detalladas en la model card).
- Conmutacion dinamica de precision entre 2, 3 y 4 bits por peso sin recargar el checkpoint.
- Compatibilidad con `text-generation-inference` y `endpoints_compatible` (segun tags del Hub).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPUs con VRAM limitada: cargar el checkpoint a 2 bits (2,00 bits/peso medidos) para servir Qwen2.5-14B-Instruct en tarjetas consumer de 16-24 GB, y subir a 3 o 4 bits cuando haya margen de memoria sin cambiar de artefacto.
- Servicio con calidad adaptativa: ajustar `set_bits(4)` para peticiones que requieran mayor fidelidad (generacion de codigo, matematicas) y `set_bits(2)` para tareas de baja exigencia (clasificacion, resumen), reutilizando el mismo proceso en memoria.
- Evaluacion e investigacion en cuantizacion: reproducir los resultados de perplexidad de WikiText-2 y C4 del articulo y comparar el metodo DbyD frente a otras tecnicas de cuantizacion con un unico checkpoint.
- Prototipado de asistentes conversacionales: usar el modelo con contexto de 4096 tokens para dialogos multi-turno en entornos de desarrollo, aprovechando la licencia Apache 2.0.
- Integracion en pipelines de inferencia con TGI: los tags `text-generation-inference` y `endpoints_compatible` permiten desplegarlo en infraestructura compatible con endpoints de Hugging Face.
- Educacion y demostraciones: mostrar en una sola maquina el efecto de la precision (2 vs 3 vs 4 bits) sobre la perplexidad y la calidad de generacion, con cambios en caliente.

## Benchmarks y rendimiento

Perplexidad medida en la model card (contexto 4096, valores menores son mejores, una sola ejecucion):

| Precision | Bits/peso medidos | WikiText-2 | C4 |
|---|---|---|---|
| FP16 (base) | 16 | 5.25 | 8.95 |
| 4 bits | 4.01 | 5.54 | 9.22 |
| 3 bits | 3.01 | 6.12 | 9.91 |
| 2 bits | 2.00 | 8.00 | 12.65 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. El autor remite al articulo (arXiv:2606.12876) para metricas adicionales y comparaciones con metodos del estado del arte.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): aproximadamente 2,1 GB a 2 bits, 3,1 GB a 3 bits y 4,1 GB a 4 bits, mas overhead de activaciones y KV cache para contexto de 4096 tokens (no cuantificado en la informacion proporcionada).
- GPU recomendadas: cualquier GPU con al menos ~8-12 GB de VRAM para 2 bits con contexto completo; A100, H100 o RTX 4090 para 3-4 bits con margen amplio.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores a 2 bits; a 4 bits es comodo en 16-24 GB.
- Opciones de despliegue: `transformers` con el modulo `dbyd_hf` incluido en el repositorio (`load_dbyd`), y `text-generation-inference` segun los tags del Hub. Compatibilidad con llama.cpp, Ollama o vLLM: no disponible en la informacion proporcionada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Precision | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-14B-Instruct-DbyD-234W-2to4-FT | 8.171.058.176 (cuantizado) | 2/3/4 bits conmutables | 4096 evaluado | Apache 2.0 | Any-precision, un solo checkpoint |
| Qwen/Qwen2.5-14B-Instruct (base) | 14B | FP16/BF16 | no disponible en la informacion | Apache 2.0 | Modelo de referencia, mayor VRAM |
| Otras cuantizaciones de Qwen2.5-14B (GPTQ/AWQ) | 14B | 4 u 8 bits fijos | no disponible en la informacion | Apache 2.0 | Requieren checkpoints separados por precision |

No se dispone de datos comparativos de rendimiento frente a GPTQ, AWQ u otros metodos en la informacion proporcionada; el articulo referenciado contiene dichas comparaciones.

## Limitaciones y advertencias

- A 2 bits la degradacion es notable: la perplexidad en WikiText-2 pasa de 5,25 (FP16) a 8,00, y en C4 de 8,95 a 12,65; usar 2 bits solo cuando la calidad no sea critica.
- Los resultados de perplexidad provienen de una unica ejecucion, segun indica el propio autor; no hay intervalos de confianza ni evaluaciones de tareas publicadas en la ficha.
- Riesgo de alucinacion inherente al modelo base Qwen2.5-14B-Instruct; no se documenta mitigacion adicional en la model card.
- Idioma y sesgos: la model card no detalla idiomas soportados ni sesgos conocidos; hereda los del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los pesos han sido modificados por cuantizacion; conservar avisos de licencia y citar el articulo si se usa el metodo.
- El contexto evaluado es de 4096 tokens; no se confirma en la informacion proporcionada si se mantiene el contexto nativo mayor del base.
- Requiere codigo personalizado (`dbyd_hf`) para cargar y conmutar bits; no es un checkpoint estandar de transformers sin ese modulo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Drop-by-Drop/Qwen2.5-14B-Instruct-DbyD-234W-2to4-FT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Articulo (arXiv): https://arxiv.org/abs/2606.12876
- Repositorio del autor Drop-by-Drop: no disponible en la informacion proporcionada
- Demo o blog adicional: no disponible en la informacion proporcionada
