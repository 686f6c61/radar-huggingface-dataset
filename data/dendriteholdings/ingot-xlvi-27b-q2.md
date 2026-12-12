# dendriteholdings/Ingot-XLVI-27B-Q2

## Resumen

Ingot-XLVI-27B-Q2 es un modelo de lenguaje de 27.000 millones de parametros distribuido en formato GGUF cuantizado de forma agresiva (entre 1,75 y 2,125 bits por peso), derivado de Prism ML Ternary Bonsai 2 27B. Lo publica el usuario dendriteholdings como espejo publico de una submission ganadora del subred Bittensor denominado Ingot, en el que los mineros compiten por producir la cuantizacion que mas se aproxima a un modelo profesor fijo. En este caso el minero reajusto los pesos no ternarios para acercar la salida del modelo a Qwen3.8-27B, que actua como referencia.

La relevancia del modelo es doble. Por un lado demuestra que es posible mantener un modelo de 27B en menos de 8 GB de pesos con una divergencia KL de 0,08144 frente al profesor en BF16, lo que abre la puerta a inferencia local en GPUs de consumo. Por otro lado, su ecosistema de ejecucion es atipico: requiere un fork especifico de llama.cpp (DendriteLabs) que incorpora una rotacion de Hadamard y una actualizacion de estado de atencion lineal que el llama.cpp oficial no implementa.

El modelo base es Ternary Bonsai 2 27B de Prism ML, un transformer con pesos ternarios y atencion lineal parcial. Ingot-XLVI conserva los codigos ternarios y reajusta el resto de pesos. Se distribuye en dos ficheros: PTQ1_0 (1,75 bpw, 5,95 GB) y PQ2_0 (2,125 bpw, 7,21 GB), ambos con los mismos pesos decodificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos ternarios y atencion lineal (familia Ternary Bonsai 2) |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria: PTQ1_0 (1,75 bpw) y PQ2_0 (2,125 bpw, mismo contenido ternario en contenedor de 2 bits) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 13,2 GB (dos ficheros GGUF) |
| Modelo base | prism-ml/Ternary-Bonsai-2-27B-gguf |
| Bits por peso | 1,75 (PTQ1_0) / 2,125 (PQ2_0) |
| Tamano de fichero | 5,95 GB (PTQ1_0) / 7,21 GB (PQ2_0) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Ternary Bonsai 2 27B de Prism ML: un transformer con pesos ternarios y atencion lineal parcial, disenado para reducir el coste de memoria y computo manteniendo capacidad de razonamiento. Ingot-XLVI no reentrena desde cero: parte de los codigos ternarios de Bonsai 2 y el minero reajusta el resto de pesos (los no ternarios) mediante un proceso de optimizacion orientado a minimizar la divergencia KL respecto a Qwen3.8-27B, que actua como profesor de referencia en el subred Ingot.

El proceso de cuantizacion es el nucleo tecnico del modelo. Cada bloque de 128 pesos conserva sus codigos ternarios y su escala en fp16. El fichero PTQ1_0 es un reempaquetado sin perdida del fichero original del minero (PQ2_0) al formato de Prism, de modo que cada peso decodifica al mismo valor. La metrica de calidad publicada es la divergencia KL por token de respuesta entre el modelo y el profesor en BF16, ponderada por dominio: 0,08144 para este modelo frente a 0,08321 del rey anterior en la misma evaluacion. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esa informacion no esta disponible.

## Capacidades

- Generacion de texto conversacional y de respuesta abierta (pipeline text-generation, tag conversational).
- Razonamiento y conocimiento general heredado del profesor Qwen3.8-27B, aunque degradado por la cuantizacion ternaria.
- Capacidad multimodal opcional: se puede anadir la torre de vision de Ternary Bonsai 2 27B como proyector mmproj (Q8_0 o BF16), aunque el autor advierte que no fue entrenada para estos pesos y la calidad de imagen no esta verificada.
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como servidor compatible con la API de OpenAI mediante llama-server con --jinja.
- Decodificacion especulativa mediante el drafter DFlash 2 (dendriteholdings/Ingot-27B-DFlash2), que acelera la generacion aproximadamente 1,8x en modo greedy y 1,3-1,4x con muestreo.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: con 5,95-7,21 GB de pesos, el modelo cabe en tarjetas de 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070) usando el fork de Dendrite, lo que permite desplegar un 27B en hardware de escritorio.
- Despliegue en estaciones de trabajo con GPU profesional: en una RTX PRO 6000 Blackwell (96 GB) alcanza 137-145 tok/s de decodificacion y 3.865 tok/s de prompt, adecuado para servir chat interactivo a varios usuarios.
- Prototipado y experimentacion en Mac: en un Mac Studio M3 Ultra con el fork de Dendrite logra 52,8-56,4 tok/s de decodificacion, suficiente para desarrollo y pruebas sin GPU dedicada.
- Servicio de chat compatible con OpenAI: el tag endpoints_compatible y el flag --jinja permiten exponerlo como backend de una API compatible, integrandolo en aplicaciones existentes sin reescribir el cliente.
- Investigacion sobre cuantizacion extrema: sirve como caso de estudio reproducible de como la cuantizacion ternaria con reajuste de pesos no ternarios preserva la distribucion del profesor (KL 0,08144), util para quienes investigan compresion de modelos.
- Generacion acelerada con decodificacion especulativa: combinado con el drafter DFlash 2, permite flujos de generacion larga (resumenes, redaccion) con menor latencia a cambio de unos 6 GB adicionales de VRAM.
- Experimentacion multimodal: anadiendo el proyector mmproj de Bonsai 2 se puede probar entrada de imagenes, aunque con la advertencia de que la calidad no esta validada para estos pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica de calidad publicada es la divergencia KL frente al profesor:

