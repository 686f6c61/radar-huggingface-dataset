# MouseWurX/Qwen4-35B-A3B-WickTrim-GGUF

## Resumen

Qwen4-35B-A3B-WickTrim-GGUF es una coleccion de cuantizaciones GGUF del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) de Qwen con 35.000 millones de parametros totales y 3.000 millones activos por token. La publica MouseWurX bajo el nombre de receta WickTrim, una metodologia propia de cuantizacion mixta con imatrix orientada a reducir el error respecto a la receta estandar de llama.cpp a igual presupuesto de memoria de GPU.

El repositorio agrupa ocho ficheros GGUF desde 24 GB (IQ2_M) hasta 37 GB (Q5_K_M), pensados para ejecutarse en GPUs de consumo de 12 a 25 GB de VRAM. Su relevancia practica es directa: permite servir localmente un MoE de 35B en tarjetas como RTX 4090 o 3090 manteniendo el error de prediccion muy por debajo de las cuantizaciones convencionales al mismo tamano, y con un 92-95% de la velocidad de escritura de los ficheros de llama.cpp.

La licencia heredada del modelo base es Apache-2.0 y los pesos se distribuyen exclusivamente en formato GGUF para llama.cpp. El modelo base esta publicado por Alibaba Qwen y la ficha original incluye la model card de Qwen4-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en transformer, segun el modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (56.376.690.560 parametros de pesos completos segun metadatos del Hub) |
| Parametros activos | 3.000 millones (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de ejecucion usa `-c 32768`) |
| Tipos de cuantizacion | IQ2_M, Q2_K, IQ3_XXS, IQ3_S, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M (con cuantizacion mixta e imatrix propia) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

La ficha no documenta el entrenamiento del modelo base: solo identifica Qwen/Qwen4-35B-A3B como origen y declara la relacion `quantized`. El modelo es un MoE de 35B totales con 3B activos por token, lo que explica la relacion entre el tamano del repositorio (443,3 GB en total, sumando las ocho variantes) y el de cada fichero individual (24-37 GB).

El trabajo propio del autor es la receta de cuantizacion WickTrim: cuantizacion mixta con imatrix, publicada con informe tecnico, codigo en GitHub y video explicativo. El autor evalua la calidad midiendo el error de prediccion del siguiente token frente al modelo completo en dos conjuntos de prueba, texto de Wikipedia y codigo, y compara con las recetas de llama.cpp, Unsloth, ISTA DASLab (GSQ-RCO) y Xylolabs. Segun sus datos, a igual memoria de GPU el error es sistematicamente inferior al de la receta de llama.cpp (por ejemplo, 0,183 frente a 0,374 en IQ2_M de 12 GB en texto, y 0,036 frente a 0,075 en Q4_K_M de 21 GB). Ademas, los ficheros de 25 GB y 29 GB escriben al 94,7% y 92,3% de la velocidad de los de llama.cpp.

Todos los ficheros comparten un detalle tecnico relevante: el procesamiento de 11,5 GB de cada cuantizacion corresponde a la matriz de embeddings (word table), que puede residir en memoria RAM del sistema en lugar de VRAM mediante el parametro `-ot per_layer_token_embd=CPU` de llama.cpp. Esto es lo que permite que un fichero de 24 GB ocupe solo 12 GB de GPU.

## Capacidades

- Generacion de texto conversacional: el repo incluye la etiqueta `conversational` y soporte de plantilla Jinja (`--jinja`).
- Razonamiento y codigo: las evaluaciones del autor cubren texto de Wikipedia y generacion de codigo, con error medido frente al modelo completo.
- Capacidades derivadas del modelo base Qwen4-35B-A3B (tool calling, agentes, multilingue, vision): no disponibles como datos verificables en la informacion proporcionada; deben consultarse en la ficha del modelo base.
- Eficiencia por arquitectura MoE: 3B parametros activos por token frente a 35B totales, lo que reduce el coste de computacion por token en inferencia.
- Ejecucion local en GPU de consumo: disenado explicitamente para GPUs de 12 a 25 GB de VRAM con offload de embeddings a CPU.

## Casos de uso

- Asistente conversacional local en un equipo con RTX 4090 (24 GB): usar `WICK-24GB-R-IQ2_M` o `WICK-25GB-R-Q2_K`, que ocupan 12-13 GB de VRAM dejando margen para el contexto de chat, con el atencion de que la matriz de embeddings (11,5 GB) se mantiene en RAM del sistema.
- Despliegue del modelo en servidores con GPU de 16 GB: las variantes IQ3_S e IQ3_XXS ocupan 14-15 GB de VRAM y el autor reporta errores de 0,086-0,110 en texto, inferiores a los de la receta de llama.cpp a mismo presupuesto.
- Analisis de codigo y asistencia a la programacion con foco en baja memoria: usar las variantes desde IQ4_XS (19 GB de VRAM) en adelante, porque segun el autor solo a partir de 19 GB WickTrim supera a los ficheros de Unsloth en codigo.
- Servicio de modelo con llama.cpp en modo servidor: el autor documenta el arranque con `llama-server --jinja -ngl 99 -c 32768 -ot per_layer_token_embd=CPU`, apto para integrarse tras una API HTTP compatible con endpoints conversacionales (tag `endpoints_compatible`).
- Evaluacion de impacto de cuantizacion en investigacion: la coleccion de ocho tamanos con errores medidos frente al modelo completo permite estudiar la curva error-memoria de un MoE de 35B sin necesidad de cuantizar uno mismo.
- Inferencia en entornos con VRAM limitada y mucha RAM: el diseno de offload de la matriz de embeddings a CPU permite ejecutar variantes de 25-37 GB en GPUs de 13-25 GB.
- Prototipado offline sin API externa: el repositorio es autocontenido (GGUF) y con licencia Apache-2.0, util en entornos sin conexion o con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica unicamente metricas propias de error de prediccion del siguiente token frente al modelo completo, a igual memoria de GPU:

