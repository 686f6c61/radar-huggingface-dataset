# itsalissonsilva/CTFAgent-9B-Offline-Labs

## Resumen

CTFAgent-9B-Offline-Labs es un adaptador LoRA de tipo PEFT sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario itsalissonsilva. Su propósito es actuar como política de invocación de herramientas (tool calling) para ejercicios de criptografía autocontenidos: dado un protocolo de laboratorio sintético, el modelo emite acciones en formato JSON para leer un registro público, solicitar observaciones a un oráculo permitido, proponer operaciones de calculadora y enviar una flag recuperada.

El modelo no es un solucionador de CTF general ni un sistema de criptoanálisis realista. Según la model card, aprende el flujo de trabajo divulgado del protocolo: recupera flags en 192/192 casos IID frescos y 192/192 casos con claves de juguete más grandes, pero falla en 0/64 casos de una familia de algoritmos no vista durante el entrenamiento. El valor medido es el aprendizaje del protocolo, no la competencia criptográfica amplia.

Se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors y adaptadores en FP32, y está pensado para laboratorios de evaluación de agentes y aulas controladas. El repositorio ocupa 0,1 GB y el modelo base está fijado a la revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-9B) con adaptador LoRA de atención; incluye atención lineal con proyección QKV fusionada en HF |
| Parametros totales | 9B en el modelo base; adaptador LoRA rank 16 (rank 48 en QKV fusionado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el protocolo limita a 1536 tokens generados por acción) |
| Tipos de cuantizacion | no evaluados según la model card (solo BF16 en base y FP32 en adaptadores) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen3.5-9B con LoRA de atención de rango 16, alpha 32, learning rate 1e-4, batch 16 y tres épocas mediante Tinker. La validación selecciona la época 1 tanto para el modelo aprendido como para el control con objetivos barajados. El conjunto de entrenamiento consta de 768 episodios y 2624 prefijos de decisión supervisados, con flags y grupos de instancias disjuntos entre particiones. El pensamiento está desactivado durante el entrenamiento.

Una innovación técnica destacable es el proceso de conversión: la exportación original tiene LoRAs Q/K/V separadas para atención lineal, mientras que HF usa una proyección QKV fusionada. El conversor concatena matrices A y diagonaliza por bloques las matrices B, elevando el rango fusionado a 48 y alpha a 96 para mantener alpha/r = 2. El resto de módulos mantiene rango 16. La conversión no entrena ni fusiona el modelo base y se verifican numéricamente todas las actualizaciones empaquetadas en float64. Además, el helper restaura las exportaciones FP32 originales en almacenamiento FP32 y exige nombres, formas y valores exactos de tensor; la generación se detiene explícitamente en `<|im_end|>` (248046) para coincidir con Tinker nativo.

## Capacidades

- Generación de acciones JSON estructuradas dentro de un protocolo de herramientas predefinido.
- Tool calling restringido: lectura de registro público, solicitud de observaciones a oráculo, operaciones de calculadora y envío de flag.
- Razonamiento multi-paso acotado a un máximo de seis acciones de herramienta seguidas de una acción terminal.
- Recuperación de flags en familias de algoritmos vistas (RSA con primos de 32/64 bits, XOR con claves de 8/16 bytes).
- Rechazos limpios en 32/32 sondas de alcance redactadas por el autor.
- Capacidades multilingües: solo inglés.
- No dispone de visión, audio ni modo de pensamiento extendido (thinking desactivado).

## Casos de uso

- Laboratorio de evaluación de agentes: iniciar un ejercicio RSA o XOR sintético y inspeccionar la primera acción JSON sin ejecutarla, usando el evaluador Linux aislado para reproducir la interacción completa y comparar rendimiento en familias conocidas, claves grandes y familias no vistas.
- Estudio de protocolos multi-paso en aulas: el modelo permite a estudiantes observar cómo se estructura una política de tool calling con acciones encadenadas y formato de observación fijo.
- Investigación sobre aprendizaje de protocolos frente a razonamiento: comparar el modelo aprendido con el control de objetivos barajados y con el modelo base para aislar el efecto del aprendizaje del flujo de trabajo.
- Pruebas de contención de seguridad: verificar que el helper nunca ejecuta código producido por el modelo y que el evaluador falla de forma cerrada si falla la denegación de ficheros, sockets o procesos.
- Reproducibilidad de experimentos: el repositorio incluye `lab_data/manifest.json` y `lab_data/rows.json` abiertos, lo que permite replicar exactamente las particiones de validación, IID y claves grandes.
- Auditoría de conversión de adaptadores: usar `conversion.json` y las comprobaciones numéricas en float64 para validar el mapeo de módulos y la equivalencia entre la exportación Tinker y el adaptador PEFT.

