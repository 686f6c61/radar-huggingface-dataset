# 4ltena/kasumi-1-137M

## Resumen

`kasumi-1-137M` es un modelo de lenguaje de 137 millones de parametros desarrollado por el usuario 4ltena, publicado en Hugging Face bajo licencia Apache 2.0. Se presenta como el tier "Small (Edge)" de la arquitectura **Noesis**, una arquitectura experimental descrita por el autor como "4D Zero-KV, Zero-Attention, strict O(1) GPU state", lo que sugiere un diseno orientado a eliminar el coste cuadratico de la atencion clasica mediante un estado recurrente de complejidad constante en GPU.

El modelo se etiqueta con terminos como `linear-rnn`, `state-space-model`, `zero-kv` y `zero-attention`, lo que lo situa en la familia de arquitecturas recurrentes lineales o de espacio de estados (SSM), alternativas a los transformers clasicos para escenarios de inferencia en dispositivos con recursos limitados. Su tamano de 137M parametros lo hace candidato a despliegues en edge y en GPUs de consumo.

La relevancia actual es limitada pero informativa: la model card indica explicitamente que el estado es "Pretraining in progress (Noesis v1)", por lo que no es un modelo listo para produccion, sino un checkpoint intermedio de un proyecto de investigacion sobre arquitecturas sin atencion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Noesis (4D Zero-KV / Zero-Attention / O(1) GPU state), familia linear-RNN / state-space-model |
| Parametros totales | 137M (segun nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La arquitectura Noesis se describe en la model card como "4D Zero-KV, Zero-Attention, strict O(1) GPU state". Los tags `linear-rnn` y `state-space-model` apuntan a un modelo recurrente lineal o SSM en el que el estado interno se actualiza con coste constante por token, evitando el cache KV y la atencion cuadratica de los transformers. El calificativo "4D" y "Zero-KV" sugiere un estado recurrente multidimensional sin cache de claves/valores, aunque la model card no detalla la formulacion matematica ni las dimensiones del estado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o instruccion. La model card indica que el entrenamiento previo esta en curso ("Pretraining in progress"), por lo que los pesos publicados corresponden a un checkpoint intermedio y no a un modelo final afinado. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal hibrida mas alla de la propia arquitectura Noesis.

## Capacidades

- Generacion de texto autoregresiva (capacidad esperada en un modelo de lenguaje, aunque no verificada en la model card).
- Razonamiento, codigo, matematicas y vision: no disponible; no hay evidencia de que el modelo soporte estas tareas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se declaran idiomas soportados.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion de arquitecturas sin atencion: el modelo sirve como banco de pruebas para evaluar si un SSM/linear-RNN de 137M con estado O(1) puede igualar a transformers pequenos en perplejidad y generacion, comparando curvas de entrenamiento y coste de inferencia.
- Inferencia en dispositivos edge: por su tamano (137M) y su estado de complejidad constante, es adecuado para prototipos en GPUs de consumo o SoCs, midiendo latencia y memoria frente a un transformer de tamano equivalente.
- Experimentos de eficiencia de memoria: al eliminar el cache KV, permite medir el ahorro de VRAM en generacion de secuencias largas, aunque la longitud de contexto soportada no esta documentada.
- Base para fine-tuning academico: con licencia Apache 2.0, puede usarse como punto de partida para experimentos de ajuste supervisado en dominios concretos una vez finalice el pretraining.
- Evaluacion comparativa de SSM: util para reproducir benchmarks de perplejidad frente a modelos recurrentes lineales similares (Mamba, RWKV, etc.) en el rango de 100-200M.
- Docencia y demostraciones: permite ilustrar en un aula o blog el funcionamiento de un modelo de lenguaje con estado recurrente constante, sin requerir hardware de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia orientativa, un modelo de 137M en FP16 ocuparia aproximadamente 0,27 GB de pesos, y en cuantizacion de 8 bits unos 0,14 GB, sin contar el estado recurrente ni el overhead del runtime.
- GPU recomendadas: no disponible; por tamano, cabria en cualquier GPU consumer moderna (RTX 3060, RTX 4090) e incluso en CPU.
- Cabe en consumer GPU: si, por el tamano de parametros, aunque no hay confirmacion oficial de compatibilidad con runtimes concretos.
- Opciones de despliegue: no disponible; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI. Al ser una arquitectura no estandar (Zero-Attention), es probable que requiera codigo de inferencia propio del autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Estado |
|---|---|---|---|---|---|
| kasumi-1-137M | 137M | no disponible | Noesis (linear-RNN / SSM, zero-attention) | Apache 2.0 | Pretraining en curso |
| Mamba-130M | 130M | no disponible en esta ficha | SSM selectivo | Apache 2.0 | Publicado |
| RWKV-4 169M | 169M | no disponible en esta ficha | RNN lineal | Apache 2.0 | Publicado |
| GPT-2 124M | 124M | 1024 tokens | Transformer | MIT | Publicado |

La comparativa es orientativa por rango de parametros; no se dispone de datos de rendimiento de `kasumi-1-137M` para establecer una comparacion cuantitativa con Mamba, RWKV o GPT-2.

## Limitaciones y advertencias

- El modelo esta en fase de pretraining ("Pretraining in progress"), por lo que no debe usarse en produccion ni como base de aplicaciones reales.
- No hay informacion sobre sesgos, datos de entrenamiento ni composicion del corpus, lo que impide evaluar riesgos de sesgo o contaminacion.
- Riesgo de alucinacion: no evaluado; al ser un checkpoint intermedio, la calidad de generacion es incierta.
- Longitud de contexto e idiomas soportados no documentados; no se puede garantizar el comportamiento en secuencias largas ni en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado experimental del modelo desaconseja cualquier despliegue productivo.
- La arquitectura no estandar (Zero-Attention) implica que las herramientas habituales (vLLM, llama.cpp, transformers) pueden no soportarla sin adaptaciones.
- No se han publicado benchmarks ni evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/4ltena/kasumi-1-137M
- Paper, blog, repositorio o demo adicionales: no disponible en la informacion proporcionada.