| Fichero | Descarga | VRAM | Error (texto) | Error llama.cpp | Error (codigo) |
|---|---|---|---|---|---|
| WICK-24GB-R-IQ2_M | 24 GB | 12 GB | 0,183 | 0,374 | 0,201 |
| WICK-25GB-R-Q2_K | 25 GB | 13 GB | 0,140 | 0,365 | 0,169 |
| WICK-3-R-IQ3_XXS | 26 GB | 14 GB | 0,110 | 0,235 | 0,131 |
| WICK-27GB-R-IQ3_S | 27 GB | 15 GB | 0,086 | 0,169 | 0,105 |
| WICK-29GB-R-Q3_K_M | 29 GB | 17 GB | 0,058 | 0,148 | 0,068 |
| WICK-4-R-IQ4_XS | 31 GB | 19 GB | 0,048 | 0,087 | 0,053 |
| WICK-4-R-Q4_K_M | 34 GB | 21 GB | 0,036 | 0,075 | 0,038 |
| WICK-5-R-Q5_K_M | 37 GB | 25 GB | 0,031 | 0,041 | 0,030 |

Velocidad de escritura de los ficheros de 25 GB y 29 GB: 94,7% y 92,3% de la velocidad de los ficheros equivalentes de llama.cpp.

## Requisitos de hardware

- VRAM estimada para inferencia: 12 GB (IQ2_M) a 25 GB (Q5_K_M) por fichero, segun el autor; el resto (11,5 GB) puede residir en RAM del sistema.
- GPU recomendadas: RTX 4090, RTX 3090, RTX 4080 Super o A100 40GB/H100 en escenarios con contexto largo y maximos ficheros.
- Caben en GPU de consumo: si, desde una GPU de 12 GB (IQ2_M) hasta 24 GB (Q4_K_M, 21 GB de VRAM).
- Opciones de despliegue: llama.cpp (llama-server con `--jinja -ngl 99 -c 32768 -ot per_layer_token_embd=CPU`); el repo se etiqueta como `endpoints_compatible`. Otras herramientas (Ollama, vLLM, TGI) no disponibles en la informacion proporcionada.
- Latencia y throughput: solo datos parciales; el autor reporta un 92-95% de la velocidad de escritura de llama.cpp en los ficheros de 25 y 29 GB. No hay cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (texto/codigo, error) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MouseWurX WickTrim (este repo) | 35B totales / 3B activos | no disponible | 0,183-0,031 / 0,201-0,030 según fichero | Apache-2.0 | GGUF, 8 variantes |
| Unsloth Qwen4-35B-A3B-GGUF | mismos | no disponible | En texto 4-20% peor que WickTrim; en codigo mejor por debajo de 19 GB | Apache-2.0 (heredada del base) | GGUF |
| ISTA DASLab GSQ-RCO GGUF | mismos | no disponible | 8-18% peor que WickTrim en texto hasta 17 GB; ligeramente mejor en ambos a 19 GB | Apache-2.0 (heredada del base) | GGUF |
| Receta oficial llama.cpp (con la misma correccion) | mismos | no disponible | 0,374-0,041 en texto y 0,325-0,046 en codigo | Apache-2.0 (heredada del base) | GGUF |
| Xylolabs GSQ-RCO y ficheros regulares | mismos | no disponible | 12 GB: 0,178-0,206 en texto; 15-26 GB: 0,105-0,025 | no disponible | GGUF |

## Limitaciones y advertencias

- La cuantizacion introduce derivacion respecto al modelo completo: segun el autor, «cada fichero se aleja del original» en distinto grado; el error de prediccion menor no garantiza igualdad exacta en tareas complejas.
- En codigo, por debajo de 19 GB de VRAM los ficheros de Unsloth tienen menos error; el autor lo declara explicitamente.
- A 19 GB, GSQ-RCO de ISTA DASLab reporta ligeramente menos error en ambos dominios; considerar ese fichero si se dispone de ese presupuesto exacto.
- No hay resultados de benchmarks estandar publicados en la informacion disponible, por lo que no es posible comparar con MMLU, HumanEval o GSM8K.
- No se han documentado sesgos, riesgos de alucinacion ni limitaciones de idioma especificas en la informacion proporcionada; consultar la ficha del modelo base Qwen/Qwen4-35B-A3B.
- Licencia Apache-2.0 no impone restricciones de uso comercial al modelo base ni a la cuantizacion, pero deben revisarse las condiciones del modelo base y de las fuentes de datos de entrenamiento para usos concretos.
- Restriccion de despliegue: la ejecucion requiere el parametro `-ot per_layer_token_embd=CPU` (u equivalente) para los ficheros que superen la VRAM disponible; sin el, la mencion de 12 GB de GPU para un fichero de 24 GB no se cumple.
- El repositorio ocupa 443,3 GB en total; descargar solo la variante necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MouseWurX/Qwen4-35B-A3B-WickTrim-GGUF
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Informe tecnico (Space): https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Codigo en GitHub: https://github.com/MouseWurX/WickTrim
- Perfil del autor: https://huggingface.co/MouseWurX
- Video explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Unsloth Qwen4-35B-A3B-GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- ISTA DASLab GSQ-RCO-GGUF: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