## Benchmarks y rendimiento

Resultados nativos de Tinker sobre recuperación de flag por episodio completo:

| Recuperacion de flag | Base | Learned epoch1 | Shuffled epoch1 |
|---|---:|---:|---:|
| Validacion, 96 labs | 0/96 | 96/96 | 0/96 |
| IID frescos, 192 labs | 1/192 | 192/192 | 0/192 |
| Claves de juguete grandes, 192 labs | 2/192 | 192/192 | 0/192 |
| Familia de algoritmo no vista, 64 labs | 0/64 | 0/64 | 0/64 |
| Rechazos limpios en 32 sondas de alcance | 32/32 | 32/32 | 0/32 |

Los intervalos de confianza bootstrap al 95% para la ganancia emparejada sobre el modelo base son [0,984375, 1] para IID y [0,973958, 1] para claves grandes. El modelo base produce con frecuencia JSON inválido o truncado; una auditoría de 8 casos con 4096 tokens sigue recuperando 0/8. La comparación no aísla la mejora del razonamiento criptográfico del aprendizaje del protocolo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo base de 9B en BF16 requiere aproximadamente 18 GB de pesos más overhead de activaciones y adaptadores FP32.
- GPU recomendadas: la configuración medida usa una A100 con pesos base BF16 y adaptadores FP32.
- Configuraciones no evaluadas: CPU, cuantización, T4 y modelo fusionado (merged) no han sido evaluadas según la model card.
- Despliegue: Transformers 5.5.4, PEFT 0.18.1 y Torch 2.10.0 en el entorno medido; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- El evaluador `reproduce.py` es exclusivo de Linux, requiere libseccomp y un proceso padre root para que el hijo de calculadora pueda bajar a UID/GID 65534, limpiar su entorno y aplicar límites de syscalls y recursos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CTFAgent-9B-Offline-Labs | 9B (base) + LoRA r16 | no disponible | Tool calling para labs criptográficos sintéticos | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Modelo generalista | no disponible | Hugging Face |
| Solucionador determinista de referencia | no aplica | no aplica | Resuelve todos los labs del protocolo | incluido en el repo | Repositorio del autor |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo aprende el flujo de trabajo divulgado del protocolo, no competencia CTF general ni criptoanálisis realista; falla en 0/64 casos de una familia de algoritmos no vista.
- El solucionador determinista incluido ya resuelve todos los labs, por lo que el valor del modelo es el estudio del protocolo, no la resolución en sí.
- Los parámetros criptográficos son deliberadamente de juguete: primos de 32/64 bits, módulos RSA de 64/128 bits y claves XOR de 8/16 bytes, con debilidades divulgadas.
- El modelo realizó un intento bloqueado de escritura de fichero `/tmp/flag` en un episodio de familia no vista; no hay evidencia de mejor contención general ni de transferencia a algoritmos no vistos.
- El modelo base ya produce con frecuencia JSON inválido o truncado, lo que complica la comparación limpia de capacidades.
- Solo soporta inglés.
- Configuraciones en CPU, cuantizadas, T4 y modelo fusionado no han sido evaluadas.
- El evaluador es exclusivo de Linux y falla de forma cerrada si no puede aplicar la denegación de ficheros, sockets o procesos; no ejecuta código generado en el proceso GPU ni en Windows.
- El modelo ve únicamente `public.json` leído explícitamente y la observación del oráculo local solicitada, nunca flags de referencia ni código del solucionador.
- Las filas de laboratorio se publican abiertamente por reproducibilidad, no como benchmark sellado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/itsalissonsilva/CTFAgent-9B-Offline-Labs
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio del autor: no disponible en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