| Metrica | Ingot-XLVI-27B-Q2 | Rey anterior (misma evaluacion) |
|---|---|---|
| KL(profesor ‖ modelo), por token de respuesta | 0,08144 | 0,08321 |

Rendimiento de inferencia publicado (llama-bench, tg128 y pp512, -ngl 99 -fa 1):

| Hardware | Fichero | Decodificacion (tok/s) | Prompt (tok/s) |
|---|---|---|---|
| RTX PRO 6000 Blackwell 96 GB | PQ2_0 | 137 | 3.865 |
| RTX PRO 6000 Blackwell 96 GB | PTQ1_0 | 145 | 3.865 |
| Mac Studio M3 Ultra, fork PrismML stock | PQ2_0 | 44,5 | 432 |
| Mac Studio M3 Ultra, fork PrismML stock | PTQ1_0 | 43,1 | 368 |
| Mac Studio M3 Ultra, fork Dendrite (Metal) | PQ2_0 | 56,4 | 432 |
| Mac Studio M3 Ultra, fork Dendrite (Metal) | PTQ1_0 | 52,8 | 368 |
| RTX 5090 (dato de PrismML para Bonsai 2 PQ2_0) | PQ2_0 | 142 | no disponible |

## Requisitos de hardware

- VRAM para pesos: 5,95 GB (PTQ1_0) o 7,21 GB (PQ2_0); con overhead de contexto y KV cache, prever 8-10 GB para uso comodo.
- VRAM adicional con decodificacion especulativa: unos 6 GB mas si se usa el drafter DFlash 2 Q8_0.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 5090). El autor reporta 142 tok/s en RTX 5090 para el modelo base equivalente.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) para maxima velocidad (137-145 tok/s); RTX 5090 para escritorio de altas prestaciones; cualquier GPU con 8 GB o mas para uso basico.
- Apple Silicon: funciona en Mac Studio M3 Ultra con Metal (52,8-56,4 tok/s con el fork de Dendrite).
- Opciones de despliegue: exclusivamente llama.cpp con el fork de DendriteLabs en el commit 40e2018 (llama-server con --jinja). El llama.cpp oficial no ejecuta estos ficheros. No hay soporte documentado para vLLM, TGI ni Ollama.
- Latencia y throughput: ver tabla de benchmarks; el fichero PTQ1_0 decodifica algo mas rapido en GPU (145 vs 137 tok/s) pese a ser menor, mientras que en Mac el PQ2_0 rinde mejor con el parche de Dendrite.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-XLVI-27B-Q2 | ~26,9B | no disponible | Ternaria 1,75-2,125 bpw | no disponible | GGUF, fork Dendrite de llama.cpp |
| prism-ml/Ternary-Bonsai-2-27B-gguf | ~27B | no disponible | Ternaria (PQ2_0/PTQ1_0) | no disponible | GGUF, fork PrismML de llama.cpp |
| dendriteholdings/Ingot-genesis-27B-Q2 | 27B | no disponible | Ternaria 2 bits | no disponible | GGUF, fork Dendrite de llama.cpp |
| Qwen3.8-27B (profesor de referencia) | 27B | no disponible | BF16 y otras | no disponible | no disponible en la informacion |

No se dispone de datos de benchmarks comparativos entre estos modelos mas alla de la metrica KL frente al profesor.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; verificar antes de desplegar en produccion.
- Dependencia de un fork no oficial de llama.cpp (DendriteLabs, commit 40e2018): el llama.cpp oficial no ejecuta los ficheros, lo que complica el mantenimiento y la portabilidad.
- Cuantizacion ternaria extrema: la perdida de calidad frente al modelo en BF16 esta cuantificada solo como KL (0,08144); no hay evaluaciones en tareas concretas que permitan estimar el impacto real en razonamiento, codigo o matematicas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay datos especificos de tasas de alucinacion para este modelo.
- Idiomas soportados no documentados: no se puede garantizar calidad en castellano ni en otros idiomas distintos del que domine el profesor.
- Capacidad multimodal no validada: el proyector mmproj de Bonsai 2 no fue entrenado para estos pesos y la calidad de imagen es desconocida.
- Longitud de contexto no disponible: no se puede planificar el uso con documentos largos sin verificacion empirica.
- Origen comunitario y trazabilidad limitada: es una submission de un minero de Bittensor, sin model card tecnica detallada ni datos de entrenamiento.
- Sesgos conocidos: no documentados; se heredan del modelo profesor y de los datos de este, sin evaluacion publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XLVI-27B-Q2
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Modelo de referencia de layout: https://huggingface.co/dendriteholdings/Ingot-genesis-27B-Q2
- Drafter de decodificacion especulativa: https://huggingface.co/dendriteholdings/Ingot-27B-DFlash2
- Fork de llama.cpp de DendriteLabs: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluacion: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
- Proyector de vision Q8_0: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-Q8_0.gguf
- Proyector de vision BF16: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf/blob/b072e1d3b35a0a630cece372c2127528e0994386/Ternary-Bonsai-2-27B-mmproj-BF16.gguf
