# icecliffs/Qwen4-35B-A3B-Uncensored-16G-zh

## Resumen

`icecliffs/Qwen4-35B-A3B-Uncensored-16G-zh` es un repositorio alojado en Hugging Face por el usuario icecliffs. Por el nombre se infiere que se trata de una variante del modelo Qwen4 de Alibaba, con una arquitectura de mezcla de expertos (MoE) de 35 mil millones de parametros totales y aproximadamente 3 mil millones de parametros activos por token (el sufijo "A3B"). El sufijo "Uncensored" sugiere un ajuste fino orientado a eliminar las restricciones de alineamiento del modelo base, "16G" podria referirse al tamano de los pesos cuantizados y "zh" al enfoque en chino.

La model card publicada no contiene mas informacion que la linea de licencia Apache 2.0. No se aportan datos sobre arquitectura, datos de entrenamiento, capacidades, benchmarks ni requisitos de hardware. El repositorio registra cero descargas y cero likes en el momento de la consulta, y fue creado y actualizado el 6 de diciembre de 2026.

Dado que no existe documentacion tecnica verificable, esta ficha se limita a describir lo que puede deducirse del identificador del repositorio y advierte explicitamente de la ausencia de datos contrastables. Cualquier uso en produccion requeriria una evaluacion independiente del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se infiere MoE por el sufijo "A3B") |
| Parametros totales | no disponible (se infiere 35B por el nombre) |
| Parametros activos | no disponible (se infiere ~3B por el nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el sufijo "zh" sugiere enfasis en chino) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la model card. El identificador del repositorio sugiere una arquitectura de mezcla de expertos con 35 mil millones de parametros totales y 3 mil millones activos, pero no hay confirmacion oficial. Tampoco se detallan los datos de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras etapas de alineamiento. El termino "Uncensored" indica que el ajuste fino habria revertido total o parcialmente el alineamiento del modelo base, pero se desconoce el metodo exacto.

No hay informacion sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal, atencion con ventana deslizante ni estrategias de enrutamiento de expertos. Tampoco se documenta el proceso de cuantizacion que justificaria el sufijo "16G".

## Capacidades

- Generacion de texto: capacidad esperada en cualquier modelo de lenguaje, pero no verificada en este repositorio.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Vision: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el sufijo "zh" sugiere un enfasis en chino, pero no se confirma.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Evaluacion comparativa de variantes sin censura: el modelo podria emplearse en entornos de investigacion para estudiar como afecta la eliminacion del alineamiento al comportamiento del modelo base, siempre que se disponga de una evaluacion independiente previa.
- Generacion de texto en chino: si el sufijo "zh" es correcto, podria usarse para tareas de redaccion o resumen en chino, aunque sin datos de calidad verificados.
- Experimentacion con arquitecturas MoE de ~3B activos: util para estudiar el equilibrio entre coste de inferencia y capacidad en entornos de investigacion.
- Pruebas de robustez y seguridad: un modelo sin censura sirve como referencia para medir la eficacia de filtros y clasificadores de contenido.
- Despliegue en entornos con recursos limitados: si los pesos cuantizados de "16G" son correctos, cabria en GPUs de gama alta de consumo, aunque no se confirma.
- Fine-tuning adicional: la licencia Apache 2.0 permite adaptaciones, pero la ausencia de documentacion obliga a validar el modelo antes de cualquier uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Si los pesos cuantizados ocupan aproximadamente 16 GB (por el sufijo "16G"), cabrian en GPUs con 24 GB de VRAM en cuantizacion de 4 bits.
- GPU recomendadas: no disponible. Por tamano, un modelo de 35B totales con 3B activos requeriria al menos una RTX 4090 (24 GB) en cuantizacion agresiva, o una A100/H100 para precision completa.
- Compatibilidad con GPU de consumo: probable en cuantizacion de 4 bits si el tamano de 16 GB es correcto, pero no confirmado.
- Opciones de despliegue: no disponible. En principio seria compatible con llama.cpp, Ollama o vLLM si los pesos estuvieran en formatos estandar, pero no se documenta.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| icecliffs/Qwen4-35B-A3B-Uncensored-16G-zh | no disponible (~35B) | no disponible (~3B) | no disponible | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B | 30B | 3B | 262144 | Apache 2.0 | Hugging Face |
| Mixtral 8x7B | 46,7B | 12,9B | 32768 | Apache 2.0 | Hugging Face |
| DeepSeek-V2-Lite | 15,7B | 2,4B | 32768 | MIT | Hugging Face |

La comparativa se basa en modelos publicos con arquitectura MoE de tamano similar. No se dispone de datos de rendimiento del modelo evaluado para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no hay model card sustantiva, benchmarks ni datos de entrenamiento.
- Riesgo elevado de alucinacion y comportamiento impredecible al no existir evaluacion publicada.
- El calificativo "Uncensored" implica la posible eliminacion de filtros de seguridad, con el consiguiente riesgo de generar contenido danino, sesgado o ilegal.
- Sesgos conocidos: no disponible, aunque los modelos sin alineamiento suelen reproducir sesgos de los datos de entrenamiento sin mitigacion.
- Limitaciones de idioma: no confirmadas; el sufijo "zh" sugiere un enfoque en chino que podria degradar el rendimiento en castellano.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume toda la responsabilidad legal sobre el contenido generado.
- Repositorio sin descargas ni validacion de la comunidad: no hay evidencia de que el modelo funcione segun lo que sugiere su nombre.
- No apto para produccion sin una evaluacion independiente exhaustiva.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/icecliffs/Qwen4-35B-A3B-Uncensored-16G-zh
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
